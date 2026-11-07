"""
Quantum Computation Algorithmic Companion (Stage 03 — Branch 03)
================================================================

Pure Python 3 standard-library implementation of exact state-vector quantum
circuit simulation, foundational unitary transforms, Quantum Fourier Transform (QFT),
Grover's unstructured quantum search, and Quantum Phase Estimation (QPE).

Adheres strictly to AGENTS.md rules: pure standard library, exact mathematical
invariants, fully typed, verifiable execution.

Mathematical Invariant:
    Unitary state normalization: sum_{x=0}^{2^n - 1} |a_x|^2 = 1.0 +/- 1e-7
"""

import cmath
import math
from typing import Callable, List, Tuple


class QuantumCircuit:
    """Exact state-vector quantum circuit simulator for n qubits.

    Represents a pure quantum state |psi> in the 2^n dimensional Hilbert space
    C^{2^n} using standard computational basis ordering |q_{n-1} ... q_1 q_0>.
    """

    def __init__(self, n_qubits: int):
        if n_qubits < 1:
            raise ValueError("Circuit must have at least 1 qubit.")
        self.n_qubits = n_qubits
        self.dim = 1 << n_qubits
        # Initialize to state |00...0>
        self.state: List[complex] = [0.0 + 0.0j] * self.dim
        self.state[0] = 1.0 + 0.0j

    def reset(self) -> None:
        """Reset state vector to |00...0>."""
        for i in range(self.dim):
            self.state[i] = 0.0 + 0.0j
        self.state[0] = 1.0 + 0.0j

    def is_normalized(self, tol: float = 1e-7) -> bool:
        """Verify the unitary state normalization invariant."""
        norm_sq = sum(abs(amp) ** 2 for amp in self.state)
        return abs(norm_sq - 1.0) < tol

    def get_probabilities(self) -> List[float]:
        """Return the probability distribution over computational basis states."""
        return [abs(amp) ** 2 for amp in self.state]

    def apply_single_qubit_gate(
        self, u: List[List[complex]], target: int
    ) -> None:
        """Apply a 2x2 unitary gate to target qubit.

        Args:
            u: 2x2 matrix of complex amplitudes [[u00, u01], [u10, u11]].
            target: Target qubit index in {0, ..., n_qubits - 1}.
        """
        if not (0 <= target < self.n_qubits):
            raise IndexError(f"Target qubit {target} out of range.")

        u00, u01 = u[0][0], u[0][1]
        u10, u11 = u[1][0], u[1][1]
        bit_mask = 1 << target

        # Transform pairs of basis states differing only at the target bit
        for i in range(self.dim):
            if (i & bit_mask) == 0:
                i0 = i
                i1 = i | bit_mask
                a0 = self.state[i0]
                a1 = self.state[i1]
                self.state[i0] = u00 * a0 + u01 * a1
                self.state[i1] = u10 * a0 + u11 * a1

    def apply_controlled_single_qubit_gate(
        self, u: List[List[complex]], control: int, target: int
    ) -> None:
        """Apply a controlled 2x2 unitary gate.

        Target is transformed if and only if the control bit is 1.
        """
        if control == target:
            raise ValueError("Control and target qubits must be distinct.")
        if not (0 <= control < self.n_qubits and 0 <= target < self.n_qubits):
            raise IndexError("Qubit indices out of bounds.")

        u00, u01 = u[0][0], u[0][1]
        u10, u11 = u[1][0], u[1][1]
        ctrl_mask = 1 << control
        tgt_mask = 1 << target

        for i in range(self.dim):
            if (i & ctrl_mask) != 0 and (i & tgt_mask) == 0:
                i0 = i
                i1 = i | tgt_mask
                a0 = self.state[i0]
                a1 = self.state[i1]
                self.state[i0] = u00 * a0 + u01 * a1
                self.state[i1] = u10 * a0 + u11 * a1

    # Standard Gate Library
    def h(self, qubit: int) -> None:
        """Hadamard gate H = (1/sqrt(2)) * [[1, 1], [1, -1]]."""
        inv_sqrt2 = 1.0 / math.sqrt(2.0)
        h_matrix = [
            [complex(inv_sqrt2, 0.0), complex(inv_sqrt2, 0.0)],
            [complex(inv_sqrt2, 0.0), complex(-inv_sqrt2, 0.0)],
        ]
        self.apply_single_qubit_gate(h_matrix, qubit)

    def x(self, qubit: int) -> None:
        """Pauli-X (NOT) gate: [[0, 1], [1, 0]]."""
        x_matrix = [
            [0.0 + 0.0j, 1.0 + 0.0j],
            [1.0 + 0.0j, 0.0 + 0.0j],
        ]
        self.apply_single_qubit_gate(x_matrix, qubit)

    def z(self, qubit: int) -> None:
        """Pauli-Z (Phase flip) gate: [[1, 0], [0, -1]]."""
        z_matrix = [
            [1.0 + 0.0j, 0.0 + 0.0j],
            [0.0 + 0.0j, -1.0 + 0.0j],
        ]
        self.apply_single_qubit_gate(z_matrix, qubit)

    def phase(self, qubit: int, theta: float) -> None:
        """Phase gate R(theta) = [[1, 0], [0, e^{i * theta}]]."""
        p_matrix = [
            [1.0 + 0.0j, 0.0 + 0.0j],
            [0.0 + 0.0j, cmath.exp(1j * theta)],
        ]
        self.apply_single_qubit_gate(p_matrix, qubit)

    def cnot(self, control: int, target: int) -> None:
        """Controlled-NOT gate (Flipping target iff control is 1)."""
        x_matrix = [
            [0.0 + 0.0j, 1.0 + 0.0j],
            [1.0 + 0.0j, 0.0 + 0.0j],
        ]
        self.apply_controlled_single_qubit_gate(x_matrix, control, target)

    def cp(self, control: int, target: int, theta: float) -> None:
        """Controlled Phase shift gate."""
        p_matrix = [
            [1.0 + 0.0j, 0.0 + 0.0j],
            [0.0 + 0.0j, cmath.exp(1j * theta)],
        ]
        self.apply_controlled_single_qubit_gate(p_matrix, control, target)

    def swap(self, q1: int, q2: int) -> None:
        """SWAP gate exchanging amplitudes of qubits q1 and q2."""
        if q1 == q2:
            return
        self.cnot(q1, q2)
        self.cnot(q2, q1)
        self.cnot(q1, q2)


def quantum_fourier_transform(
    circuit: QuantumCircuit, qubits: List[int], inverse: bool = False
) -> None:
    """Apply the Quantum Fourier Transform (QFT) or Inverse QFT to specified qubits.

    Maps computational basis state |j> to:
        (1/sqrt(2^n)) * sum_{k=0}^{2^n - 1} e^{2 pi i j k / 2^n} |k>

    Args:
        circuit: The QuantumCircuit instance.
        qubits: Ordered list of qubit indices to transform (qubits[0]=LSB, qubits[-1]=MSB).
        inverse: If True, applies the inverse QFT (QFT^dagger).
    """
    n = len(qubits)
    if not inverse:
        for i in range(n - 1, -1, -1):
            q_i = qubits[i]
            circuit.h(q_i)
            for j in range(i - 1, -1, -1):
                q_j = qubits[j]
                k = i - j + 1
                angle = 2.0 * math.pi / (1 << k)
                circuit.cp(q_j, q_i, angle)
        # Reverse swaps
        for i in range(n // 2):
            circuit.swap(qubits[i], qubits[n - 1 - i])
    else:
        # Inverse QFT: undo reverse swaps, then reverse gate sequence with negative phase
        for i in range(n // 2):
            circuit.swap(qubits[i], qubits[n - 1 - i])
        for i in range(n):
            q_i = qubits[i]
            for j in range(i):
                q_j = qubits[j]
                k = i - j + 1
                angle = -2.0 * math.pi / (1 << k)
                circuit.cp(q_j, q_i, angle)
            circuit.h(q_i)


def grover_search(
    oracle: Callable[[int], bool], num_qubits: int
) -> Tuple[int, float]:
    """Execute Grover's unstructured quantum search algorithm.

    Finds target x* such that oracle(x*) == True in O(sqrt(N)) queries.

    Args:
        oracle: Boolean function oracle(x) returning True for target states.
        num_qubits: Number of qubits (search space N = 2^num_qubits).

    Returns:
        Tuple (best_state, success_probability).
    """
    n = num_qubits
    N = 1 << n
    circuit = QuantumCircuit(n)

    # Step 1: Initialize uniform superposition |s> = H^{\otimes n} |0>
    for q in range(n):
        circuit.h(q)

    # Optimal iteration count R = round((pi / 4) * sqrt(N))
    R = max(1, int(round((math.pi / 4.0) * math.sqrt(N))))

    for _ in range(R):
        # Oracle reflection R_w = I - 2|w><w| (flip phase of marked states)
        for i in range(N):
            if oracle(i):
                circuit.state[i] = -circuit.state[i]

        # Diffusion operator R_s = 2|s><s| - I = H^{\otimes n} (2|0><0| - I) H^{\otimes n}
        for q in range(n):
            circuit.h(q)
        for q in range(n):
            circuit.x(q)

        # Multi-controlled phase flip on |11...1>
        # Phase flip state N - 1
        circuit.state[N - 1] = -circuit.state[N - 1]

        for q in range(n):
            circuit.x(q)
        for q in range(n):
            circuit.h(q)

        assert circuit.is_normalized(), "State must remain normalized during Grover iterations."

    probs = circuit.get_probabilities()
    best_state = max(range(N), key=lambda idx: probs[idx])
    return best_state, probs[best_state]


def quantum_phase_estimation(
    phase_theta: float, precision_qubits: int
) -> float:
    """Demonstrate Quantum Phase Estimation (QPE).

    Given a unitary U whose eigenstate has eigenvalue e^{2 pi i theta},
    estimates theta using precision_qubits measurement register.

    Args:
        phase_theta: Exact phase theta in [0, 1).
        precision_qubits: Number of counting qubits t.

    Returns:
        Estimated phase theta_hat.
    """
    t = precision_qubits
    # Total qubits: t precision qubits + 1 eigenstate qubit
    circuit = QuantumCircuit(t + 1)
    eigen_qubit = t

    # Prepare eigenstate |1> on the target register
    circuit.x(eigen_qubit)

    # Put precision register in uniform superposition
    for q in range(t):
        circuit.h(q)

    # Controlled-U^{2^j} applications:
    # U |1> = e^{2 pi i theta} |1>
    # So controlled-U^{2^j} applies phase 2 pi * 2^j * theta when precision qubit j is 1.
    for j in range(t):
        weight = 1 << j
        angle = 2.0 * math.pi * weight * phase_theta
        circuit.cp(control=j, target=eigen_qubit, theta=angle)

    # Inverse QFT on the precision register [0, ..., t-1]
    quantum_fourier_transform(circuit, list(range(t)), inverse=True)

    # Find the most probable measurement outcome on precision register
    probs = circuit.get_probabilities()
    # Marginalize over eigen_qubit (which is in state |1>)
    reg_probs: List[float] = [0.0] * (1 << t)
    for state_idx, prob in enumerate(probs):
        prec_val = state_idx & ((1 << t) - 1)
        reg_probs[prec_val] += prob

    best_outcome = max(range(1 << t), key=lambda idx: reg_probs[idx])
    estimated_theta = best_outcome / float(1 << t)
    return estimated_theta


if __name__ == "__main__":
    print("=== Self-Test: Quantum Computation Companion ===")

    # Test 1: Normalization Invariant and Bell State
    qc = QuantumCircuit(2)
    assert qc.is_normalized(), "Initial state must be normalized."
    qc.h(0)
    qc.cnot(0, 1)
    assert qc.is_normalized(), "Bell state must be normalized."
    probs = qc.get_probabilities()
    assert abs(probs[0] - 0.5) < 1e-6 and abs(probs[3] - 0.5) < 1e-6, "Bell state |Phi+> probabilities must be 0.5."
    print("[PASS] Normalization invariant and Bell state verified.")

    # Test 2: Quantum Fourier Transform on 3-qubit basis state |001> (index 1)
    qc3 = QuantumCircuit(3)
    qc3.x(0)  # state |001> = index 1
    quantum_fourier_transform(qc3, [0, 1, 2], inverse=False)
    assert qc3.is_normalized(), "QFT state must be normalized."
    p3 = qc3.get_probabilities()
    for p in p3:
        assert abs(p - 1.0 / 8.0) < 1e-6, "QFT of basis state must have uniform probability 1/8."
    # Invert QFT and verify return to state |001>
    quantum_fourier_transform(qc3, [0, 1, 2], inverse=True)
    p3_rev = qc3.get_probabilities()
    assert abs(p3_rev[1] - 1.0) < 1e-6, "Inverse QFT must reconstruct original state |001>."
    print("[PASS] QFT and Inverse QFT exact reversibility verified.")

    # Test 3: Grover Search for target state in 4-qubit space (N=16)
    target = 11
    oracle = lambda x: x == target
    found_state, p_success = grover_search(oracle, num_qubits=4)
    assert found_state == target, f"Grover search failed to find target {target} (found {found_state})."
    assert p_success > 0.90, f"Grover search success probability too low: {p_success:.4f} <= 0.90"
    print(f"[PASS] Grover Search found target {target} with probability {p_success:.4f} (> 0.90).")

    # Test 4: Quantum Phase Estimation of phase theta = 3/8 = 0.375 with 3 precision qubits
    theta_true = 3.0 / 8.0
    theta_est = quantum_phase_estimation(theta_true, precision_qubits=3)
    assert abs(theta_est - theta_true) < 1e-6, f"QPE estimation error: true={theta_true}, est={theta_est}"
    print(f"[PASS] QPE recovered exact phase theta = {theta_est} using 3 precision qubits.")

    print("All Quantum Computation self-tests PASSED successfully!")
