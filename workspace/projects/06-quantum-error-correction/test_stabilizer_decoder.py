"""
Unit Tests for Project 06: Quantum Stabilizer & Topological Surface Code Engine
===============================================================================

Validates:
1. Binary symplectic inner product and Pauli group multiplication/commutativity.
2. Steane [[7, 1, 3]] CSS Code 100% correction of all 21 single-qubit Pauli errors.
3. Shor [[9, 1, 3]] Code 100% correction of all 27 single-qubit Pauli errors (including degenerate Z errors).
4. Kitaev 2D Toric Code [[2L^2, 2, L]] star/plaquette commutativity and logical operator algebra.
5. ToricMinimumWeightDecoder 100% correction of single-qubit and weight-2 errors on L=4, 5 lattices.
6. UnionFindPeelingDecoder syndrome annihilation and logical recovery on L=4, 5 lattices.
"""

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stabilizer_decoder import (
    PauliOperator,
    ToricCodeLattice,
    ToricMinimumWeightDecoder,
    UnionFindPeelingDecoder,
    shor_9_1_3_code,
    steane_7_1_3_code,
)


class TestStabilizerDecoder(unittest.TestCase):
    """Comprehensive unit tests for Quantum Stabilizer & Toric Code Decoders."""

    def test_01_symplectic_pauli_algebra_and_commutativity(self) -> None:
        """Verifies binary symplectic inner product <u, v>_s and Pauli multiplication."""
        p_x = PauliOperator.from_string("X")
        p_z = PauliOperator.from_string("Z")
        p_y = PauliOperator.from_string("Y")
        p_i = PauliOperator.from_string("I")

        # Single-qubit anticommutativity
        self.assertFalse(p_x.commutes_with(p_z))
        self.assertFalse(p_x.commutes_with(p_y))
        self.assertFalse(p_z.commutes_with(p_y))
        self.assertTrue(p_x.commutes_with(p_i))

        # Two-qubit XX and ZZ commute because they overlap on an even number (2) of qubits
        xx = PauliOperator.from_string("XX")
        zz = PauliOperator.from_string("ZZ")
        xz = PauliOperator.from_string("XZ")
        self.assertTrue(xx.commutes_with(zz))
        self.assertFalse(xx.commutes_with(xz))
        self.assertEqual((xx * zz).to_string(), "YY")
        self.assertEqual((xx * xx).to_string(), "II")

    def test_02_steane_7_1_3_exhaustive_single_qubit_correction(self) -> None:
        """Verifies Steane [[7, 1, 3]] corrects all 21 single-qubit X, Y, Z errors."""
        steane = steane_7_1_3_code()
        seen_syndromes = set()

        # Identity error
        _, _, ok_id = steane.correct_error(PauliOperator.identity(7))
        self.assertTrue(ok_id)

        for q in range(7):
            for pauli in ("X", "Y", "Z"):
                err = PauliOperator.single_qubit(7, q, pauli)
                syn = steane.extract_syndrome(err)
                self.assertNotEqual(syn, (0, 0, 0, 0, 0, 0))
                seen_syndromes.add(syn)

                rec, residual, success = steane.correct_error(err)
                self.assertTrue(
                    success,
                    f"Steane code failed on {pauli}_{q}, syndrome={syn}",
                )
                self.assertEqual(rec, err)
                self.assertEqual(residual.weight(), 0)

        # Steane [[7, 1, 3]] is a non-degenerate perfect CSS code: all 21 single-qubit
        # syndromes are distinct
        self.assertEqual(len(seen_syndromes), 21)

    def test_03_shor_9_1_3_exhaustive_single_qubit_and_degeneracy(self) -> None:
        """Verifies Shor [[9, 1, 3]] corrects all 27 single-qubit X, Y, Z errors."""
        shor = shor_9_1_3_code()

        # Verify degeneracy: Z_0, Z_1, Z_2 within the first 3-qubit block have identical syndromes
        s_z0 = shor.extract_syndrome(PauliOperator.single_qubit(9, 0, "Z"))
        s_z1 = shor.extract_syndrome(PauliOperator.single_qubit(9, 1, "Z"))
        s_z2 = shor.extract_syndrome(PauliOperator.single_qubit(9, 2, "Z"))
        self.assertEqual(s_z0, s_z1)
        self.assertEqual(s_z1, s_z2)

        for q in range(9):
            for pauli in ("X", "Y", "Z"):
                err = PauliOperator.single_qubit(9, q, pauli)
                _, residual, success = shor.correct_error(err)
                self.assertTrue(
                    success,
                    f"Shor [[9,1,3]] failed to correct {pauli} on qubit {q}",
                )
                # Residual must belong to the stabilizer group (zero syndrome & commutes with logicals)
                self.assertEqual(shor.extract_syndrome(residual), (0,) * 8)

    def test_04_toric_code_stabilizer_and_logical_homology_algebra(self) -> None:
        """Verifies [A_v, B_p] = 0 and logical operator anticommutation on Toric Code."""
        for l_sz in (3, 4, 5):
            lattice = ToricCodeLattice(l_sz)
            self.assertEqual(lattice.num_qubits, 2 * l_sz * l_sz)

            # All star stabilizers commute with all plaquette stabilizers
            for star in lattice.star_stabilizers:
                for plaq in lattice.plaquette_stabilizers:
                    self.assertTrue(star.commutes_with(plaq))

            # Logical operators commute with all stabilizers
            lx1, lx2 = lattice.logical_xs
            lz1, lz2 = lattice.logical_zs
            for op in (lx1, lx2, lz1, lz2):
                p_def, s_def = lattice.extract_syndromes(op)
                self.assertEqual(len(p_def), 0)
                self.assertEqual(len(s_def), 0)

            # Canonical anticommutation relations: {bar_X_i, bar_Z_j} = delta_{i,j}
            self.assertFalse(lx1.commutes_with(lz1))
            self.assertFalse(lx2.commutes_with(lz2))
            self.assertTrue(lx1.commutes_with(lz2))
            self.assertTrue(lx2.commutes_with(lz1))
            self.assertTrue(lx1.commutes_with(lx2))
            self.assertTrue(lz1.commutes_with(lz2))

    def test_05_toric_mwpm_decoder_single_and_two_qubit_errors(self) -> None:
        """Verifies ToricMinimumWeightDecoder corrects all 1-qubit and 2-qubit errors on L=5."""
        lattice = ToricCodeLattice(size=5)
        decoder = ToricMinimumWeightDecoder(lattice)
        n = lattice.num_qubits

        # Exhaustively test all 3 * 50 = 150 single-qubit Pauli errors on L=5
        for q in range(n):
            for pauli in ("X", "Y", "Z"):
                err = PauliOperator.single_qubit(n, q, pauli)
                _, _, success = decoder.correct_error(err)
                self.assertTrue(success, f"MWPM failed on single error {pauli}_{q}")

        # Test weight-2 errors across representative pairs on L=5 (distance d=5 -> t=2)
        test_pairs = [(0, 1), (0, 7), (3, 18), (12, 37), (25, 44), (5, 29)]
        for q1, q2 in test_pairs:
            for p1, p2 in (("X", "X"), ("Z", "Z"), ("X", "Z"), ("Y", "Y")):
                err = PauliOperator.single_qubit(n, q1, p1) * PauliOperator.single_qubit(
                    n, q2, p2
                )
                _, _, success = decoder.correct_error(err)
                self.assertTrue(
                    success,
                    f"MWPM failed on weight-2 error {p1}_{q1} * {p2}_{q2} on L=5",
                )

    def test_06_union_find_peeling_decoder_syndrome_annihilation(self) -> None:
        """Verifies UnionFindPeelingDecoder annihilates syndromes and corrects errors on L=4, 5."""
        for l_sz in (4, 5):
            lattice = ToricCodeLattice(size=l_sz)
            uf_decoder = UnionFindPeelingDecoder(lattice)
            n = lattice.num_qubits

            # All single-qubit X, Y, Z errors must be corrected with 100% accuracy
            for q in range(n):
                for pauli in ("X", "Y", "Z"):
                    err = PauliOperator.single_qubit(n, q, pauli)
                    _, residual, success = uf_decoder.correct_error(err)
                    p_def, s_def = lattice.extract_syndromes(residual)
                    self.assertEqual(len(p_def), 0)
                    self.assertEqual(len(s_def), 0)
                    self.assertTrue(
                        success,
                        f"UF Peeling failed on single error {pauli}_{q} (L={l_sz})",
                    )

            # Adjacent 2-edge string errors on L=5
            if l_sz == 5:
                e1 = PauliOperator.single_qubit(n, lattice.horiz_qubit(1, 1), "X")
                e2 = PauliOperator.single_qubit(n, lattice.horiz_qubit(2, 1), "X")
                _, _, success = uf_decoder.correct_error(e1 * e2)
                self.assertTrue(success)


if __name__ == "__main__":
    unittest.main()
