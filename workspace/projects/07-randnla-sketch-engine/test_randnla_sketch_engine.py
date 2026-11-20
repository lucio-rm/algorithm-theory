#!/usr/bin/env python3
"""
test_randnla_sketch_engine.py: Unit tests for Capstone Project 07 (RandNLA Sketching Engine).
"""

import importlib.util
import math
import pathlib
import sys
import unittest

_MODULE_PATH = pathlib.Path(__file__).resolve().parent / "project.py"
_SPEC = importlib.util.spec_from_file_location("project_07_randnla", _MODULE_PATH)
if _SPEC is None or _SPEC.loader is None:
    raise ImportError(f"Cannot load spec from {_MODULE_PATH}")
p07 = importlib.util.module_from_spec(_SPEC)
sys.modules["project_07_randnla"] = p07
_SPEC.loader.exec_module(p07)


class TestProject07RandNLA(unittest.TestCase):
    """Verification tests for Capstone Project 07 (RandNLA Sketching Engine)."""

    def test_countsketch_unbiased_inner_product_and_sparse_coo(self) -> None:
        """Verify Count-Sketch expectation unbiasedness and sparse COO representation equivalence."""
        u = [float((i % 7) - 3) * 0.5 for i in range(120)]
        v = [float(((i * 3) % 5) - 2) * 0.4 for i in range(120)]
        exact = p07.dot(u, v)

        estimates = [
            p07.CountSketchEmbedder(120, 48, seed=s).estimate_inner_product(u, v)
            for s in range(1, 121)
        ]
        mean_est = sum(estimates) / len(estimates)
        self.assertLess(abs(mean_est - exact), 1.5)

        dense = [[0.0] * 5 for _ in range(60)]
        entries = [(0, 1, 2.5), (12, 4, -1.25), (37, 0, 3.0), (59, 3, -0.75)]
        for r, c, val in entries:
            dense[r][c] = val

        cs = p07.CountSketchEmbedder(60, 16, seed=99)
        from_dense = cs.sketch_matrix(dense)
        from_coo = cs.sketch_sparse_coo(5, entries)
        for i in range(16):
            for j in range(5):
                self.assertAlmostEqual(from_dense[i][j], from_coo[i][j], places=12)

    def test_srht_fwht_parseval_and_padding(self) -> None:
        """Verify Fast Walsh-Hadamard Parseval isometry and non-power-of-two zero padding."""
        x = [math.sin(0.3 * i + 0.1) for i in range(64)]
        norm_sq_x = p07.dot(x, x)
        y = p07.SRHTEmbedder.fwht_inplace(x[:])
        norm_sq_y = p07.dot(y, y)
        self.assertAlmostEqual(norm_sq_y, 64.0 * norm_sq_x, places=9)

        # Non-power-of-two length (m=300 -> padded_m=512)
        srht = p07.SRHTEmbedder(num_rows=300, sketch_dim=140, seed=17)
        self.assertEqual(srht.padded_m, 512)
        vec = [math.cos(0.11 * i) for i in range(300)]
        exact_norm = p07.vec_norm(vec)
        sketched_norm = p07.vec_norm(srht.sketch_vector(vec))
        self.assertGreater(sketched_norm, 0.70 * exact_norm)
        self.assertLess(sketched_norm, 1.30 * exact_norm)

    def test_sketched_ols_and_preconditioned_cg_accuracy(self) -> None:
        """Verify sketch-and-solve residual bounds and preconditioned CG machine precision convergence."""
        A, b, _ = p07._generate_overdetermined_ols_instance(m=600, d=8, noise_std=0.05, seed=11)
        exact = p07.solve_exact_ols_qr(A, b)
        cs_ols = p07.solve_sketched_ols(A, b, sketch_dim=140, method="countsketch", seed=42)
        srht_ols = p07.solve_sketched_ols(A, b, sketch_dim=140, method="srht", seed=42)

        self.assertGreaterEqual(cs_ols.residual_norm, exact.residual_norm - 1e-10)
        self.assertLessEqual(cs_ols.residual_norm, 1.15 * exact.residual_norm)
        self.assertGreaterEqual(srht_ols.residual_norm, exact.residual_norm - 1e-10)
        self.assertLessEqual(srht_ols.residual_norm, 1.15 * exact.residual_norm)

        for method in ("srht", "countsketch"):
            prec = p07.solve_sketch_and_precondition_ols(
                A, b, sketch_dim=140, method=method, tol=1e-10, max_iter=60, seed=42
            )
            self.assertAlmostEqual(prec.residual_norm, exact.residual_norm, places=8)
            max_coeff_diff = max(
                abs(a - c) for a, c in zip(prec.coefficients, exact.coefficients)
            )
            self.assertLess(max_coeff_diff, 1e-7)

    def test_randomized_svd_eckart_young_and_orthonormality(self) -> None:
        """Verify factor orthonormality, Eckart-Young bounds, and power iteration monotonicity."""
        A = p07._generate_spiked_matrix(m=48, n=32, rank=4, tail_decay=0.35, seed=23)
        exact_spec, exact_frob = p07.eckart_young_errors(A, 4)

        rsvd_q0 = p07.randomized_svd(A, target_rank=4, oversampling=6, power_iterations=0, seed=7)
        rsvd_q2 = p07.randomized_svd(A, target_rank=4, oversampling=6, power_iterations=2, seed=7)

        # Verify orthonormal factors U^T U = I_4 and V_T V_T^T = I_4
        utu = p07.matmul(p07.transpose(rsvd_q2.U), rsvd_q2.U)
        vvt = p07.matmul(rsvd_q2.V_T, p07.transpose(rsvd_q2.V_T))
        for i in range(4):
            for j in range(4):
                target = 1.0 if i == j else 0.0
                self.assertAlmostEqual(utu[i][j], target, places=8)
                self.assertAlmostEqual(vvt[i][j], target, places=8)

        spec_q2 = rsvd_q2.spectral_error(A)
        frob_q2 = rsvd_q2.frobenius_error(A)
        self.assertLessEqual(spec_q2, 1.02 * exact_spec + 1e-9)
        self.assertLessEqual(frob_q2, 1.02 * exact_frob + 1e-9)
        self.assertLessEqual(spec_q2, rsvd_q0.spectral_error(A) + 1e-9)

    def test_empty_and_invalid_inputs_raise_value_error(self) -> None:
        """Verify empty matrices, mismatched RHS lengths, and invalid target ranks raise ValueError."""
        with self.assertRaises(ValueError):
            p07.solve_exact_ols_qr([], [])
        with self.assertRaises(ValueError):
            p07.solve_exact_ols_qr([[1.0, 2.0], [3.0, 4.0]], [1.0])
        with self.assertRaises(ValueError):
            p07.solve_sketched_ols([], [], sketch_dim=4)
        with self.assertRaises(ValueError):
            p07.solve_sketched_ols([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]], [1.0, 2.0, 3.0], sketch_dim=1)
        with self.assertRaises(ValueError):
            p07.solve_sketch_and_precondition_ols([], [], sketch_dim=4)
        with self.assertRaises(ValueError):
            p07.solve_sketch_and_precondition_ols(
                [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]], [1.0, 2.0, 3.0], sketch_dim=1
            )
        with self.assertRaises(ValueError):
            p07.randomized_svd([], target_rank=2)
        with self.assertRaises(ValueError):
            p07.randomized_svd([[1.0, 2.0], [3.0, 4.0]], target_rank=0)
        with self.assertRaises(ValueError):
            p07.randomized_svd([[1.0, 2.0], [3.0, 4.0]], target_rank=1, oversampling=-1)

    def test_rank_deficient_and_zero_matrix_svd(self) -> None:
        """Verify all-zero and rank-deficient matrices produce orthonormal U and V_T without NaNs."""
        zero_mat = p07.zeros(12, 8)
        res_zero = p07.randomized_svd(zero_mat, target_rank=4, oversampling=2, power_iterations=1, seed=5)
        for s in res_zero.Sigma:
            self.assertAlmostEqual(s, 0.0, places=12)

        utu_z = p07.matmul(p07.transpose(res_zero.U), res_zero.U)
        vvt_z = p07.matmul(res_zero.V_T, p07.transpose(res_zero.V_T))
        for i in range(4):
            for j in range(4):
                target = 1.0 if i == j else 0.0
                self.assertAlmostEqual(utu_z[i][j], target, places=8)
                self.assertAlmostEqual(vvt_z[i][j], target, places=8)

        # Rank-2 axis-aligned matrix requested with target_rank=4
        rank2_mat = p07.zeros(16, 10)
        for i in range(16):
            rank2_mat[i][0] = float(i + 1)
            rank2_mat[i][1] = float((i % 5) - 2)
        res_r2 = p07.randomized_svd(rank2_mat, target_rank=4, oversampling=4, power_iterations=2, seed=19)
        self.assertAlmostEqual(res_r2.frobenius_error(rank2_mat), 0.0, places=8)
        utu_r2 = p07.matmul(p07.transpose(res_r2.U), res_r2.U)
        vvt_r2 = p07.matmul(res_r2.V_T, p07.transpose(res_r2.V_T))
        for i in range(4):
            for j in range(4):
                target = 1.0 if i == j else 0.0
                self.assertAlmostEqual(utu_r2[i][j], target, places=8)
                self.assertAlmostEqual(vvt_r2[i][j], target, places=8)


if __name__ == "__main__":
    unittest.main()
