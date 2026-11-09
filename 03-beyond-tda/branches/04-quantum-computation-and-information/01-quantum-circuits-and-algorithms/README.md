# Sub-Branch 04.1: Quantum Circuits and Algorithms

**Parent Branch**: [`../`](../README.md) (Quantum Computation and Quantum Information)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Quantum algorithms leverage unitary evolution in complex Hilbert space to solve computational problems faster than any known classical algorithm. Key milestones include:
- Unstructured search: Quadratic speedup via Grover's diffusion operator.
- Factoring and period finding: Exponential speedup via Quantum Phase Estimation and QFT.
- Linear systems of equations ($A x = b$): Exponential speedup in dimension via the Harrow-Hassidim-Lloyd (HHL) algorithm.
- Unified polynomial transformations: Quantum Singular Value Transformation (QSVT).

---

## 2. Mathematical Formalization

### 2.1 The Quantum Fourier Transform (QFT)
The QFT acts on an orthonormal basis $|0\rangle, \dots, |N-1\rangle$ of $\mathbb{C}^N$ ($N = 2^n$):
$$\text{QFT}_N |j\rangle = \frac{1}{\sqrt{N}} \sum_{k=0}^{N-1} e^{2\pi i j k / N} |k\rangle$$
Circuit decomposition utilizes $n$ Hadamard gates and $n(n-1)/2$ controlled-phase gates $R_k = \text{diag}(1, e^{2\pi i / 2^k})$, achieving total circuit gate count $O(n^2)$.

### 2.2 Quantum Phase Estimation (QPE)
Given a unitary operator $U$ with eigenvector $|\psi\rangle$ and eigenvalue $e^{2\pi i \theta}$ ($\theta \in [0, 1)$):
1. Prepare precision register of $t$ qubits in state $|0\rangle^{\otimes t}$ and target register in $|\psi\rangle$.
2. Apply Hadamard transform $H^{\otimes t}$ to precision register.
3. Apply controlled-$U^{2^j}$ operations for $j = 0, \dots, t-1$.
4. Apply inverse QFT ($\text{QFT}^\dagger$) to precision register.
5. Measurement of the precision register yields $\theta$ with high probability to $t$ bits of precision.

### 2.3 Grover's Diffusion Operator
The Grover diffusion operator $D = 2 |s\rangle \langle s| - I$ performs an inversion through the mean state $|s\rangle = \frac{1}{\sqrt{N}} \sum_x |x\rangle$.
Starting from $|s\rangle$, alternating between the phase oracle $R_{\text{oracle}} = I - 2|x^*\rangle \langle x^*|$ and $D$ rotates the state vector toward $|x^*\rangle$ in steps of angle $2\theta = 2 \arcsin(1/\sqrt{N})$. After $\frac{\pi}{4}\sqrt{N}$ iterations, the success probability exceeds $1 - 1/N$.

---

## 3. Enterprise Applications

- **Post-Quantum Cryptographic Auditing**: Evaluating cryptanalytic security parameters against quantum circuits.
- **Quantum Machine Learning & Financial Risk (HHL / QSVT)**: Portfolio optimization and Monte Carlo derivative pricing speedups via amplitude estimation.
