#!/usr/bin/env python3
"""
test_wcoj_triangle_query_engine.py: Unit tests for Capstone Project 08 (WCOJ Leapfrog Triejoin Engine).
"""

import importlib.util
import math
import pathlib
import sys
import unittest

_MODULE_PATH = pathlib.Path(__file__).resolve().parent / "project.py"
_SPEC = importlib.util.spec_from_file_location("project_08_wcoj", _MODULE_PATH)
if _SPEC is None or _SPEC.loader is None:
    raise ImportError(f"Cannot load spec from {_MODULE_PATH}")
p08 = importlib.util.module_from_spec(_SPEC)
sys.modules["project_08_wcoj"] = p08
_SPEC.loader.exec_module(p08)


class TestProject08WCOJ(unittest.TestCase):
    """Verification tests for Capstone Project 08 (WCOJ Leapfrog Triejoin Engine)."""

    def test_trie_iterator_seek_and_leapfrog_primitives(self) -> None:
        """Verify prefix trie galloping/binary seek, depth manipulation, and leapfrog ring intersection."""
        rel1 = p08.SortedRelationTrie("R1", ["A"], [(x,) for x in (1, 3, 5, 7, 11, 15, 30)])
        rel2 = p08.SortedRelationTrie("R2", ["A"], [(x,) for x in (2, 3, 6, 7, 11, 20, 30)])
        rel3 = p08.SortedRelationTrie("R3", ["A"], [(x,) for x in (0, 3, 7, 9, 11, 12, 30)])

        it_single = p08.TrieIterator(rel1)
        it_single.seek(4)
        self.assertEqual(it_single.key(), 5)
        it_single.seek(15)
        self.assertEqual(it_single.key(), 15)
        it_single.seek(99)
        self.assertTrue(it_single.at_end())

        its = [p08.TrieIterator(r) for r in (rel1, rel2, rel3)]
        state = p08.leapfrog_init(its)
        self.assertFalse(state.at_end)
        self.assertEqual(state.iterators[state.p].key(), 3)

        p08.leapfrog_seek(state, 8)
        self.assertFalse(state.at_end)
        self.assertEqual(state.iterators[state.p].key(), 11)

        p08.leapfrog_next(state)
        self.assertFalse(state.at_end)
        self.assertEqual(state.iterators[state.p].key(), 30)

        p08.leapfrog_next(state)
        self.assertTrue(state.at_end)

    def test_wcoj_matches_hash_join_on_triangles_and_4cycles(self) -> None:
        """Verify exact output equivalence between WCOJ and Binary Hash Join with 0 intermediate blowup."""
        # Directed K_4 gives 4*3*2 = 24 triangles
        k4_edges = [(u, v) for u in range(4) for v in range(4) if u != v]
        w_res, w_m = p08.triangle_query_wcoj(k4_edges, k4_edges, k4_edges)
        b_res, _ = p08.triangle_query_binary_hash(k4_edges, k4_edges, k4_edges)
        self.assertEqual(len(w_res), 24)
        self.assertEqual(set(w_res), set(b_res))
        self.assertEqual(w_m.intermediate_tuples_materialized, 0)

        # Asymmetric directed cyclic 4-cycle Q_C4(A,B,C,D)
        r_ab = [(1, 10), (1, 11), (2, 10), (3, 12)]
        s_bc = [(10, 100), (10, 101), (11, 101), (12, 102)]
        t_cd = [(100, 1000), (101, 1000), (101, 1001)]
        u_ad = [(1, 1000), (2, 1000), (2, 1001), (3, 1002)]

        trie_engine = p08.LeapfrogTrieJoin(
            ["A", "B", "C", "D"],
            [
                p08.SortedRelationTrie("R", ["A", "B"], r_ab),
                p08.SortedRelationTrie("S", ["B", "C"], s_bc),
                p08.SortedRelationTrie("T", ["C", "D"], t_cd),
                p08.SortedRelationTrie("U", ["A", "D"], u_ad),
            ],
        )
        c4_wcoj, c4_wm = trie_engine.execute()
        c4_bhj, _ = p08.execute_binary_hash_join_plan(
            [
                p08.RelationTable("R", ("A", "B"), tuple(r_ab)),
                p08.RelationTable("S", ("B", "C"), tuple(s_bc)),
                p08.RelationTable("T", ("C", "D"), tuple(t_cd)),
                p08.RelationTable("U", ("A", "D"), tuple(u_ad)),
            ],
            ["A", "B", "C", "D"],
        )
        self.assertEqual(set(c4_wcoj), set(c4_bhj))
        self.assertEqual(len(c4_wcoj), 6)
        self.assertEqual(c4_wm.intermediate_tuples_materialized, 0)

    def test_adversarial_star_and_lollipop_zero_blowup(self) -> None:
        """Verify worst-case adversarial star and lollipop graphs avoid quadratic binary join explosion."""
        star_edges = p08.build_adversarial_star_graph(num_leaves=80)
        w_star, wm_star = p08.triangle_query_wcoj(star_edges, star_edges, star_edges)
        b_star, bm_star = p08.triangle_query_binary_hash(star_edges, star_edges, star_edges)
        self.assertEqual(w_star, [])
        self.assertEqual(b_star, [])
        self.assertEqual(wm_star.intermediate_tuples_materialized, 0)
        self.assertGreaterEqual(bm_star.intermediate_tuples_materialized, 80 * 80)

        lolli = p08.build_adversarial_lollipop_graph(star_leaves=120, clique_size=11)
        m = len(lolli)
        agm, _ = p08.compute_agm_bound(
            ["A", "B", "C"],
            [("R", ["A", "B"], m), ("S", ["B", "C"], m), ("T", ["A", "C"], m)],
        )
        w_lol, wm_lol = p08.triangle_query_wcoj(lolli, lolli, lolli)
        b_lol, bm_lol = p08.triangle_query_binary_hash(lolli, lolli, lolli)
        self.assertEqual(set(w_lol), set(b_lol))
        self.assertEqual(len(w_lol), 6 * math.comb(11, 3))
        self.assertLessEqual(len(w_lol), agm + 1e-6)
        self.assertEqual(wm_lol.intermediate_tuples_materialized, 0)
        self.assertGreaterEqual(bm_lol.intermediate_tuples_materialized, 120 * 120)

    def test_symmetric_three_hub_and_agm_bound(self) -> None:
        """Verify Ngo-Porat-Ré-Rudra 3-hub relation join blowup vs WCOJ 0-intermediate evaluation and LP AGM bound."""
        R, S, T = p08.build_three_hub_adversarial_relations(k=100)
        w_res, w_m = p08.triangle_query_wcoj(R, S, T)
        self.assertEqual(w_res, [])
        self.assertEqual(w_m.intermediate_tuples_materialized, 0)

        tab_r = p08.RelationTable("R", ("A", "B"), tuple(R))
        tab_s = p08.RelationTable("S", ("B", "C"), tuple(S))
        tab_t = p08.RelationTable("T", ("A", "C"), tuple(T))
        for order in (
            [tab_r, tab_s, tab_t],
            [tab_s, tab_t, tab_r],
            [tab_r, tab_t, tab_s],
        ):
            res, m_bhj = p08.execute_binary_hash_join_plan(order, ["A", "B", "C"])
            self.assertEqual(res, [])
            self.assertGreaterEqual(m_bhj.intermediate_tuples_materialized, 100 * 100)

        agm_asym, cover = p08.compute_agm_bound(
            ["A", "B", "C"],
            [("R", ["A", "B"], 100), ("S", ["B", "C"], 400), ("T", ["A", "C"], 900)],
        )
        self.assertAlmostEqual(agm_asym, 6000.0, places=4)
        self.assertAlmostEqual(cover["R"], 0.5, places=4)
        self.assertAlmostEqual(cover["S"], 0.5, places=4)
        self.assertAlmostEqual(cover["T"], 0.5, places=4)

    def test_empty_relations_and_single_edge_boundary(self) -> None:
        """Verify empty relations and single-edge disjoint relations return [] with 0 intermediates."""
        w_empty, wm_empty = p08.triangle_query_wcoj([], [(1, 2)], [(1, 2)])
        b_empty, bm_empty = p08.triangle_query_binary_hash([], [(1, 2)], [(1, 2)])
        self.assertEqual(w_empty, [])
        self.assertEqual(b_empty, [])
        self.assertEqual(wm_empty.intermediate_tuples_materialized, 0)
        self.assertEqual(bm_empty.intermediate_tuples_materialized, 0)

        w_all_empty, wm_all_empty = p08.triangle_query_wcoj([], [], [])
        self.assertEqual(w_all_empty, [])
        self.assertEqual(wm_all_empty.intermediate_tuples_materialized, 0)

        # Single-tuple disjoint relations
        w_disjoint, wm_disjoint = p08.triangle_query_wcoj([(1, 2)], [(3, 4)], [(5, 6)])
        b_disjoint, _ = p08.triangle_query_binary_hash([(1, 2)], [(3, 4)], [(5, 6)])
        self.assertEqual(w_disjoint, [])
        self.assertEqual(b_disjoint, [])
        self.assertEqual(wm_disjoint.intermediate_tuples_materialized, 0)

    def test_self_loops_and_duplicate_tuples_deduplication(self) -> None:
        """Verify SortedRelationTrie deduplicates duplicate edges and evaluates self-loop triangles (v,v,v)."""
        raw_edges = [
            (7, 7),
            (7, 7),
            (7, 7),
            (1, 2),
            (1, 2),
            (2, 3),
            (1, 3),
        ]
        trie = p08.SortedRelationTrie("E", ["A", "B"], raw_edges)
        self.assertEqual(trie.cardinality, 4)

        w_res, w_m = p08.triangle_query_wcoj(raw_edges, raw_edges, raw_edges)
        b_res, _ = p08.triangle_query_binary_hash(raw_edges, raw_edges, raw_edges)
        self.assertEqual(w_m.intermediate_tuples_materialized, 0)
        self.assertEqual(set(w_res), {(7, 7, 7), (1, 2, 3)})
        self.assertEqual(len(w_res), 2)
        self.assertEqual(set(w_res), set(b_res))


if __name__ == "__main__":
    unittest.main()
