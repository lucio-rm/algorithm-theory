# Sub-Branch 26.1 — Arithmetic Circuits, Baur–Strassen Gradients & $\mathbf{VP}$ vs. $\mathbf{VNP}$

> **Parent Treatise**: [Branch 26 Hub (`26-algebraic-complexity-and-tensor-rank`)](../README.md)  
> **Companion Module**: [`algebraic_complexity.py`](../algebraic_complexity.py) (`berkowitz_det`, `ryser_perm`, `multilinear_circuit_eval`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) ([Problems 1, 2, 5, 7, 10, 11](../exercises/problems.md#problem-1)) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition (Stages A–B)

Boolean complexity measures the cost of computing truth tables $\{0,1\}^n \to \{0,1\}$. **Valiant's Algebraic Complexity** measures the cost of computing *formal polynomials* $f \in \mathbb{F}[x_1, \dots, x_n]$ using only addition ($+$), scalar-weighted linear combination, and multiplication ($\times$) gates.

Two miracles separate algebraic circuits from classical Boolean intuition:
1. **Reverse-Mode Gradients Are Almost Free (Baur–Strassen 1983)**: Given a single circuit computing $f(x_1, \dots, x_n)$ in $L$ gates, computing *all $n$ partial derivatives simultaneously* $(\frac{\partial f}{\partial x_1}, \dots, \frac{\partial f}{\partial x_n})$ takes at most $5L$ total gates—independent of $n$! This theorem directly powers both automatic differentiation and algebraic lower bounds via Jacobian rank.
2. **Shallow Depth Compression (VSBR 1983) & Division-Free Determinant (Berkowitz 1984)**: Any polynomial-size, polynomial-degree circuit $C$ can be compressed into depth $O(\log^2 n)$ without blowup beyond $\operatorname{poly}(n)$ size! Meanwhile, Berkowitz's Toeplitz-matrix algorithm places $\det_n$ in $\mathbf{VNC}^2 \subseteq \mathbf{VP}$ over *any* commutative ring without dividing by zero, while $\operatorname{perm}_n$ remains $\mathbf{VNP}$-complete (Valiant 1979) whenever $\operatorname{char}(\mathbb{F}) \neq 2$.

---

## 2. Formal Problem Definition, Symbol Table & Worked Trace (Stages C–E)

| Symbol | Formal Definition |
| :--- | :--- |
| $L(f)$, $L_{\text{ns}}(f)$ | Minimum total arithmetic gates / non-scalar multiplications of any circuit computing $f$. |
| $\mathbf{VP}$ | Polynomial families $\{f_n\}$ with $\deg(f_n) \le \operatorname{poly}(n)$ and $L(f_n) \le \operatorname{poly}(n)$. |
| $\mathbf{VNP}$ | Polynomial families expressible as $f_n(\vec{x}) = \sum_{\vec{e} \in \{0,1\}^{m(n)}} g_n(\vec{x}, \vec{e})$ with $\{g_n\} \in \mathbf{VP}$, $m(n) = \operatorname{poly}(n)$. |
| $\det_n(X)$, $\operatorname{perm}_n(X)$ | Determinant $\sum_{\sigma \in S_n} \operatorname{sgn}(\sigma)\prod_{i=1}^n x_{i,\sigma(i)}$ and Permanent $\sum_{\sigma \in S_n} \prod_{i=1}^n x_{i,\sigma(i)}$. |
| $T^{(n)}$ | Berkowitz $(n+1) \times n$ lower-triangular Toeplitz matrix with column $(1, -a_{11}, -R C, -R M C, \dots)^T$. |

### Worked Symbolic & Numerical Walkthrough (Stages D–E)
Consider $f(x_1, x_2, x_3) = (x_1 x_2 + x_3)^2$ computed with $3$ gates:
- $g_1 = x_1 \cdot x_2$, $g_2 = g_1 + x_3$, $g_3 = g_2 \cdot g_2 = f$.
Reverse-mode Baur–Strassen adjoints start at $u_3 = \frac{\partial f}{\partial g_3} = 1$:
- At $g_3 = g_2 \cdot g_2$: $u_2 = u_3 \cdot \frac{\partial (g_2^2)}{\partial g_2} = 2 g_2 = 2(x_1 x_2 + x_3)$.
- At $g_2 = g_1 + x_3$: $u_1 = u_2 \cdot 1 = 2(x_1 x_2 + x_3)$ and $\frac{\partial f}{\partial x_3} = u_2 \cdot 1 = 2(x_1 x_2 + x_3)$.
- At $g_1 = x_1 \cdot x_2$: $\frac{\partial f}{\partial x_1} = u_1 \cdot x_2 = 2 x_2(x_1 x_2 + x_3)$ and $\frac{\partial f}{\partial x_2} = u_1 \cdot x_1 = 2 x_1(x_1 x_2 + x_3)$.
At $(x_1, x_2, x_3) = (2, 3, 5)$, $g_2 = 11$, $f = 121$, and $\nabla f = (66, 44, 22)$, matching direct calculus!

---

## 3. Algorithm Construction, Theorems & Proofs (Stages F–J)

### Theorem 26.1.1 (Strassen Homogenization & VSBR Depth Reduction)
**Statement**:
1. (*Homogenization*): If $f = \sum_{d=0}^D f_d$ is computed by a circuit of size $s$, then all homogeneous components $f_0, \dots, f_D$ can be computed simultaneously by a homogeneous circuit of size $O(D^2 s)$ (using at most $D+1$ parallel layers per gate).
2. (*VSBR, 1983*): Any polynomial $f$ of degree $d$ computable by a circuit of size $s$ admits an equivalent circuit of size $\operatorname{poly}(s, d)$ and depth $O(\log s \cdot \log d + \log^2 d)$.

**Proof Sketch**: For (1), split every gate $g$ into $(g^{(0)}, \dots, g^{(D)})$; additions map $(u^{(i)} + v^{(i)})$ linearly and multiplications convolve $(u \cdot v)^{(k)} = \sum_{i=0}^k u^{(i)} v^{(k-i)}$ using $\le (D+1)^2$ gates per original multiplication. For (2), partition the homogenized DAG at balanced degree thresholds $[d/4, d/2]$: every gate of degree $> d/2$ is linear in gates of degree $\in [d/4, d/2]$, enabling recursive $2$-to-$1$ degree halving in $O(\log d)$ rounds via matrix multiplication of path-weight matrices (`Valiant–Skyum–Berkowitz–Rackoff 1983`). $\blacksquare$

### Theorem 26.1.2 (Ryser's Inclusion-Exclusion Permanent Formula)
**Statement**: For every $n \times n$ matrix $A$ over any commutative ring,
$$\operatorname{perm}(A) = \sum_{\emptyset \neq S \subseteq \{1, \dots, n\}} (-1)^{n - |S|} \prod_{i=1}^n \left(\sum_{j \in S} A_{ij}\right).$$

**Proof**: Expand the inner product $\prod_{i=1}^n \sum_{j \in S} A_{ij} = \sum_{f: [n] \to S} \prod_{i=1}^n A_{i, f(i)}$. Fixing any function $f: [n] \to [n]$ whose image has size $m = |\operatorname{im}(f)|$, $f$ contributes $\prod_{i=1}^n A_{i, f(i)}$ to all subsets $S \supseteq \operatorname{im}(f)$. Summing $(-1)^{n - |S|}$ over all $S \supseteq \operatorname{im}(f)$ gives:
$$\sum_{k = m}^n (-1)^{n - k} \binom{n - m}{k - m} = (-1)^{n - m} \sum_{r = 0}^{n - m} (-1)^r \binom{n - m}{r} = \begin{cases} 1 & \text{if } m = n \text{ (i.e. } f \in S_n\text{)}, \\ 0 & \text{if } m < n. \end{cases}$$
Hence only bijections $f \in S_n$ survive, yielding $\operatorname{perm}(A)$ exactly in $O(n 2^n)$ operations (and $O(2^n)$ via Gray codes). $\blacksquare$

---

## 4. Complexity Derivations, Failure Modes & Python Correspondence (Stages K–M)

| Algorithm | Target Problem | Time / Size Complexity | Structural Assumption | Companion Target |
| :--- | :--- | :--- | :--- | :--- |
| **Berkowitz Toeplitz Chain** | $\det_n(A)$ & charpoly | $O(n^4)$ ops, depth $O(\log^2 n)$ | Arbitrary commutative ring (division-free!) | `berkowitz_det` |
| **Gaussian Elimination** | $\det_n(A)$ over a field | $O(n^\omega)$ ops | Requires field division; fails over $\mathbb{Z}[X]$ | — |
| **Ryser Inclusion-Exclusion** | $\operatorname{perm}_n(A)$ | $\Theta(n 2^n)$ ops ($\mathbf{VNP}$) | Exact over any commutative ring | `ryser_perm` |

### Structural Failure Modes
1. **Gaussian Division-by-Zero Over Polynomial Rings**: Computing $\det(A)$ over $\mathbb{Z}[x_1, \dots, x_m]$ via division-based Gaussian elimination introduces rational functions and intermediate denominator growth; Berkowitz (`berkowitz_det`) avoids all divisions.
2. **Characteristic-$2$ Collapse**: Over $\mathbb{F}_2$, $\operatorname{sgn}(\sigma) \equiv 1$, making $\operatorname{perm}(A) = \det(A) \in \mathbf{VP}$ and falsifying $\mathbf{VNP}$-completeness in characteristic $2$.

---

## 5. Connections, Frontier Status & Sub-Branch Mastery Check (Stages N–P)

- **Cross-Branch Bridges**: Directly connects to Algebraic Proof Systems (`IPS` / Polynomial Calculus) in [`10-proof-complexity-and-verifiable-computation`](../../10-proof-complexity-and-verifiable-computation/README.md) and Gröbner/polynomial rings in [`07-algebra-number-theory-and-cryptography`](../../07-algebra-number-theory-and-cryptography/README.md).
- **Verified References**: Valiant (1979, DOI `10.1145/800135.804419` & `10.1016/0304-3975(79)90044-6`); Baur & Strassen (1983, DOI `10.1016/0304-3975(83)90082-9`); VSBR (1983, DOI `10.1137/0212043`); Berkowitz (1984, DOI `10.1016/0020-0190(84)90018-8`).
- **Sub-Branch Mastery Checklist**:
  - [ ] Construct Baur–Strassen reverse-mode gradient DAGs and trace exact $5L$ gate bounds.
  - [ ] Prove Ryser's inclusion-exclusion formula and verify why $\operatorname{perm} \equiv \det \pmod 2$.
  - [ ] Trace Berkowitz's Toeplitz matrix chain on a $3\times 3$ matrix without division and verify [`berkowitz_det` / `ryser_perm`](../algebraic_complexity.py).
