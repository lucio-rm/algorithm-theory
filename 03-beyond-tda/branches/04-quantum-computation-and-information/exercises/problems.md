# Quantum Computation and Information — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/04-quantum-computation-and-information`  
**Companion Implementation**: `../quantum_computation.py`  
**Distribution**: Exactly 7 problems across the 7-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 1, `Level 3`: 1, `Level 4`: 1, `Level 5`: 1, `Level 6`: 1).  
**Instructions**: Attempt each problem independently and record your derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Bell State Preparation and Density Matrix Purity
- **Difficulty**: `Level 0`
- **Problem Focus**: Prepare the four Bell states using Hadamard and CNOT gates, verify the unitary normalization invariant, and compute reduced density matrix purity.
- **Audit Criteria**: Quantum state vector representation in computational basis, CNOT transformation matrix, and entanglement entropy calculation $S(\rho_A) = 1$.
- **Statement**:
  Let $|00\rangle \in \mathbb{C}^4$ be the initial 2-qubit state.
  1. Show that applying $H$ to qubit 0 followed by $\text{CNOT}(0 \to 1)$ produces the maximally entangled Bell state:
     $$|\Phi^+\rangle = \frac{|00\rangle + |11\rangle}{\sqrt{2}}$$
  2. Compute the four Bell states $\{|\Phi^+\rangle, |\Phi^-\rangle, |\Psi^+\rangle, |\Psi^-\rangle\}$ obtained from initial states $|00\rangle, |01\rangle, |10\rangle, |11\rangle$.
  3. Compute the reduced density matrix $\rho_A = \text{Tr}_B(|\Phi^+\rangle \langle \Phi^+|)$ of qubit $A$, calculate its purity $\gamma = \text{Tr}(\rho_A^2)$, and deduce that qubit $A$ is in a completely mixed state.

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: The Deutsch-Jozsa Algorithm
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the Deutsch-Jozsa algorithm to distinguish between constant and balanced boolean functions $f: \{0, 1\}^n \to \{0, 1\}$ in a single quantum query.
- **Audit Criteria**: Phase kickback mechanism with ancilla $|-\rangle$, $n$-qubit Hadamard transform $H^{\otimes n} |x\rangle = \frac{1}{\sqrt{2^n}} \sum_y (-1)^{x \cdot y} |y\rangle$, and constructive quantum interference at $|0^n\rangle$.
- **Statement**:
  Let $f: \{0, 1\}^n \to \{0, 1\}$ be promised to be either constant ($f(x) = c$) or balanced ($|\{x : f(x) = 0\}| = 2^{n-1}$).
  1. Prove that preparing the input register in $|0^{\otimes n}\rangle$ and ancilla in $|-\rangle = \frac{|0\rangle - |1\rangle}{\sqrt{2}}$, applying the oracle $U_f |x\rangle |y\rangle = |x\rangle |y \oplus f(x)\rangle$, and measuring the input register after $H^{\otimes n}$ yields amplitude at $|0^{\otimes n}\rangle$:
     $$\langle 0^{\otimes n} | \psi_{\text{final}} \rangle = \frac{1}{2^n} \sum_{x \in \{0, 1\}^n} (-1)^{f(x)}$$
  2. Deduce that the probability of measuring $|0^{\otimes n}\rangle$ is $1$ if $f$ is constant, and $0$ if $f$ is balanced.
  3. Implement Deutsch-Jozsa in Python for $n = 3$ qubits and verify deterministic single-query classification.

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Exercise 3: Quantum Fourier Transform (QFT) and Exact Reversibility
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the circuit for the $n$-qubit Quantum Fourier Transform, derive its $O(n^2)$ gate complexity, and prove exact unitarity and reversibility.
- **Audit Criteria**: Controlled phase rotation gates $R_k = \begin{pmatrix} 1 & 0 \\ 0 & e^{2\pi i / 2^k} \end{pmatrix}$, binary fraction expansion $0.j_1 j_2 \dots j_n$, bit-reversal SWAP gates, and $QFT^\dagger QFT = I$.
- **Statement**:
  The Quantum Fourier Transform maps computational basis state $|j\rangle$ to:
  $$\text{QFT} |j\rangle = \frac{1}{\sqrt{2^n}} \sum_{k=0}^{2^n - 1} e^{2\pi i j k / 2^n} |k\rangle$$
  1. Prove the product representation:
     $$\text{QFT} |j_1 j_2 \dots j_n\rangle = \frac{1}{\sqrt{2^n}} (|0\rangle + e^{2\pi i 0.j_n} |1\rangle) \otimes (|0\rangle + e^{2\pi i 0.j_{n-1} j_n} |1\rangle) \otimes \dots \otimes (|0\rangle + e^{2\pi i 0.j_1 \dots j_n} |1\rangle)$$
  2. Prove that the total number of elementary 1-qubit and 2-qubit gates in the $n$-qubit QFT circuit is $\frac{n(n+1)}{2}$ gates plus $\lfloor n/2 \rfloor$ SWAP gates, giving $\Theta(n^2)$ total gate complexity.
  3. Implement QFT and Inverse QFT on a 3-qubit circuit and verify that applying $\text{QFT}^\dagger \text{QFT}$ recovers the original computational basis state with fidelity $1.0$.

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Exercise 4: Grover's Unstructured Quantum Search Algorithm
- **Difficulty**: `Level 3`
- **Problem Focus**: Analyze the geometric rotation of Grover's search algorithm in the 2D subspace spanned by the target state and its orthogonal complement, and derive the optimal iteration bound.
- **Audit Criteria**: Oracle phase flip $I - 2|x^*\rangle \langle x^*|$, diffusion operator $2|s\rangle \langle s| - I$, rotation angle $\theta = 2 \arcsin(1/\sqrt{N})$, and optimal iteration count $R = \lfloor \frac{\pi}{4}\sqrt{N} \rfloor$.
- **Statement**:
  Let $N = 2^n$ and let $x^* \in \{0, \dots, N-1\}$ be a unique target item.
  The uniform superposition is $|s\rangle = \frac{1}{\sqrt{N}} \sum_{x=0}^{N-1} |x\rangle$.
  1. Decompose $|s\rangle = \sin(\theta/2) |x^*\rangle + \cos(\theta/2) |s^\perp\rangle$, where $|s^\perp\rangle = \frac{1}{\sqrt{N-1}} \sum_{x \ne x^*} |x\rangle$ and $\sin(\theta/2) = \frac{1}{\sqrt{N}}$.
  2. Prove that one Grover iteration $G = (2|s\rangle \langle s| - I)(I - 2|x^*\rangle \langle x^*|)$ rotates the state vector in the 2D plane $\{|s^\perp\rangle, |x^*\rangle\}$ by angle $\theta$.
  3. Show that after $R = \lfloor \frac{\pi}{4}\sqrt{N} \rfloor$ iterations, the success probability of measuring $x^*$ is at least $1 - \frac{1}{N}$.

---

## Level 4 — Advanced Hardness & Complexity (1 Problem)

### Exercise 5: Quantum Phase Estimation (QPE) Precision Analysis
- **Difficulty**: `Level 4`
- **Problem Focus**: Derive the Quantum Phase Estimation algorithm for estimating eigenvalue phase $\theta \in [0, 1)$ of unitary operator $U |u\rangle = e^{2\pi i \theta} |u\rangle$, and bound the probability of error.
- **Audit Criteria**: Controlled-$U^{2^j}$ gates, inverse QFT application, phase register projection, and proof that $t = n + \lceil \log_2(2 + \frac{1}{2\epsilon}) \rceil$ qubits guarantee $n$-bit accuracy with probability $\ge 1 - \epsilon$.
- **Statement**:
  Let $U$ be a unitary operator with known eigenvector $|u\rangle$ and unknown eigenvalue $e^{2\pi i \theta}$.
  1. Trace the state of the $t$-qubit precision register before the inverse QFT is applied:
     $$|\psi\rangle = \frac{1}{\sqrt{2^t}} \sum_{k=0}^{2^t - 1} e^{2\pi i \theta k} |k\rangle$$
  2. If $\theta = \frac{b}{2^t}$ is an exact $t$-bit dyadic rational ($b \in \{0, \dots, 2^t - 1\}$), prove that $\text{QFT}^\dagger$ yields state $|b\rangle$ with probability $1$.
  3. If $\theta$ is not an exact dyadic rational, prove that measuring the state closest to $\theta$ succeeds with probability $\ge \frac{4}{\pi^2} \approx 0.405$, and that $t = n + \lceil \log_2(2 + \frac{1}{2\epsilon}) \rceil$ precision qubits bound error $> 2^{-n}$ to at most $\epsilon$.

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Exercise 6: Quantum Error Correction: 3-Qubit Bit-Flip Code & Stabilizer Formalism
- **Difficulty**: `Level 5`
- **Problem Focus**: Construct the 3-qubit bit-flip repetition code, derive its stabilizer generators, and implement syndrome measurement using ancilla qubits without collapsing quantum superposition.
- **Audit Criteria**: Code subspace $\mathcal{C} = \text{span}\{|000\rangle, |111\rangle\}$, stabilizer group $S = \langle Z_0 Z_1, Z_1 Z_2 \rangle$, syndrome extraction circuit, and Pauli-X correction operator.
- **Statement**:
  The 3-qubit bit-flip code encodes a logical qubit $|\psi\rangle = \alpha |0\rangle + \beta |1\rangle$ into 3 physical qubits:
  $$|\psi_L\rangle = \alpha |000\rangle + \beta |111\rangle$$
  1. Define the stabilizer generators $S_1 = Z \otimes Z \otimes I$ and $S_2 = I \otimes Z \otimes Z$. Show that $S_1 |\psi_L\rangle = |\psi_L\rangle$ and $S_2 |\psi_L\rangle = |\psi_L\rangle$.
  2. Suppose an arbitrary single-qubit bit-flip error $X_k$ occurs for $k \in \{0, 1, 2\}$. Compute the syndrome $(s_1, s_2)$ where $s_i \in \{-1, +1\}$ is the eigenvalue of $S_i$.
  3. Implement the syndrome measurement and correction procedure in Python and verify that an arbitrary state $(\alpha |0\rangle + \beta |1\rangle)$ subject to a bit-flip error on any of the 3 qubits is restored with fidelity $1.0$.

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Exercise 7: The Quantum PCP Conjecture and the NLTS Theorem
- **Difficulty**: `Level 6`
- **Problem Focus**: Investigate the Quantum PCP (QPCP) Conjecture, the QMA-completeness of the Local Hamiltonian problem, and the No Low-Energy Trivial States (NLTS) Theorem (Anshu, Breuckmann, Nirkhe 2022).
- **Audit Criteria**: $k$-local Hamiltonian $H = \sum_j H_j$, ground state energy $E_0 = \min_{\langle \psi | \psi \rangle = 1} \langle \psi | H | \psi \rangle$, definition of quantum low-energy trivial states (circuits of depth $O(\log n)$), and statement of QPCP vs NLTS.
- **Statement**:
  Let $H = \sum_{j=1}^m H_j$ be a $k$-local Hamiltonian on $n$ qubits with $\|H_j\| \le 1$. The Local Hamiltonian problem decides whether $E_0 \le a$ or $E_0 \ge b$ promised that $b - a \ge 1/\text{poly}(n)$ (Kitaev's QMA-completeness theorem).
  1. State the **Quantum PCP Conjecture**: deciding whether $E_0 \le a$ or $E_0 \ge a + \epsilon m$ for a constant $\epsilon > 0$ is QMA-complete.
  2. Explain the physical barrier that prevents classical PCP techniques from directly applying to quantum states (quantum monogamy of entanglement, absence of quantum cloning).
  3. State the **NLTS Theorem** (Anshu, Breuckmann, Nirkhe, STOC 2023): there exist families of local Hamiltonians whose states with energy $\le E_0 + \epsilon m$ cannot be generated by constant-depth quantum circuits.
  4. Write a Python Hamiltonian simulation calculating the ground state energy of a 4-qubit transverse-field Ising chain via exact matrix diagonalization and verifying the energy gap.
