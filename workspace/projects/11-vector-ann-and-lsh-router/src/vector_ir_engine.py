"""
Hybrid BM25 Block-Max WAND, Johnson-Lindenstrauss Projection, and HNSW / Vamana
Vector Similarity Engine.

Implemented strictly with the Python 3 standard library for Project 11
(``11-vector-ann-and-lsh-router``). Combines:
1. Sparse lexical inverted indexing with Okapi BM25 scoring (Lucene strictly
   positive smoothed IDF) and exact Block-Max WAND dynamic block skipping
   (Ding & Suel, SIGIR 2011).
2. Johnson-Lindenstrauss random Gaussian metric embedding.
3. Hierarchical Navigable Small World (HNSW) proximity graph search with
   Algorithm 4 diversity pruning (Malkov & Yashunin, IEEE TPAMI 2020) and a
   Vamana-style alpha-RNG ``robust_prune`` helper (Subramanya et al., NeurIPS 2019).
4. Reciprocal Rank Fusion (RRF) hybrid lexical + dense retrieval.
"""

from __future__ import annotations

from bisect import bisect_left
from collections import Counter, defaultdict
from dataclasses import dataclass
import heapq
import math
import random
from typing import Dict, List, Optional, Sequence, Set, Tuple


def _squared_l2(vec_a: Sequence[float], vec_b: Sequence[float]) -> float:
    """Computes squared Euclidean distance between two equal-length vectors.

    Time Complexity:
        O(D) where D is the vector dimensionality.
    Space Complexity:
        O(1).
    """
    total = 0.0
    for a, b in zip(vec_a, vec_b):
        diff = a - b
        total += diff * diff
    return total


def _euclidean_l2(vec_a: Sequence[float], vec_b: Sequence[float]) -> float:
    """Computes Euclidean (L2) distance between two equal-length vectors."""
    return math.sqrt(_squared_l2(vec_a, vec_b))


@dataclass(frozen=True)
class _TermPostingData:
    """Immutable compiled posting list and block-max metadata for a single term."""

    idf: float
    postings: Tuple[Tuple[int, int], ...]
    doc_ids: Tuple[int, ...]
    blocks: Tuple[Tuple[int, float], ...]
    term_max_score: float


class _PostingCursor:
    """Mutable cursor over a term's posting list and block-max skip table."""

    __slots__ = (
        "term_order",
        "weight",
        "idf",
        "postings",
        "doc_ids",
        "blocks",
        "block_size",
        "term_max",
        "pos",
        "block_idx",
        "cur_doc",
        "cur_tf",
    )

    def __init__(
        self,
        term_order: int,
        weight: int,
        data: _TermPostingData,
        block_size: int,
    ) -> None:
        self.term_order = term_order
        self.weight = weight
        self.idf = data.idf
        self.postings = data.postings
        self.doc_ids = data.doc_ids
        self.blocks = [
            (max_doc, weight * bmax) for max_doc, bmax in data.blocks
        ]
        self.block_size = block_size
        self.term_max = weight * data.term_max_score
        self.pos = 0
        self.block_idx = 0
        self.cur_doc = self.postings[0][0]
        self.cur_tf = self.postings[0][1]

    @property
    def exhausted(self) -> bool:
        return self.pos >= len(self.postings)

    def advance_one(self) -> None:
        """Advances cursor by a single posting entry."""
        self.pos += 1
        if self.pos < len(self.postings):
            self.cur_doc, self.cur_tf = self.postings[self.pos]
            self.block_idx = self.pos // self.block_size

    def seek(self, target_doc: int) -> None:
        """Seeks to the first posting with doc_id >= target_doc using block headers.

        Time Complexity:
            O(log(N_t / B) + log B) = O(log N_t) where N_t is posting list length.
        """
        if self.pos >= len(self.postings) or self.cur_doc >= target_doc:
            return

        # Advance block_idx until block_max_doc >= target_doc
        num_blocks = len(self.blocks)
        b = self.block_idx
        while b < num_blocks and self.blocks[b][0] < target_doc:
            b += 1

        if b >= num_blocks:
            self.pos = len(self.postings)
            self.block_idx = num_blocks
            return

        lo = max(self.pos, b * self.block_size)
        hi = min(len(self.postings), (b + 1) * self.block_size)
        new_pos = bisect_left(self.doc_ids, target_doc, lo, hi)
        self.pos = new_pos
        if self.pos < len(self.postings):
            self.cur_doc, self.cur_tf = self.postings[self.pos]
            self.block_idx = self.pos // self.block_size

    def block_upper_bound(self, target_doc: int) -> Tuple[float, Optional[int]]:
        """Returns (weighted block_max_score, block_max_doc_id) covering target_doc.

        If target_doc exceeds the last posting of this term, returns (0.0, None).
        """
        b = self.block_idx
        num_blocks = len(self.blocks)
        while b < num_blocks and self.blocks[b][0] < target_doc:
            b += 1
        if b >= num_blocks:
            return 0.0, None
        max_doc, bmax = self.blocks[b]
        return bmax, max_doc


class BM25InvertedIndex:
    """Inverted index with Okapi BM25 scoring and exact Block-Max WAND retrieval.

    Uses Lucene's strictly positive smoothed IDF formula:
        IDF(t) = ln(1 + (N - df(t) + 0.5) / (df(t) + 0.5)) > 0
    guaranteeing non-negative term contributions and valid monotonic block upper
    bounds even when a query term appears in all N documents (df(t) == N).

    Invariants:
        - Every posting list is sorted strictly ascending by ``doc_id``.
        - Every block's ``block_max_score`` equals the exact maximum BM25 term score
          over all postings inside that contiguous block of size ``block_size``.
        - ``search_block_max_wand`` returns the exact same top-k ``(doc_id, score)``
          list as ``search_exhaustive`` (with identical ``(-score, doc_id)``
          tie-breaking).
    """

    def __init__(
        self,
        block_size: int = 16,
        k1: float = 1.5,
        b: float = 0.75,
    ) -> None:
        if block_size < 1:
            raise ValueError(f"block_size must be >= 1, got {block_size}")
        if k1 < 0.0:
            raise ValueError(f"k1 must be >= 0.0, got {k1}")
        if not (0.0 <= b <= 1.0):
            raise ValueError(f"b must be in [0.0, 1.0], got {b}")

        self.block_size: int = block_size
        self.k1: float = k1
        self.b: float = b

        self._doc_lengths: Dict[int, int] = {}
        self._total_length: int = 0
        self._raw_postings: Dict[str, List[Tuple[int, int]]] = defaultdict(list)
        self._compiled: Dict[str, _TermPostingData] = {}
        self._avgdl: float = 0.0
        self._dirty: bool = False

        self.last_postings_evaluated: int = 0
        self.last_blocks_skipped: int = 0

    def __len__(self) -> int:
        return len(self._doc_lengths)

    def add_document(self, doc_id: int, tokens: Sequence[str]) -> None:
        """Indexes a document's token sequence under a unique integer ``doc_id``.

        Time Complexity:
            O(|tokens|) amortized.
        Space Complexity:
            O(unique tokens in document).
        """
        if doc_id in self._doc_lengths:
            raise ValueError(f"Duplicate doc_id {doc_id} in BM25InvertedIndex")

        dl = len(tokens)
        self._doc_lengths[doc_id] = dl
        self._total_length += dl

        tf_map = Counter(tokens)
        for term, tf in tf_map.items():
            self._raw_postings[term].append((doc_id, tf))

        self._dirty = True

    def _term_score(self, idf: float, tf: int, dl: int) -> float:
        """Computes Okapi BM25 term contribution for a single (term, doc) pair."""
        if tf <= 0:
            return 0.0
        if self.k1 == 0.0:
            return idf
        norm_dl = (dl / self._avgdl) if self._avgdl > 0.0 else 0.0
        denom = tf + self.k1 * (1.0 - self.b + self.b * norm_dl)
        return idf * (tf * (self.k1 + 1.0)) / denom

    def _finalize(self) -> None:
        """Lazily compiles IDF values and per-block upper bounds when dirty.

        Time Complexity:
            O(sum_t df(t) log df(t)) if postings are unsorted, O(sum_t df(t)) when
            doc_ids arrive in sorted order.
        """
        if not self._dirty:
            return

        num_docs = len(self._doc_lengths)
        self._avgdl = (self._total_length / num_docs) if num_docs > 0 else 0.0
        compiled: Dict[str, _TermPostingData] = {}

        for term, plist in self._raw_postings.items():
            # Ensure strictly ascending doc_id order
            sorted_plist = sorted(plist, key=lambda pair: pair[0])
            df = len(sorted_plist)
            idf = math.log(1.0 + (num_docs - df + 0.5) / (df + 0.5))
            assert idf > 0.0, "Lucene smoothed IDF must remain strictly positive"

            blocks: List[Tuple[int, float]] = []
            term_max = 0.0
            for start in range(0, df, self.block_size):
                chunk = sorted_plist[start : start + self.block_size]
                max_doc = chunk[-1][0]
                bmax = 0.0
                for doc_id, tf in chunk:
                    s = self._term_score(idf, tf, self._doc_lengths[doc_id])
                    if s > bmax:
                        bmax = s
                blocks.append((max_doc, bmax))
                if bmax > term_max:
                    term_max = bmax

            doc_ids_tuple = tuple(doc_id for doc_id, _ in sorted_plist)
            compiled[term] = _TermPostingData(
                idf=idf,
                postings=tuple(sorted_plist),
                doc_ids=doc_ids_tuple,
                blocks=tuple(blocks),
                term_max_score=term_max,
            )

        self._compiled = compiled
        self._dirty = False

    def _prepare_query_terms(
        self, query_tokens: Sequence[str]
    ) -> List[Tuple[str, int, _TermPostingData]]:
        """Deduplicates query terms preserving first-seen order and term weights."""
        counts: Dict[str, int] = {}
        for tok in query_tokens:
            if tok in self._compiled:
                counts[tok] = counts.get(tok, 0) + 1
        return [
            (term, weight, self._compiled[term])
            for term, weight in counts.items()
        ]

    def search_exhaustive(
        self,
        query_tokens: Sequence[str],
        k: int = 10,
    ) -> List[Tuple[int, float]]:
        """Computes exact top-k BM25 documents by scanning all query posting lists.

        Time Complexity:
            O(sum_{t in q} df(t) + M log k) where M is matching documents.
        Space Complexity:
            O(M) for score accumulation.
        """
        if k < 0:
            raise ValueError(f"k must be >= 0, got {k}")
        self._finalize()
        self.last_postings_evaluated = 0
        self.last_blocks_skipped = 0

        if k == 0 or not self._doc_lengths or not query_tokens:
            return []

        terms = self._prepare_query_terms(query_tokens)
        if not terms:
            return []

        scores: Dict[int, float] = defaultdict(float)
        evaluated = 0
        for _, weight, data in terms:
            idf = data.idf
            for doc_id, tf in data.postings:
                evaluated += 1
                scores[doc_id] += weight * self._term_score(
                    idf, tf, self._doc_lengths[doc_id]
                )

        self.last_postings_evaluated = evaluated
        ranked = sorted(scores.items(), key=lambda item: (-item[1], item[0]))
        return ranked[:k]

    def search_block_max_wand(
        self,
        query_tokens: Sequence[str],
        k: int = 10,
    ) -> List[Tuple[int, float]]:
        """Computes exact top-k BM25 documents via Block-Max WAND dynamic pruning.

        Maintains per-block score upper bounds and a min-heap of the top-k
        candidates ``(score, -doc_id)``. A candidate pivot is evaluated only if the
        sum of covering block upper bounds exceeds ``threshold - 1e-12``, ensuring
        exact equivalence with ``search_exhaustive`` under floating-point arithmetic
        and identical ``(-score, doc_id)`` tie-breaking.

        Time Complexity:
            Sublinear in total postings on selective multi-term queries; worst-case
            O(sum_{t in q} df(t) * |q| log |q|).
        Space Complexity:
            O(|q| + k).
        """
        if k < 0:
            raise ValueError(f"k must be >= 0, got {k}")
        self._finalize()
        self.last_postings_evaluated = 0
        self.last_blocks_skipped = 0

        if k == 0 or not self._doc_lengths or not query_tokens:
            return []

        terms = self._prepare_query_terms(query_tokens)
        if not terms:
            return []

        cursors: List[_PostingCursor] = [
            _PostingCursor(idx, weight, data, self.block_size)
            for idx, (_, weight, data) in enumerate(terms)
        ]

        # Min-heap storing (score, -doc_id); heap[0] is the weakest of top-k
        top_heap: List[Tuple[float, int]] = []
        evaluated = 0
        blocks_skipped = 0

        while True:
            active = [c for c in cursors if not c.exhausted]
            if not active:
                break

            active.sort(key=lambda c: c.cur_doc)
            eff_threshold = (top_heap[0][0] - 1e-12) if len(top_heap) == k else -1.0

            # Step 1: Select pivot using term-level upper bounds
            ub_sum = 0.0
            pivot_idx = -1
            for i, c in enumerate(active):
                ub_sum += c.term_max
                if ub_sum > eff_threshold:
                    pivot_idx = i
                    break

            if pivot_idx == -1:
                # No remaining doc in any active posting list can beat threshold
                break

            pivot_doc = active[pivot_idx].cur_doc

            # Step 2: Refine upper bound at pivot_doc using Block-Max bounds
            bm_sum = 0.0
            min_block_end: Optional[int] = None
            next_doc_after_pivot: Optional[int] = None

            for c in active:
                if c.cur_doc <= pivot_doc:
                    bmax, b_end = c.block_upper_bound(pivot_doc)
                    bm_sum += bmax
                    if b_end is not None:
                        if min_block_end is None or b_end < min_block_end:
                            min_block_end = b_end
                else:
                    if next_doc_after_pivot is None or c.cur_doc < next_doc_after_pivot:
                        next_doc_after_pivot = c.cur_doc

            if bm_sum > eff_threshold:
                if active[0].cur_doc == pivot_doc:
                    # Evaluate pivot_doc in canonical term order for bit-identical sums
                    matching = [c for c in active if c.cur_doc == pivot_doc]
                    matching.sort(key=lambda c: c.term_order)
                    doc_score = 0.0
                    dl = self._doc_lengths[pivot_doc]
                    for c in matching:
                        evaluated += 1
                        doc_score += c.weight * self._term_score(c.idf, c.cur_tf, dl)
                        c.advance_one()

                    entry = (doc_score, -pivot_doc)
                    if len(top_heap) < k:
                        heapq.heappush(top_heap, entry)
                    elif entry > top_heap[0]:
                        heapq.heapreplace(top_heap, entry)
                else:
                    # No doc < pivot_doc can exceed eff_threshold; seek predecessors
                    for c in active:
                        if c.cur_doc < pivot_doc:
                            c.seek(pivot_doc)
                        else:
                            break
            else:
                # Entire interval [pivot_doc, next_target) is upper-bounded <= eff_threshold
                blocks_skipped += 1
                next_target = pivot_doc + 1
                if min_block_end is not None and min_block_end + 1 > next_target:
                    next_target = min_block_end + 1
                if next_doc_after_pivot is not None and next_doc_after_pivot < next_target:
                    next_target = next_doc_after_pivot
                if next_target <= pivot_doc:
                    next_target = pivot_doc + 1

                for c in active:
                    if c.cur_doc < next_target:
                        c.seek(next_target)
                    else:
                        break

        self.last_postings_evaluated = evaluated
        self.last_blocks_skipped = blocks_skipped

        results = [(-neg_doc, score) for score, neg_doc in top_heap]
        results.sort(key=lambda item: (-item[1], item[0]))
        return results


class JohnsonLindenstraussProjector:
    """Random Gaussian Johnson-Lindenstrauss dimensionality reduction projector.

    Constructs R in R^{k x D} with i.i.d. entries R_{ij} ~ N(0, 1) / sqrt(k) so that
    for any x, y in R^D, E[||R(x - y)||_2^2] = ||x - y||_2^2, preserving pairwise
    Euclidean distances within (1 +/- eps) with high probability for
    k = Omega(eps^{-2} log N).
    """

    def __init__(self, input_dim: int, target_dim: int, seed: int = 42) -> None:
        if input_dim < 1:
            raise ValueError(f"input_dim must be >= 1, got {input_dim}")
        if target_dim < 1:
            raise ValueError(f"target_dim must be >= 1, got {target_dim}")

        self.input_dim: int = input_dim
        self.target_dim: int = target_dim
        self.seed: int = seed

        rng = random.Random(seed)
        scale = 1.0 / math.sqrt(target_dim)
        self._matrix: Tuple[Tuple[float, ...], ...] = tuple(
            tuple(rng.gauss(0.0, 1.0) * scale for _ in range(input_dim))
            for _ in range(target_dim)
        )

    @staticmethod
    def recommended_dim(num_points: int, eps: float) -> int:
        """Computes the classical JL target dimension upper bound for (N, eps)."""
        if num_points < 2:
            raise ValueError(f"num_points must be >= 2, got {num_points}")
        if not (0.0 < eps < 1.0):
            raise ValueError(f"eps must be in (0, 1), got {eps}")
        denom = (eps * eps) / 2.0 - (eps * eps * eps) / 3.0
        return math.ceil(4.0 * math.log(num_points) / denom)

    def project(self, vector: Sequence[float]) -> List[float]:
        """Projects a single D-dimensional vector into R^k.

        Time Complexity:
            O(k * D).
        Space Complexity:
            O(k).
        """
        if len(vector) != self.input_dim:
            raise ValueError(
                f"Expected vector of dimension {self.input_dim}, got {len(vector)}"
            )
        return [
            sum(row[j] * vector[j] for j in range(self.input_dim))
            for row in self._matrix
        ]

    def project_batch(self, vectors: Sequence[Sequence[float]]) -> List[List[float]]:
        """Projects a sequence of D-dimensional vectors into R^k."""
        return [self.project(vec) for vec in vectors]


def robust_prune(
    center_vector: Sequence[float],
    candidate_ids: Sequence[int],
    vectors_by_id: Sequence[Tuple[float, ...]] | Dict[int, Tuple[float, ...]],
    max_degree: int,
    alpha: float = 1.2,
    exclude_id: Optional[int] = None,
    keep_pruned: bool = False,
) -> List[int]:
    """Vamana-style alpha-RNG RobustPrune diversity neighbor selection.

    Given center vector p and candidate node IDs V, greedily selects the closest
    candidate p* to p, adds p* to the output list, and prunes any remaining
    candidate p' satisfying:
        alpha^2 * ||p* - p'||_2^2 <= ||p - p'||_2^2
    (equivalent to alpha * d(p*, p') <= d(p, p')).

    When ``alpha == 1.0`` and ``keep_pruned == True``, this matches HNSW Algorithm 4
    ``SELECT-NEIGHBORS-HEURISTIC``.

    Time Complexity:
        O(|V| log |V| + |V| * max_degree * D).
    Space Complexity:
        O(|V|).
    """
    if max_degree < 1:
        raise ValueError(f"max_degree must be >= 1, got {max_degree}")
    if alpha < 1.0:
        raise ValueError(f"alpha must be >= 1.0, got {alpha}")

    seen: Set[int] = set()
    scored: List[Tuple[float, int]] = []
    for cid in candidate_ids:
        if cid == exclude_id or cid in seen:
            continue
        seen.add(cid)
        scored.append((_squared_l2(center_vector, vectors_by_id[cid]), cid))

    scored.sort(key=lambda item: (item[0], item[1]))

    alpha_sq = alpha * alpha
    selected: List[int] = []
    discarded: List[int] = []

    for dist_p_cand, cand_id in scored:
        if len(selected) >= max_degree:
            break
        cand_vec = vectors_by_id[cand_id]
        pruned = False
        for sel_id in selected:
            dist_sel_cand = _squared_l2(vectors_by_id[sel_id], cand_vec)
            if alpha_sq * dist_sel_cand <= dist_p_cand:
                pruned = True
                break
        if not pruned:
            selected.append(cand_id)
        elif keep_pruned:
            discarded.append(cand_id)

    if keep_pruned and len(selected) < max_degree:
        for cand_id in discarded:
            if len(selected) >= max_degree:
                break
            selected.append(cand_id)

    return selected


class HNSWIndex:
    """Hierarchical Navigable Small World (HNSW) approximate nearest neighbor index.

    Implements Malkov & Yashunin (IEEE TPAMI 2020) multi-layer proximity graph
    construction using Algorithm 4 (``SELECT-NEIGHBORS-HEURISTIC``) for diverse
    bidirectional edge selection, plus Vamana-style ``robust_prune`` support.

    Invariants:
        - Every node's out-degree is bounded by ``2 * m`` at layer 0 and ``m`` at
          layers >= 1.
        - Graph traversal tracks visited nodes by internal integer ID, making
          identical duplicate vectors and zero-norm vectors completely safe.
        - ``last_search_dist_ops`` records exact unique distance evaluations per
          ``search`` invocation.
    """

    def __init__(
        self,
        m: int = 8,
        ef_construction: int = 32,
        seed: int = 42,
        alpha: float = 1.0,
    ) -> None:
        if m < 1:
            raise ValueError(f"m must be >= 1, got {m}")
        if ef_construction < 1:
            raise ValueError(f"ef_construction must be >= 1, got {ef_construction}")
        if alpha < 1.0:
            raise ValueError(f"alpha must be >= 1.0, got {alpha}")

        self.m: int = m
        self.m_max: int = m
        self.m_max0: int = 2 * m
        self.ef_construction: int = ef_construction
        self.seed: int = seed
        self.alpha: float = alpha

        self._rng: random.Random = random.Random(seed)
        self._level_mult: float = 1.0 / math.log(max(m, 2))

        self._dim: Optional[int] = None
        self._vectors: List[Tuple[float, ...]] = []
        self._doc_ids: List[int] = []
        self._id_to_node: Dict[int, int] = {}
        self._layers: List[List[List[int]]] = []
        self._entry_point: Optional[int] = None
        self._max_level: int = -1

        self.last_search_dist_ops: int = 0

    def __len__(self) -> int:
        return len(self._vectors)

    @property
    def dim(self) -> Optional[int]:
        return self._dim

    @property
    def max_level(self) -> int:
        return self._max_level

    def _sample_level(self) -> int:
        u = max(self._rng.random(), 1e-12)
        return int(-math.log(u) * self._level_mult)

    def _ensure_layers(self, target_max_level: int) -> None:
        while len(self._layers) <= target_max_level:
            self._layers.append([[] for _ in range(len(self._vectors))])

    def _search_layer(
        self,
        query: Sequence[float],
        entry_nodes: Sequence[int],
        ef: int,
        layer: int,
        dist_cache: Dict[int, float],
    ) -> List[Tuple[float, int]]:
        """Greedy beam search within a single HNSW graph layer."""
        vectors = self._vectors
        adj = self._layers[layer]

        def get_dist(node_idx: int) -> float:
            d = dist_cache.get(node_idx)
            if d is None:
                d = _squared_l2(query, vectors[node_idx])
                dist_cache[node_idx] = d
            return d

        visited: Set[int] = set(entry_nodes)
        candidates: List[Tuple[float, int]] = []
        results: List[Tuple[float, int]] = []  # max-heap via (-dist, node_idx)

        for ep in entry_nodes:
            d_ep = get_dist(ep)
            heapq.heappush(candidates, (d_ep, ep))
            heapq.heappush(results, (-d_ep, ep))
            if len(results) > ef:
                heapq.heappop(results)

        while candidates:
            c_dist, c_node = heapq.heappop(candidates)
            furthest_dist = -results[0][0]
            if c_dist > furthest_dist and len(results) >= ef:
                break

            for nb in adj[c_node]:
                if nb not in visited:
                    visited.add(nb)
                    d_nb = get_dist(nb)
                    if len(results) < ef or d_nb < -results[0][0]:
                        heapq.heappush(candidates, (d_nb, nb))
                        heapq.heappush(results, (-d_nb, nb))
                        if len(results) > ef:
                            heapq.heappop(results)

        out = [(-neg_d, node_idx) for neg_d, node_idx in results]
        out.sort(key=lambda item: (item[0], item[1]))
        return out

    def _select_neighbors_heuristic(
        self,
        center_vec: Sequence[float],
        candidates: Sequence[Tuple[float, int]],
        max_neighbors: int,
    ) -> List[int]:
        """HNSW Algorithm 4 SELECT-NEIGHBORS-HEURISTIC with keepPrunedConnections."""
        if not candidates:
            return []

        vectors = self._vectors
        alpha_sq = self.alpha * self.alpha
        selected: List[int] = []
        discarded: List[int] = []

        for d_eq, e_idx in candidates:
            if len(selected) >= max_neighbors:
                break
            e_vec = vectors[e_idx]
            diverse = True
            for r_idx in selected:
                d_er = _squared_l2(e_vec, vectors[r_idx])
                if d_er <= 1e-18 or (d_eq > 1e-18 and alpha_sq * d_er < d_eq):
                    diverse = False
                    break
            if diverse:
                selected.append(e_idx)
            else:
                discarded.append(e_idx)

        if len(selected) < max_neighbors:
            for e_idx in discarded:
                if len(selected) >= max_neighbors:
                    break
                selected.append(e_idx)

        return selected

    def insert(self, doc_id: int, vector: Sequence[float]) -> None:
        """Inserts a vector with unique ``doc_id`` into the HNSW index.

        Time Complexity:
            O(ef_construction * M * D * log N) expected on navigable data.
        Space Complexity:
            O(D + M) amortized per node.
        """
        if not vector:
            raise ValueError("Cannot insert an empty 0-dimensional vector")
        if doc_id in self._id_to_node:
            raise ValueError(f"Duplicate doc_id {doc_id} in HNSWIndex")

        vec_tuple = tuple(float(x) for x in vector)
        if self._dim is None:
            self._dim = len(vec_tuple)
        elif len(vec_tuple) != self._dim:
            raise ValueError(
                f"Vector dimension mismatch: expected {self._dim}, got {len(vec_tuple)}"
            )

        node_idx = len(self._vectors)
        self._vectors.append(vec_tuple)
        self._doc_ids.append(doc_id)
        self._id_to_node[doc_id] = node_idx

        level = self._sample_level()
        for layer_adj in self._layers:
            layer_adj.append([])
        if level > self._max_level:
            self._ensure_layers(level)

        if self._entry_point is None:
            self._entry_point = node_idx
            self._max_level = level
            return

        curr = self._entry_point
        curr_dist = _squared_l2(vec_tuple, self._vectors[curr])

        # Phase 1: Greedy descent from top layer down to level + 1
        for lc in range(self._max_level, level, -1):
            while True:
                changed = False
                for nb in self._layers[lc][curr]:
                    d = _squared_l2(vec_tuple, self._vectors[nb])
                    if d < curr_dist:
                        curr_dist = d
                        curr = nb
                        changed = True
                if not changed:
                    break

        # Phase 2: Beam search and bidirectional heuristic linking on layers <= min(level, max_level)
        dist_cache: Dict[int, float] = {curr: curr_dist}
        entry_nodes = [curr]
        top_insert_layer = min(level, self._max_level)

        for lc in range(top_insert_layer, -1, -1):
            candidates = self._search_layer(
                vec_tuple, entry_nodes, self.ef_construction, lc, dist_cache
            )
            max_deg = self.m_max0 if lc == 0 else self.m_max
            neighbors = self._select_neighbors_heuristic(vec_tuple, candidates, self.m)

            self._layers[lc][node_idx] = list(neighbors)
            for nb in neighbors:
                nb_list = self._layers[lc][nb]
                nb_list.append(node_idx)
                if len(nb_list) > max_deg:
                    nb_vec = self._vectors[nb]
                    nb_cands = sorted(
                        ((_squared_l2(nb_vec, self._vectors[x]), x) for x in nb_list),
                        key=lambda item: (item[0], item[1]),
                    )
                    self._layers[lc][nb] = self._select_neighbors_heuristic(
                        nb_vec, nb_cands, max_deg
                    )

            if candidates:
                entry_nodes = [c_idx for _, c_idx in candidates]

        if level > self._max_level:
            self._max_level = level
            self._entry_point = node_idx

    def search(
        self,
        query: Sequence[float],
        k: int = 10,
        ef_search: Optional[int] = None,
    ) -> List[Tuple[int, float]]:
        """Finds approximate k-nearest neighbors by Euclidean (L2) distance.

        Args:
            query: Query vector of dimensionality ``self.dim``.
            k: Number of neighbors to return.
            ef_search: Search beam width (defaults to ``max(ef_construction, k)``;
                internally clamped to ``max(ef_search, k)``).

        Returns:
            List of ``(doc_id, l2_distance)`` sorted ascending by
            ``(l2_distance, doc_id)``.

        Time Complexity:
            O(ef_search * M * D * log N) expected on navigable small-world graphs.
        """
        if k < 0:
            raise ValueError(f"k must be >= 0, got {k}")
        self.last_search_dist_ops = 0

        if k == 0 or self._entry_point is None:
            return []
        if self._dim is not None and len(query) != self._dim:
            raise ValueError(
                f"Query dimension mismatch: expected {self._dim}, got {len(query)}"
            )

        q_tuple = tuple(float(x) for x in query)
        ef_eff = max(ef_search if ef_search is not None else self.ef_construction, k)
        ef_eff = min(ef_eff, len(self._vectors)) if k <= len(self._vectors) else len(self._vectors)
        ef_eff = max(ef_eff, k)

        dist_cache: Dict[int, float] = {}

        def get_dist(node_idx: int) -> float:
            d = dist_cache.get(node_idx)
            if d is None:
                d = _squared_l2(q_tuple, self._vectors[node_idx])
                dist_cache[node_idx] = d
            return d

        curr = self._entry_point
        curr_dist = get_dist(curr)

        for lc in range(self._max_level, 0, -1):
            while True:
                changed = False
                for nb in self._layers[lc][curr]:
                    d = get_dist(nb)
                    if d < curr_dist:
                        curr_dist = d
                        curr = nb
                        changed = True
                if not changed:
                    break

        candidates = self._search_layer(q_tuple, [curr], ef_eff, 0, dist_cache)
        self.last_search_dist_ops = len(dist_cache)

        results = [
            (self._doc_ids[node_idx], math.sqrt(max(0.0, sq_d)))
            for sq_d, node_idx in candidates
        ]
        results.sort(key=lambda item: (item[1], item[0]))
        return results[:k]

    def exact_search(
        self,
        query: Sequence[float],
        k: int = 10,
    ) -> List[Tuple[int, float]]:
        """Exact brute-force L2 scan oracle for Recall@k evaluation.

        Time Complexity:
            O(N * D + N log k).
        """
        if k < 0:
            raise ValueError(f"k must be >= 0, got {k}")
        if k == 0 or not self._vectors:
            return []
        if self._dim is not None and len(query) != self._dim:
            raise ValueError(
                f"Query dimension mismatch: expected {self._dim}, got {len(query)}"
            )

        q_tuple = tuple(float(x) for x in query)
        scored = [
            (
                self._doc_ids[idx],
                math.sqrt(max(0.0, _squared_l2(q_tuple, vec))),
            )
            for idx, vec in enumerate(self._vectors)
        ]
        scored.sort(key=lambda item: (item[1], item[0]))
        return scored[:k]


def hybrid_rrf_search(
    bm25_index: BM25InvertedIndex,
    hnsw_index: HNSWIndex,
    query_tokens: Sequence[str],
    query_vector: Sequence[float],
    k: int = 10,
    candidate_k: int = 50,
    ef_search: Optional[int] = None,
    rrf_k: int = 60,
    use_bmw: bool = True,
) -> List[Tuple[int, float]]:
    """Combines sparse BM25 and dense HNSW rankings via Reciprocal Rank Fusion (RRF).

    Score formula (Cormack, Clarke & Buettcher, SIGIR 2009):
        RRF(d) = sum_{r in {BM25, HNSW}} 1 / (rrf_k + rank_r(d))
    where ``rank_r(d)`` is 1-based within each candidate list of depth ``candidate_k``.

    Time Complexity:
        O(T_BM25 + T_HNSW + candidate_k log candidate_k).
    """
    if k < 0:
        raise ValueError(f"k must be >= 0, got {k}")
    if candidate_k < 1:
        raise ValueError(f"candidate_k must be >= 1, got {candidate_k}")
    if rrf_k < 1:
        raise ValueError(f"rrf_k must be >= 1, got {rrf_k}")
    if k == 0:
        return []

    bm25_hits = (
        bm25_index.search_block_max_wand(query_tokens, candidate_k)
        if use_bmw
        else bm25_index.search_exhaustive(query_tokens, candidate_k)
    )
    hnsw_hits = hnsw_index.search(
        query_vector,
        candidate_k,
        ef_search=max(ef_search or candidate_k, candidate_k),
    )

    rrf_scores: Dict[int, float] = defaultdict(float)
    for rank, (doc_id, _) in enumerate(bm25_hits, start=1):
        rrf_scores[doc_id] += 1.0 / (rrf_k + rank)
    for rank, (doc_id, _) in enumerate(hnsw_hits, start=1):
        rrf_scores[doc_id] += 1.0 / (rrf_k + rank)

    fused = sorted(rrf_scores.items(), key=lambda item: (-item[1], item[0]))
    return fused[:k]
