"""
Comprehensive Unit Test Suite for Project 11:
Hybrid BM25 Block-Max WAND, Johnson-Lindenstrauss Projection, and HNSW / Vamana.

Covers:
1. Smoke & boundary cases (empty indices, k=0, k>N, single doc, validation guards).
2. Exact oracle equivalence (Block-Max WAND vs Exhaustive BM25 across 20 random
   multi-term queries + score ties + duplicate query terms).
3. HNSW Recall@10 >= 0.90 on clustered D=32, N=400 Gaussian vectors,
   Johnson-Lindenstrauss pairwise distortion bounds, Vamana robust_prune, and
   Hybrid RRF fusion.
4. Pathological cases (identical duplicate vectors, zero-norm vectors,
   single-term query hitting 100% of documents).
"""

from __future__ import annotations

import math
import pathlib
import random
import sys
import unittest
from typing import Dict, List, Sequence, Tuple

_SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from vector_ir_engine import (
    BM25InvertedIndex,
    HNSWIndex,
    JohnsonLindenstraussProjector,
    hybrid_rrf_search,
    robust_prune,
)


def _l2_dist(a: Sequence[float], b: Sequence[float]) -> float:
    return math.sqrt(sum((x - y) * (x - y) for x, y in zip(a, b)))


class TestVectorANNEngine(unittest.TestCase):
    """Test suite verifying lexical BMW exactness, JL bounds, HNSW recall, and RRF."""

    def test_01_smoke_and_boundary_cases(self) -> None:
        """Smoke and boundary tests: empty indices, k=0, k>N, single doc, guards."""
        bm25 = BM25InvertedIndex(block_size=4)
        hnsw = HNSWIndex(m=4, ef_construction=16, seed=7)

        # Empty index queries
        self.assertEqual(bm25.search_exhaustive(["alpha"], k=5), [])
        self.assertEqual(bm25.search_block_max_wand(["alpha"], k=5), [])
        self.assertEqual(hnsw.search([1.0, 2.0], k=5), [])
        self.assertEqual(
            hybrid_rrf_search(bm25, hnsw, ["alpha"], [1.0, 2.0], k=5), []
        )

        # Single-document insertion & retrieval
        bm25.add_document(10, ["graph", "vector", "search"])
        hnsw.insert(10, [0.5, -0.5, 1.0])

        self.assertEqual(bm25.search_block_max_wand(["vector"], k=0), [])
        self.assertEqual(hnsw.search([0.5, -0.5, 1.0], k=0), [])

        # k > N returns all N matching items
        bmw_single = bm25.search_block_max_wand(["vector"], k=50)
        exh_single = bm25.search_exhaustive(["vector"], k=50)
        self.assertEqual(len(bmw_single), 1)
        self.assertEqual(bmw_single[0][0], 10)
        self.assertAlmostEqual(bmw_single[0][1], exh_single[0][1], places=12)

        hnsw_single = hnsw.search([0.5, -0.5, 1.0], k=50)
        self.assertEqual(len(hnsw_single), 1)
        self.assertEqual(hnsw_single[0][0], 10)
        self.assertAlmostEqual(hnsw_single[0][1], 0.0, places=12)

        # Unknown query terms & empty document tokens
        bm25.add_document(20, [])
        self.assertEqual(bm25.search_block_max_wand(["nonexistent"], k=5), [])
        self.assertEqual(
            len(hybrid_rrf_search(bm25, hnsw, ["vector"], [0.5, -0.5, 1.0], k=10)),
            1,
        )

        # Validation guards
        with self.assertRaises(ValueError):
            BM25InvertedIndex(block_size=0)
        with self.assertRaises(ValueError):
            BM25InvertedIndex(b=1.5)
        with self.assertRaises(ValueError):
            bm25.add_document(10, ["dup"])
        with self.assertRaises(ValueError):
            HNSWIndex(m=0)
        with self.assertRaises(ValueError):
            hnsw.insert(10, [1.0, 2.0, 3.0])
        with self.assertRaises(ValueError):
            hnsw.insert(30, [1.0, 2.0])  # wrong dimension
        with self.assertRaises(ValueError):
            hnsw.search([1.0, 2.0], k=1)  # wrong dimension
        with self.assertRaises(ValueError):
            JohnsonLindenstraussProjector(0, 4)
        with self.assertRaises(ValueError):
            JohnsonLindenstraussProjector(4, 2).project([1.0, 2.0])

    def test_02_block_max_wand_exact_oracle_equivalence(self) -> None:
        """BMW matches exhaustive BM25 within 1e-12 across 20 queries and skips postings."""
        rng = random.Random(2026)
        vocab = [f"term_{i}" for i in range(45)]
        weights = [1.0 / ((i + 1) ** 1.15) for i in range(len(vocab))]

        index = BM25InvertedIndex(block_size=16, k1=1.5, b=0.75)
        num_docs = 320
        for doc_id in range(num_docs):
            dl = rng.randint(15, 65)
            tokens = rng.choices(vocab, weights=weights, k=dl)
            # Inject rare high-TF burst on a few docs to sharpen block-max bounds
            if doc_id % 37 == 0:
                tokens.extend([vocab[10 + (doc_id % 10)]] * 5)
            index.add_document(doc_id, tokens)

        total_exh_ops = 0
        total_bmw_ops = 0

        for q_idx in range(20):
            q_len = rng.randint(2, 5)
            query = rng.sample(vocab[:30], k=q_len)
            if q_idx % 4 == 0:
                # Include duplicate query terms to verify identical multiplicity handling
                query.append(query[0])

            for k in (5, 10):
                exh = index.search_exhaustive(query, k=k)
                exh_ops = index.last_postings_evaluated
                bmw = index.search_block_max_wand(query, k=k)
                bmw_ops = index.last_postings_evaluated

                self.assertEqual(len(bmw), len(exh))
                for (b_id, b_sc), (e_id, e_sc) in zip(bmw, exh):
                    self.assertEqual(b_id, e_id)
                    self.assertAlmostEqual(b_sc, e_sc, delta=1e-12)

                if k == 5:
                    total_exh_ops += exh_ops
                    total_bmw_ops += bmw_ops

        self.assertLess(total_bmw_ops, total_exh_ops)

        # Explicit score tie-breaking check: smaller doc_id must win on identical docs
        tie_index = BM25InvertedIndex(block_size=2)
        for did in [50, 10, 30, 20, 40]:
            tie_index.add_document(did, ["alpha", "beta"])
        tie_exh = tie_index.search_exhaustive(["alpha", "beta"], k=3)
        tie_bmw = tie_index.search_block_max_wand(["alpha", "beta"], k=3)
        self.assertEqual([d for d, _ in tie_bmw], [10, 20, 30])
        self.assertEqual([d for d, _ in tie_bmw], [d for d, _ in tie_exh])

    def test_03_hnsw_clustered_recall_and_jl_distortion(self) -> None:
        """HNSW achieves Recall@10 >= 0.90 on D=32, N=400 Gaussians; JL preserves L2."""
        rng = random.Random(42)
        dim = 32
        n_points = 400
        n_clusters = 8
        k = 10

        centers = [
            [rng.gauss(0.0, 2.5) for _ in range(dim)]
            for _ in range(n_clusters)
        ]

        hnsw = HNSWIndex(m=8, ef_construction=32, seed=42)
        dataset: List[List[float]] = []
        for idx in range(n_points):
            c = centers[idx % n_clusters]
            vec = [c[d] + rng.gauss(0.0, 0.45) for d in range(dim)]
            dataset.append(vec)
            hnsw.insert(idx, vec)

        recalls: List[float] = []
        dist_ops_list: List[int] = []
        n_queries = 30
        for q_idx in range(n_queries):
            c = centers[q_idx % n_clusters]
            q = [c[d] + rng.gauss(0.0, 0.5) for d in range(dim)]
            exact_top = {doc_id for doc_id, _ in hnsw.exact_search(q, k=k)}
            approx_top = {
                doc_id for doc_id, _ in hnsw.search(q, k=k, ef_search=48)
            }
            dist_ops_list.append(hnsw.last_search_dist_ops)
            recalls.append(len(exact_top & approx_top) / k)

        mean_recall = sum(recalls) / len(recalls)
        mean_ops = sum(dist_ops_list) / len(dist_ops_list)
        self.assertGreaterEqual(
            mean_recall,
            0.90,
            f"Expected Recall@10 >= 0.90, got {mean_recall:.4f}",
        )
        self.assertLess(mean_ops, n_points)

        # Johnson-Lindenstrauss pairwise distance distortion test
        jl_dim_in = 256
        jl_dim_out = 220
        eps = 0.35
        jl = JohnsonLindenstraussProjector(jl_dim_in, jl_dim_out, seed=99)
        pts = [
            [rng.gauss(0.0, 1.0) for _ in range(jl_dim_in)]
            for _ in range(16)
        ]
        proj = jl.project_batch(pts)
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                orig_d = _l2_dist(pts[i], pts[j])
                proj_d = _l2_dist(proj[i], proj[j])
                ratio = proj_d / orig_d
                self.assertGreaterEqual(ratio, 1.0 - eps)
                self.assertLessEqual(ratio, 1.0 + eps)

        # Vamana robust_prune invariant check
        vecs_by_id: Dict[int, Tuple[float, ...]] = {
            0: (0.0, 0.0),
            1: (1.0, 0.0),
            2: (1.5, 0.0),   # collinear behind 1 -> pruned by alpha=1.2
            3: (0.0, 2.0),   # orthogonal -> kept
            4: (-2.5, 0.0),  # opposite direction -> kept
        }
        pruned = robust_prune(
            vecs_by_id[0],
            candidate_ids=[0, 1, 2, 3, 4],
            vectors_by_id=vecs_by_id,
            max_degree=3,
            alpha=1.2,
            exclude_id=0,
        )
        self.assertNotIn(0, pruned)
        self.assertNotIn(2, pruned)
        self.assertEqual(pruned, [1, 3, 4])

        # Hybrid RRF search oracle verification
        bm25 = BM25InvertedIndex(block_size=4)
        vec_idx = HNSWIndex(m=4, ef_construction=16, seed=11)
        docs = {
            0: (["neural", "vector", "ann"], [0.9, 0.1, 0.0]),
            1: (["bm25", "inverted", "index"], [0.1, 0.9, 0.0]),
            2: (["hybrid", "bm25", "vector"], [0.85, 0.15, 0.0]),
            3: (["unrelated", "noise"], [0.0, 0.0, 1.0]),
        }
        for did, (toks, v) in docs.items():
            bm25.add_document(did, toks)
            vec_idx.insert(did, v)

        q_toks = ["bm25", "vector"]
        q_vec = [0.86, 0.14, 0.0]
        fused = hybrid_rrf_search(
            bm25, vec_idx, q_toks, q_vec, k=4, candidate_k=4, rrf_k=60
        )
        # Doc 2 ranks high in BOTH BM25 and HNSW -> must be top-1
        self.assertEqual(fused[0][0], 2)

        # Verify exact RRF arithmetic against manual calculation
        b_ranks = {
            d: r for r, (d, _) in enumerate(bm25.search_block_max_wand(q_toks, 4), 1)
        }
        v_ranks = {
            d: r for r, (d, _) in enumerate(vec_idx.search(q_vec, 4, ef_search=4), 1)
        }
        for did, rrf_score in fused:
            expected = (1.0 / (60 + b_ranks[did]) if did in b_ranks else 0.0) + (
                1.0 / (60 + v_ranks[did]) if did in v_ranks else 0.0
            )
            self.assertAlmostEqual(rrf_score, expected, places=12)

    def test_04_pathological_duplicates_zero_norm_and_all_doc_term(self) -> None:
        """Pathological cases: identical duplicates, zero-norm vector, 100%-df term."""
        dim = 16
        hnsw = HNSWIndex(m=8, ef_construction=24, seed=123)

        # 25 identical duplicate vectors + zero-norm vector + distinct outliers
        dup_vec = [1.25] * dim
        for did in range(25):
            hnsw.insert(did, dup_vec)
        zero_vec = [0.0] * dim
        hnsw.insert(25, zero_vec)
        for did in range(26, 40):
            hnsw.insert(did, [float(did - 20)] * dim)

        dup_hits = hnsw.search(dup_vec, k=10, ef_search=32)
        self.assertEqual(len(dup_hits), 10)
        for did, dist in dup_hits:
            self.assertLess(did, 25)
            self.assertAlmostEqual(dist, 0.0, places=12)

        zero_hits = hnsw.search(zero_vec, k=5, ef_search=32)
        self.assertEqual(zero_hits[0][0], 25)
        self.assertAlmostEqual(zero_hits[0][1], 0.0, places=12)

        # Single-term query hitting 100% of documents (df == N)
        bm25 = BM25InvertedIndex(block_size=8, k1=1.5, b=0.75)
        num_docs = 64
        for did in range(num_docs):
            # Vary TF and length so blocks have different upper bounds
            tf = (did % 5) + 1
            pad = ["pad"] * (did % 7)
            bm25.add_document(did, ["common"] * tf + pad)

        exh = bm25.search_exhaustive(["common"], k=8)
        bmw = bm25.search_block_max_wand(["common"], k=8)
        self.assertEqual(len(bmw), 8)
        for (b_id, b_sc), (e_id, e_sc) in zip(bmw, exh):
            self.assertEqual(b_id, e_id)
            self.assertGreater(b_sc, 0.0)
            self.assertAlmostEqual(b_sc, e_sc, delta=1e-12)


if __name__ == "__main__":
    unittest.main()
