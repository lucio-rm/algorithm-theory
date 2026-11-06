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
import math
import random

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

def _load_mod(mod_name, file_path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(mod_name, file_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

class TestStage02AdvancedAlgorithms(unittest.TestCase):
    def test_matroids(self):
        mat_path = ROOT / "02-advanced-tda" / "matroid-and-submodular-optimization" / "submodular_and_matroids.py"
        if not mat_path.exists():
            self.skipTest("submodular_and_matroids.py missing")
        sm = _load_mod("mod_matroids", mat_path)

        umat = sm.UniformMatroid(ground_set=[1, 2, 3, 4, 5], k=3)
        weights = {1: 10, 2: 50, 3: 20, 4: 40, 5: 30}
        base, weight = sm.rado_edmonds_greedy(umat, weights)
        self.assertEqual(base, {2, 4, 5})
        self.assertEqual(weight, 120.0)

    def test_streaming_sketches(self):
        stream_path = ROOT / "02-advanced-tda" / "streaming-algorithms-and-linear-sketches" / "streaming_sketches.py"
        if not stream_path.exists():
            self.skipTest("streaming_sketches.py missing")
        ss = _load_mod("mod_streaming", stream_path)

        cms = ss.CountMinSketch(width=128, depth=7, seed=42)
        for _ in range(100):
            cms.update(101, 1)
        for _ in range(50):
            cms.update(202, 1)
        self.assertGreaterEqual(cms.query(101), 100)
        self.assertGreaterEqual(cms.query(202), 50)

    def test_fine_grained_complexity(self):
        fgc_path = ROOT / "02-advanced-tda" / "fine-grained-complexity" / "algorithm.py"
        if not fgc_path.exists():
            self.skipTest("fine-grained algorithm.py missing")
        fgc = _load_mod("mod_fgc", fgc_path)

        triple = fgc.ThreeSumSolver.solve_two_pointer([-15, -10, -5, 0, 5, 10, 15])
        self.assertIsNotNone(triple)
        self.assertEqual(sum(triple), 0)

    def test_parameterized_algorithms(self):
        param_path = ROOT / "02-advanced-tda" / "parameterized-algorithms-and-treewidth" / "algorithm.py"
        if not param_path.exists():
            self.skipTest("parameterized algorithm.py missing")
        param = _load_mod("mod_param", param_path)

        edges = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
        adj = {i: set() for i in range(4)}
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)
        sol = param.VertexCoverFPT.bounded_search_tree(adj, k=2)
        self.assertIsNotNone(sol)
        self.assertLessEqual(len(sol), 2)

    def test_online_algorithms(self):
        online_path = ROOT / "02-advanced-tda" / "online-and-learning-augmented-algorithms" / "algorithm.py"
        if not online_path.exists():
            self.skipTest("online algorithm.py missing")
        online = _load_mod("mod_online", online_path)

        sr = online.SkiRental(B=10)
        cost, ratio = sr.deterministic_classical(y=15)
        self.assertEqual(cost, 19)

    def test_dynamic_connectivity(self):
        dc_path = ROOT / "02-advanced-tda" / "dynamic-graph-algorithms-and-cell-probe" / "dynamic_connectivity.py"
        if not dc_path.exists():
            self.skipTest("dynamic_connectivity.py missing")
        dc = _load_mod("mod_dc", dc_path)

        hdt = dc.HDTDynamicConnectivity(5)
        hdt.insert_edge(0, 1)
        hdt.insert_edge(1, 2)
        self.assertTrue(hdt.connected(0, 2))
        self.assertFalse(hdt.connected(0, 3))
        hdt.delete_edge(1, 2)
        self.assertFalse(hdt.connected(0, 2))

    def test_convex_hierarchies_sdp_and_sos(self):
        sdp_path = ROOT / "02-advanced-tda" / "convex-hierarchies-sdp-and-sos" / "algorithm.py"
        if not sdp_path.exists():
            self.skipTest("convex-hierarchies algorithm.py missing")
        sdp = _load_mod("mod_sdp", sdp_path)

        # 1. Pseudo-expectation moment matrix verification
        verifier = sdp.PseudoExpectationVerifier(n=3)
        valid_M = [
            [1.0, 0.2, -0.1, 0.0],
            [0.2, 1.0, 0.05, 0.1],
            [-0.1, 0.05, 1.0, -0.2],
            [0.0, 0.1, -0.2, 1.0],
        ]
        is_valid, _ = verifier.verify_valid_moment_matrix(valid_M)
        self.assertTrue(is_valid)

        invalid_M = [
            [1.0, 0.9, 0.9, 0.9],
            [0.9, 1.0, -0.9, -0.9],
            [0.9, -0.9, 1.0, -0.9],
            [0.9, -0.9, -0.9, 1.0],
        ]
        is_invalid, _ = verifier.verify_valid_moment_matrix(invalid_M)
        self.assertFalse(is_invalid)

        # 2. Goemans-Williamson Max-Cut SDP relaxation & rounding on 5-cycle
        c5_edges = [(0, 1, 1.0), (1, 2, 1.0), (2, 3, 1.0), (3, 4, 1.0), (4, 0, 1.0)]
        gw = sdp.GoemansWilliamsonMaxCut(5, c5_edges, seed=42)
        _, opt_val = gw.exact_max_cut_brute_force()
        self.assertEqual(opt_val, 4.0)
        v = gw.solve_sdp_projected_gradient(iterations=100, lr=0.08)
        sdp_val = gw.sdp_objective_value(v)
        self.assertGreaterEqual(sdp_val, opt_val - 1e-3)
        cut, cut_w = gw.random_hyperplane_round(v, trials=50)
        self.assertGreaterEqual(cut_w, 0.87856 * opt_val)

    def test_cutting_planes_and_lift_and_project_hierarchies(self):
        cplp_path = ROOT / "02-advanced-tda" / "cutting-planes-and-lift-and-project-hierarchies" / "algorithm.py"
        if not cplp_path.exists():
            self.skipTest("cutting-planes algorithm.py missing")
        cplp = _load_mod("mod_cplp", cplp_path)

        Frac = cplp.Frac
        # Exact rational simplex tableau
        A = [
            [Frac(2), Frac(1), Frac(1), Frac(0)],
            [Frac(1), Frac(2), Frac(0), Frac(1)],
        ]
        b = [Frac(5), Frac(5)]
        c = [Frac(-1), Frac(-1), Frac(0), Frac(0)]
        simplex = cplp.SimplexTableau(A, b, c)
        self.assertTrue(simplex.solve())
        sol = simplex.get_solution()
        self.assertEqual(sol[0], Frac(5, 3))
        self.assertEqual(sol[1], Frac(5, 3))

        cut_coeffs, cut_rhs = simplex.generate_gomory_cut(0)
        self.assertEqual(cut_rhs, Frac(2, 3))

        # Chvatal-Gomory closure on C_5
        c5_edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
        cg_c5 = cplp.ChvatalGomoryVertexCover(5, c5_edges)
        self.assertEqual(cg_c5.fractional_lp_optimum(), Frac(5, 2))
        _, rhs = cg_c5.odd_cycle_chvatal_cut([0, 1, 2, 3, 4])
        self.assertEqual(rhs, 3)

    def test_dynamic_and_nearly_linear_flows(self):
        flow_path = ROOT / "02-advanced-tda" / "dynamic-and-nearly-linear-flows" / "algorithm.py"
        if not flow_path.exists():
            self.skipTest("dynamic-and-nearly-linear-flows algorithm.py missing")
        dyn = _load_mod("mod_dynflows", flow_path)

        # 1. Ford-Fulkerson temporally repeated dynamic flow
        net = dyn.DynamicFlowNetwork(n=4, source=0, sink=3, horizon=10)
        net.add_edge(0, 1, 4.0, 1)
        net.add_edge(1, 3, 4.0, 2)
        net.add_edge(0, 2, 3.0, 2)
        net.add_edge(2, 3, 3.0, 2)
        total_flow, paths = net.compute_max_dynamic_flow()
        self.assertEqual(total_flow, 46.0)
        self.assertEqual(len(paths), 2)

        # 2. Electrical flow solver via Laplacian CG
        res_edges = [
            (0, 1, 1.0),
            (0, 2, 2.0),
            (1, 3, 2.0),
            (2, 3, 1.0),
            (1, 2, 1.0),
        ]
        elec = dyn.ElectricalFlowSolver(n=4, edges=res_edges)
        b_ext = [3.0, 0.0, 0.0, -3.0]
        phi = elec.solve_potentials_cg(b_ext)
        currents = elec.compute_currents(phi)
        passed, kcl_err, kvl_err = elec.verify_kirchhoff_laws(phi, currents, b_ext)
        self.assertTrue(passed)
        self.assertLess(kcl_err, 1e-4)
        self.assertLess(kvl_err, 1e-4)

    def test_sublinear_algorithms_and_property_testing(self):
        sublin_path = ROOT / "02-advanced-tda" / "sublinear-algorithms-and-property-testing" / "algorithm.py"
        if not sublin_path.exists():
            self.skipTest("sublinear algorithm.py missing")
        sublin = _load_mod("mod_sublin", sublin_path)

        # 1. Monotonicity tester
        sorted_arr = [float(i * 3) for i in range(1000)]
        mono_tester = sublin.MonotonicityTester(sorted_arr, seed=42)
        self.assertTrue(mono_tester.test_monotonicity(eps=0.1))

        # 2. Dense graph bipartiteness tester (GGR 1998)
        query_bipartite = lambda u, v: (u < 50 <= v) or (v < 50 <= u)
        ggr_bip = sublin.DenseGraphPropertyTester(100, query_bipartite, seed=42)
        self.assertTrue(ggr_bip.test_bipartite(eps=0.1))

        query_clique = lambda u, v: u != v
        ggr_clique = sublin.DenseGraphPropertyTester(100, query_clique, seed=42)
        self.assertFalse(ggr_clique.test_bipartite(eps=0.1))

        # 3. Distribution uniformity tester
        domain = 200
        rng = random.Random(42)
        unif_sampler = lambda: rng.randrange(0, domain)
        dist_tester = sublin.DistributionUniformityTester(unif_sampler, domain, seed=42)
        is_unif, _, _ = dist_tester.test_uniform(eps=0.3)
        self.assertTrue(is_unif)

    def test_metric_embeddings_bourgain_and_frt(self):
        emb_path = ROOT / "02-advanced-tda" / "metric-embeddings-bourgain-and-frt" / "algorithm.py"
        if not emb_path.exists():
            self.skipTest("metric-embeddings algorithm.py missing")
        emb = _load_mod("mod_emb", emb_path)

        # 1. Johnson-Lindenstrauss dimension reduction
        rng = random.Random(42)
        pts = [[rng.gauss(0, 1) for _ in range(50)] for _ in range(15)]
        proj = emb.JohnsonLindenstrauss.project(pts, target_dim=150, seed=123)
        self.assertEqual(len(proj), 15)
        self.assertEqual(len(proj[0]), 150)

        # 2. FRT Tree Metric Embedding dominance on C_8
        n_c = 8
        D_c = [[min(abs(i - j), n_c - abs(i - j)) for j in range(n_c)] for i in range(n_c)]
        frt = emb.FRTTreeEmbedding(D_c, seed=42)
        avg_stretch, is_dominating = frt.evaluate_expected_distortion(num_trees=25)
        self.assertTrue(is_dominating)
        self.assertLess(avg_stretch, 4.0 * math.log2(n_c))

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
