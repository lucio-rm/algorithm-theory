r"""
Quantum Stabilizer Code Syndrome Decoding & Topological Surface Code Engine
===========================================================================

Pure Python 3 standard-library implementation of:
1. Binary Symplectic Pauli Operator & Stabilizer Tableau Engine (`PauliOperator`, `StabilizerCode`)
2. Steane [[7, 1, 3]] CSS Code & Shor [[9, 1, 3]] Nine-Qubit Code Syndrome Decoders
3. Kitaev 2D Toric / Surface Code Lattice (`ToricCodeLattice`, [[2L^2, 2, L]])
4. Minimum-Weight Perfect Matching Decoder (`ToricMinimumWeightDecoder`)
5. Delfosse-Nickerson Union-Find Peeling Decoder (`UnionFindPeelingDecoder`)

Zero external dependencies. Compliant with AGENTS.md Rules 3, 4, 6, 9, 10.
"""

from __future__ import annotations

import collections
import dataclasses
import random
from typing import Dict, List, Optional, Sequence, Set, Tuple


@dataclasses.dataclass(frozen=True)
class PauliOperator:
    """
    Represents an n-qubit Pauli operator in the binary symplectic formalism
    (x | z) in F_2^{2n} modulo global phase {+1, -1, +i, -i}:
      - I <-> (x_q = 0, z_q = 0)
      - X <-> (x_q = 1, z_q = 0)
      - Z <-> (x_q = 0, z_q = 1)
      - Y <-> (x_q = 1, z_q = 1)
    """

    x_bits: Tuple[int, ...]
    z_bits: Tuple[int, ...]

    def __post_init__(self) -> None:
        if len(self.x_bits) != len(self.z_bits):
            raise ValueError("x_bits and z_bits must have identical length n.")
        if any(b not in (0, 1) for b in self.x_bits) or any(
            b not in (0, 1) for b in self.z_bits
        ):
            raise ValueError("Symplectic bits must be in {0, 1}.")

    @property
    def num_qubits(self) -> int:
        """Number of physical qubits n."""
        return len(self.x_bits)

    @classmethod
    def identity(cls, num_qubits: int) -> "PauliOperator":
        """Returns the n-qubit identity operator I^{\\otimes n}."""
        zeros = tuple(0 for _ in range(num_qubits))
        return cls(x_bits=zeros, z_bits=zeros)

    @classmethod
    def single_qubit(cls, num_qubits: int, qubit: int, pauli: str) -> "PauliOperator":
        """Constructs an n-qubit operator with `pauli` in {'I','X','Y','Z'} on `qubit`."""
        if not (0 <= qubit < num_qubits):
            raise ValueError(f"Qubit index {qubit} out of range [0, {num_qubits}).")
        x = [0] * num_qubits
        z = [0] * num_qubits
        p = pauli.upper()
        if p == "X":
            x[qubit] = 1
        elif p == "Z":
            z[qubit] = 1
        elif p == "Y":
            x[qubit] = 1
            z[qubit] = 1
        elif p != "I":
            raise ValueError(f"Invalid Pauli character: {pauli}")
        return cls(x_bits=tuple(x), z_bits=tuple(z))

    @classmethod
    def from_string(cls, pauli_str: str) -> "PauliOperator":
        """Constructs a PauliOperator from a string such as 'XZIY'."""
        x: List[int] = []
        z: List[int] = []
        for ch in pauli_str.strip().upper():
            if ch == "I":
                x.append(0)
                z.append(0)
            elif ch == "X":
                x.append(1)
                z.append(0)
            elif ch == "Z":
                x.append(0)
                z.append(1)
            elif ch == "Y":
                x.append(1)
                z.append(1)
            else:
                raise ValueError(f"Invalid Pauli symbol '{ch}' in '{pauli_str}'.")
        return cls(x_bits=tuple(x), z_bits=tuple(z))

    def to_string(self) -> str:
        """Converts the binary symplectic vector back into a Pauli string over {I,X,Y,Z}."""
        chars: List[str] = []
        for xb, zb in zip(self.x_bits, self.z_bits):
            if xb == 0 and zb == 0:
                chars.append("I")
            elif xb == 1 and zb == 0:
                chars.append("X")
            elif xb == 0 and zb == 1:
                chars.append("Z")
            else:
                chars.append("Y")
        return "".join(chars)

    def weight(self) -> int:
        """Returns the Hamming weight (number of non-identity tensor factors)."""
        return sum(1 for xb, zb in zip(self.x_bits, self.z_bits) if (xb or zb))

    def symplectic_vector(self) -> Tuple[int, ...]:
        """Returns the 2n-element binary row vector (x | z) in F_2^{2n}."""
        return self.x_bits + self.z_bits

    def symplectic_inner_product(self, other: "PauliOperator") -> int:
        """
        Computes the binary symplectic inner product:
            <u, v>_s = (u_x . v_z + u_z . v_x) mod 2.
        Equals 0 iff u and v commute, and 1 iff u and v anticommute.
        """
        if self.num_qubits != other.num_qubits:
            raise ValueError("Qubit count mismatch in symplectic inner product.")
        dot = sum(
            (ux * vz + uz * vx)
            for ux, uz, vx, vz in zip(
                self.x_bits, self.z_bits, other.x_bits, other.z_bits
            )
        )
        return dot & 1

    def commutes_with(self, other: "PauliOperator") -> bool:
        """Returns True iff self and other commute (<self, other>_s == 0)."""
        return self.symplectic_inner_product(other) == 0

    def multiply(self, other: "PauliOperator") -> "PauliOperator":
        """Multiplies two n-qubit Pauli operators modulo global phase (XOR in F_2^{2n})."""
        if self.num_qubits != other.num_qubits:
            raise ValueError("Qubit count mismatch in Pauli multiplication.")
        return PauliOperator(
            x_bits=tuple(a ^ b for a, b in zip(self.x_bits, other.x_bits)),
            z_bits=tuple(a ^ b for a, b in zip(self.z_bits, other.z_bits)),
        )

    def __mul__(self, other: "PauliOperator") -> "PauliOperator":
        return self.multiply(other)


class StabilizerCode:
    """
    Represents an [[n, k, d]] Quantum Stabilizer Code over the n-qubit Pauli group.

    Enforces:
    1. All stabilizer generators g_1, ..., g_{n-k} pairwise commute.
    2. Logical operators bar_X_l, bar_Z_l commute with all stabilizer generators
       and satisfy {bar_X_l, bar_Z_l} = 0.
    """

    def __init__(
        self,
        num_qubits: int,
        stabilizers: Sequence[PauliOperator],
        logical_xs: Sequence[PauliOperator],
        logical_zs: Sequence[PauliOperator],
        distance: int = 3,
        name: str = "StabilizerCode",
    ) -> None:
        self.num_qubits = num_qubits
        self.stabilizers = list(stabilizers)
        self.logical_xs = list(logical_xs)
        self.logical_zs = list(logical_zs)
        self.distance = distance
        self.name = name
        self._syndrome_table: Optional[Dict[Tuple[int, ...], PauliOperator]] = None

        self._validate_tableau()

    def _validate_tableau(self) -> None:
        """Verifies symplectic commutativity invariants of stabilizers and logicals."""
        m = len(self.stabilizers)
        for i in range(m):
            if self.stabilizers[i].num_qubits != self.num_qubits:
                raise ValueError(f"Stabilizer {i} has wrong qubit count.")
            for j in range(i + 1, m):
                if not self.stabilizers[i].commutes_with(self.stabilizers[j]):
                    raise ValueError(
                        f"Stabilizers {i} and {j} anticommute; stabilizer group must be abelian."
                    )

        if len(self.logical_xs) != len(self.logical_zs):
            raise ValueError("Number of logical X and logical Z operators must match.")

        for l_idx, (lx, lz) in enumerate(zip(self.logical_xs, self.logical_zs)):
            for s_idx, g in enumerate(self.stabilizers):
                if not lx.commutes_with(g):
                    raise ValueError(f"Logical X_{l_idx} anticommutes with stabilizer {s_idx}.")
                if not lz.commutes_with(g):
                    raise ValueError(f"Logical Z_{l_idx} anticommutes with stabilizer {s_idx}.")
            if lx.commutes_with(lz):
                raise ValueError(
                    f"Logical X_{l_idx} and Z_{l_idx} commute; they must anticommute."
                )

    def extract_syndrome(self, error: PauliOperator) -> Tuple[int, ...]:
        """
        Computes the binary syndrome s = H_symp * Omega * e^T mod 2 in F_2^{n-k},
        where s_i = <g_i, error>_s.
        """
        return tuple(g.symplectic_inner_product(error) for g in self.stabilizers)

    def build_syndrome_lookup_table(
        self, max_weight: int = 1
    ) -> Dict[Tuple[int, ...], PauliOperator]:
        """
        Builds a minimum-weight syndrome lookup table for errors of weight <= max_weight.
        """
        n = self.num_qubits
        table: Dict[Tuple[int, ...], PauliOperator] = {}

        # Weight 0 (identity)
        ident = PauliOperator.identity(n)
        table[self.extract_syndrome(ident)] = ident

        # Weight 1 errors
        if max_weight >= 1:
            for q in range(n):
                for p in ("X", "Z", "Y"):
                    op = PauliOperator.single_qubit(n, q, p)
                    syn = self.extract_syndrome(op)
                    if syn not in table:
                        table[syn] = op

        # Weight 2 errors (optional for higher-distance or concatenated codes)
        if max_weight >= 2:
            for q1 in range(n):
                for q2 in range(q1 + 1, n):
                    for p1 in ("X", "Z", "Y"):
                        op1 = PauliOperator.single_qubit(n, q1, p1)
                        for p2 in ("X", "Z", "Y"):
                            op2 = PauliOperator.single_qubit(n, q2, p2)
                            op = op1 * op2
                            syn = self.extract_syndrome(op)
                            if syn not in table:
                                table[syn] = op

        self._syndrome_table = table
        return table

    def decode_syndrome(self, syndrome: Tuple[int, ...]) -> PauliOperator:
        """Returns the minimum-weight recovery operator R for the given syndrome."""
        if self._syndrome_table is None:
            self.build_syndrome_lookup_table(max_weight=1)
        assert self._syndrome_table is not None
        return self._syndrome_table.get(
            syndrome, PauliOperator.identity(self.num_qubits)
        )

    def is_logical_identity(self, residual: PauliOperator) -> bool:
        """
        Checks whether a residual operator C = R * E acts trivially on the codespace:
        C must have zero syndrome (commute with all stabilizers) AND commute with all
        logical operators bar_X_l, bar_Z_l (meaning C is in the stabilizer group S).
        """
        if any(b != 0 for b in self.extract_syndrome(residual)):
            return False
        for lx, lz in zip(self.logical_xs, self.logical_zs):
            if not residual.commutes_with(lx) or not residual.commutes_with(lz):
                return False
        return True

    def correct_error(
        self, error: PauliOperator
    ) -> Tuple[PauliOperator, PauliOperator, bool]:
        """
        Performs full syndrome extraction, lookup decoding, and verification.

        Returns:
            (recovery, residual, success) where residual = recovery * error and
            success is True iff residual is in the stabilizer group S.
        """
        syndrome = self.extract_syndrome(error)
        recovery = self.decode_syndrome(syndrome)
        residual = recovery * error
        success = self.is_logical_identity(residual)
        return recovery, residual, success


def steane_7_1_3_code() -> StabilizerCode:
    """
    Constructs the Steane [[7, 1, 3]] CSS Code from the classical [7, 4, 3]
    Hamming code parity-check matrix.
    """
    stabilizers = [
        # 3 X-type generators
        PauliOperator.from_string("XIXIXIX"),
        PauliOperator.from_string("IXXIIXX"),
        PauliOperator.from_string("IIIXXXX"),
        # 3 Z-type generators
        PauliOperator.from_string("ZIZIZIZ"),
        PauliOperator.from_string("IZZIIZZ"),
        PauliOperator.from_string("IIIZZZZ"),
    ]
    logical_x = [PauliOperator.from_string("XXXXXXX")]
    logical_z = [PauliOperator.from_string("ZZZZZZZ")]
    code = StabilizerCode(
        num_qubits=7,
        stabilizers=stabilizers,
        logical_xs=logical_x,
        logical_zs=logical_z,
        distance=3,
        name="Steane [[7, 1, 3]] CSS Code",
    )
    code.build_syndrome_lookup_table(max_weight=1)
    return code


def shor_9_1_3_code() -> StabilizerCode:
    """
    Constructs the Shor [[9, 1, 3]] Nine-Qubit Concatenated Stabilizer Code.
    """
    stabilizers = [
        # 6 Z-type bit-flip checks within the three 3-qubit blocks
        PauliOperator.from_string("ZZIIIIIII"),
        PauliOperator.from_string("IZZIIIIII"),
        PauliOperator.from_string("IIIZZIIII"),
        PauliOperator.from_string("IIIIZZIII"),
        PauliOperator.from_string("IIIIIIZZI"),
        PauliOperator.from_string("IIIIIIIZZ"),
        # 2 X-type phase-flip checks across the three 3-qubit blocks
        PauliOperator.from_string("XXXXXXIII"),
        PauliOperator.from_string("IIIXXXXXX"),
    ]
    logical_x = [PauliOperator.from_string("XXXXXXXXX")]
    logical_z = [PauliOperator.from_string("ZZZZZZZZZ")]
    code = StabilizerCode(
        num_qubits=9,
        stabilizers=stabilizers,
        logical_xs=logical_x,
        logical_zs=logical_z,
        distance=3,
        name="Shor [[9, 1, 3]] Code",
    )
    code.build_syndrome_lookup_table(max_weight=1)
    return code


class ToricCodeLattice:
    """
    Kitaev 2D Toric Code [[2L^2, 2, L]] on an L x L periodic square lattice Z_L x Z_L.

    Qubit Layout:
      - Horizontal edges (r, c): qubit index r * L + c          in [0, L^2 - 1]
      - Vertical edges   (r, c): qubit index L^2 + r * L + c    in [L^2, 2L^2 - 1]

    Stabilizers:
      - Star (vertex) operators A_{r,c} = prod_{e ni (r,c)} X_e  (detect Z errors)
      - Plaquette (face) operators B_{r,c} = prod_{e in d(r,c)} Z_e (detect X errors)

    Logical Operators:
      - bar_Z_1: Z along horizontal cycle r = 0
      - bar_X_1: X along dual vertical cycle cutting horizontal edges at c = 0
      - bar_Z_2: Z along vertical cycle c = 0
      - bar_X_2: X along dual horizontal cycle cutting vertical edges at r = 0
    """

    def __init__(self, size: int) -> None:
        if size < 2:
            raise ValueError("Toric code lattice size L must be at least 2.")
        self.size = size
        self.num_qubits = 2 * size * size

        self.star_stabilizers: List[PauliOperator] = []
        self.plaquette_stabilizers: List[PauliOperator] = []
        self._build_stabilizers()

        self.logical_xs, self.logical_zs = self._build_logical_operators()

    def horiz_qubit(self, r: int, c: int) -> int:
        """Returns qubit index for horizontal edge at (r mod L, c mod L)."""
        l_sz = self.size
        return (r % l_sz) * l_sz + (c % l_sz)

    def vert_qubit(self, r: int, c: int) -> int:
        """Returns qubit index for vertical edge at (r mod L, c mod L)."""
        l_sz = self.size
        return l_sz * l_sz + (r % l_sz) * l_sz + (c % l_sz)

    def star_qubits(self, r: int, c: int) -> Tuple[int, int, int, int]:
        """Returns the 4 edge qubits incident to vertex (r, c)."""
        return (
            self.horiz_qubit(r, c),
            self.horiz_qubit(r, c - 1),
            self.vert_qubit(r, c),
            self.vert_qubit(r - 1, c),
        )

    def plaquette_qubits(self, r: int, c: int) -> Tuple[int, int, int, int]:
        """Returns the 4 boundary edge qubits of face (r, c)."""
        return (
            self.horiz_qubit(r, c),
            self.horiz_qubit(r + 1, c),
            self.vert_qubit(r, c),
            self.vert_qubit(r, c + 1),
        )

    def _build_stabilizers(self) -> None:
        l_sz = self.size
        n = self.num_qubits
        for r in range(l_sz):
            for c in range(l_sz):
                x_vec = [0] * n
                for q in self.star_qubits(r, c):
                    x_vec[q] = 1
                self.star_stabilizers.append(
                    PauliOperator(x_bits=tuple(x_vec), z_bits=tuple([0] * n))
                )

                z_vec = [0] * n
                for q in self.plaquette_qubits(r, c):
                    z_vec[q] = 1
                self.plaquette_stabilizers.append(
                    PauliOperator(x_bits=tuple([0] * n), z_bits=tuple(z_vec))
                )

    def _build_logical_operators(
        self,
    ) -> Tuple[List[PauliOperator], List[PauliOperator]]:
        l_sz = self.size
        n = self.num_qubits

        # Logical Z_1: horizontal cycle at row r = 0
        z1 = [0] * n
        # Logical X_1: dual vertical cycle cutting horizontal edges at col c = 0
        x1 = [0] * n
        # Logical Z_2: vertical cycle at col c = 0
        z2 = [0] * n
        # Logical X_2: dual horizontal cycle cutting vertical edges at row r = 0
        x2 = [0] * n

        for i in range(l_sz):
            z1[self.horiz_qubit(0, i)] = 1
            x1[self.horiz_qubit(i, 0)] = 1
            z2[self.vert_qubit(i, 0)] = 1
            x2[self.vert_qubit(0, i)] = 1

        zeros = tuple([0] * n)
        logical_xs = [
            PauliOperator(x_bits=tuple(x1), z_bits=zeros),
            PauliOperator(x_bits=tuple(x2), z_bits=zeros),
        ]
        logical_zs = [
            PauliOperator(x_bits=zeros, z_bits=tuple(z1)),
            PauliOperator(x_bits=zeros, z_bits=tuple(z2)),
        ]
        return logical_xs, logical_zs

    def extract_syndromes(
        self, error: PauliOperator
    ) -> Tuple[List[Tuple[int, int]], List[Tuple[int, int]]]:
        """
        Extracts topological syndrome defect coordinates:
          - plaquette_defects: list of (r, c) faces where B_{r,c} anticommutes with `error`
            (caused by X-component of `error`).
          - star_defects: list of (r, c) vertices where A_{r,c} anticommutes with `error`
            (caused by Z-component of `error`).
        """
        l_sz = self.size
        plaquette_defects: List[Tuple[int, int]] = []
        star_defects: List[Tuple[int, int]] = []

        for r in range(l_sz):
            for c in range(l_sz):
                idx = r * l_sz + c
                if not self.plaquette_stabilizers[idx].commutes_with(error):
                    plaquette_defects.append((r, c))
                if not self.star_stabilizers[idx].commutes_with(error):
                    star_defects.append((r, c))

        return plaquette_defects, star_defects

    def toroidal_distance(
        self, u: Tuple[int, int], v: Tuple[int, int]
    ) -> int:
        """Computes toroidal L_1 Manhattan distance on Z_L x Z_L."""
        l_sz = self.size
        dr = abs(u[0] - v[0])
        dc = abs(u[1] - v[1])
        return min(dr, l_sz - dr) + min(dc, l_sz - dc)

    def shortest_plaquette_chain_qubits(
        self, u: Tuple[int, int], v: Tuple[int, int]
    ) -> List[int]:
        """
        Returns the list of primal data-qubit indices along a shortest toroidal
        dual path connecting plaquette u = (r1, c1) to plaquette v = (r2, c2).
        Applying X on these qubits flips the plaquette syndrome at u and v.
        """
        l_sz = self.size
        r1, c1 = u
        r2, c2 = v
        qubits: List[int] = []

        # Move vertically from r1 to r2 across horizontal edges
        dr_fwd = (r2 - r1) % l_sz
        dr_bwd = (r1 - r2) % l_sz
        curr_r = r1
        if dr_fwd <= dr_bwd:
            for _ in range(dr_fwd):
                curr_r = (curr_r + 1) % l_sz
                qubits.append(self.horiz_qubit(curr_r, c1))
        else:
            for _ in range(dr_bwd):
                qubits.append(self.horiz_qubit(curr_r, c1))
                curr_r = (curr_r - 1) % l_sz

        # Move horizontally from c1 to c2 across vertical edges
        dc_fwd = (c2 - c1) % l_sz
        dc_bwd = (c1 - c2) % l_sz
        curr_c = c1
        if dc_fwd <= dc_bwd:
            for _ in range(dc_fwd):
                curr_c = (curr_c + 1) % l_sz
                qubits.append(self.vert_qubit(r2, curr_c))
        else:
            for _ in range(dc_bwd):
                qubits.append(self.vert_qubit(r2, curr_c))
                curr_c = (curr_c - 1) % l_sz

        return qubits

    def shortest_star_chain_qubits(
        self, u: Tuple[int, int], v: Tuple[int, int]
    ) -> List[int]:
        """
        Returns the list of primal data-qubit indices along a shortest toroidal
        path connecting vertex u = (r1, c1) to vertex v = (r2, c2).
        Applying Z on these qubits flips the star syndrome at u and v.
        """
        l_sz = self.size
        r1, c1 = u
        r2, c2 = v
        qubits: List[int] = []

        # Move vertically from r1 to r2 along vertical edges
        dr_fwd = (r2 - r1) % l_sz
        dr_bwd = (r1 - r2) % l_sz
        curr_r = r1
        if dr_fwd <= dr_bwd:
            for _ in range(dr_fwd):
                qubits.append(self.vert_qubit(curr_r, c1))
                curr_r = (curr_r + 1) % l_sz
        else:
            for _ in range(dr_bwd):
                curr_r = (curr_r - 1) % l_sz
                qubits.append(self.vert_qubit(curr_r, c1))

        # Move horizontally from c1 to c2 along horizontal edges
        dc_fwd = (c2 - c1) % l_sz
        dc_bwd = (c1 - c2) % l_sz
        curr_c = c1
        if dc_fwd <= dc_bwd:
            for _ in range(dc_fwd):
                qubits.append(self.horiz_qubit(r2, curr_c))
                curr_c = (curr_c + 1) % l_sz
        else:
            for _ in range(dc_bwd):
                curr_c = (curr_c - 1) % l_sz
                qubits.append(self.horiz_qubit(r2, curr_c))

        return qubits

    def is_logical_identity(self, residual: PauliOperator) -> bool:
        """
        Verifies whether `residual = recovery * error` acts trivially on both
        encoded logical qubits (zero syndrome and trivial homology class).
        """
        p_def, s_def = self.extract_syndromes(residual)
        if p_def or s_def:
            return False
        for lx, lz in zip(self.logical_xs, self.logical_zs):
            if not residual.commutes_with(lx) or not residual.commutes_with(lz):
                return False
        return True


class ToricMinimumWeightDecoder:
    """
    Minimum-Weight Perfect Matching (MWPM) Topological Syndrome Decoder
    for the 2D Toric Code [[2L^2, 2, L]].

    Pairs syndrome defects (anyons) on Z_L x Z_L to minimize total toroidal
    Manhattan weight using exact bitmask dynamic programming (for <= 14 defects)
    with greedy closest-pair fallback for larger defect counts.
    """

    def __init__(self, lattice: ToricCodeLattice) -> None:
        self.lattice = lattice

    def _minimum_weight_matching(
        self, defects: Sequence[Tuple[int, int]]
    ) -> List[Tuple[Tuple[int, int], Tuple[int, int]]]:
        m = len(defects)
        if m == 0:
            return []
        if m % 2 != 0:
            raise ValueError("Toric code syndrome defects must occur in even parity.")

        # Precompute pairwise toroidal distances
        dist = [
            [self.lattice.toroidal_distance(defects[i], defects[j]) for j in range(m)]
            for i in range(m)
        ]

        if m <= 14:
            memo: Dict[int, Tuple[int, List[Tuple[int, int]]]] = {0: (0, [])}

            def solve(mask: int) -> Tuple[int, List[Tuple[int, int]]]:
                if mask in memo:
                    return memo[mask]
                # Find lowest set bit i
                lowbit = mask & -mask
                i = lowbit.bit_length() - 1
                rem_after_i = mask ^ (1 << i)

                best_cost = 10**9
                best_pairs: List[Tuple[int, int]] = []
                for j in range(i + 1, m):
                    if (rem_after_i >> j) & 1:
                        sub_cost, sub_pairs = solve(rem_after_i ^ (1 << j))
                        total = dist[i][j] + sub_cost
                        if total < best_cost:
                            best_cost = total
                            best_pairs = [(i, j)] + sub_pairs

                memo[mask] = (best_cost, best_pairs)
                return best_cost, best_pairs

            _, index_pairs = solve((1 << m) - 1)
            return [(defects[i], defects[j]) for i, j in index_pairs]

        # Greedy closest-pair fallback when m > 14
        all_edges = [
            (dist[i][j], i, j) for i in range(m) for j in range(i + 1, m)
        ]
        all_edges.sort()
        used = [False] * m
        pairs: List[Tuple[Tuple[int, int], Tuple[int, int]]] = []
        for _, i, j in all_edges:
            if not used[i] and not used[j]:
                used[i] = True
                used[j] = True
                pairs.append((defects[i], defects[j]))
        return pairs

    def decode(self, error: PauliOperator) -> PauliOperator:
        """
        Extracts plaquette and star syndromes from `error`, computes minimum-weight
        defect pairings, and returns the recovery PauliOperator.
        """
        plaquette_defects, star_defects = self.lattice.extract_syndromes(error)
        n = self.lattice.num_qubits
        x_rec = [0] * n
        z_rec = [0] * n

        # Match plaquette defects -> apply X along dual shortest paths
        for u, v in self._minimum_weight_matching(plaquette_defects):
            for q in self.lattice.shortest_plaquette_chain_qubits(u, v):
                x_rec[q] ^= 1

        # Match star defects -> apply Z along primal shortest paths
        for u, v in self._minimum_weight_matching(star_defects):
            for q in self.lattice.shortest_star_chain_qubits(u, v):
                z_rec[q] ^= 1

        return PauliOperator(x_bits=tuple(x_rec), z_bits=tuple(z_rec))

    def correct_error(
        self, error: PauliOperator
    ) -> Tuple[PauliOperator, PauliOperator, bool]:
        """Decodes `error` and returns (recovery, residual, logical_success)."""
        recovery = self.decode(error)
        residual = recovery * error
        success = self.lattice.is_logical_identity(residual)
        return recovery, residual, success


class UnionFindPeelingDecoder:
    """
    Delfosse-Nickerson (2021) Almost-Linear Time Union-Find Peeling Decoder
    for the 2D Toric Code [[2L^2, 2, L]].

    Operates in two phases independently on the primal (Z-error / star-syndrome)
    and dual (X-error / plaquette-syndrome) lattices:
      1. Syndrome Validation (Cluster Growth): Grow odd-parity syndrome clusters
         along lattice edges using Disjoint-Set Union-Find until every cluster
         contains an even number of defects.
      2. Peeling Decoder: Construct a spanning forest of the grown clusters and
         peel leaf edges bottom-up in O(n) time to reconstruct the Pauli recovery.
    """

    def __init__(self, lattice: ToricCodeLattice) -> None:
        self.lattice = lattice
        self._star_adj = self._build_star_graph()
        self._plaq_adj = self._build_plaquette_graph()

    def _build_star_graph(self) -> List[List[Tuple[int, int]]]:
        """Builds primal graph: L^2 vertices connected by 2L^2 qubit edges."""
        l_sz = self.lattice.size
        num_v = l_sz * l_sz
        adj: List[List[Tuple[int, int]]] = [[] for _ in range(num_v)]
        for r in range(l_sz):
            for c in range(l_sz):
                u = r * l_sz + c
                # Horizontal edge (r, c) connects vertex (r, c) to (r, (c+1)%L)
                v_right = r * l_sz + ((c + 1) % l_sz)
                q_h = self.lattice.horiz_qubit(r, c)
                adj[u].append((v_right, q_h))
                adj[v_right].append((u, q_h))

                # Vertical edge (r, c) connects vertex (r, c) to ((r+1)%L, c)
                v_down = ((r + 1) % l_sz) * l_sz + c
                q_v = self.lattice.vert_qubit(r, c)
                adj[u].append((v_down, q_v))
                adj[v_down].append((u, q_v))
        return adj

    def _build_plaquette_graph(self) -> List[List[Tuple[int, int]]]:
        """Builds dual graph: L^2 faces connected by 2L^2 dual qubit edges."""
        l_sz = self.lattice.size
        num_f = l_sz * l_sz
        adj: List[List[Tuple[int, int]]] = [[] for _ in range(num_f)]
        for r in range(l_sz):
            for c in range(l_sz):
                u = r * l_sz + c
                # Horizontal edge (r+1, c) separates face (r, c) and ((r+1)%L, c)
                f_down = ((r + 1) % l_sz) * l_sz + c
                q_h = self.lattice.horiz_qubit(r + 1, c)
                adj[u].append((f_down, q_h))
                adj[f_down].append((u, q_h))

                # Vertical edge (r, c+1) separates face (r, c) and (r, (c+1)%L)
                f_right = r * l_sz + ((c + 1) % l_sz)
                q_v = self.lattice.vert_qubit(r, c + 1)
                adj[u].append((f_right, q_v))
                adj[f_right].append((u, q_v))
        return adj

    def _peel_graph(
        self,
        adj: List[List[Tuple[int, int]]],
        defect_nodes: Sequence[int],
    ) -> List[int]:
        """
        Runs Union-Find cluster growth + spanning-tree leaf peeling on `adj`
        to annihilate `defect_nodes`. Returns list of flipped qubit indices.
        """
        if not defect_nodes:
            return []
        num_nodes = len(adj)
        syndrome = [0] * num_nodes
        for u in defect_nodes:
            syndrome[u] = 1

        parent = list(range(num_nodes))
        rank = [0] * num_nodes
        parity = syndrome[:]

        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        def union(i: int, j: int) -> bool:
            ri, rj = find(i), find(j)
            if ri == rj:
                return False
            if rank[ri] < rank[rj]:
                ri, rj = rj, ri
            parent[rj] = ri
            parity[ri] ^= parity[rj]
            if rank[ri] == rank[rj]:
                rank[ri] += 1
            return True

        # Phase 1: Grow odd-parity clusters via half-edge steps
        erasure_edges: Set[Tuple[int, int, int]] = set()
        edge_growth: Dict[int, int] = {}
        boundary: Dict[int, List[Tuple[int, int, int]]] = {
            u: [(u, v, q) for v, q in adj[u]] for u in range(num_nodes)
        }

        while any(parity[find(u)] == 1 for u in defect_nodes):
            odd_roots = {find(u) for u in defect_nodes if parity[find(u)] == 1}
            newly_grown: List[Tuple[int, int, int]] = []
            for root in odd_roots:
                next_boundary: List[Tuple[int, int, int]] = []
                for u, v, q in boundary[root]:
                    if find(u) == find(v):
                        continue
                    edge_growth[q] = edge_growth.get(q, 0) + 1
                    if edge_growth[q] >= 2:
                        newly_grown.append((u, v, q))
                    else:
                        next_boundary.append((u, v, q))
                boundary[root] = next_boundary

            # If only single half-steps occurred, promote them to full edges
            if not newly_grown:
                for root in odd_roots:
                    for u, v, q in boundary[root]:
                        if find(u) != find(v):
                            newly_grown.append((u, v, q))

            for u, v, q in newly_grown:
                canon = (min(u, v), max(u, v), q)
                erasure_edges.add(canon)
                ru, rv = find(u), find(v)
                if ru != rv:
                    union(ru, rv)
                    new_root = find(u)
                    other_root = rv if new_root == ru else ru
                    boundary[new_root].extend(boundary.get(other_root, []))

        # Phase 2: Build spanning forest over erasure subgraph and peel leaves
        sub_adj: List[List[Tuple[int, int]]] = [[] for _ in range(num_nodes)]
        for u, v, q in erasure_edges:
            sub_adj[u].append((v, q))
            sub_adj[v].append((u, q))

        visited = [False] * num_nodes
        flipped_qubits: List[int] = []

        for start in range(num_nodes):
            if visited[start] or (not sub_adj[start] and syndrome[start] == 0):
                continue
            # BFS to build spanning tree rooted at `start`
            order: List[int] = []
            tree_parent: Dict[int, Tuple[int, int]] = {}
            queue = collections.deque([start])
            visited[start] = True
            while queue:
                curr = queue.popleft()
                order.append(curr)
                for nxt, q in sub_adj[curr]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        tree_parent[nxt] = (curr, q)
                        queue.append(nxt)

            # Peel leaves in reverse BFS order
            for u in reversed(order):
                if u == start:
                    break
                p_node, q_edge = tree_parent[u]
                if syndrome[u] == 1:
                    flipped_qubits.append(q_edge)
                    syndrome[u] ^= 1
                    syndrome[p_node] ^= 1

        return flipped_qubits

    def decode(self, error: PauliOperator) -> PauliOperator:
        """Decodes `error` using Union-Find cluster growth and tree peeling."""
        l_sz = self.lattice.size
        plaquette_defects, star_defects = self.lattice.extract_syndromes(error)
        p_nodes = [r * l_sz + c for r, c in plaquette_defects]
        s_nodes = [r * l_sz + c for r, c in star_defects]

        n = self.lattice.num_qubits
        x_rec = [0] * n
        z_rec = [0] * n

        for q in self._peel_graph(self._plaq_adj, p_nodes):
            x_rec[q] ^= 1
        for q in self._peel_graph(self._star_adj, s_nodes):
            z_rec[q] ^= 1

        return PauliOperator(x_bits=tuple(x_rec), z_bits=tuple(z_rec))

    def correct_error(
        self, error: PauliOperator
    ) -> Tuple[PauliOperator, PauliOperator, bool]:
        """Decodes `error` and verifies whether logical information is preserved."""
        recovery = self.decode(error)
        residual = recovery * error
        success = self.lattice.is_logical_identity(residual)
        return recovery, residual, success


def sample_depolarizing_error(
    num_qubits: int, physical_error_rate: float, rng: random.Random
) -> PauliOperator:
    """
    Samples an n-qubit i.i.d. depolarizing noise operator:
      - With probability 1 - p: Identity I
      - With probability p / 3 each: Pauli X, Y, or Z.
    """
    x = [0] * num_qubits
    z = [0] * num_qubits
    for q in range(num_qubits):
        if rng.random() < physical_error_rate:
            r = rng.random()
            if r < 1.0 / 3.0:
                x[q] = 1
            elif r < 2.0 / 3.0:
                z[q] = 1
            else:
                x[q] = 1
                z[q] = 1
    return PauliOperator(x_bits=tuple(x), z_bits=tuple(z))
