# Student Exercise Workspace: Physics & Quantum Computation

**Branch**: Multiverse Branch 03 (`QTM`)  
**Primary Monograph**: [`03-physics-and-quantum-computation.md`](../../../03-beyond-tda/branches/03-physics-and-quantum-computation.md)  
**Nexus Point on Sacred Spine**: Stage 01, Topic 01 (Divide and Conquer & FFT)  
**Status**: In Progress  

---

## Instructions
Work through the 6 graded exercises below. Derive quantum circuit operators, spectral decomposition of reflection matrices, continued fraction decodings, BBBV query lower bounds, and block-encodings. Reference solutions are located in Section 6 of [`03-physics-and-quantum-computation.md`](../../../03-beyond-tda/branches/03-physics-and-quantum-computation.md).

---

## Exercise 1 (Level 0 — Warmup: Single-Qubit Grover Reflection Matrix)
*Topic: Geometric Rotation in 2D Invariant Subspace*

### Problem Statement
Let $|\psi\rangle = \cos(\theta/2)|0\rangle + \sin(\theta/2)|1\rangle$ be an arbitrary qubit state.
1. Compute the explicit $2 \times 2$ unitary matrix representing the reflection operator $R_\psi = 2|\psi\rangle\langle\psi| - I$.
2. Verify that $R_\psi^2 = I$ and that its eigenvalues are $+1$ and $-1$.
3. Show that the composition of two reflections $R_\psi R_\phi$ is a pure 2D rotation by angle $\theta - \phi$.

### My Derivation & Proof Scratchpad
```markdown
[Write outer product expansion and verify rotation dynamics here]
```

### Self-Check Rubric
- [ ] Outer product: $|\psi\rangle\langle\psi| = \begin{pmatrix} \cos^2(\theta/2) & \cos(\theta/2)\sin(\theta/2) \\ \cos(\theta/2)\sin(\theta/2) & \sin^2(\theta/2) \end{pmatrix}$.
- [ ] Matrix form: $R_\psi = \begin{pmatrix} \cos\theta & \sin\theta \\ \sin\theta & -\cos\theta \end{pmatrix}$.
- [ ] Rotation composition: $\begin{pmatrix} \cos\theta & \sin\theta \\ \sin\theta & -\cos\theta \end{pmatrix} \begin{pmatrix} \cos\phi & \sin\phi \\ \sin\phi & -\cos\phi \end{pmatrix} = \begin{pmatrix} \cos(\theta-\phi) & -\sin(\theta-\phi) \\ \sin(\theta-\phi) & \cos(\theta-\phi) \end{pmatrix}$.

---

## Exercise 2 (Level 1 — Foundational: 3-Qubit Quantum Fourier Transform Gate Trace)
*Topic: QFT Circuit Construction & Phase Rotations*

### Problem Statement
Trace the action of the 3-qubit Quantum Fourier Transform circuit on the computational basis state $|j\rangle = |j_1 j_2 j_3\rangle$ where $j \in \{0, \dots, 7\}$.
1. Write down the sequence of Hadamard $H$ and controlled phase rotation gates $R_k = \begin{pmatrix} 1 & 0 \\ 0 & e^{2\pi i / 2^k} \end{pmatrix}$.
2. Show that the final output state factorizes into:
$$\frac{1}{\sqrt{8}} (|0\rangle + e^{2\pi i 0.j_3}|1\rangle) \otimes (|0\rangle + e^{2\pi i 0.j_2 j_3}|1\rangle) \otimes (|0\rangle + e^{2\pi i 0.j_1 j_2 j_3}|1\rangle)$$
3. Explain why a final bit-reversal SWAP operation is required.

### My Derivation & Proof Scratchpad
```markdown
[Trace QFT gate application step by step]
```

### Self-Check Rubric
- [ ] Apply $H$ to qubit 1: $(|0\rangle + e^{2\pi i 0.j_1}|1\rangle)/\sqrt{2}$.
- [ ] Controlled $R_2, R_3$ add binary fractional phases $0.j_1 j_2 j_3$.
- [ ] SWAP gates invert qubit order to match standard canonical QFT definition.

---

## Exercise 3 (Level 2 — Application: Continued Fractions Decoding in Shor's Algorithm)
*Topic: Period Finding & Rational Approximation*

### Problem Statement
In an execution of Shor's algorithm to factor $N = 91$ with base $a = 3$:
1. Suppose Phase Estimation measures the phase estimate $\phi \approx \frac{s}{r}$ as $\tilde{\phi} = 0.16666 \dots = 1/6$.
2. Perform continued fractions expansion on $\tilde{\phi}$ to identify candidate convergent fractions $\frac{p_k}{q_k}$.
3. Verify if $r = 6$ is the true order: compute $3^6 \pmod{91}$.
4. Compute $\gcd(3^{r/2} - 1, 91)$ and $\gcd(3^{r/2} + 1, 91)$ to recover the non-trivial prime factors of 91.

### My Derivation & Proof Scratchpad
```markdown
[Execute continued fraction expansion and compute gcd factors]
```

### Self-Check Rubric
- [ ] $3^1=3, 3^2=9, 3^3=27, 3^4=81, 3^5=243 \equiv 61, 3^6 = 183 \equiv 729 \equiv 1 \pmod{91}$. Order $r = 6$.
- [ ] $r = 6$ is even; $3^{r/2} = 3^3 = 27$.
- [ ] $\gcd(27 - 1, 91) = \gcd(26, 91) = 13$.
- [ ] $\gcd(27 + 1, 91) = \gcd(28, 91) = 7$. Successfully factored: $91 = 7 \times 13$.

---

## Exercise 4 (Level 3 — Analysis: Complete Proof of the BBBV Lower Bound)
*Topic: Quantum Query Complexity & Bennett-Bernstein-Brassard-Vazirani Theorem*

### Problem Statement
Prove that any quantum algorithm that searches an unstructured database of size $N$ for a marked item requires $\Omega(\sqrt{N})$ queries.
1. Let $|\psi_k\rangle$ be the state of the quantum register after $k$ oracle queries with empty oracle, and $|\psi_k^x\rangle$ with marked item $x$.
2. Define the deviation $D_k = \sum_{x=1}^N \| |\psi_k^x\rangle - |\psi_k\rangle \|^2$.
3. Show by induction that $D_k \le 4 k^2$.
4. Conclude that achieving success probability $\ge 2/3$ requires $k = \Omega(\sqrt{N})$.

### My Derivation & Proof Scratchpad
```markdown
[Write inductive proof of D_k bound and Cauchy-Schwarz sum]
```

### Self-Check Rubric
- [ ] Base case $D_0 = 0$ since initial state is independent of $x$.
- [ ] Apply triangle inequality on unitary query step $O_x = I - 2|x\rangle\langle x|$.
- [ ] Relate $D_T \ge \Omega(N)$ for distinct output states to $4 T^2 \ge \Omega(N) \implies T = \Omega(\sqrt{N})$.

---

## Exercise 5 (Level 4 — Synthesis: Construction of Block-Encoding for Sparse Matrices)
*Topic: Quantum Singular Value Transformation (QSVT)*

### Problem Statement
Given an $s$-sparse matrix $A \in \mathbb{C}^{N \times N}$ with $\|A\|_{\max} \le 1$.
1. Construct an $(\alpha, a, \epsilon)$-block-encoding unitary $U = \begin{pmatrix} A/\alpha & \cdot \\ \cdot & \cdot \end{pmatrix}$.
2. Explain the role of qubitization and how Chebychev polynomial transformations $P(A)$ are implemented via alternating phase rotations.
3. Contrast this approach with the Harrow-Hassidim-Lloyd (HHL) algorithm for matrix inversion.

### My Derivation & Proof Scratchpad
```markdown
[Detail block-encoding construction and QSVT circuit structure]
```

### Self-Check Rubric
- [ ] $\alpha = s \|A\|_{\max}$ normalization factor.
- [ ] State preparation and row-column oracle definitions.
- [ ] QSVT implements $P(A)$ using $d$ queries to the block-encoding without phase estimation overhead.

---

## Exercise 6 (Level 5 — Research Frontier: Raz-Tal Oracle Separation of $\mathbf{BQP}$ and $\mathbf{PH}$)
*Topic: Quantum vs. Classical Polynomial Hierarchy Separation*

### Problem Statement
In 2019, Ran Raz and Avishay Tal proved that there exists an oracle $\mathcal{O}$ relative to which $\mathbf{BQP} \not\subseteq \mathbf{PH}$.
1. Formulate the "Forrelation" problem introduced by Scott Aaronson.
2. Explain why a 1-query quantum algorithm solves Forrelation using the Hadamard transform.
3. Outline the classical lower bound: why any classical circuit in $\mathbf{AC}^0$ or bounded-depth threshold circuit cannot distinguish correlated Gaussians from independent Gaussians without exponential queries.

### My Derivation & Proof Scratchpad
```markdown
[Summarize Forrelation problem, quantum circuit, and classical Fourier analysis bound]
```

### Self-Check Rubric
- [ ] Forrelation metric: $\Phi(f, g) = \frac{1}{2^{3n/2}} \sum_{x, y \in \{0, 1\}^n} f(x) (-1)^{x \cdot y} g(y)$.
- [ ] Quantum circuit uses $H^{\otimes n} \to O_f \to H^{\otimes n} \to O_g \to H^{\otimes n}$.
- [ ] Classical lower bound relies on bounds on the $k$-th order Fourier coefficients of $\mathbf{AC}^0$ functions.
