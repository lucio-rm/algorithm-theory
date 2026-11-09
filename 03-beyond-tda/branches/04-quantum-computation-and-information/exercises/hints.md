# Quantum Computation and Information — Pedagogical Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/04-quantum-computation-and-information`  
**Problem Set**: [`problems.md`](problems.md)  
**Instructions**: Attempt problems independently first. If stuck, consult Tier 1 for conceptual direction. If still stuck, consult Tier 2 for structural decomposition. Use Tier 3 only when you need algebraic or algorithmic specifics.

---

## Hints for Exercise 1: Bell State Preparation and Density Matrix Purity
- **Tier 1 (Conceptual Clue)**: Hadamard puts qubit 0 into an equal superposition $\frac{|0\rangle + |1\rangle}{\sqrt{2}}$. CNOT with control 0 and target 1 flips qubit 1 only when qubit 0 is $|1\rangle$, entangling the qubits.
- **Tier 2 (Structural / Decomposition Clue)**: The density matrix for $|\Phi^+\rangle$ is $\rho = |\Phi^+\rangle \langle \Phi^+| = \frac{1}{2} (|00\rangle \langle 00| + |00\rangle \langle 11| + |11\rangle \langle 00| + |11\rangle \langle 11|)$. The partial trace over qubit $B$ sums diagonal entries of $B$: $\rho_A = \text{Tr}_B(\rho) = \langle 0_B | \rho | 0_B \rangle + \langle 1_B | \rho | 1_B \rangle$.
- **Tier 3 (Algorithmic / Analytical Clue)**: $\rho_A = \frac{1}{2} |0\rangle \langle 0| + \frac{1}{2} |1\rangle \langle 1| = \frac{1}{2} I_2$. The purity is $\gamma = \text{Tr}(\rho_A^2) = \text{Tr}(\frac{1}{4} I_2) = \frac{1}{4}(1 + 1) = \frac{1}{2} < 1$, which is the minimum possible purity for a 2-level quantum system (completely mixed state).

---

## Hints for Exercise 2: The Deutsch-Jozsa Algorithm
- **Tier 1 (Conceptual Clue)**: Prepare the ancilla in $|-\rangle = \frac{|0\rangle - |1\rangle}{\sqrt{2}}$. When $U_f$ is applied, $U_f |x\rangle |-\rangle = (-1)^{f(x)} |x\rangle |-\rangle$ (phase kickback).
- **Tier 2 (Structural / Decomposition Clue)**: Applying $H^{\otimes n}$ to $\sum_x (-1)^{f(x)} |x\rangle$ transforms each basis state $|x\rangle$ to $\frac{1}{\sqrt{2^n}} \sum_y (-1)^{x \cdot y} |y\rangle$.
- **Tier 3 (Algorithmic / Analytical Clue)**: For the $|0^{\otimes n}\rangle$ outcome, $(-1)^{x \cdot 0} = 1$. The total amplitude is $\frac{1}{2^n} \sum_x (-1)^{f(x)}$. If $f(x)$ is constant, all $(-1)^{f(x)}$ have the same sign, so the sum is $\pm 2^n$ and amplitude is $\pm 1$. If $f(x)$ is balanced, half are $+1$ and half are $-1$, so the sum is 0.

---

## Hints for Exercise 3: Quantum Fourier Transform (QFT) and Exact Reversibility
- **Tier 1 (Conceptual Clue)**: QFT is the discrete Fourier transform applied to amplitude vectors. In the product representation, each qubit's phase depends on binary fractional expansions of the input bits.
- **Tier 2 (Structural / Decomposition Clue)**: The circuit applies $H$ to qubit $i$, followed by controlled phase shifts $R_2, R_3, \dots, R_{n-i}$ controlled by qubits $i+1, \dots, n-1$, where $R_k = \begin{pmatrix} 1 & 0 \\ 0 & e^{2\pi i / 2^k} \end{pmatrix}$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Summing gates: $n$ Hadamards plus $\sum_{i=1}^n (i - 1) = \frac{n(n-1)}{2}$ controlled phase gates plus $\lfloor n/2 \rfloor$ SWAP gates equals $\frac{n(n+1)}{2} + \lfloor n/2 \rfloor$ total gates. Since every gate is unitary ($U^\dagger U = I$), inverting the circuit step-by-step with negative phase angles exactly reconstructs the input.

---

## Hints for Exercise 4: Grover's Unstructured Quantum Search Algorithm
- **Tier 1 (Conceptual Clue)**: The search space is partitioned into target state $|x^*\rangle$ and non-target states $|s^\perp\rangle$. All intermediate states remain inside the 2D plane spanned by $\{|x^*\rangle, |s^\perp\rangle\}$.
- **Tier 2 (Structural / Decomposition Clue)**: The oracle reflection $R_{x^*} = I - 2|x^*\rangle \langle x^*|$ reflects across the $|s^\perp\rangle$ axis. The diffusion operator $R_s = 2|s\rangle \langle s| - I$ reflects across the initial state $|s\rangle$.
- **Tier 3 (Algorithmic / Analytical Clue)**: The composition of two reflections across lines separated by angle $\theta/2$ is a rotation by angle $\theta$ in the 2D plane. Since $|s\rangle$ starts at angle $\theta/2$ from $|s^\perp\rangle$, after $R$ steps the angle is $(2R + 1)\frac{\theta}{2}$. Setting $(2R + 1)\frac{\theta}{2} \approx \frac{\pi}{2}$ with $\sin(\theta/2) \approx \frac{\theta}{2} \approx \frac{1}{\sqrt{N}}$ gives $R \approx \frac{\pi}{4}\sqrt{N}$.

---

## Hints for Exercise 5: Quantum Phase Estimation (QPE) Precision Analysis
- **Tier 1 (Conceptual Clue)**: QPE uses $t$ precision qubits to write the binary fraction of phase $\theta = 0.\theta_1 \dots \theta_t$ into the phase amplitudes, then uses Inverse QFT to extract the digits.
- **Tier 2 (Structural / Decomposition Clue)**: Applying controlled-$U^{2^j}$ from precision qubit $j$ entangles $|j\rangle$ with phase $e^{2\pi i \theta 2^j}$. The state of the register becomes $\frac{1}{\sqrt{2^t}} \sum_{k=0}^{2^t - 1} e^{2\pi i \theta k} |k\rangle$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Applying $\text{QFT}^\dagger$ computes the inner product with basis states. If $\theta = b / 2^t$, this inner product is Kronecker delta $\delta_{k, b}$. If not exact, the geometric series $\sum_{k=0}^{2^t - 1} e^{2\pi i (\theta - b/2^t) k}$ peaks at the nearest integer $b$.

---

## Hints for Exercise 6: Quantum Error Correction: 3-Qubit Bit-Flip Code
- **Tier 1 (Conceptual Clue)**: Bit-flip errors $X_0, X_1, X_2$ commute with stabilizer generators $Z_0 Z_1$ and $Z_1 Z_2$ differently because Pauli $X$ and $Z$ anti-commute: $X Z = -Z X$.
- **Tier 2 (Structural / Decomposition Clue)**: Measure eigenvalues of $S_1 = Z_0 Z_1$ and $S_2 = Z_1 Z_2$ using ancilla qubits:
  - No error: syndrome $(+1, +1)$.
  - Error on qubit 0: syndrome $(-1, +1)$ because $X_0$ anti-commutes with $Z_0$.
  - Error on qubit 1: syndrome $(-1, -1)$ because $X_1$ anti-commutes with both $Z_0$ and $Z_1$.
  - Error on qubit 2: syndrome $(+1, -1)$ because $X_2$ anti-commutes with $Z_2$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Once the syndrome identifies which qubit experienced a bit-flip, apply Pauli $X$ to that specific qubit. Since $X^2 = I$, this restores the original state without affecting quantum amplitudes $\alpha$ and $\beta$.

---

## Hints for Exercise 7: The Quantum PCP Conjecture and the NLTS Theorem
- **Tier 1 (Conceptual Clue)**: In classical PCP, a verifier queries a constant number of bits to verify a proof. In quantum systems, entanglement and the No-Cloning Theorem prevent arbitrary copying of quantum proofs.
- **Tier 2 (Structural / Decomposition Clue)**: The NLTS theorem proves that there exist local Hamiltonians where every state with energy $\le E_0 + \epsilon m$ has non-trivial topological entanglement (cannot be prepared by constant-depth quantum circuits).
- **Tier 3 (Algorithmic / Analytical Clue)**: For a 1D transverse-field Ising chain $H = -J \sum_{i=1}^{n-1} Z_i Z_{i+1} - h \sum_{i=1}^n X_i$, construct the $2^n \times 2^n$ matrix representation using Kronecker products, find eigenvalues via exact diagonalization, and verify the non-zero energy gap $\Delta = E_1 - E_0 > 0$.
