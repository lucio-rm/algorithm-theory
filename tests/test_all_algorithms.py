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
import collections

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Preserved FIUBA university coursework directories treated as read-only historical
# archives (may contain unexecuted paper-exam pseudocode drafts and local virtualenvs).
READONLY_ACADEMIC_ARCHIVES = {"00-0-TDA-FIUBA", "00-1-AYED-FIUBA"}

class TestPythonSyntax(unittest.TestCase):
    def test_all_python_files_compile(self):
        py_files = [
            p for p in ROOT.rglob("*.py")
            if p.relative_to(ROOT).parts[0] not in (READONLY_ACADEMIC_ARCHIVES | {".git", ".agents"})
        ]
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
        agt_path = ROOT / "03-beyond-tda" / "branches" / "02-algorithmic-game-theory" / "game_theory_algorithms.py"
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
        ea_path = ROOT / "03-beyond-tda" / "branches" / "12-evolutionary-and-nature-inspired-search" / "evolutionary_algorithms.py"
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
    sys.modules[mod_name] = mod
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

class TestStage03BeyondTDA(unittest.TestCase):
    def test_quantum_computation(self):
        qc_path = ROOT / "03-beyond-tda" / "branches" / "04-quantum-computation-and-information" / "quantum_computation.py"
        if not qc_path.exists():
            self.skipTest("quantum_computation.py missing")
        qc_mod = _load_mod("mod_qc", qc_path)

        # 1. QuantumCircuit, normalization and Bell state
        qc = qc_mod.QuantumCircuit(2)
        self.assertTrue(qc.is_normalized())
        qc.h(0)
        qc.cnot(0, 1)
        self.assertTrue(qc.is_normalized())
        probs = qc.get_probabilities()
        self.assertAlmostEqual(probs[0], 0.5, places=5)
        self.assertAlmostEqual(probs[3], 0.5, places=5)

        # 2. QFT & Inverse QFT exact reversibility on 3 qubits
        qc3 = qc_mod.QuantumCircuit(3)
        qc3.x(0)
        qc_mod.quantum_fourier_transform(qc3, [0, 1, 2], inverse=False)
        self.assertTrue(qc3.is_normalized())
        for p in qc3.get_probabilities():
            self.assertAlmostEqual(p, 0.125, places=5)
        qc_mod.quantum_fourier_transform(qc3, [0, 1, 2], inverse=True)
        p3_rev = qc3.get_probabilities()
        self.assertAlmostEqual(p3_rev[1], 1.0, places=5)

        # 3. Grover search (4-qubit space, target 11)
        target = 11
        oracle = lambda x: x == target
        found, p_succ = qc_mod.grover_search(oracle, num_qubits=4)
        self.assertEqual(found, target)
        self.assertGreater(p_succ, 0.90)

        # 4. Quantum Phase Estimation (phase 3/8 = 0.375)
        theta_true = 3.0 / 8.0
        theta_est = qc_mod.quantum_phase_estimation(theta_true, precision_qubits=3)
        self.assertAlmostEqual(theta_est, theta_true, places=5)

    def test_algebra_and_cryptography(self):
        alg_path = ROOT / "03-beyond-tda" / "branches" / "07-algebra-number-theory-and-cryptography" / "algebra_and_cryptography.py"
        if not alg_path.exists():
            self.skipTest("algebra_and_cryptography.py missing")
        alg_mod = _load_mod("mod_alg_crypto", alg_path)

        # 1. Exact rational Gram-Schmidt orthogonality
        basis = [[1, -1, 1], [1, 0, 1], [1, 1, 2]]
        gs = alg_mod.ExactGramSchmidt(basis)
        for i in range(3):
            for j in range(i + 1, 3):
                dp = alg_mod.dot_product(gs.b_star[i], gs.b_star[j])
                self.assertEqual(dp, alg_mod.Fraction(0))

        # 2. LLL basis reduction
        unreduced = [[1, 1, 1], [-1, 0, 2], [3, 5, 6]]
        lll = alg_mod.LLLBasisReduction(unreduced, delta=alg_mod.Fraction(3, 4))
        self.assertTrue(lll.verify_invariants())
        reduced = lll.get_reduced_basis()
        self.assertEqual(len(reduced), 3)

        # 3. Babai CVP nearest plane
        target = [alg_mod.Fraction(21, 10), alg_mod.Fraction(19, 10), alg_mod.Fraction(20, 10)]
        closest = alg_mod.babai_cvp_nearest_plane(reduced, target)
        self.assertEqual(len(closest), 3)

        # 4. AKS deterministic primality test
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
        composites = [4, 6, 8, 9, 10, 12, 14, 15, 16, 18]
        for p in primes:
            self.assertTrue(alg_mod.aks_primality_test(p))
        for c in composites:
            self.assertFalse(alg_mod.aks_primality_test(c))

        # 5. LWE toy cryptosystem
        random.seed(42)
        lwe = alg_mod.LearningWithErrorsToy(n=8, m=16, q=101, error_bound=1)
        test_bits = [0, 1, 1, 0, 1, 0, 0, 1]
        decrypted = [lwe.decrypt_bit(lwe.encrypt_bit(b)) for b in test_bits]
        self.assertEqual(test_bits, decrypted)

    def test_distributed_consensus(self):
        dist_path = ROOT / "03-beyond-tda" / "branches" / "03-distributed-systems-and-consensus" / "distributed_consensus.py"
        if not dist_path.exists():
            self.skipTest("distributed_consensus.py missing")
        dist_mod = _load_mod("mod_dist_consensus", dist_path)

        # 1. Vector Clock causality tracking & concurrency
        vc_a = dist_mod.VectorClock("A", ["A", "B", "C"])
        vc_b = dist_mod.VectorClock("B", ["A", "B", "C"])
        vc_c = dist_mod.VectorClock("C", ["A", "B", "C"])
        msg_a = vc_a.send_event()
        vc_b.receive_event(msg_a)
        self.assertTrue(vc_a.happens_before(vc_b))
        vc_c.tick()
        self.assertTrue(vc_b.are_concurrent(vc_c))

        # 2. Raft cluster simulation
        random.seed(123)
        cluster = dist_mod.RaftClusterSimulator(num_nodes=5)
        leader_found = False
        for _ in range(50):
            cluster.tick()
            if any(n.role == "LEADER" for n in cluster.nodes):
                leader_found = True
                break
        self.assertTrue(leader_found)
        self.assertTrue(cluster.submit_command("SET x = 42"))
        for _ in range(25):
            cluster.tick()
        self.assertTrue(cluster.verify_log_matching_invariant())

        # 3. PBFT 3-phase commit with 1 Byzantine node
        pbft = dist_mod.PBFTConsensusSimulator(num_nodes=4, max_faulty=1)
        pbft.set_byzantine(3)
        success = pbft.execute_transaction(seq_num=1, command="TRANSFER $100 FROM Alice TO Bob")
        self.assertTrue(success)
        self.assertEqual(len(pbft.executed_commands[0]), 1)

        # 4. Dijkstra self-stabilizing ring
        ring = dist_mod.DijkstraSelfStabilizingRing(num_nodes=5, num_states=6)
        ring.set_arbitrary_state([1, 4, 2, 5, 3])
        self.assertGreater(len(ring.privileged_nodes()), 1)
        stabilized, _ = ring.stabilize()
        self.assertTrue(stabilized)
        self.assertEqual(len(ring.privileged_nodes()), 1)

    def test_formal_verification(self):
        fv_path = ROOT / "03-beyond-tda" / "branches" / "06-formal-verification-and-program-logics" / "formal_verification.py"
        if not fv_path.exists():
            self.skipTest("formal_verification.py missing")
        fv_mod = _load_mod("mod_formal_verif", fv_path)

        # 1. CDCL SAT solver (SAT and PHP UNSAT)
        sat_clauses = [[1, 2], [-1, 2], [-2, 3]]
        solver_sat = fv_mod.CDCLSatSolver(num_vars=3, clauses=sat_clauses)
        is_sat, assignment = solver_sat.solve()
        self.assertTrue(is_sat)
        self.assertTrue(assignment[2])
        self.assertTrue(assignment[3])

        unsat_clauses = [[1], [2], [-1, -2]]
        solver_unsat = fv_mod.CDCLSatSolver(num_vars=2, clauses=unsat_clauses)
        is_sat_u, _ = solver_unsat.solve()
        self.assertFalse(is_sat_u)

        # 2. Difference Logic Theory Solver (feasible and infeasible)
        dl = fv_mod.DifferenceLogicTheorySolver(["x1", "x2", "x3"])
        dl.add_constraint("x1", "x2", 3.0)
        dl.add_constraint("x2", "x3", -1.0)
        dl.add_constraint("x3", "x1", 5.0)
        sat, res = dl.solve()
        self.assertTrue(sat)
        self.assertIsNotNone(res)

        dl_inf = fv_mod.DifferenceLogicTheorySolver(["x1", "x2"])
        dl_inf.add_constraint("x1", "x2", -2.0)
        dl_inf.add_constraint("x2", "x1", 1.0)
        sat_inf, cycle = dl_inf.solve()
        self.assertFalse(sat_inf)
        self.assertIsNotNone(cycle)

        # 3. Interval Abstract Interpreter
        ai = fv_mod.IntervalAbstractInterpreter()
        inv = ai.analyze_counter_loop(init_val=0, upper_bound=100)
        self.assertEqual(inv.low, 0)
        self.assertGreaterEqual(inv.high, 100)

        # 4. Separation Logic
        h_total = fv_mod.SeparationLogicHeap({100: 42, 200: 99})
        pred_100 = lambda h: h.satisfies_points_to(100, 42)
        pred_200 = lambda h: h.satisfies_points_to(200, 99)
        self.assertTrue(h_total.satisfies_star(pred_100, pred_200))

    def test_cognitive_and_rl(self):
        cog_path = ROOT / "03-beyond-tda" / "branches" / "13-cognitive-science-and-reinforcement-learning" / "cognitive_and_rl.py"
        if not cog_path.exists():
            self.skipTest("cognitive_and_rl.py missing")
        cog_mod = _load_mod("mod_cog_rl", cog_path)

        # 1. Hopfield attractor recall
        pat1 = [1, 1, 1, 1, -1, -1, -1, -1]
        pat2 = [1, -1, 1, -1, 1, -1, 1, -1]
        hopfield = cog_mod.HopfieldNetwork(num_neurons=8)
        hopfield.store_patterns([pat1, pat2])
        noisy = list(pat1)
        noisy[0] = -noisy[0]
        noisy[1] = -noisy[1]
        retrieved, _ = hopfield.retrieve(noisy)
        self.assertEqual(retrieved, pat1)

        # 2. Modern Hopfield attention
        cmh = cog_mod.ContinuousModernHopfield(dim=4, beta=2.0)
        pats = [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 1.0]]
        cmh.store_patterns(pats)
        query = [0.9, 0.1, 0.0, 0.0]
        _, attn = cmh.update_step(query)
        self.assertGreater(attn[0], 0.7)

        # 3. EXP3 multi-armed bandit
        bandit = cog_mod.EXP3AdversarialBandit(num_arms=3, gamma=0.1)
        random.seed(42)
        arm_counts = [0, 0, 0]
        for _ in range(200):
            arm = bandit.select_arm()
            arm_counts[arm] += 1
            payoff = 1.0 if arm == 1 else 0.1
            bandit.update(arm, payoff)
        self.assertGreater(arm_counts[1], arm_counts[0])
        self.assertGreater(arm_counts[1], arm_counts[2])

        # 4. Bellman contraction solver
        states = [0, 1]
        actions = [0, 1]
        transitions = {(0, 0): [(1.0, 0)], (0, 1): [(0.8, 1), (0.2, 0)], (1, 0): [(1.0, 0)], (1, 1): [(1.0, 1)]}
        rewards = {(0, 0): 0.0, (0, 1): 1.0, (1, 0): 0.0, (1, 1): 2.0}
        solver = cog_mod.BellmanContractionSolver(states, actions, transitions, rewards, discount=0.8)
        is_contract, d_before, d_after = solver.verify_contraction({0: 5.0, 1: 10.0}, {0: 1.0, 1: 3.0})
        self.assertTrue(is_contract)
        self.assertLessEqual(d_after, 0.8 * d_before + 1e-9)
        V_opt, iters = solver.solve()
        self.assertGreater(V_opt[1], V_opt[0])

    def test_geometry_and_tda(self):
        geom_path = ROOT / "03-beyond-tda" / "branches" / "09-computational-geometry-and-tda" / "geometry_and_tda.py"
        if not geom_path.exists():
            self.skipTest("geometry_and_tda.py missing")
        geom_mod = _load_mod("mod_geom_tda", geom_path)

        # 1. Vietoris-Rips homology
        pts = [[0.0, 0.0], [1.0, 0.0], [0.5, math.sqrt(3.0) / 2.0]]
        vr = geom_mod.VietorisRipsComplex(pts, max_radius=1.5, max_dim=2)
        ph = geom_mod.PersistentHomologyBoundaryReduction(vr.filtration)
        self.assertIn(0, ph.intervals)
        self.assertGreaterEqual(len(ph.intervals[0]), 1)

        # 2. Bowyer-Watson Delaunay
        pts_del = [(0.0, 0.0), (2.0, 0.0), (1.0, 1.5), (1.0, 0.5)]
        dt = geom_mod.BowyerWatsonDelaunay2D(pts_del)
        self.assertGreaterEqual(len(dt.triangles), 2)

        # 3. Sinkhorn optimal transport
        cost_matrix = [[0.0, 2.0], [2.0, 0.0]]
        p = [0.5, 0.5]
        q = [0.5, 0.5]
        sinkhorn = geom_mod.SinkhornOptimalTransport(cost_matrix, p, q, reg=0.1)
        plan, dist = sinkhorn.solve()
        self.assertLess(dist, 0.1)
        self.assertGreater(plan[0][0], 0.45)
        self.assertGreater(plan[1][1], 0.45)

    def test_computability_and_automata(self):
        comp_path = ROOT / "03-beyond-tda" / "branches" / "14-computability-theory-and-mathematical-logic" / "computability_and_logic.py"
        if not comp_path.exists():
            self.skipTest("computability_and_automata.py missing")
        comp_mod = _load_mod("mod_comp_auto", comp_path)

        # 1. Turing machine binary increment
        transitions = {
            ("q0", "0"): ("q0", "0", "R"),
            ("q0", "1"): ("q0", "1", "R"),
            ("q0", "_"): ("q_carry", "_", "L"),
            ("q_carry", "1"): ("q_carry", "0", "L"),
            ("q_carry", "0"): ("q_done", "1", "L"),
            ("q_carry", "_"): ("q_done", "1", "L"),
            ("q_done", "0"): ("q_done", "0", "L"),
            ("q_done", "1"): ("q_done", "1", "L"),
            ("q_done", "_"): ("q_acc", "_", "R"),
        }
        tm = comp_mod.TuringMachine(
            states={"q0", "q_carry", "q_done", "q_acc", "q_rej"},
            input_alphabet={"0", "1"},
            tape_alphabet={"0", "1", "_"},
            transitions=transitions,
            start_state="q0",
            accept_state="q_acc",
        )
        acc, _, tape = tm.run("101")
        self.assertTrue(acc)
        self.assertIn("110", tape)

        # 2. PCP verifier & bounded search
        dominoes = [("ab", "a"), ("a", "ba"), ("b", "b")]
        pcp = comp_mod.PostCorrespondenceProblem(dominoes)
        sol = pcp.bounded_search(max_depth=4)
        self.assertIsNotNone(sol)
        self.assertTrue(pcp.verify_solution(sol))

        # 3. Büchi automaton emptiness
        nba_nonempty = comp_mod.BuchiAutomaton(
            states={0, 1, 2},
            start_state=0,
            accept_states={1},
            transitions={0: [1], 1: [2], 2: [1]},
        )
        is_empty, _, _ = nba_nonempty.check_emptiness()
        self.assertFalse(is_empty)

        nba_empty = comp_mod.BuchiAutomaton(
            states={0, 1},
            start_state=0,
            accept_states={1},
            transitions={0: [1], 1: []},
        )
        is_empty2, _, _ = nba_empty.check_emptiness()
        self.assertTrue(is_empty2)

        # 4. Parity game solver (Zielonka)
        pg = comp_mod.ParityGame(
            player_0_nodes={0, 2},
            player_1_nodes={1},
            edges={0: [1], 1: [0, 2], 2: [2]},
            priorities={0: 2, 1: 1, 2: 0},
        )
        W0, W1 = pg.solve_zielonka()
        self.assertEqual(W0, {0, 1, 2})
        self.assertEqual(W1, set())

    def test_information_theory(self):
        it_path = ROOT / "03-beyond-tda" / "branches" / "08-information-theory-and-coding" / "information_and_coding.py"
        if not it_path.exists():
            self.skipTest("information_theory.py missing")
        it_mod = _load_mod("mod_inf_theory", it_path)

        # 1. Shannon entropy
        fair_coin = {"H": 0.5, "T": 0.5}
        self.assertAlmostEqual(it_mod.shannon_entropy(fair_coin), 1.0, places=5)

        # 2. Huffman coding & source coding theorem
        freqs = {"a": 0.45, "b": 0.13, "c": 0.12, "d": 0.16, "e": 0.09, "f": 0.05}
        h_source = it_mod.shannon_entropy(freqs)
        root = it_mod.build_huffman_tree(freqs)
        codes = it_mod.generate_huffman_codes(root)
        avg_len = it_mod.average_code_length(codes, freqs)
        self.assertGreaterEqual(avg_len, h_source - 1e-9)
        self.assertLess(avg_len, h_source + 1.0)

        # 3. Fano bound
        p_e = it_mod.fano_minimax_lower_bound(num_hypotheses=16, mutual_info_bound=1.0)
        self.assertAlmostEqual(p_e, 0.5, places=5)

        # 4. Communication complexity equality protocol
        self.assertEqual(it_mod.compute_fooling_set_size_equality(8), 256)
        dec_eq, _ = it_mod.simulate_equality_randomized_protocol(12345, 12345, 16)
        dec_neq, _ = it_mod.simulate_equality_randomized_protocol(12345, 67890, 16)
        self.assertTrue(dec_eq)
        self.assertFalse(dec_neq)

    def test_proof_complexity_and_interactive_proofs(self):
        pc_path = ROOT / "03-beyond-tda" / "branches" / "10-proof-complexity-and-verifiable-computation" / "proof_complexity_and_ip.py"
        if not pc_path.exists():
            self.skipTest("proof_complexity_and_ip.py missing")
        pc_mod = _load_mod("mod_proof_ip", pc_path)

        # 1. LFKN Sumcheck protocol
        clauses_3cnf = [(1, 2, 3), (-1, 2, -4), (2, -3, 4)]
        sc = pc_mod.SumcheckProtocol.from_3cnf(4, clauses_3cnf, 10007)
        cnt = sc.compute_exact_hypercube_sum()
        tr = sc.run_interactive_protocol(claimed_sum=cnt)
        self.assertTrue(tr.accepted)
        self.assertEqual(tr.claimed_sum, cnt)

        # 2. Resolution Refutation DAG & Width
        rp = pc_mod.ResolutionProver()
        _, _, analysis = rp.build_php_refutation(2)
        self.assertTrue(analysis.is_valid_refutation)
        self.assertGreater(analysis.refutation_size, 0)

        # 3. GMR Graph Non-Isomorphism IP
        g0 = ((0, 1, 1), (1, 0, 1), (1, 1, 0))
        g1 = ((0, 1, 0), (1, 0, 1), (0, 1, 0))
        gni = pc_mod.GraphNonIsomorphismIP(g0, g1)
        accepted, transcript = gni.run_protocol(num_rounds=10)
        self.assertTrue(accepted)
        self.assertEqual(len(transcript), 10)

    def test_statistical_physics_and_random_structures(self):
        sp_path = ROOT / "03-beyond-tda" / "branches" / "11-statistical-physics-and-random-structures" / "statistical_physics_and_random_structures.py"
        if not sp_path.exists():
            self.skipTest("statistical_physics_and_random_structures.py missing")
        sp_mod = _load_mod("mod_stat_phys", sp_path)

        # 1. Exact vs Bethe BP on factor graph
        bp = sp_mod.FactorGraphBP(num_vars=5, domain_size=2)
        for v in range(5):
            bp.add_factor([v], lambda a: 0.7 if a[0] == 0 else 0.3)
        bp.add_factor([0, 1], lambda a: math.exp(1.5 if a[0] == a[1] else -1.5))
        z_exact, _, _ = bp.exact_brute_force()
        res = bp.run_sum_product(max_iter=40)
        self.assertTrue(res.converged)
        self.assertAlmostEqual(z_exact, res.bethe_partition_function, places=4)

        # 2. Moser-Tardos constructive LLL
        lll_clauses = [
            (1, 2, 3, 4, 5),
            (-1, 6, 7, 8, 9),
            (-5, -9, 10, 11, 12),
        ]
        mt = sp_mod.MoserTardosLLL(num_vars=12, clauses=lll_clauses)
        mres = mt.solve(seed=42)
        self.assertTrue(mres.witness_trees_valid)

    def test_continuous_optimization_and_info_geometry(self):
        co_path = ROOT / "03-beyond-tda" / "branches" / "05-continuous-optimization-and-manifolds" / "continuous_optimization_and_info_geometry.py"
        if not co_path.exists():
            self.skipTest("continuous_optimization_and_info_geometry.py missing")
        co_mod = _load_mod("mod_cont_opt", co_path)

        # 1. Nesterov Accelerated Gradient vs standard GD
        lambdas = (5.0, 1.0)
        x_star = (1.0, -1.0)
        f_q = lambda x: 0.5 * sum(lam * (xi - xsi)**2 for lam, xi, xsi in zip(lambdas, x, x_star))
        g_q = lambda x: tuple(lam * (xi - xsi) for lam, xi, xsi in zip(lambdas, x, x_star))
        nag = co_mod.NesterovAcceleratedGradient(f_q, g_q, 5.0, x_star)
        nag_res = nag.run_comparison((0.0, 0.0), num_steps=30)
        self.assertTrue(nag_res.lyapunov_monotone)

        # 2. Entropic Mirror Descent on simplex
        p_target = (0.45, 0.25, 0.15, 0.05, 0.04, 0.03, 0.02, 0.01)
        md = co_mod.MirrorDescentSimplex(dimension=8)
        md_res = md.optimize(
            f_fn=lambda x: 0.5 * sum((xi - pi) ** 2 for xi, pi in zip(x, p_target)),
            grad_fn=lambda x: tuple(xi - pi for xi, pi in zip(x, p_target)),
            lipschitz_linf=1.0,
            num_steps=100,
            f_star_lower_bound=0.0,
        )
        self.assertLess(md_res.empirical_gap, 0.2)

        # 3. Natural Gradient on Gaussian manifold
        nat = co_mod.NaturalGradientFisher()
        cmp_res = nat.run_comparison(num_steps=30)
        self.assertLess(cmp_res.kl_loss_natural, cmp_res.kl_loss_euclidean)

    def test_information_and_coding(self):
        ic_path = ROOT / "03-beyond-tda" / "branches" / "08-information-theory-and-coding" / "information_and_coding.py"
        if not ic_path.exists():
            self.skipTest("information_and_coding.py missing")
        ic_mod = _load_mod("mod_info_coding", ic_path)

        # 1. Blahut-Arimoto Capacity
        ba = ic_mod.BlahutArimotoCapacity.bsc(0.11).solve()
        self.assertTrue(ba.converged)
        self.assertAlmostEqual(ba.capacity_bits, 1.0 - ic_mod.BlahutArimotoCapacity.binary_entropy(0.11), places=4)

        # 2. Polar Codes
        polar_16 = ic_mod.PolarCodeEngine(n_stages=4, info_bits_k=8, base_bhattacharyya=0.25)
        msg_true = (1, 0, 1, 1, 0, 1, 0, 1)
        cw = polar_16.encode(msg_true)
        llrs = [4.0 if b == 0 else -4.0 for b in cw]
        msg_dec, _ = polar_16.decode_sc(llrs)
        self.assertEqual(msg_dec, msg_true)

        # 3. LDPC BP Decoder
        h_matrix = [
            [1, 0, 1, 0, 1, 0, 1],
            [0, 1, 1, 0, 0, 1, 1],
            [0, 0, 0, 1, 1, 1, 1],
        ]
        ldpc = ic_mod.LDPCDecoder(h_matrix)
        x_true = (1, 1, 0, 1, 0, 0, 1)
        rx_llrs = [3.5 if b == 0 else -3.5 for b in x_true]
        rx_llrs[2] = -1.2
        ldpc_res = ldpc.decode(rx_llrs, max_iter=30)
        self.assertTrue(ldpc_res.syndrome_zero)
        self.assertEqual(ldpc_res.decoded_codeword, x_true)

    def test_other_fields_monographs(self):
        oth_path = ROOT / "03-beyond-tda" / "other-fields" / "other_fields_algorithms.py"
        if not oth_path.exists():
            self.skipTest("other_fields_algorithms.py missing")
        oth_mod = _load_mod("mod_other_fields", oth_path)

        oth_mod.test_spectral_graph_theory()
        oth_mod.test_online_convex_optimization()
        oth_mod.test_lattice_lll_and_cvp()
        oth_mod.test_tropical_geometry()
        oth_mod.test_differential_privacy()
        oth_mod.test_conformal_prediction()
        oth_mod.test_restless_bandits()
        oth_mod.test_maxent_irl()
        oth_mod.test_persistent_homology_and_audit_u24_1()

    def test_randomized_nla(self):
        rnla_path = ROOT / "03-beyond-tda" / "branches" / "15-randomized-numerical-linear-algebra" / "randomized_linear_algebra.py"
        if not rnla_path.exists():
            self.skipTest("randomized_linear_algebra.py missing")
        rnla = _load_mod("mod_randomized_nla", rnla_path)

        # 1. Johnson-Lindenstrauss embedding distance preservation
        jl = rnla.JohnsonLindenstrauss(input_dim=80, target_dim=40, seed=42)
        u = [1.0 if i < 10 else 0.0 for i in range(80)]
        v = [0.0 if i < 10 else 1.0 for i in range(80)]
        preserved, orig_d, proj_d = jl.verify_distance_preservation(u, v, epsilon=0.5)
        self.assertTrue(preserved)
        self.assertAlmostEqual(orig_d, 80.0)

        # 2. CountSketch linear sketching
        cs = rnla.CountSketch(input_dim=64, sketch_size=16, seed=123)
        x = [float(i % 5) for i in range(64)]
        sk = cs.sketch_vector(x)
        self.assertEqual(len(sk), 16)
        # Verify sketch linearity: S(2x) == 2 * S(x)
        x2 = [2.0 * v for v in x]
        sk2 = cs.sketch_vector(x2)
        for a, b in zip(sk, sk2):
            self.assertAlmostEqual(2.0 * a, b)

        # 3. Subsampled Randomized Hadamard Transform (SRHT)
        srht = rnla.SubsampledRandomizedHadamardTransform(input_dim=32, target_dim=8, seed=999)
        tx = srht.transform(x[:32])
        self.assertEqual(len(tx), 8)

        # 4. Randomized SVD low-rank matrix approximation
        m, n = 15, 12
        A = [[sum(float(i + r) * float(j - r) for r in range(2)) for j in range(n)] for i in range(m)]
        rsvd = rnla.RandomizedSVD(target_rank=2, oversampling=4, power_iterations=2, seed=42)
        U, Sigma, V_T = rsvd.decompose(A)
        self.assertEqual(len(U), m)
        self.assertEqual(len(Sigma), 2)
        self.assertEqual(len(V_T), 2)
        # Check reconstruction relative error
        err = rsvd.reconstruction_relative_error(A)
        self.assertLess(err, 1e-4)

    def test_worst_case_optimal_joins(self):
        wcoj_path = ROOT / "03-beyond-tda" / "branches" / "16-database-theory-and-worst-case-optimal-joins" / "worst_case_optimal_joins.py"
        if not wcoj_path.exists():
            self.skipTest("worst_case_optimal_joins.py missing")
        wcoj = _load_mod("mod_wcoj", wcoj_path)

        # 1. LinearKeyIter binary seek
        trie_node = wcoj.TrieNode()
        for val in [2, 5, 8, 12, 19]:
            trie_node.insert([val])
        it = wcoj.LinearKeyIter(trie_node)
        self.assertEqual(it.key(), 2)
        it.seek(7)
        self.assertEqual(it.key(), 8)
        it.seek(20)
        self.assertTrue(it.at_end())

        # 2. Leapfrog Triejoin Triangle Query
        edges_R = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5)]
        edges_S = [(2, 3), (3, 1), (3, 4), (4, 5)]
        edges_T = [(1, 3), (1, 2), (2, 4)]
        rel_R = wcoj.RelationTrie("R", ["A", "B"], edges_R)
        rel_S = wcoj.RelationTrie("S", ["B", "C"], edges_S)
        rel_T = wcoj.RelationTrie("T", ["A", "C"], edges_T)

        engine = wcoj.LeapfrogTrieJoin(["A", "B", "C"], [rel_R, rel_S, rel_T])
        triangles = engine.execute_join()
        self.assertTrue(any(t["A"] == 1 and t["B"] == 2 and t["C"] == 3 for t in triangles))

        # 3. AGM Bound calculation via Fractional Edge Cover LP
        query_rels = [
            ("R", ["A", "B"], len(edges_R)),
            ("S", ["B", "C"], len(edges_S)),
            ("T", ["A", "C"], len(edges_T)),
        ]
        agm_val, weights = wcoj.compute_agm_bound(["A", "B", "C"], query_rels)
        self.assertGreaterEqual(agm_val, len(triangles))
        self.assertAlmostEqual(weights["R"], 0.5, places=2)
        self.assertAlmostEqual(weights["S"], 0.5, places=2)
        self.assertAlmostEqual(weights["T"], 0.5, places=2)

    def test_robotics_motion_planning(self):
        rmp_path = ROOT / "03-beyond-tda" / "branches" / "17-algorithmic-robotics-and-motion-planning" / "robotics_motion_planning.py"
        if not rmp_path.exists():
            self.skipTest("robotics_motion_planning.py missing")
        rmp = _load_mod("mod_rmp", rmp_path)

        # 1. Collision detection geometry
        cspace = rmp.ConfigurationSpace2D(bounds=(0.0, 0.0, 100.0, 100.0))
        cspace.add_circle(cx=50.0, cy=50.0, radius=10.0)
        cspace.add_box(x_min=20.0, y_min=20.0, x_max=30.0, y_max=30.0)

        self.assertFalse(cspace.is_collision_free_point(50.0, 50.0))
        self.assertTrue(cspace.is_collision_free_point(10.0, 10.0))
        self.assertFalse(cspace.is_collision_free_segment((40.0, 50.0), (60.0, 50.0)))
        self.assertTrue(cspace.is_collision_free_segment((0.0, 0.0), (10.0, 10.0)))

        # 2. RRT Planner
        start = (5.0, 5.0)
        goal = (90.0, 90.0)
        rrt = rmp.RRTPlanner(cspace, step_size=6.0, goal_bias=0.1, seed=42)
        path = rrt.plan(start, goal, max_iterations=1500)
        self.assertIsNotNone(path)
        self.assertEqual(path[0], start)
        self.assertEqual(path[-1], goal)
        for i in range(len(path) - 1):
            self.assertTrue(cspace.is_collision_free_segment(path[i], path[i + 1]))

        # 3. RRT* Planner
        rrt_star = rmp.RRTStarPlanner(cspace, step_size=6.0, goal_bias=0.1, gamma_rrt=35.0, seed=42)
        path_star = rrt_star.plan(start, goal, max_iterations=1500)
        self.assertIsNotNone(path_star)
        self.assertEqual(path_star[0], start)
        self.assertEqual(path_star[-1], goal)

    def test_computational_genomics(self):
        cg_path = ROOT / "03-beyond-tda" / "branches" / "18-computational-biology-and-genomics" / "computational_biology.py"
        if not cg_path.exists():
            self.skipTest("computational_biology.py missing")
        cg = _load_mod("mod_genomics", cg_path)

        # 1. De Bruijn Graph & Eulerian path sequence assembly
        dna = "TAATGCCATGGGATGTT"
        k = 4
        kmers = [dna[i : i + k] for i in range(len(dna) - k + 1)]
        dbg = cg.DeBruijnGraph.from_reads(kmers, k=k)
        assembled = dbg.reconstruct_sequence()
        self.assertEqual(len(assembled), len(dna))
        asm_kmers = [assembled[i : i + k] for i in range(len(assembled) - k + 1)]
        self.assertEqual(collections.Counter(asm_kmers), collections.Counter(kmers))

        # 2. Burrows-Wheeler Transform & Exact Inversion
        text = "BANANA"
        bwt = cg.burrows_wheeler_transform(text)
        inverted = cg.inverse_bwt(bwt)
        self.assertEqual(inverted, text)

        # 3. FM-Index backward search
        ref = "ACGTACGTTAGCTAACGT"
        fm = cg.FMIndex(ref)
        self.assertEqual(fm.count("ACGT"), 3)
        self.assertEqual(fm.count("TAGCTA"), 1)
        self.assertEqual(fm.count("ZZZZ"), 0)
        locs = fm.locate("ACGT")
        self.assertEqual(sorted(locs), [0, 4, 14])

    def test_submodular_optimization(self):
        sub_path = ROOT / "03-beyond-tda" / "branches" / "19-operations-research-and-combinatorial-optimization" / "combinatorial_optimization.py"
        if not sub_path.exists():
            self.skipTest("combinatorial_optimization.py missing")
        sub_mod = _load_mod("mod_submodular", sub_path)

        # 1. Submodularity verification on Set Coverage
        sets = [{0, 1, 2}, {1, 3, 5}, {2, 4, 6}, {0, 3, 6}, {4, 5, 7}]
        cov = sub_mod.SetCoverageFunction(sets)
        self.assertTrue(cov.verify_submodularity())

        # 2. Lovász Extension
        x = [0.9, 0.6, 0.3, 0.0, 0.0]
        val, grad = sub_mod.lovasz_extension(cov, x)
        self.assertGreater(val, 0.0)
        self.assertEqual(len(grad), 5)

        # 3. Greedy vs Lazy Greedy equivalence
        k = 3
        sol_std, val_std = sub_mod.greedy_submodular_maximization(cov, k=k)
        sol_lazy, val_lazy, evals = sub_mod.lazy_greedy_submodular_maximization(cov, k=k)
        self.assertEqual(sol_std, sol_lazy)
        self.assertEqual(val_std, val_lazy)
        self.assertLessEqual(evals, 5 * k)


class TestPracticalProjects(unittest.TestCase):
    def test_stream_telemetry(self):
        st_path = ROOT / "workspace" / "projects" / "01-stream-telemetry" / "stream_telemetry.py"
        if not st_path.exists():
            self.skipTest("stream_telemetry.py missing")
        st_mod = _load_mod("mod_stream_telemetry", st_path)

        # 1. HyperLogLog cardinality
        hll = st_mod.HyperLogLog(p=12)
        true_set = set()
        rng = random.Random(42)
        for _ in range(5000):
            ip = f"192.168.{rng.randint(0, 50)}.{rng.randint(0, 255)}"
            true_set.add(ip)
            hll.add(ip)
        est = hll.estimate()
        rel_err = abs(est - len(true_set)) / len(true_set)
        self.assertLess(rel_err, 0.05)

        # 2. Count-Min sketch no underestimate
        cms = st_mod.CountMinSketch(epsilon=0.01, delta=0.01)
        freq = collections.Counter()
        rng = random.Random(1337)
        for _ in range(1000):
            item = f"key_{rng.randint(1, 30)}"
            freq[item] += 1
            cms.add(item, 1)
        for item, cnt in freq.items():
            self.assertGreaterEqual(cms.estimate(item), cnt)

        # 3. Top-K heavy hitters
        cms_top = st_mod.CountMinSketch(epsilon=0.005, delta=0.01)
        topk = st_mod.TopKHeavyHitters(k=3, sketch=cms_top)
        for _ in range(500):
            topk.add("heavy_1")
        for _ in range(300):
            topk.add("heavy_2")
        for _ in range(150):
            topk.add("heavy_3")
        for i in range(50):
            topk.add(f"noise_{i}")
        result = topk.get_top_k()
        keys = [k for k, _ in result]
        self.assertIn("heavy_1", keys)
        self.assertIn("heavy_2", keys)
        self.assertIn("heavy_3", keys)

    def test_dispatch_pacing(self):
        dp_path = ROOT / "workspace" / "projects" / "02-dispatch-pacing" / "dispatch_pacing.py"
        if not dp_path.exists():
            self.skipTest("dispatch_pacing.py missing")
        dp_mod = _load_mod("mod_dispatch_pacing", dp_path)

        # 1. BipartiteMinCostMatcher
        cost_matrix = [
            [10.0, 5.0, 8.0],
            [9.0, 8.0, 1.0],
            [4.0, 12.0, 7.0]
        ]
        matcher = dp_mod.BipartiteMinCostMatcher(cost_matrix)
        total_cost, pairs = matcher.solve()
        self.assertAlmostEqual(total_cost, 10.0)
        self.assertEqual(len(pairs), 3)

        # 2. DualBudgetPacer
        campaigns = {
            "fleet_alpha": dp_mod.FleetCampaign(campaign_id="fleet_alpha", total_budget=100.0, spent_budget=0.0)
        }
        pacer = dp_mod.DualBudgetPacer(campaigns)
        m0 = pacer.get_pacing_multiplier("fleet_alpha")
        self.assertAlmostEqual(m0, 1.0 - 1.0 / 2.718281828, places=2)
        pacer.record_spend("fleet_alpha", 100.0)
        m1 = pacer.get_pacing_multiplier("fleet_alpha")
        self.assertAlmostEqual(m1, 0.0, places=4)

    def test_distributed_consensus_engine(self):
        rft_path = ROOT / "workspace" / "projects" / "03-distributed-consensus" / "consensus_engine.py"
        if not rft_path.exists():
            self.skipTest("consensus_engine.py missing")
        rft_mod = _load_mod("mod_consensus_engine", rft_path)

        random.seed(42)
        cluster = rft_mod.RaftConsensusCluster(num_nodes=5, drop_rate=0.0)
        leader_id = cluster.run_until_leader(max_ticks=80)
        self.assertIsNotNone(leader_id)

        # Commit consensus and state replication
        ok1 = cluster.execute_transaction("SET", "cluster_name", "alpha")
        self.assertTrue(ok1)
        cluster.run_ticks(30)
        for node in cluster.nodes:
            self.assertEqual(node.kv_store.get("cluster_name"), "alpha")

        # Partition healing: 3 vs 2 partition
        cluster.network.set_partition([{0, 1, 2}, {3, 4}])
        cluster.run_ticks(60)
        cluster.execute_transaction("SET", "majority_key", "v_majority")
        cluster.run_ticks(40)
        for nid in [0, 1, 2]:
            self.assertEqual(cluster.nodes[nid].kv_store.get("majority_key"), "v_majority")
        for nid in [3, 4]:
            self.assertNotIn("majority_key", cluster.nodes[nid].kv_store)

        cluster.network.heal()
        cluster.run_ticks(80)
        for node in cluster.nodes:
            self.assertEqual(node.kv_store.get("majority_key"), "v_majority")
        self.assertTrue(cluster.verify_safety_invariants())

    def test_smt_decision_engine(self):
        smt_path = ROOT / "workspace" / "projects" / "04-smt-solver" / "smt_engine.py"
        if not smt_path.exists():
            self.skipTest("smt_engine.py missing")
        smt_mod = _load_mod("mod_smt_engine", smt_path)

        # 1. DPLL(T) CDCL SAT coupled with rational Simplex (Satisfiable formula)
        smt = smt_mod.DPLLTSmtSolver()
        smt.add_linear_constraint(1, {"x": 1}, "<=", 1)
        smt.add_linear_constraint(2, {"y": 1}, ">=", 3)
        smt.add_linear_constraint(3, {"x": 1, "y": 1}, "<=", 2)
        smt.add_linear_constraint(4, {"x": 1}, ">=", 0)
        smt.add_linear_constraint(5, {"y": 1}, ">=", 0)

        smt.add_clause([1, 2])
        smt.add_clause([3])
        smt.add_clause([4])
        smt.add_clause([5])

        is_sat, model, _ = smt.solve()
        self.assertTrue(is_sat)
        self.assertIsNotNone(model)
        x, y = model["x"], model["y"]
        self.assertLessEqual(x + y, smt_mod.Fraction(2))
        self.assertGreaterEqual(x, smt_mod.Fraction(0))
        self.assertGreaterEqual(y, smt_mod.Fraction(0))
        self.assertTrue(x <= smt_mod.Fraction(1) or y >= smt_mod.Fraction(3))

        # 2. Infeasible formula refuted via theory lemmas
        smt_unsat = smt_mod.DPLLTSmtSolver()
        smt_unsat.add_linear_constraint(1, {"x": 1}, ">=", 2)
        smt_unsat.add_linear_constraint(2, {"y": 1}, ">=", 3)
        smt_unsat.add_linear_constraint(3, {"x": 1, "y": 1}, "<=", 1)
        smt_unsat.add_linear_constraint(4, {"x": 1}, ">=", 0)
        smt_unsat.add_linear_constraint(5, {"y": 1}, ">=", 0)

        smt_unsat.add_clause([1, 2])
        smt_unsat.add_clause([3])
        smt_unsat.add_clause([4])
        smt_unsat.add_clause([5])

        is_sat_u, _, _ = smt_unsat.solve()
        self.assertFalse(is_sat_u)

    def test_spectral_graph_partitioner(self):
        sg_path = ROOT / "workspace" / "projects" / "05-spectral-graph-partitioner" / "spectral_partitioner.py"
        if not sg_path.exists():
            self.skipTest("spectral_partitioner.py missing")
        sg_mod = _load_mod("mod_spectral_part", sg_path)

        # 1. Exact Jacobi eigensolver verification
        sym_mat = [
            [4.0, 1.0, -1.0],
            [1.0, 3.0, 0.0],
            [-1.0, 0.0, 2.0],
        ]
        evals, evecs = sg_mod.jacobi_eigensolver(sym_mat)
        self.assertLess(evals[0], evals[1])
        self.assertLess(evals[1], evals[2])

        # 2. Cheeger sweep cut on barbell graph
        edges_barbell = [
            (0, 1), (0, 2), (1, 2), (2, 3),
            (3, 4), (3, 5), (4, 5)
        ]
        g_barbell = sg_mod.WeightedGraph.from_edges(6, edges_barbell)
        c_res = sg_mod.cheeger_sweep_cut(g_barbell)
        self.assertTrue(c_res.cheeger_certified)
        self.assertLess(c_res.conductance, 0.5)

        # 3. Goemans-Williamson SDP Max-Cut on C5 (ratio >= 0.878)
        g_c5 = sg_mod.WeightedGraph.from_edges(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)])
        gw_res = sg_mod.goemans_williamson_max_cut(g_c5, num_trials=30)
        self.assertEqual(gw_res.cut_weight, 4.0)
        self.assertGreaterEqual(gw_res.approximation_ratio, 0.87856)

    def test_quantum_stabilizer_decoder(self):
        qec_path = ROOT / "workspace" / "projects" / "06-quantum-error-correction" / "stabilizer_decoder.py"
        if not qec_path.exists():
            self.skipTest("stabilizer_decoder.py missing")
        qec_mod = _load_mod("mod_stabilizer_qec", qec_path)

        # 1. Steane [[7,1,3]] code 100% error correction
        steane = qec_mod.steane_7_1_3_code()
        err = qec_mod.PauliOperator.single_qubit(7, 2, "X")
        correction, residual, success = steane.correct_error(err)
        self.assertTrue(success)
        self.assertTrue(steane.is_logical_identity(residual))

        # 2. Shor [[9,1,3]] code error correction
        shor = qec_mod.shor_9_1_3_code()
        err_shor = qec_mod.PauliOperator.single_qubit(9, 5, "Z")
        _, res_shor, ok_shor = shor.correct_error(err_shor)
        self.assertTrue(ok_shor)
        self.assertTrue(shor.is_logical_identity(res_shor))

        # 3. Toric Code Lattice and homology logical commutation
        toric = qec_mod.ToricCodeLattice(size=3)
        err_toric = qec_mod.PauliOperator.single_qubit(toric.num_qubits, 0, "X")
        p_def, s_def = toric.extract_syndromes(err_toric)
        self.assertEqual(len(p_def), 2)

        # 4. Decoders: MWPM and Union-Find Peeling
        decoder = qec_mod.ToricMinimumWeightDecoder(toric)
        _, res_toric, success_toric = decoder.correct_error(err_toric)
        self.assertTrue(success_toric)
        self.assertTrue(toric.is_logical_identity(res_toric))

        uf_dec = qec_mod.UnionFindPeelingDecoder(toric)
        _, res_uf, ok_uf = uf_dec.correct_error(err_toric)
        self.assertTrue(ok_uf)
        self.assertTrue(toric.is_logical_identity(res_uf))

    def test_randnla_sketch_engine(self):
        rnla_path = ROOT / "workspace" / "projects" / "07-randnla-sketch-engine" / "project.py"
        if not rnla_path.exists():
            self.skipTest("07-randnla-sketch-engine/project.py missing")
        rnla_mod = _load_mod("mod_project_07_randnla", rnla_path)

        # 1. Count-Sketch inner product estimation
        u = [float((i % 7) - 3) * 0.5 for i in range(120)]
        v = [float(((i * 3) % 5) - 2) * 0.4 for i in range(120)]
        exact_dot = rnla_mod.dot(u, v)
        estimates = [
            rnla_mod.CountSketchEmbedder(120, 48, seed=s).estimate_inner_product(u, v)
            for s in range(1, 121)
        ]
        mean_est = sum(estimates) / len(estimates)
        self.assertLess(abs(mean_est - exact_dot), 1.5)

        # 2. Fast Walsh-Hadamard Transform Parseval norm preservation
        x = [math.sin(0.3 * i + 0.1) for i in range(64)]
        norm_sq_x = rnla_mod.dot(x, x)
        y = rnla_mod.SRHTEmbedder.fwht_inplace(x[:])
        norm_sq_y = rnla_mod.dot(y, y)
        self.assertAlmostEqual(norm_sq_y, 64.0 * norm_sq_x, places=9)

        # 3. Sketched OLS residual bound
        A, b, _ = rnla_mod._generate_overdetermined_ols_instance(m=600, d=8, noise_std=0.05, seed=11)
        exact_ols = rnla_mod.solve_exact_ols_qr(A, b)
        cs_ols = rnla_mod.solve_sketched_ols(A, b, sketch_dim=140, method="countsketch", seed=42)
        self.assertLessEqual(cs_ols.residual_norm, 1.15 * exact_ols.residual_norm)

        # 4. Randomized SVD Eckart-Young bound
        spiked = rnla_mod._generate_spiked_matrix(m=48, n=32, rank=4, tail_decay=0.35, seed=23)
        exact_spec, exact_frob = rnla_mod.eckart_young_errors(spiked, 4)
        rsvd = rnla_mod.randomized_svd(spiked, target_rank=4, oversampling=6, power_iterations=2, seed=7)
        self.assertLessEqual(rsvd.spectral_error(spiked), 1.02 * exact_spec + 1e-9)

    def test_wcoj_triangle_query_engine(self):
        wcoj_path = ROOT / "workspace" / "projects" / "08-wcoj-triangle-query-engine" / "project.py"
        if not wcoj_path.exists():
            self.skipTest("08-wcoj-triangle-query-engine/project.py missing")
        wcoj_mod = _load_mod("mod_project_08_wcoj", wcoj_path)

        # 1. Directed K4 triangle query: 24 triangles, 0 intermediates in WCOJ
        k4_edges = [(u, v) for u in range(4) for v in range(4) if u != v]
        w_res, w_m = wcoj_mod.triangle_query_wcoj(k4_edges, k4_edges, k4_edges)
        b_res, _ = wcoj_mod.triangle_query_binary_hash(k4_edges, k4_edges, k4_edges)
        self.assertEqual(len(w_res), 24)
        self.assertEqual(set(w_res), set(b_res))
        self.assertEqual(w_m.intermediate_tuples_materialized, 0)

        # 2. Adversarial star graph zero-intermediate guarantee vs binary join blowup
        star_edges = wcoj_mod.build_adversarial_star_graph(num_leaves=80)
        w_star, wm_star = wcoj_mod.triangle_query_wcoj(star_edges, star_edges, star_edges)
        b_star, bm_star = wcoj_mod.triangle_query_binary_hash(star_edges, star_edges, star_edges)
        self.assertEqual(w_star, [])
        self.assertEqual(wm_star.intermediate_tuples_materialized, 0)
        self.assertGreaterEqual(bm_star.intermediate_tuples_materialized, 80 * 80)

        # 3. AGM fractional edge cover LP bound calculation
        agm, cover = wcoj_mod.compute_agm_bound(
            ["A", "B", "C"],
            [("R", ["A", "B"], 100), ("S", ["B", "C"], 400), ("T", ["A", "C"], 900)],
        )
        self.assertAlmostEqual(agm, 6000.0, places=4)
        self.assertAlmostEqual(cover["R"], 0.5, places=4)
        self.assertAlmostEqual(cover["S"], 0.5, places=4)
        self.assertAlmostEqual(cover["T"], 0.5, places=4)

class TestStage04ResearchFrontier(unittest.TestCase):
    def test_frontier_paper_replications(self):
        rep_path = ROOT / "04-research-frontier" / "frontier_replications.py"
        if not rep_path.exists():
            self.skipTest("frontier_replications.py missing")
        rep_mod = _load_mod("mod_frontier_rep", rep_path)

        # 1. Hao Huang (2019) Sensitivity theorem matrix identity A_n^2 == n I
        ok, max_deg, bound = rep_mod.verify_huang_matrix_identity(3)
        self.assertTrue(ok)
        self.assertGreaterEqual(max_deg, bound - 1e-9)

        # 2. Cook-Mertz (STOC 2024) Catalytic Tree Evaluation
        cat_machine = rep_mod.CatalyticRegisterMachine(modulus=101, initial_catalytic_tape=[17, 83, 42, 99, 12, 65, 77, 31, 54])
        leaves = {4: 7, 5: 13, 6: 5, 7: 19}
        ops = {1: "*", 2: "+", 3: "*"}
        expected_root = ((leaves[4] + leaves[5]) * (leaves[6] * leaves[7])) % 101
        rep_mod.catalytic_tree_eval_node(cat_machine, 1, 3, leaves, ops, out_reg=0, work_reg_base=1, sign=1)
        computed_delta = (cat_machine.tape[0] - 17) % 101
        self.assertEqual(computed_delta, expected_root)
        cat_machine.add_scaled(0, expected_root, -1)
        self.assertTrue(cat_machine.is_catalytically_restored())

        # 3. Bender et al. (FOCS 2024) Elastic Hashing non-reordering
        elastic = rep_mod.ElasticHashTable(min_capacity=64)
        for i in range(40):
            elastic.insert(f"k_{i}", i * 11)
        for i in range(40):
            self.assertEqual(elastic.search(f"k_{i}"), i * 11)
        self.assertLess(elastic.total_insertion_probes / 40.0, 5.0)

        # 4. Duan et al. (STOC 2025) Block-frontier SSSP
        adj = {0: [(1, 2.0), (2, 5.0)], 1: [(2, 1.0), (3, 4.0)], 2: [(3, 2.0)], 3: []}
        dists = rep_mod.block_frontier_sssp(4, adj, source=0)
        self.assertAlmostEqual(dists[3], 5.0)

        # 5. Ryan Williams fast SYM o AND evaluation
        masks = [0b001, 0b010, 0b100]
        sym_fn = lambda c: 1 if c >= 2 else 0
        res = rep_mod.fast_sym_and_multipoint_eval(3, masks, sym_fn)
        self.assertEqual(res[0b011], 1)
        self.assertEqual(res[0b001], 0)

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
        self.assertGreaterEqual(slides_count, 61)

    def test_all_study_path_resources_exist(self):
        import json
        sp_path = ROOT / "data" / "study-path.json"
        if not sp_path.exists():
            self.skipTest("data/study-path.json missing")
        sp = json.loads(sp_path.read_text(encoding="utf-8"))
        for node in sp.get("nodes", []):
            for k, v in node.get("resources", {}).items():
                if isinstance(v, list):
                    for item in v:
                        p = item.get("path") if isinstance(item, dict) else item
                        if p:
                            self.assertTrue((ROOT / p).exists(), f"Node {node['id']} resource {k} missing: {p}")
                elif isinstance(v, str) and v:
                    self.assertTrue((ROOT / v).exists(), f"Node {node['id']} resource {k} missing: {v}")

class TestUniversalExerciseVerification(unittest.TestCase):
    def test_all_exercise_solution_blocks_pass(self):
        script_path = ROOT / "scripts" / "verify_all_exercises.py"
        if not script_path.exists():
            self.skipTest("scripts/verify_all_exercises.py missing")
        sys.path.insert(0, str(script_path.parent))
        import verify_all_exercises as vae

        res = vae.run_verification(stages=["00", "01", "02", "03"], verbose=False)
        self.assertTrue(res["all_passed"], f"Universal exercise failures: {res['errors']}")
        self.assertGreaterEqual(res["total_blocks"], 317)
        self.assertEqual(res["failed_blocks"], 0)
        self.assertEqual(res["placeholder_errors"], 0)

if __name__ == "__main__":
    unittest.main()
