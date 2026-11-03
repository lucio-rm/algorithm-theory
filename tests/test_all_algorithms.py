#!/usr/bin/env python3
"""
Comprehensive Automated Test Suite for theory-of-algorithms.
Tests syntax across all Python files, and executes functional unit tests
for core algorithms across Stages 00, 01, 02, and 03.
"""

import unittest
import py_compile
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

class TestPythonSyntax(unittest.TestCase):
    def test_all_python_files_compile(self):
        py_files = list(ROOT.rglob("*.py"))
        self.assertGreater(len(py_files), 5, "Expected multiple Python files across the repository")
        for py_file in py_files:
            try:
                py_compile.compile(str(py_file), doraise=True)
            except Exception as e:
                self.fail(f"Syntax error compiling {py_file.relative_to(ROOT)}: {e}")

class TestDataStructures(unittest.TestCase):
    def test_data_structures(self):
        ds_path = ROOT / "00-prerequisites" / "data-structures" / "python" / "data_structures.py"
        if not ds_path.exists():
            self.skipTest("data_structures.py not yet generated")
        
        sys.path.insert(0, str(ds_path.parent))
        import data_structures as ds
        
        # 1. Stack
        s = ds.DynamicStack()
        for i in range(10):
            s.push(i)
        self.assertEqual(len(s), 10)
        self.assertEqual(s.pop(), 9)

        # 2. Queue
        q = ds.LinkedQueue()
        for i in range(5):
            q.enqueue(i)
        self.assertEqual(q.dequeue(), 0)
        self.assertEqual(len(q), 4)

        # 3. Hash Table Open Addressing
        ht = ds.OpenAddressingHashTable()
        ht.put("alpha", 1)
        ht.put("beta", 2)
        ht.put("gamma", 3)
        self.assertEqual(ht.get("beta"), 2)
        self.assertTrue(ht.remove("beta"))
        self.assertFalse(ht.contains("beta"))
        self.assertEqual(ht.get("gamma"), 3) # verifies probe past tombstone

        # 4. AVL Tree
        avl = ds.AVLTree()
        elements = [10, 20, 30, 40, 50, 25]
        for x in elements:
            avl.put(x, f"val_{x}")
        self.assertTrue(avl.check_avl_invariant())
        self.assertEqual(avl.get(30), "val_30")

        # 5. Binary Heap
        arr = [5, 3, 8, 1, 9, 2]
        h = ds.BinaryHeap(arr) # uses bottom-up Floyd heapify
        sorted_out = [h.pop() for _ in range(len(arr))]
        self.assertEqual(sorted_out, sorted(arr))

        # 6. Disjoint Set
        dsu = ds.DisjointSet()
        for i in range(10):
            dsu.make_set(i)
        dsu.union(1, 2)
        dsu.union(2, 3)
        self.assertTrue(dsu.connected(1, 3))
        self.assertFalse(dsu.connected(1, 4))

class TestCoreTDAAlgorithms(unittest.TestCase):
    def test_divide_and_conquer(self):
        dyc_path = ROOT / "01-core-tda" / "divide-and-conquer" / "python" / "divide_and_conquer.py"
        if not dyc_path.exists():
            self.skipTest("divide_and_conquer.py not yet generated")
        
        sys.path.insert(0, str(dyc_path.parent))
        import divide_and_conquer as dyc

        # Counting inversions
        arr = [2, 4, 1, 3, 5]
        _, inv_count = dyc.count_inversions(arr)
        self.assertEqual(inv_count, 3)

        # Karatsuba
        x, y = 12345678, 87654321
        self.assertEqual(dyc.karatsuba_multiply(x, y), x * y)

        # BFPRT Linear Selection
        nums = [12, 3, 5, 7, 4, 19, 26, 1, 8]
        for k in range(len(nums)):
            self.assertEqual(dyc.bfprt_select(list(nums), k), sorted(nums)[k])

    def test_network_flows(self):
        flow_path = ROOT / "01-core-tda" / "network-flows" / "python" / "network_flows.py"
        if not flow_path.exists():
            self.skipTest("network_flows.py not yet generated")

        sys.path.insert(0, str(flow_path.parent))
        import network_flows as nf

        # Edmonds-Karp and Dinic on 4-vertex diamond network (s=0, u=1, v=2, t=3)
        ek = nf.EdmondsKarp(4)
        ek.add_edge(0, 1, 10)
        ek.add_edge(0, 2, 10)
        ek.add_edge(1, 2, 1)
        ek.add_edge(1, 3, 10)
        ek.add_edge(2, 3, 10)
        max_f_ek = ek.max_flow(0, 3)
        self.assertEqual(max_f_ek, 20)

        dinic = nf.Dinic(4)
        dinic.add_edge(0, 1, 10)
        dinic.add_edge(0, 2, 10)
        dinic.add_edge(1, 2, 1)
        dinic.add_edge(1, 3, 10)
        dinic.add_edge(2, 3, 10)
        max_f_dinic = dinic.max_flow(0, 3)
        self.assertEqual(max_f_dinic, 20)

class TestDynamicProgrammingSpeedups(unittest.TestCase):
    def test_dp_speedups(self):
        dp_speedup_path = ROOT / "01-core-tda" / "dynamic-programming" / "python" / "dp_speedup_algorithms.py"
        if not dp_speedup_path.exists():
            self.skipTest("dp_speedup_algorithms.py missing")
        sys.path.insert(0, str(dp_speedup_path.parent))
        import dp_speedup_algorithms as dps

        # 1. Broken-profile domino tilings
        self.assertEqual(dps.count_domino_tilings_broken_profile(4, 4), 36)
        self.assertEqual(dps.count_domino_tilings_broken_profile(4, 6), 281)

        # 2. Knuth OBST
        freq = [0.05, 0.40, 0.08, 0.04, 0.10, 0.10, 0.23]
        cost_knuth = dps.optimal_bst_knuth(freq)
        cost_naive = dps.optimal_bst_naive(freq)
        self.assertAlmostEqual(cost_knuth, cost_naive, places=4)

        # 3. Convex Hull Trick vs Li Chao Tree
        cht = dps.ConvexHullTrickDeque()
        lct = dps.LiChaoTree(x_min=0, x_max=10)
        lines = [(-2.0, 5.0), (-1.0, 10.0), (0.0, 12.0), (1.0, 15.0)]
        for m, c in lines:
            cht.add_line(m, c)
            lct.add_line(m, c)
        for x in [0.0, 1.0, 2.0, 3.0, 4.0]:
            val_cht = cht.query(x)
            val_lct = lct.query(int(x))
            val_brute = min(m * x + c for m, c in lines)
            self.assertAlmostEqual(val_cht, val_brute, places=4)
            self.assertAlmostEqual(val_lct, val_brute, places=4)

class TestAlgorithmicGameTheory(unittest.TestCase):
    def test_game_theory(self):
        agt_path = ROOT / "03-beyond-tda" / "algorithmic-game-theory" / "game_theory_algorithms.py"
        if not agt_path.exists():
            self.skipTest("game_theory_algorithms.py missing")
        sys.path.insert(0, str(agt_path.parent))
        import game_theory_algorithms as agt

        # 1. Matching Pennies mixed Nash
        A = [[1.0, -1.0], [-1.0, 1.0]]
        B = [[-1.0, 1.0], [1.0, -1.0]]
        game = agt.BimatrixGame(A, B)
        nash = game.solve_2x2_mixed_nash()
        self.assertIsNotNone(nash)
        p, q = nash
        self.assertAlmostEqual(p[0], 0.5, places=3)
        self.assertAlmostEqual(q[0], 0.5, places=3)

        # 2. Myerson virtual valuation for U[0, 1]
        v_res = agt.MyersonOptimalAuction.virtual_valuation_uniform(0.5, 0.0, 1.0)
        self.assertAlmostEqual(v_res, 0.0, places=3)
        v_high = agt.MyersonOptimalAuction.virtual_valuation_uniform(0.8, 0.0, 1.0)
        self.assertAlmostEqual(v_high, 0.6, places=3)

        # 3. Roughgarden affine congestion smoothness
        is_smooth = agt.RoughgardenSmoothnessVerifier.verify_affine_smoothness()
        self.assertTrue(is_smooth)

class TestEvolutionaryAlgorithms(unittest.TestCase):
    def test_evolutionary(self):
        ea_path = ROOT / "03-beyond-tda" / "evolutionary-algorithms" / "evolutionary_algorithms.py"
        if not ea_path.exists():
            self.skipTest("evolutionary_algorithms.py missing")
        sys.path.insert(0, str(ea_path.parent))
        import evolutionary_algorithms as ea

        # 1. Differential Evolution on Sphere
        de = ea.DifferentialEvolution(
            objective_func=lambda x: sum(xi**2 for xi in x),
            bounds=[(-5.0, 5.0)] * 3,
            pop_size=20,
            F=0.8,
            CR=0.9,
            seed=42
        )
        best_sol, best_val = de.solve(max_generations=60)
        self.assertLess(best_val, 1e-4)

        # 2. Particle Swarm Optimization on Sphere
        pso = ea.ParticleSwarmOptimization(
            objective_func=lambda x: sum(xi**2 for xi in x),
            bounds=[(-5.0, 5.0)] * 3,
            num_particles=20,
            seed=42
        )
        best_pso, best_pso_val = pso.solve(max_iterations=60)
        self.assertLess(best_pso_val, 1e-4)

class TestWorkspaceSandbox(unittest.TestCase):
    def test_workspace(self):
        ws_test_path = ROOT / "workspace" / "sandbox" / "test_my_solutions.py"
        if not ws_test_path.exists():
            self.skipTest("test_my_solutions.py missing")
        sys.path.insert(0, str(ROOT))
        import python as top
        self.assertTrue(hasattr(top, "AVLTree"))
        self.assertTrue(hasattr(top, "Dinic"))
        self.assertTrue(hasattr(top, "karatsuba_multiply"))

class TestCurriculumTools(unittest.TestCase):
    def test_inspect_curriculum(self):
        tool_path = ROOT / "python" / "tools" / "inspect_curriculum.py"
        if not tool_path.exists():
            self.skipTest("inspect_curriculum.py missing")
        sys.path.insert(0, str(tool_path.parent))
        import inspect_curriculum as ic

        sp = ic.load_study_path()
        self.assertGreaterEqual(len(sp.get("nodes", [])), 35)

        refs = ic.load_references()
        self.assertGreaterEqual(len(refs), 100)

        slides_count = ic.count_slides()
        self.assertGreaterEqual(slides_count, 15)

if __name__ == "__main__":
    unittest.main()
