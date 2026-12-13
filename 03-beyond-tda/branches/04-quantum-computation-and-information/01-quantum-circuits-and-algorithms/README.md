# Sub-Branch 04.1 — Quantum Circuits and Algorithms

> **Parent Branch**: [Quantum Computation and Information](../README.md)  
> **Companion Module**: [`quantum_computation.py`](../quantum_computation.py) (`QuantumCircuit`, `quantum_fourier_transform`, `grover_search`, `quantum_phase_estimation`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Classical randomized algorithms manipulate non-negative probability vectors whose entries must add to $1$ and can only reinforce each other. **Quantum algorithms** manipulate complex *probability amplitudes* in a $2^n$-dimensional Hilbert space: amplitudes can be positive, negative, or complex, allowing computational paths leading to wrong answers to **destructively interfere** and cancel out while paths leading to the true answer **constructively interfere**.

Three core algorithmic primitives account for nearly all known quantum speedups:
1. **Quantum Fourier Transform (QFT)**: Maps periodicity in computational-basis states into sharp peaks in frequency space using only $O(n^2)$ gates on $n$ qubits ($N = 2^n$ amplitudes).
2. **Quantum Phase Estimation (QPE)**: Extracts the eigenphase $\theta$ of a unitary operator $U|\psi\rangle = e^{2\pi i\theta}|\psi\rangle$, powering Shor's factoring/discrete-log algorithms and HHL linear systems.
3. **Amplitude Amplification (Grover's Algorithm)**: Rotates a uniform superposition toward marked solutions inside a 2D invariant subspace, achieving an $O(\sqrt{N})$ quadratic speedup over classical $O(N)$ unstructured search.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $n \in \mathbb{Z}_{>0},\, N = 2^n$ | Number of qubits $n$ and Hilbert-space dimension $N = 2^n$ of $(\mathbb{C}^2)^{\otimes n}$. |
| $\lVert \psi\rangle = \sum_{x=0}^{N-1} \alpha_x \rVertx\rangle$ | Normalized pure quantum state with $\alpha_x \in \mathbb{C}$ and $\sum_{x=0}^{N-1} \lvert \alpha_x \rvert^2 = 1$. |
| $U \in \text{U}(N)$ | Unitary evolution operator ($U^\dagger U = U U^\dagger = I_N$) preserving $\ell_2$ norm. |
| $H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ | Single-qubit Hadamard gate; $H^{\otimes n}\\mid 0^n\rangle = \frac{1}{\sqrt{N}}\sum_{x=0}^{N-1} \\mid x\rangle \triangleq \\mid s\rangle$. |
| $R_k = \operatorname{diag}(1, e^{2\pi i / 2^k})$ | Controlled phase-rotation gate used in the QFT decomposition. |
| $R_O = I - 2\sum_{x \in M} \lVert x\rangle\langle x \rVert$ | Phase oracle flipping the sign of marked states $M \subseteq \{0,\dots,N-1\}$ ($\lvert M \rvert=r$). |
| $D = 2\lVert s\rangle\langle s \rVert - I$ | Grover diffusion operator reflecting amplitudes across the uniform state $\\mid s\rangle$. |

- **Phase Estimation Problem**: Given black-box controlled-$U^{2^j}$ gates and an eigenstate $|\psi\rangle$ satisfying $U|\psi\rangle = e^{2\pi i \theta}|\psi\rangle$ ($\theta \in [0, 1)$), output a $t$-bit estimate $\hat{\theta}$ satisfying $|\hat{\theta} - \theta| \le 2^{-m}$ with probability $\ge 1 - \varepsilon$.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Geometric Proof of Grover's $O(\sqrt{N/r})$ Rotation (Grover, 1996)
**Theorem 3.1 (Grover, *STOC* 1996).** *Given a phase oracle $R_O$ for $r \ge 1$ marked states out of $N$, $k = \lfloor \frac{\pi}{4}\sqrt{N/r} \rfloor$ iterations of $G = D \cdot R_O$ yield a marked state upon measurement with probability at least $1 - r/N$.*

*Proof (Step-by-Step in the 2D Invariant Subspace).*
1. Define two orthonormal basis states spanning a 2-dimensional subspace $\mathcal{H}_2 \subset \mathbb{C}^N$:
   $$|w\rangle \triangleq \frac{1}{\sqrt{r}} \sum_{x \in M} |x\rangle \quad (\text{marked}), \qquad |u\rangle \triangleq \frac{1}{\sqrt{N - r}} \sum_{x \notin M} |x\rangle \quad (\text{unmarked}).$$
2. Decompose the initial uniform state $|s\rangle$ in $\{|u\rangle, |w\rangle\}$:
   $$|s\rangle = \sqrt{\frac{N - r}{N}} |u\rangle + \sqrt{\frac{r}{N}} |w\rangle = \cos\theta \, |u\rangle + \sin\theta \, |w\rangle, \qquad \text{where } \sin\theta \triangleq \sqrt{\frac{r}{N}}, \; \theta \in (0, \pi/2).$$
3. On $\mathcal{H}_2$, $R_O$ maps $|u\rangle \mapsto |u\rangle$ and $|w\rangle \mapsto -|w\rangle$ (reflection across $|u\rangle$). Thus for any angle $\phi$, $R_O(\cos\phi|u\rangle + \sin\phi|w\rangle) = \cos(-\phi)|u\rangle + \sin(-\phi)|w\rangle$.
4. Similarly, $D = 2|s\rangle\langle s| - I$ reflects any vector in $\mathcal{H}_2$ across $|s\rangle$ (which sits at angle $\theta$ from $|u\rangle$). Reflecting across $|u\rangle$ and then across $|s\rangle$ yields a pure planar rotation toward $|w\rangle$ by angle $2\theta$:
   $$G(\cos\phi|u\rangle + \sin\phi|w\rangle) = \cos(\phi + 2\theta)|u\rangle + \sin(\phi + 2\theta)|w\rangle.$$
5. Starting from $|s\rangle$ ($\phi = \theta$), after $k$ applications of $G$:
   $$G^k |s\rangle = \cos\big((2k + 1)\theta\big)|u\rangle + \sin\big((2k + 1)\theta\big)|w\rangle.$$
6. Setting $(2k + 1)\theta \approx \pi/2$ gives $k = \lfloor \frac{\pi}{4\theta} - \frac{1}{2} \rfloor$. Since $\sin\theta = \sqrt{r/N} \le \theta$, $k \le \frac{\pi}{4}\sqrt{N/r}$, and the angle deviates from $\pi/2$ by at most $\theta$, ensuring success probability $\sin^2((2k+1)\theta) \ge \cos^2(\theta) = 1 - r/N$. $\blacksquare$

### B. Quantum Phase Estimation & Inverse QFT Error Bound
Applying $H^{\otimes t}$ and controlled-$U^{2^j}$ to $|0\rangle^{\otimes t}|\psi\rangle$ produces the separable state:
$$\frac{1}{2^{t/2}} \sum_{y=0}^{2^t - 1} e^{2\pi i \theta y} |y\rangle \otimes |\psi\rangle.$$
Applying $\text{QFT}_{2^t}^\dagger$ maps the first register to $\sum_{x=0}^{2^t-1} \alpha_x |x\rangle$ with:
$$\alpha_x = \frac{1}{2^t} \sum_{y=0}^{2^t-1} e^{2\pi i y (\theta - x/2^t)} = \frac{1}{2^t} \frac{1 - e^{2\pi i (2^t\theta - x)}}{1 - e^{2\pi i (\theta - x/2^t)}}.$$
When $2^t \theta \in \mathbb{Z}$, $\alpha_{2^t\theta} = 1$ deterministically! In general, using $|1 - e^{i\phi}| = 2|\sin(\phi/2)| \ge 2|\phi|/\pi$ for $|\phi| \le \pi$, choosing $t = m + \lceil \log_2(2 + 1/(2\varepsilon)) \rceil$ ensures that measuring the precision register yields an integer $x$ with $|x/2^t - \theta| \le 2^{-m}$ with probability at least $1 - \varepsilon$.

---

## 4. Worked Numerical Trace

Trace **Grover's Algorithm** on $n = 2$ qubits ($N = 4$) with unique marked state $M = \{|11\rangle\}$ ($r = 1$):
1. **Initial Angle**: $\sin\theta = \sqrt{1/4} = 1/2 \implies \theta = \pi / 6$ ($30^\circ$).
2. **State $|s\rangle$**:
   $$|s\rangle = \frac{1}{2}|00\rangle + \frac{1}{2}|01\rangle + \frac{1}{2}|10\rangle + \frac{1}{2}|11\rangle.$$
3. **Iteration 1 — Oracle $R_O$**: Flips sign of $|11\rangle$:
   $$R_O|s\rangle = \frac{1}{2}|00\rangle + \frac{1}{2}|01\rangle + \frac{1}{2}|10\rangle - \frac{1}{2}|11\rangle.$$
4. **Iteration 1 — Diffusion $D = 2|s\rangle\langle s| - I$**:
   - Mean amplitude: $\mu = \frac{1}{4}\left(\frac{1}{2} + \frac{1}{2} + \frac{1}{2} - \frac{1}{2}\right) = \frac{1}{4}$.
   - Inversion about the mean ($a_x \mapsto 2\mu - a_x = \frac{1}{2} - a_x$):
     - $x \in \{00, 01, 10\}$: $a_x' = \frac{1}{2} - \frac{1}{2} = 0$.
     - $x = 11$: $a_{11}' = \frac{1}{2} - \left(-\frac{1}{2}\right) = 1$.
5. **Result**: $G|s\rangle = |11\rangle$, matching $\sin((2\cdot 1 + 1)\frac{\pi}{6}) = \sin(\frac{\pi}{2}) = 1$: measurement succeeds with **probability $1.000$** after $1$ query!

---

## 5. Complexity Comparison Table

| Quantum Algorithm | Classical Best Known | Quantum Complexity | Speedup Type & Caveat |
| :--- | :--- | :--- | :--- |
| **Grover Search** | $\Theta(N)$ queries | $\Theta(\sqrt{N})$ queries | Quadratic; tight by BBBV $\Omega(\sqrt{N})$ lower bound |
| **QFT on $n$ qubits** | $O(N \log N)$ classical FFT | $O(n^2)$ gates | Exponential in $n$, but amplitudes unreadable directly |
| **Shor Factoring ($n$-bit)** | $2^{\tilde{O}(n^{1/3})}$ (GNFS) | $O(n^2 \log n \log\log n)$ gates | Superpolynomial (relies on QPE + continued fractions) |
| **HHL Linear Systems** | $O(N s \kappa)$ (CG) | $\tilde{O}(\log(N) s^2 \kappa^2 / \varepsilon)$ | Exponential in $N$ *only* for sparse, well-conditioned QRAM |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Grover Over-Rotation**: Running Grover's loop past $\frac{\pi}{4}\sqrt{N/r}$ rotates the state vector *away* from $|w\rangle$, oscillating $\sin^2((2k+1)\theta)$ down toward $0$! Unknown $r$ requires exponential-backoff randomized schedule (Boyer et al., 1998) or Fixed-Point Amplitude Amplification.
2. **State Readout Bottleneck (HHL / QFT)**: A quantum state $\sum \alpha_x |x\rangle$ cannot reveal all $N = 2^n$ amplitudes without $\Omega(N)$ measurements; algorithms must extract *global properties* (period, expectation value $\langle\psi|M|\psi\rangle$) rather than full vectors.
3. **Python Implementation Walkthrough ([`quantum_computation.py`](../quantum_computation.py))**:
   - `QuantumCircuit`: State-vector simulator supporting single-qubit unitaries, controlled phases, multi-qubit gates, and projective measurement.
   - `quantum_fourier_transform`, `grover_search`, `quantum_phase_estimation`: Exact circuit implementations verified in [`exercises/solutions.md`](../exercises/solutions.md).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`randomized-algorithms`](../../../../01-core-tda/randomized-algorithms/README.md) | [`sublinear-algorithms-and-property-testing`](../../../../02-advanced-tda/sublinear-algorithms-and-property-testing/README.md).
- **Verified References**: Grover (1996, DOI `10.1145/237814.237866`); Shor (1997, DOI `10.1137/S0097539795293172`); Montanaro et al. (2024, DOI `10.1145/3618260.3649665`).
- **Mastery Check**:
  - [ ] Prove why $D \cdot R_O$ performs an exact $2\theta$ rotation in $\operatorname{span}\{|u\rangle, |w\rangle\}$.
  - [ ] Count the exact Hadamard and controlled-$R_k$ gates in $\text{QFT}_{2^n}$ and explain why reversing qubit order is required.
  - [ ] Trace QPE on an eigenphase $\theta = 3/8$ with $t = 3$ precision qubits.
  - [ ] Explain why HHL does not contradict classical matrix-inversion lower bounds when full vector output is required.
