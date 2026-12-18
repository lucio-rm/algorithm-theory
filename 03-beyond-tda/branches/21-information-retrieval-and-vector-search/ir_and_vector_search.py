"""
Pure Python Standard Library Module for Branch 21:
Information Retrieval, Metric Indexing, and Vector Similarity Search (03-ir).

Implements three foundational algorithmic pillars from scratch with zero
external dependencies:
1. Lexical Retrieval (03.21.1): Inverted index with block-max metadata,
   Okapi BM25 term-saturation scoring, WAND dynamic pruning, and
   Block-Max WAND (BMW) exact top-k retrieval.
2. Locality-Sensitive Hashing & Quantization (03.21.2): Euclidean p-stable
   LSH (E2LSH), SimHash cosine LSH, Product Quantization (PQ) subspace
   k-means codebooks, and Asymmetric Distance Computation (ADC).
3. Proximity Graphs (03.21.3): Hierarchical Navigable Small World (HNSW)
   multi-layer beam index and Vamana / DiskANN single-layer graph with
   two-pass alpha-RNG RobustPrune and PQ-assisted beam search.
"""

from __future__ import annotations

import heapq
import math
import random
from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple

Vector = Sequence[float]


# ---------------------------------------------------------------------------
# Basic Vector Geometry Primitives
# ---------------------------------------------------------------------------


def dot_product(u: Vector, v: Vector) -> float:
    """Computes Euclidean inner product <u, v> in O(d) time."""
    if len(u) != len(v):
        raise ValueError(f"Dimension mismatch: {len(u)} != {len(v)}")
    return sum(a * b for a, b in zip(u, v))


def l2_norm_sq(v: Vector) -> float:
    """Computes squared Euclidean norm ||v||_2^2 in O(d) time."""
    return sum(x * x for x in v)


def l2_dist_sq(u: Vector, v: Vector) -> float:
    """Computes squared Euclidean distance ||u - v||_2^2 in O(d) time."""
    if len(u) != len(v):
        raise ValueError(f"Dimension mismatch: {len(u)} != {len(v)}")
    return sum((a - b) * (a - b) for a, b in zip(u, v))


def l2_dist(u: Vector, v: Vector) -> float:
    """Computes Euclidean distance ||u - v||_2 in O(d) time."""
    return math.sqrt(l2_dist_sq(u, v))


def cosine_similarity(u: Vector, v: Vector) -> float:
    """Computes cosine similarity <u, v> / (||u||_2 ||v||_2)."""
    nu = math.sqrt(l2_norm_sq(u))
    nv = math.sqrt(l2_norm_sq(v))
    if nu == 0.0 or nv == 0.0:
        return 0.0
    return dot_product(u, v) / (nu * nv)


def normalize_vector(v: Vector) -> List[float]:
    """Returns unit-norm copy of v (or zero vector if norm is zero)."""
    norm = math.sqrt(l2_norm_sq(v))
    if norm == 0.0:
        return [0.0 for _ in v]
    return [x / norm for x in v]


# ---------------------------------------------------------------------------
# Pillar 1: Lexical Retrieval — Inverted Index, Okapi BM25, WAND & Block-Max WAND
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Posting:
    """Single posting storing document identifier, term frequency, and BM25 score."""

    doc_id: int
    tf: int
    bm25_score: float


@dataclass
class PostingBlock:
    """Fixed-size block of postings with precomputed block-max upper bound."""

    postings: List[Posting]
    max_doc_id: int
    max_score: float


@dataclass
class SearchStats:
    """Diagnostic counters verifying dynamic pruning work savings."""

    full_evaluations: int = 0
    postings_scored: int = 0
    blocks_skipped: int = 0
    pivots_tested: int = 0


class InvertedBM25Index:
    """
    Inverted index with Okapi BM25 scoring and Block-Max metadata.

    Uses the non-negative Robertson-Zaragoza (2009) smoothed IDF variant:
        IDF(t) = ln(1 + (N - df(t) + 0.5) / (df(t) + 0.5))
    so every posting contribution s(t, d) >= 0 is a valid non-negative term
    weight for WAND and Block-Max WAND upper-bound pruning.
    """

    def __init__(
        self,
        k1: float = 1.2,
        b: float = 0.75,
        block_size: int = 8,
    ) -> None:
        if k1 < 0.0:
            raise ValueError("BM25 saturation parameter k1 must be >= 0")
        if not (0.0 <= b <= 1.0):
            raise ValueError("BM25 length normalization parameter b must lie in [0, 1]")
        if block_size < 1:
            raise ValueError("block_size must be >= 1")
        self.k1 = k1
        self.b = b
        self.block_size = block_size

        self.num_docs: int = 0
        self.doc_lengths: List[int] = []
        self.avgdl: float = 0.0
        self.idf: Dict[str, float] = {}
        self.postings: Dict[str, List[Posting]] = {}
        self.blocks: Dict[str, List[PostingBlock]] = {}
        self.term_max_score: Dict[str, float] = {}

    def build(self, documents: Sequence[Sequence[str]]) -> None:
        """Builds inverted posting lists, BM25 weights, and block-max summaries."""
        self.num_docs = len(documents)
        self.doc_lengths = [len(doc) for doc in documents]
        self.avgdl = (
            sum(self.doc_lengths) / self.num_docs if self.num_docs > 0 else 0.0
        )

        raw_lists: Dict[str, List[Tuple[int, int]]] = {}
        for doc_id, tokens in enumerate(documents):
            tf_map: Dict[str, int] = {}
            for tok in tokens:
                tf_map[tok] = tf_map.get(tok, 0) + 1
            for term, tf in tf_map.items():
                raw_lists.setdefault(term, []).append((doc_id, tf))

        self.idf.clear()
        self.postings.clear()
        self.blocks.clear()
        self.term_max_score.clear()

        denom_avg = self.avgdl if self.avgdl > 0.0 else 1.0
        for term, doc_tfs in raw_lists.items():
            df = len(doc_tfs)
            idf_val = math.log(1.0 + (self.num_docs - df + 0.5) / (df + 0.5))
            self.idf[term] = idf_val

            scored_postings: List[Posting] = []
            max_term_s = 0.0
            for doc_id, tf in doc_tfs:
                dl = self.doc_lengths[doc_id]
                norm_factor = 1.0 - self.b + self.b * (dl / denom_avg)
                tf_sat = (tf * (self.k1 + 1.0)) / (tf + self.k1 * norm_factor)
                score = idf_val * tf_sat
                if score > max_term_s:
                    max_term_s = score
                scored_postings.append(Posting(doc_id=doc_id, tf=tf, bm25_score=score))

            self.postings[term] = scored_postings
            self.term_max_score[term] = max_term_s

            term_blocks: List[PostingBlock] = []
            for start in range(0, len(scored_postings), self.block_size):
                chunk = scored_postings[start : start + self.block_size]
                term_blocks.append(
                    PostingBlock(
                        postings=chunk,
                        max_doc_id=chunk[-1].doc_id,
                        max_score=max(p.bm25_score for p in chunk),
                    )
                )
            self.blocks[term] = term_blocks

    def _query_term_weights(self, query_tokens: Sequence[str]) -> List[Tuple[str, float]]:
        q_counts: Dict[str, int] = {}
        for tok in query_tokens:
            if tok in self.postings:
                q_counts[tok] = q_counts.get(tok, 0) + 1
        return [(t, float(c)) for t, c in q_counts.items()]

    def search_exhaustive(
        self, query_tokens: Sequence[str], k: int
    ) -> Tuple[List[Tuple[float, int]], SearchStats]:
        """Exhaustive DAAT/TAAT baseline scoring every posting of every query term."""
        stats = SearchStats()
        if k <= 0:
            return [], stats
        term_weights = self._query_term_weights(query_tokens)
        if not term_weights:
            return [], stats

        doc_scores: Dict[int, float] = {}
        for term, q_w in term_weights:
            for p in self.postings[term]:
                stats.postings_scored += 1
                doc_scores[p.doc_id] = doc_scores.get(p.doc_id, 0.0) + q_w * p.bm25_score

        stats.full_evaluations = len(doc_scores)
        ranked = sorted(
            ((score, doc_id) for doc_id, score in doc_scores.items()),
            key=lambda x: (-x[0], x[1]),
        )
        return ranked[:k], stats

    def search_wand(
        self, query_tokens: Sequence[str], k: int
    ) -> Tuple[List[Tuple[float, int]], SearchStats]:
        """
        Broder et al. (2003) WAND dynamic pruning algorithm.

        Maintains loop invariant: every document d whose true score exceeds the
        current k-th best threshold has sum of term_max_score for terms containing d
        at least threshold, so advancing cursors past docs below pivot never drops
        a top-k result.
        """
        stats = SearchStats()
        if k <= 0:
            return [], stats
        term_weights = self._query_term_weights(query_tokens)
        if not term_weights:
            return [], stats

        # State per cursor: [cur_doc_id, posting_idx, postings_list, q_weight, term_ub]
        cursors = []
        for term, q_w in term_weights:
            plist = self.postings[term]
            if plist:
                cursors.append(
                    [plist[0].doc_id, 0, plist, q_w, q_w * self.term_max_score[term]]
                )

        # Min-heap storing (score, -doc_id) so ties prefer smaller doc_id consistently
        top_heap: List[Tuple[float, int]] = []
        eps = 1e-12

        def current_threshold() -> float:
            return top_heap[0][0] if len(top_heap) >= k else -1.0

        def advance_to(cursor: list, target_doc: int) -> None:
            plist = cursor[2]
            idx = cursor[1]
            # Binary search from idx for first posting with doc_id >= target_doc
            lo, hi = idx, len(plist)
            while lo < hi:
                mid = (lo + hi) // 2
                if plist[mid].doc_id < target_doc:
                    lo = mid + 1
                else:
                    hi = mid
            cursor[1] = lo
            cursor[0] = plist[lo].doc_id if lo < len(plist) else math.inf

        while True:
            active = [c for c in cursors if c[1] < len(c[2])]
            if not active:
                break
            active.sort(key=lambda c: c[0])
            threshold = current_threshold()

            ub_sum = 0.0
            pivot_idx = -1
            for idx, c in enumerate(active):
                ub_sum += c[4]
                if ub_sum + eps >= threshold:
                    pivot_idx = idx
                    break
            if pivot_idx == -1:
                break

            pivot_doc = active[pivot_idx][0]
            stats.pivots_tested += 1

            if active[0][0] == pivot_doc:
                # Full evaluation of pivot_doc across all cursors aligned at pivot_doc
                score = 0.0
                for c in active:
                    if c[0] == pivot_doc:
                        posting = c[2][c[1]]
                        score += c[3] * posting.bm25_score
                        stats.postings_scored += 1
                        c[1] += 1
                        c[0] = c[2][c[1]].doc_id if c[1] < len(c[2]) else math.inf
                    else:
                        break
                stats.full_evaluations += 1
                entry = (score, -pivot_doc)
                if len(top_heap) < k:
                    heapq.heappush(top_heap, entry)
                elif entry > top_heap[0]:
                    heapq.heapreplace(top_heap, entry)
            else:
                # Pick a cursor with cur_doc < pivot_doc (highest UB reduces skips)
                leading = [c for c in active[:pivot_idx] if c[0] < pivot_doc]
                best_advance = max(leading, key=lambda c: c[4])
                advance_to(best_advance, pivot_doc)

        results = sorted(
            ((score, -neg_doc) for score, neg_doc in top_heap),
            key=lambda x: (-x[0], x[1]),
        )
        return results, stats

    def search_bmw(
        self, query_tokens: Sequence[str], k: int
    ) -> Tuple[List[Tuple[float, int]], SearchStats]:
        """
        Ding & Suel (2011) Block-Max WAND (BMW) exact dynamic pruning.

        Refines WAND by checking per-block score upper bounds around the pivot
        document before fully decoding/scoring postings, enabling entire
        blocks of postings to be bypassed safely.
        """
        stats = SearchStats()
        if k <= 0:
            return [], stats
        term_weights = self._query_term_weights(query_tokens)
        if not term_weights:
            return [], stats

        # Cursor tuple/dict:
        # cur_doc, blk_idx, in_blk_idx, blocks, q_w, term_ub
        cursors = []
        for term, q_w in term_weights:
            blks = self.blocks[term]
            if blks:
                cursors.append(
                    {
                        "cur_doc": blks[0].postings[0].doc_id,
                        "blk_idx": 0,
                        "in_blk_idx": 0,
                        "blocks": blks,
                        "q_w": q_w,
                        "term_ub": q_w * self.term_max_score[term],
                    }
                )

        top_heap: List[Tuple[float, int]] = []
        eps = 1e-12

        def threshold() -> float:
            return top_heap[0][0] if len(top_heap) >= k else -1.0

        def advance_cursor_ge(c: dict, target_doc: int) -> None:
            blks: List[PostingBlock] = c["blocks"]
            b_idx = c["blk_idx"]
            if b_idx >= len(blks):
                c["cur_doc"] = math.inf
                return
            # Advance block index using max_doc_id (binary search on blocks)
            if blks[b_idx].max_doc_id < target_doc:
                lo, hi = b_idx + 1, len(blks)
                while lo < hi:
                    mid = (lo + hi) // 2
                    if blks[mid].max_doc_id < target_doc:
                        lo = mid + 1
                    else:
                        hi = mid
                b_idx = lo
                c["blk_idx"] = b_idx
                c["in_blk_idx"] = 0
            if b_idx >= len(blks):
                c["cur_doc"] = math.inf
                return
            postings = blks[b_idx].postings
            lo, hi = c["in_blk_idx"], len(postings)
            while lo < hi:
                mid = (lo + hi) // 2
                if postings[mid].doc_id < target_doc:
                    lo = mid + 1
                else:
                    hi = mid
            c["in_blk_idx"] = lo
            c["cur_doc"] = postings[lo].doc_id if lo < len(postings) else math.inf

        def advance_step(c: dict) -> None:
            blks: List[PostingBlock] = c["blocks"]
            b_idx = c["blk_idx"]
            i_idx = c["in_blk_idx"] + 1
            if i_idx < len(blks[b_idx].postings):
                c["in_blk_idx"] = i_idx
                c["cur_doc"] = blks[b_idx].postings[i_idx].doc_id
            else:
                b_idx += 1
                c["blk_idx"] = b_idx
                c["in_blk_idx"] = 0
                c["cur_doc"] = (
                    blks[b_idx].postings[0].doc_id if b_idx < len(blks) else math.inf
                )

        def block_max_at(c: dict, target_doc: int) -> Tuple[float, int]:
            """
            Returns (q_w * block_max_score, block_max_doc_id) for the block in c
            that covers target_doc (or 0.0 if target_doc falls in a gap past end).
            Advances only a shallow block pointer without scoring inner postings.
            """
            blks: List[PostingBlock] = c["blocks"]
            lo, hi = c["blk_idx"], len(blks)
            while lo < hi:
                mid = (lo + hi) // 2
                if blks[mid].max_doc_id < target_doc:
                    lo = mid + 1
                else:
                    hi = mid
            if lo >= len(blks):
                return 0.0, math.inf
            blk = blks[lo]
            if blk.postings[0].doc_id > target_doc:
                # target_doc lies strictly before this block's first posting!
                return 0.0, blk.postings[0].doc_id - 1
            return c["q_w"] * blk.max_score, blk.max_doc_id

        while True:
            active = [c for c in cursors if c["blk_idx"] < len(c["blocks"])]
            if not active:
                break
            active.sort(key=lambda c: c["cur_doc"])
            thresh = threshold()

            ub_sum = 0.0
            pivot_idx = -1
            for idx, c in enumerate(active):
                ub_sum += c["term_ub"]
                if ub_sum + eps >= thresh:
                    pivot_idx = idx
                    break
            if pivot_idx == -1:
                break

            pivot_doc = active[pivot_idx]["cur_doc"]
            stats.pivots_tested += 1

            # Extend pivot group to include any trailing cursors also at pivot_doc
            last_pivot_idx = pivot_idx
            while (
                last_pivot_idx + 1 < len(active)
                and active[last_pivot_idx + 1]["cur_doc"] == pivot_doc
            ):
                last_pivot_idx += 1

            # Block-Max upper bound check across all lists with cur_doc <= pivot_doc
            bmw_ub = 0.0
            min_next_boundary = math.inf
            for c in active[: last_pivot_idx + 1]:
                b_max, b_end = block_max_at(c, pivot_doc)
                bmw_ub += b_max
                if b_end < min_next_boundary:
                    min_next_boundary = b_end

            if bmw_ub + eps >= thresh:
                if active[0]["cur_doc"] == pivot_doc:
                    # Exact document evaluation
                    score = 0.0
                    for c in active[: last_pivot_idx + 1]:
                        if c["cur_doc"] == pivot_doc:
                            p = c["blocks"][c["blk_idx"]].postings[c["in_blk_idx"]]
                            score += c["q_w"] * p.bm25_score
                            stats.postings_scored += 1
                            advance_step(c)
                    stats.full_evaluations += 1
                    entry = (score, -pivot_doc)
                    if len(top_heap) < k:
                        heapq.heappush(top_heap, entry)
                    elif entry > top_heap[0]:
                        heapq.heapreplace(top_heap, entry)
                else:
                    leading = [c for c in active[:pivot_idx] if c["cur_doc"] < pivot_doc]
                    best_c = max(leading, key=lambda c: c["term_ub"])
                    advance_cursor_ge(best_c, pivot_doc)
            else:
                # Block-Max prune! Skip past pivot_doc (up to min_next_boundary + 1)
                stats.blocks_skipped += 1
                next_candidate = (
                    int(min_next_boundary) + 1
                    if min_next_boundary != math.inf
                    else pivot_doc + 1
                )
                if last_pivot_idx + 1 < len(active):
                    next_candidate = min(
                        next_candidate, active[last_pivot_idx + 1]["cur_doc"]
                    )
                next_target = max(pivot_doc + 1, next_candidate)
                # Advance highest-UB cursor in active[:last_pivot_idx + 1] to next_target
                best_c = max(active[: last_pivot_idx + 1], key=lambda c: c["term_ub"])
                advance_cursor_ge(best_c, next_target)

        results = sorted(
            ((score, -neg_doc) for score, neg_doc in top_heap),
            key=lambda x: (-x[0], x[1]),
        )
        return results, stats


# ---------------------------------------------------------------------------
# Pillar 2: Locality-Sensitive Hashing (E2LSH, SimHash) & Product Quantization
# ---------------------------------------------------------------------------


def e2lsh_collision_prob(distance: float, width: float) -> float:
    """
    Exact analytical collision probability for Datar et al. (2004) p-stable
    Gaussian LSH h_{a,b}(x) = floor((<a, x> + b) / w) at Euclidean distance c:
        p(c) = 1 - 2*Phi(-w/c) - (2 / (sqrt(2*pi) * (w/c))) * (1 - exp(-w^2 / (2c^2)))
    """
    if width <= 0.0:
        raise ValueError("Bucket width w must be positive")
    if distance <= 0.0:
        return 1.0
    r = width / distance
    phi_neg_r = 0.5 * math.erfc(r / math.sqrt(2.0))
    return (
        1.0
        - 2.0 * phi_neg_r
        - (2.0 / (math.sqrt(2.0 * math.pi) * r)) * (1.0 - math.exp(-0.5 * r * r))
    )


class EuclideanLSH:
    """
    Multi-table Euclidean (l_2) Locality-Sensitive Hashing index using
    AND-amplified k-projection signatures across L independent hash tables.
    """

    def __init__(
        self,
        dim: int,
        num_tables: int = 12,
        num_hashes: int = 4,
        bucket_width: float = 4.0,
        seed: Optional[int] = 42,
    ) -> None:
        if dim <= 0 or num_tables <= 0 or num_hashes <= 0 or bucket_width <= 0.0:
            raise ValueError("Invalid EuclideanLSH parameters")
        self.dim = dim
        self.num_tables = num_tables
        self.num_hashes = num_hashes
        self.bucket_width = bucket_width
        rng = random.Random(seed)

        self.projections: List[List[Tuple[List[float], float]]] = []
        for _ in range(num_tables):
            table_projs = []
            for _ in range(num_hashes):
                a = [rng.gauss(0.0, 1.0) for _ in range(dim)]
                b = rng.uniform(0.0, bucket_width)
                table_projs.append((a, b))
            self.projections.append(table_projs)

        self.tables: List[Dict[Tuple[int, ...], List[int]]] = [
            {} for _ in range(num_tables)
        ]
        self.vectors: List[List[float]] = []

    def _hash_vec(self, vec: Vector, table_idx: int) -> Tuple[int, ...]:
        sig = []
        for a, b in self.projections[table_idx]:
            val = (dot_product(a, vec) + b) / self.bucket_width
            sig.append(math.floor(val))
        return tuple(sig)

    def index(self, vectors: Sequence[Vector]) -> None:
        """Indexes all dataset vectors into the L hash tables."""
        self.vectors = [list(v) for v in vectors]
        self.tables = [{} for _ in range(self.num_tables)]
        for vid, vec in enumerate(self.vectors):
            if len(vec) != self.dim:
                raise ValueError(f"Expected dim {self.dim}, got {len(vec)}")
            for t in range(self.num_tables):
                key = self._hash_vec(vec, t)
                self.tables[t].setdefault(key, []).append(vid)

    def query_candidates(self, query: Vector) -> Set[int]:
        """Returns union of bucket collisions across all L hash tables."""
        candidates: Set[int] = set()
        for t in range(self.num_tables):
            key = self._hash_vec(query, t)
            for vid in self.tables[t].get(key, ()):
                candidates.add(vid)
        return candidates

    def query(
        self, query: Vector, k: int = 5
    ) -> Tuple[List[Tuple[float, int]], int]:
        """Returns (top-k (dist_sq, vec_id) among collisions, candidate_count)."""
        cands = self.query_candidates(query)
        scored = sorted((l2_dist_sq(query, self.vectors[vid]), vid) for vid in cands)
        return scored[:k], len(cands)


class SimHashLSH:
    """
    Charikar (2002) Angular / Cosine Locality-Sensitive Hashing index.
    Maps each vector to L k-bit signatures via sign(<r_i, x>).
    """

    def __init__(
        self,
        dim: int,
        num_tables: int = 12,
        num_bits: int = 8,
        seed: Optional[int] = 42,
    ) -> None:
        if dim <= 0 or num_tables <= 0 or num_bits <= 0:
            raise ValueError("Invalid SimHashLSH parameters")
        self.dim = dim
        self.num_tables = num_tables
        self.num_bits = num_bits
        rng = random.Random(seed)
        self.hyperplanes: List[List[List[float]]] = [
            [[rng.gauss(0.0, 1.0) for _ in range(dim)] for _ in range(num_bits)]
            for _ in range(num_tables)
        ]
        self.tables: List[Dict[int, List[int]]] = [{} for _ in range(num_tables)]
        self.vectors: List[List[float]] = []

    def _signature(self, vec: Vector, table_idx: int) -> int:
        sig = 0
        for bit_idx, plane in enumerate(self.hyperplanes[table_idx]):
            if dot_product(plane, vec) >= 0.0:
                sig |= 1 << bit_idx
        return sig

    def index(self, vectors: Sequence[Vector]) -> None:
        self.vectors = [list(v) for v in vectors]
        self.tables = [{} for _ in range(self.num_tables)]
        for vid, vec in enumerate(self.vectors):
            if len(vec) != self.dim:
                raise ValueError(f"Expected dim {self.dim}, got {len(vec)}")
            for t in range(self.num_tables):
                sig = self._signature(vec, t)
                self.tables[t].setdefault(sig, []).append(vid)

    def query(
        self, query: Vector, k: int = 5
    ) -> Tuple[List[Tuple[float, int]], int]:
        """Returns (top-k (-cosine_sim, vec_id) among collisions, candidate_count)."""
        cands: Set[int] = set()
        for t in range(self.num_tables):
            sig = self._signature(query, t)
            for vid in self.tables[t].get(sig, ()):
                cands.add(vid)
        scored = sorted(
            (-cosine_similarity(query, self.vectors[vid]), vid) for vid in cands
        )
        return scored[:k], len(cands)


class ProductQuantizer:
    """
    Jegou, Douze & Schmid (2011) Product Quantization (PQ) with Lloyd k-means
    subspace codebooks and Asymmetric Distance Computation (ADC) lookup tables.
    """

    def __init__(
        self,
        dim: int,
        num_subspaces: int,
        num_centroids: int = 16,
        max_iters: int = 20,
        seed: Optional[int] = 42,
    ) -> None:
        if dim <= 0 or num_subspaces <= 0 or dim % num_subspaces != 0:
            raise ValueError("dim must be positive and divisible by num_subspaces")
        if num_centroids < 1:
            raise ValueError("num_centroids must be >= 1")
        self.dim = dim
        self.m = num_subspaces
        self.d_sub = dim // num_subspaces
        self.k_centroids = num_centroids
        self.max_iters = max_iters
        self.seed = seed
        self.codebooks: List[List[List[float]]] = []

    def _kmeans_subspace(
        self, subvectors: List[List[float]], rng: random.Random
    ) -> List[List[float]]:
        n = len(subvectors)
        k = min(self.k_centroids, n)
        # Farthest-first deterministic-seeded initialization for well-spread centroids
        centroids: List[List[float]] = [list(subvectors[rng.randrange(n)])]
        min_dists = [l2_dist_sq(sv, centroids[0]) for sv in subvectors]
        for _ in range(1, k):
            farthest_idx = max(range(n), key=lambda i: min_dists[i])
            new_c = list(subvectors[farthest_idx])
            centroids.append(new_c)
            for i in range(n):
                d2 = l2_dist_sq(subvectors[i], new_c)
                if d2 < min_dists[i]:
                    min_dists[i] = d2

        # Pad remaining slots if n < num_centroids
        while len(centroids) < self.k_centroids:
            centroids.append(list(centroids[len(centroids) % k]))

        assignments = [0] * n
        for _ in range(self.max_iters):
            changed = False
            counts = [0] * self.k_centroids
            sums = [[0.0] * self.d_sub for _ in range(self.k_centroids)]

            for i, sv in enumerate(subvectors):
                best_c = 0
                best_d = math.inf
                for c_idx, cent in enumerate(centroids):
                    d2 = l2_dist_sq(sv, cent)
                    if d2 < best_d:
                        best_d = d2
                        best_c = c_idx
                if assignments[i] != best_c:
                    assignments[i] = best_c
                    changed = True
                counts[best_c] += 1
                for j in range(self.d_sub):
                    sums[best_c][j] += sv[j]

            for c_idx in range(self.k_centroids):
                if counts[c_idx] > 0:
                    inv = 1.0 / counts[c_idx]
                    centroids[c_idx] = [sums[c_idx][j] * inv for j in range(self.d_sub)]

            if not changed:
                break

        return centroids

    def fit(self, vectors: Sequence[Vector]) -> None:
        """Trains m independent k-means subspace codebooks."""
        if not vectors:
            raise ValueError("Cannot fit ProductQuantizer on empty dataset")
        for v in vectors:
            if len(v) != self.dim:
                raise ValueError(f"Expected dim {self.dim}, got {len(v)}")
        rng = random.Random(self.seed)
        self.codebooks = []
        for s in range(self.m):
            lo, hi = s * self.d_sub, (s + 1) * self.d_sub
            subvecs = [list(v[lo:hi]) for v in vectors]
            self.codebooks.append(self._kmeans_subspace(subvecs, rng))

    def encode(self, vec: Vector) -> Tuple[int, ...]:
        """Encodes a vector into m centroid indices."""
        if not self.codebooks:
            raise RuntimeError("ProductQuantizer must be fitted before encode()")
        code = []
        for s in range(self.m):
            lo, hi = s * self.d_sub, (s + 1) * self.d_sub
            sub = vec[lo:hi]
            best_c = min(
                range(self.k_centroids),
                key=lambda c: l2_dist_sq(sub, self.codebooks[s][c]),
            )
            code.append(best_c)
        return tuple(code)

    def encode_all(self, vectors: Sequence[Vector]) -> List[Tuple[int, ...]]:
        return [self.encode(v) for v in vectors]

    def decode(self, code: Sequence[int]) -> List[float]:
        """Reconstructs approximate vector from its PQ centroid tuple."""
        out: List[float] = []
        for s, c_idx in enumerate(code):
            out.extend(self.codebooks[s][c_idx])
        return out

    def compute_distance_table(self, query: Vector) -> List[List[float]]:
        """
        Precomputes m x K Asymmetric Distance Computation (ADC) lookup table
        where table[s][c] = ||q^(s) - C^(s)_c||_2^2.
        """
        if len(query) != self.dim:
            raise ValueError(f"Expected dim {self.dim}, got {len(query)}")
        table: List[List[float]] = []
        for s in range(self.m):
            lo, hi = s * self.d_sub, (s + 1) * self.d_sub
            q_sub = query[lo:hi]
            table.append([l2_dist_sq(q_sub, cent) for cent in self.codebooks[s]])
        return table

    @staticmethod
    def adc_squared_distance(
        table: Sequence[Sequence[float]], code: Sequence[int]
    ) -> float:
        """Evaluates quantized squared distance in O(m) table lookups."""
        return sum(table[s][c_idx] for s, c_idx in enumerate(code))

    def search_adc(
        self,
        query: Vector,
        codes: Sequence[Sequence[int]],
        k: int = 5,
    ) -> List[Tuple[float, int]]:
        """Scans quantized database via ADC lookup table and returns top-k."""
        table = self.compute_distance_table(query)
        scored = [
            (self.adc_squared_distance(table, code), vid)
            for vid, code in enumerate(codes)
        ]
        scored.sort()
        return scored[:k]


# ---------------------------------------------------------------------------
# Pillar 3: Proximity Graphs — HNSW & Vamana / DiskANN
# ---------------------------------------------------------------------------


class HNSWIndex:
    """
    Malkov & Yashunin (2020) Hierarchical Navigable Small World (HNSW) index.

    Combines exponential skip-list hierarchy (level ~ floor(-ln(U) * m_L)) with
    relative-neighborhood angular pruning heuristic (Algorithm 4) and bounded
    beam search (Algorithm 2).
    """

    def __init__(
        self,
        dim: int,
        M: int = 8,
        ef_construction: int = 32,
        m_L: Optional[float] = None,
        seed: Optional[int] = 42,
    ) -> None:
        if dim <= 0 or M < 2 or ef_construction < 1:
            raise ValueError("Invalid HNSW parameters")
        self.dim = dim
        self.M = M
        self.M_max0 = 2 * M
        self.ef_construction = ef_construction
        self.m_L = m_L if m_L is not None else 1.0 / math.log(M)
        self.rng = random.Random(seed)

        self.vectors: List[List[float]] = []
        self.levels: List[int] = []
        # adj[level][node_id] = list of neighbor node_ids
        self.adj: List[Dict[int, List[int]]] = []
        self.enter_point: Optional[int] = None
        self.max_level: int = -1

    def _random_level(self) -> int:
        u = max(1e-12, self.rng.random())
        return int(-math.log(u) * self.m_L)

    def _dist(self, u: int, v: int) -> float:
        return l2_dist_sq(self.vectors[u], self.vectors[v])

    def _dist_to_vec(self, q: Vector, node_id: int) -> float:
        return l2_dist_sq(q, self.vectors[node_id])

    def _search_layer(
        self,
        query: Vector,
        entry_ids: Iterable[int],
        ef: int,
        level: int,
    ) -> List[Tuple[float, int]]:
        """
        Algorithm 2 of Malkov & Yashunin (2020): bounded beam search at a single layer.
        Returns up to ef closest (dist_sq, node_id) sorted ascending.
        """
        visited: Set[int] = set()
        # min-heap of candidates: (dist, node_id)
        candidates: List[Tuple[float, int]] = []
        # max-heap of best results: (-dist, node_id)
        results: List[Tuple[float, int]] = []

        for ep in entry_ids:
            if ep not in visited:
                visited.add(ep)
                d = self._dist_to_vec(query, ep)
                heapq.heappush(candidates, (d, ep))
                heapq.heappush(results, (-d, ep))
                if len(results) > ef:
                    heapq.heappop(results)

        layer_adj = self.adj[level]
        while candidates:
            c_dist, c_id = heapq.heappop(candidates)
            worst_dist = -results[0][0]
            if c_dist > worst_dist and len(results) >= ef:
                break
            for nbr in layer_adj.get(c_id, ()):
                if nbr not in visited:
                    visited.add(nbr)
                    d_nbr = self._dist_to_vec(query, nbr)
                    worst_dist = -results[0][0]
                    if len(results) < ef or d_nbr < worst_dist:
                        heapq.heappush(candidates, (d_nbr, nbr))
                        heapq.heappush(results, (-d_nbr, nbr))
                        if len(results) > ef:
                            heapq.heappop(results)

        out = [(-neg_d, nid) for neg_d, nid in results]
        out.sort()
        return out

    def _select_neighbors_heuristic(
        self,
        base_vec: Vector,
        candidates: Sequence[Tuple[float, int]],
        max_conn: int,
        keep_pruned: bool = True,
    ) -> List[int]:
        """
        Algorithm 4 (RNG-like angular diversity selection) of Malkov & Yashunin (2020):
        keeps candidate e only if d(base, e) < min_{r in R} d(r, e), ensuring diverse
        navigable directions instead of redundant clustered neighbors.
        """
        ordered = sorted(candidates, key=lambda x: x[0])
        selected: List[int] = []
        discarded: List[Tuple[float, int]] = []

        for dist_qe, e_id in ordered:
            if len(selected) >= max_conn:
                break
            e_vec = self.vectors[e_id]
            is_closer_to_query = True
            for r_id in selected:
                if l2_dist_sq(e_vec, self.vectors[r_id]) < dist_qe:
                    is_closer_to_query = False
                    break
            if is_closer_to_query:
                selected.append(e_id)
            else:
                discarded.append((dist_qe, e_id))

        if keep_pruned:
            for _, e_id in discarded:
                if len(selected) >= max_conn:
                    break
                selected.append(e_id)

        return selected

    def insert(self, vec: Vector) -> int:
        """Inserts one vector into the HNSW index and returns its assigned node ID."""
        if len(vec) != self.dim:
            raise ValueError(f"Expected dim {self.dim}, got {len(vec)}")
        node_id = len(self.vectors)
        self.vectors.append(list(vec))
        lvl = self._random_level()
        self.levels.append(lvl)

        while len(self.adj) <= lvl:
            self.adj.append({})
        for l in range(lvl + 1):
            self.adj[l][node_id] = []

        if self.enter_point is None:
            self.enter_point = node_id
            self.max_level = lvl
            return node_id

        curr = self.enter_point
        curr_dist = self._dist_to_vec(vec, curr)

        # Phase 1: Greedy 1-NN descent on upper layers above lvl
        for l in range(self.max_level, lvl, -1):
            improved = True
            while improved:
                improved = False
                for nbr in self.adj[l].get(curr, ()):
                    d = self._dist_to_vec(vec, nbr)
                    if d < curr_dist:
                        curr_dist = d
                        curr = nbr
                        improved = True

        # Phase 2: Beam search + bidirectional link insertion on layers min(lvl, max_level)..0
        entry_list = [curr]
        for l in range(min(lvl, self.max_level), -1, -1):
            found = self._search_layer(vec, entry_list, self.ef_construction, l)
            max_conn = self.M_max0 if l == 0 else self.M
            selected = self._select_neighbors_heuristic(vec, found, max_conn)
            self.adj[l][node_id] = list(selected)

            for nbr in selected:
                nbr_list = self.adj[l][nbr]
                if node_id not in nbr_list:
                    nbr_list.append(node_id)
                if len(nbr_list) > max_conn:
                    nbr_vec = self.vectors[nbr]
                    nbr_cands = [
                        (l2_dist_sq(nbr_vec, self.vectors[x]), x) for x in nbr_list
                    ]
                    self.adj[l][nbr] = self._select_neighbors_heuristic(
                        nbr_vec, nbr_cands, max_conn
                    )
            entry_list = [nid for _, nid in found]

        if lvl > self.max_level:
            self.enter_point = node_id
            self.max_level = lvl

        return node_id

    def build(self, vectors: Sequence[Vector]) -> None:
        """Builds HNSW index incrementally over all vectors."""
        for v in vectors:
            self.insert(v)

    def search(
        self, query: Vector, k: int = 5, ef_search: Optional[int] = None
    ) -> List[Tuple[float, int]]:
        """Executes hierarchical k-ANN search returning top-k (dist_sq, node_id)."""
        if self.enter_point is None or k <= 0:
            return []
        ef = max(k, ef_search if ef_search is not None else self.ef_construction)
        curr = self.enter_point
        curr_dist = self._dist_to_vec(query, curr)

        for l in range(self.max_level, 0, -1):
            improved = True
            while improved:
                improved = False
                for nbr in self.adj[l].get(curr, ()):
                    d = self._dist_to_vec(query, nbr)
                    if d < curr_dist:
                        curr_dist = d
                        curr = nbr
                        improved = True

        res = self._search_layer(query, [curr], ef, level=0)
        return res[:k]


class VamanaIndex:
    """
    Subramanya et al. (2019) Vamana single-layer proximity graph (DiskANN core).

    Constructs a bounded-degree directed graph (deg <= R) via two-pass
    construction: Pass 1 (alpha = 1.0) establishes local navigability, while
    Pass 2 (alpha > 1.0, e.g. 1.2) prunes redundant short detours using
    alpha-RNG RobustPrune to create long-range highway shortcuts.
    """

    def __init__(
        self,
        dim: int,
        R: int = 12,
        L_build: int = 24,
        alpha: float = 1.2,
        seed: Optional[int] = 42,
    ) -> None:
        if dim <= 0 or R < 2 or L_build < 1 or alpha < 1.0:
            raise ValueError("Invalid Vamana parameters")
        self.dim = dim
        self.R = R
        self.L_build = L_build
        self.alpha = alpha
        self.rng = random.Random(seed)

        self.vectors: List[List[float]] = []
        self.adj: List[List[int]] = []
        self.medoid: int = 0

    def _compute_medoid(self) -> int:
        n = len(self.vectors)
        centroid = [
            sum(self.vectors[i][j] for i in range(n)) / n for j in range(self.dim)
        ]
        return min(range(n), key=lambda i: l2_dist_sq(self.vectors[i], centroid))

    def greedy_search(
        self,
        query: Vector,
        k: int,
        L_search: Optional[int] = None,
        start_id: Optional[int] = None,
    ) -> Tuple[List[Tuple[float, int]], Set[int]]:
        """
        Algorithm 1 of Subramanya et al. (2019): beam search over Vamana graph.
        Returns (top-k (dist_sq, node_id), set of all visited node IDs).
        """
        if not self.vectors or k <= 0:
            return [], set()
        L = max(k, L_search if L_search is not None else self.L_build)
        s = self.medoid if start_id is None else start_id

        # Pool stores (dist_sq, node_id) sorted ascending, bounded by L
        pool: List[Tuple[float, int]] = [(l2_dist_sq(query, self.vectors[s]), s)]
        in_pool: Set[int] = {s}
        visited: Set[int] = set()

        while True:
            # Find closest unvisited node in pool
            unvisited_node: Optional[int] = None
            for _, nid in pool:
                if nid not in visited:
                    unvisited_node = nid
                    break
            if unvisited_node is None:
                break

            visited.add(unvisited_node)
            for nbr in self.adj[unvisited_node]:
                if nbr not in in_pool:
                    in_pool.add(nbr)
                    pool.append((l2_dist_sq(query, self.vectors[nbr]), nbr))
            pool.sort()
            if len(pool) > L:
                for _, removed_id in pool[L:]:
                    in_pool.discard(removed_id)
                pool = pool[:L]

        return pool[:k], visited

    def robust_prune(
        self,
        node_id: int,
        candidate_ids: Iterable[int],
        alpha: float,
    ) -> List[int]:
        """
        Algorithm 2 of Subramanya et al. (2019): alpha-RNG RobustPrune.
        Prunes candidate p' if alpha * ||p* - p'||_2 <= ||p - p'||_2
        (equivalently alpha^2 * d2(p*, p') <= d2(p, p')).
        """
        alpha_sq = alpha * alpha
        p_vec = self.vectors[node_id]
        pool = [
            (l2_dist_sq(p_vec, self.vectors[cid]), cid)
            for cid in set(candidate_ids)
            if cid != node_id
        ]
        pool.sort()

        new_nbrs: List[int] = []
        while pool and len(new_nbrs) < self.R:
            _, p_star = pool[0]
            new_nbrs.append(p_star)
            p_star_vec = self.vectors[p_star]

            remaining: List[Tuple[float, int]] = []
            for dist_p_pprime_sq, p_prime in pool[1:]:
                dist_star_pprime_sq = l2_dist_sq(p_star_vec, self.vectors[p_prime])
                if alpha_sq * dist_star_pprime_sq > dist_p_pprime_sq:
                    remaining.append((dist_p_pprime_sq, p_prime))
            pool = remaining

        return new_nbrs

    def build(self, vectors: Sequence[Vector]) -> None:
        """
        Algorithm 3 of Subramanya et al. (2019): Two-pass Vamana construction.
        Pass 1 uses alpha = 1.0; Pass 2 uses alpha = self.alpha (> 1.0).
        """
        n = len(vectors)
        if n == 0:
            return
        self.vectors = [list(v) for v in vectors]
        for v in self.vectors:
            if len(v) != self.dim:
                raise ValueError(f"Expected dim {self.dim}, got {len(v)}")

        # Initialize random R-out-regular directed graph
        self.adj = []
        deg = min(self.R, max(0, n - 1))
        for i in range(n):
            choices = [x for x in range(n) if x != i]
            self.adj.append(self.rng.sample(choices, deg) if deg > 0 else [])

        self.medoid = self._compute_medoid()

        for pass_alpha in (1.0, self.alpha):
            order = list(range(n))
            self.rng.shuffle(order)
            for i in order:
                _, visited = self.greedy_search(
                    self.vectors[i], k=1, L_search=self.L_build, start_id=self.medoid
                )
                candidates = set(self.adj[i]) | visited
                self.adj[i] = self.robust_prune(i, candidates, pass_alpha)

                # Add reverse edges and prune target if out-degree exceeds R
                for j in self.adj[i]:
                    if i not in self.adj[j]:
                        if len(self.adj[j]) + 1 > self.R:
                            self.adj[j] = self.robust_prune(
                                j, set(self.adj[j]) | {i}, pass_alpha
                            )
                        else:
                            self.adj[j].append(i)

    def search(
        self, query: Vector, k: int = 5, L_search: Optional[int] = None
    ) -> List[Tuple[float, int]]:
        res, _ = self.greedy_search(query, k=k, L_search=L_search)
        return res


class DiskANNIndex:
    """
    DiskANN hybrid architecture combining a Vamana proximity graph with
    in-RAM Product Quantization (PQ) Asymmetric Distance Computation (ADC)
    for fast compressed beam routing followed by exact full-precision reranking.
    """

    def __init__(
        self,
        dim: int,
        R: int = 12,
        L_build: int = 24,
        alpha: float = 1.2,
        pq_subspaces: int = 4,
        pq_centroids: int = 16,
        seed: Optional[int] = 42,
    ) -> None:
        self.vamana = VamanaIndex(dim=dim, R=R, L_build=L_build, alpha=alpha, seed=seed)
        self.pq = ProductQuantizer(
            dim=dim,
            num_subspaces=pq_subspaces,
            num_centroids=pq_centroids,
            seed=seed,
        )
        self.pq_codes: List[Tuple[int, ...]] = []

    def build(self, vectors: Sequence[Vector]) -> None:
        self.vamana.build(vectors)
        self.pq.fit(vectors)
        self.pq_codes = self.pq.encode_all(vectors)

    def search(
        self, query: Vector, k: int = 5, L_search: int = 24
    ) -> List[Tuple[float, int]]:
        """
        Routes beam search using quantized PQ-ADC distances in RAM, then
        reranks visited beam candidates using exact full-precision vectors.
        """
        if not self.vamana.vectors or k <= 0:
            return []
        L = max(k, L_search)
        table = self.pq.compute_distance_table(query)
        s = self.vamana.medoid

        pool: List[Tuple[float, int]] = [
            (self.pq.adc_squared_distance(table, self.pq_codes[s]), s)
        ]
        in_pool: Set[int] = {s}
        visited: Set[int] = set()

        while True:
            next_node: Optional[int] = None
            for _, nid in pool:
                if nid not in visited:
                    next_node = nid
                    break
            if next_node is None:
                break
            visited.add(next_node)
            for nbr in self.vamana.adj[next_node]:
                if nbr not in in_pool:
                    in_pool.add(nbr)
                    d_pq = self.pq.adc_squared_distance(table, self.pq_codes[nbr])
                    pool.append((d_pq, nbr))
            pool.sort()
            if len(pool) > L:
                for _, rem in pool[L:]:
                    in_pool.discard(rem)
                pool = pool[:L]

        # Full-precision SSD-simulated reranking over all visited + top beam nodes
        rerank_ids = visited | {nid for _, nid in pool}
        exact_scored = sorted(
            (l2_dist_sq(query, self.vamana.vectors[nid]), nid) for nid in rerank_ids
        )
        return exact_scored[:k]


# ---------------------------------------------------------------------------
# Self-Tests & Quantitative Verification
# ---------------------------------------------------------------------------


def run_self_tests() -> None:
    """Runs deterministic verification checks for all three IR/Vector pillars."""
    # 1. Lexical Retrieval: BM25 + WAND + Block-Max WAND exactness & pruning
    rng = random.Random(2026)
    vocab = [f"term_{i}" for i in range(25)]
    docs: List[List[str]] = []
    for d in range(120):
        length = rng.randint(8, 30)
        # Skew frequencies toward lower-indexed terms + document-specific terms
        tokens = [vocab[min(len(vocab) - 1, int(rng.expovariate(0.25)))] for _ in range(length)]
        if d % 11 == 0:
            tokens.extend(["rare_anchor", "rare_anchor"])
        docs.append(tokens)

    idx = InvertedBM25Index(k1=1.2, b=0.75, block_size=4)
    idx.build(docs)

    total_exh_postings = 0
    total_bmw_postings = 0
    total_bmw_skips = 0
    queries = [
        ["term_0", "term_3", "term_7"],
        ["term_1", "term_5", "rare_anchor"],
        ["term_2", "term_4", "term_9", "term_12"],
        ["term_0", "term_0", "term_6", "term_10"],
        ["term_3", "term_8", "term_14", "rare_anchor"],
    ]
    for q in queries:
        res_exh, st_exh = idx.search_exhaustive(q, k=5)
        res_wand, _ = idx.search_wand(q, k=5)
        res_bmw, st_bmw = idx.search_bmw(q, k=5)
        assert [doc for _, doc in res_exh] == [doc for _, doc in res_wand], (
            f"WAND mismatch on {q}: {res_exh} vs {res_wand}"
        )
        assert [doc for _, doc in res_exh] == [doc for _, doc in res_bmw], (
            f"BMW mismatch on {q}: {res_exh} vs {res_bmw}"
        )
        for (s1, _), (s2, _), (s3, _) in zip(res_exh, res_wand, res_bmw):
            assert abs(s1 - s2) < 1e-12 and abs(s1 - s3) < 1e-12
        total_exh_postings += st_exh.postings_scored
        total_bmw_postings += st_bmw.postings_scored
        total_bmw_skips += st_bmw.blocks_skipped

    assert total_bmw_postings < total_exh_postings, "BMW should score fewer postings"
    assert total_bmw_skips > 0, "BMW should skip blocks on multi-term queries"

    # 2. LSH & Product Quantization
    dim = 16
    n_pts = 150
    dataset = [[rng.gauss(0.0, 1.0) for _ in range(dim)] for _ in range(n_pts)]
    # Plant close cluster pairs for deterministic LSH recall verification
    target_vec = list(dataset[0])
    near_vec = [x + 0.03 * rng.gauss(0.0, 1.0) for x in target_vec]
    dataset.append(near_vec)
    near_id = len(dataset) - 1

    e2lsh = EuclideanLSH(dim=dim, num_tables=16, num_hashes=3, bucket_width=4.0, seed=7)
    e2lsh.index(dataset)
    lsh_top, cand_count = e2lsh.query(target_vec, k=3)
    assert cand_count >= 2 and 0 in {vid for _, vid in lsh_top}
    assert near_id in {vid for _, vid in lsh_top}

    # Verify theoretical E2LSH formula monotonicity and exact boundaries
    p_close = e2lsh_collision_prob(0.5, 4.0)
    p_far = e2lsh_collision_prob(8.0, 4.0)
    assert 0.85 < p_close < 1.0 and 0.0 < p_far < 0.4 and p_close > p_far

    simhash = SimHashLSH(dim=dim, num_tables=16, num_bits=6, seed=9)
    simhash.index(dataset)
    sim_top, _ = simhash.query(target_vec, k=3)
    assert 0 in {vid for _, vid in sim_top} and near_id in {vid for _, vid in sim_top}

    pq = ProductQuantizer(dim=dim, num_subspaces=4, num_centroids=16, max_iters=20, seed=11)
    pq.fit(dataset)
    codes = pq.encode_all(dataset)
    table = pq.compute_distance_table(near_vec)
    for vid in range(10):
        adc_d2 = pq.adc_squared_distance(table, codes[vid])
        decoded_d2 = l2_dist_sq(near_vec, pq.decode(codes[vid]))
        assert abs(adc_d2 - decoded_d2) < 1e-10, "ADC must match exact decoded distance"
    pq_top = pq.search_adc(near_vec, codes, k=5)
    assert near_id in {vid for _, vid in pq_top} or 0 in {vid for _, vid in pq_top}

    # 3. Proximity Graphs: HNSW & Vamana / DiskANN
    hnsw = HNSWIndex(dim=dim, M=8, ef_construction=32, seed=13)
    hnsw.build(dataset)
    hnsw_res = hnsw.search(near_vec, k=5, ef_search=32)
    exact_top5 = sorted((l2_dist_sq(near_vec, v), i) for i, v in enumerate(dataset))[:5]
    exact_ids = {i for _, i in exact_top5}
    hnsw_ids = {i for _, i in hnsw_res}
    assert len(exact_ids & hnsw_ids) >= 4, f"Low HNSW recall: {exact_ids} vs {hnsw_ids}"

    vamana = VamanaIndex(dim=dim, R=12, L_build=28, alpha=1.2, seed=17)
    vamana.build(dataset)
    assert all(len(nbrs) <= vamana.R for nbrs in vamana.adj), "Degree bound R violated"
    vamana_res = vamana.search(near_vec, k=5, L_search=28)
    vamana_ids = {i for _, i in vamana_res}
    assert len(exact_ids & vamana_ids) >= 4, f"Low Vamana recall: {exact_ids} vs {vamana_ids}"

    diskann = DiskANNIndex(dim=dim, R=12, L_build=28, alpha=1.2, pq_subspaces=4, pq_centroids=16, seed=19)
    diskann.build(dataset)
    diskann_res = diskann.search(near_vec, k=5, L_search=28)
    diskann_ids = {i for _, i in diskann_res}
    assert len(exact_ids & diskann_ids) >= 4, f"Low DiskANN recall: {exact_ids} vs {diskann_ids}"

    print(
        "[OK] ir_and_vector_search.py self-tests passed: "
        f"BMW scored {total_bmw_postings}/{total_exh_postings} postings "
        f"({total_bmw_skips} blocks skipped); "
        f"HNSW recall@5={len(exact_ids & hnsw_ids)}/5, "
        f"Vamana recall@5={len(exact_ids & vamana_ids)}/5, "
        f"DiskANN recall@5={len(exact_ids & diskann_ids)}/5."
    )


if __name__ == "__main__":
    run_self_tests()
