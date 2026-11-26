# Algebraic Complexity, Arithmetic Circuits & Tensor Rank — Standardized Exercise Set (`problems.md`)

**Branch**: [`03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank`](../README.md)  
**Companion Implementation**: [`../algebraic_complexity.py`](../algebraic_complexity.py)  
**Distribution**: 15 graded exercises across Levels 0–6 (`Level 0`: 1, `Level 1`: 1, `Level 2`: 4, `Level 3`: 2, `Level 4`: 3, `Level 5`: 2, `Level 6`: 2).  
**Instructions**: Attempt each problem independently before consulting [`hints.md`](./hints.md) and [`solutions.md`](./solutions.md).

---

## Level 0 — Foundational Comprehension & Trace (1 Problem)

### Problem 1: Determinant vs. Permanent Evaluation & Modulo-2 Parity Trace <a id="problem-1"></a>
- **Difficulty**: `Level 0`
- **Sub-Branch**: [26.1 Arithmetic Circuits, VP & VNP](../01-arithmetic-circuits-vp-and-vnp/README.md)
- **Problem Focus**: Contrast $\det_n(A)$ and $\operatorname{perm}_n(A)$ on small integer matrices and verify their congruence modulo $2$.
- **Statement**:
  Consider the $3 \times 3$ matrix $A = \begin{pmatrix} 1 & 2 & 0 \\ 3 & -1 & 4 \\ 2 & 0 & 1 \end{pmatrix}$.
  1. List all $3! = 6$ permutation products $\prod_{i=1}^3 A_{i, \sigma(i)}$ together with $\operatorname{sgn}(\sigma) \in \{+1, -1\}$.
  2. Compute $\det(A)$ and $\operatorname{perm}(A)$ over $\mathbb{Z}$ and verify that $\det(A) \equiv \operatorname{perm}(A) \pmod 2$.
  3. Verify both values programmatically in Python (comparing against `berkowitz_det` / `ryser_perm` signatures).
- **Links**: [Hint 1](./hints.md#hint-1) | [Solution 1](./solutions.md#solution-1)

---

## Level 1 — Direct Algorithmic Tracing & Baseline Implementation (1 Problem)

### Problem 2: Baur–Strassen Reverse-Mode Partial Derivatives Trace <a id="problem-2"></a>
- **Difficulty**: `Level 1`
- **Sub-Branch**: [26.1 Arithmetic Circuits, VP & VNP](../01-arithmetic-circuits-vp-and-vnp/README.md)
- **Problem Focus**: Execute reverse-mode Baur–Strassen adjoint propagation on a small arithmetic DAG and verify exact partial derivatives against finite/symbolic values.
- **Statement**:
  Let $f(x_1, x_2, x_3) = (x_1 x_2 + x_3)(x_1 + x_2 x_3)$ be computed by the 5-gate circuit:
  $$g_1 = x_1 \cdot x_2, \quad g_2 = g_1 + x_3, \quad g_3 = x_2 \cdot x_3, \quad g_4 = x_1 + g_3, \quad g_5 = g_2 \cdot g_4.$$
  1. Trace the reverse-mode adjoints $u_k = \frac{\partial f}{\partial g_k}$ from $k = 5$ down to $k = 1$, and express $\frac{\partial f}{\partial x_1}, \frac{\partial f}{\partial x_2}, \frac{\partial f}{\partial x_3}$ in terms of forward gate values.
  2. Evaluate $(f, \frac{\partial f}{\partial x_1}, \frac{\partial f}{\partial x_2}, \frac{\partial f}{\partial x_3})$ at $(x_1, x_2, x_3) = (2, 3, -1)$ and count the total arithmetic gates in the augmented gradient circuit, confirming $\le 5L$ ($L = 5$).
  3. Implement and verify the forward/reverse DAG evaluator in Python.
- **Links**: [Hint 2](./hints.md#hint-2) | [Solution 2](./solutions.md#solution-2)

---

## Level 2 — Core Algorithmic Design & Intermediate Proofs (4 Problems)

### Problem 3: Strassen Rank-7 Tensor Verification over Non-Commutative Blocks <a id="problem-3"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [26.2 Tensor Rank, Border Rank & $\omega$](../02-tensor-rank-border-rank-and-omega/README.md)
- **Problem Focus**: Express Strassen's $2\times 2$ algorithm as factor matrices $(U, V, W) \in \mathbb{Q}^{4 \times 7}$, prove ring non-commutativity invariance, and benchmark recursive `strassen_matmul`.
- **Statement**:
  1. Write the exact $4 \times 7$ factor matrices $(U, V, W)$ for Strassen's 7-product decomposition of $\langle 2,2,2\rangle$, verifying algebraically that $\sum_{\ell=1}^7 U_{a,\ell} V_{b,\ell} W_{c,\ell} = \langle 2,2,2\rangle_{a,b,c}$ for all $64$ entries.
  2. Explain why the derivation of $M_1, \dots, M_7$ never commutes $A_{ij}$ past $B_{kl}$ (using $U$ solely on $A$ and $V$ solely on $B$), making the identity valid over arbitrary non-commutative matrix blocks $M_{n/2}(R)$.
  3. Verify the tensor identity over exact `Fraction` and test recursive $8 \times 8$ Strassen multiplication against naive triple-loop multiplication in Python.
- **Links**: [Hint 3](./hints.md#hint-3) | [Solution 3](./solutions.md#solution-3)

---

### Problem 4: Bini's Rank-5 Border-Rank Approximation of $\langle 2,2,2\rangle_{\text{partial}}$ <a id="problem-4"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [26.2 Tensor Rank, Border Rank & $\omega$](../02-tensor-rank-border-rank-and-omega/README.md)
- **Problem Focus**: Verify Bini–Capovani–Lotti–Romani's 5-product $\varepsilon$-approximation of $(z_{11}, z_{12}, z_{21})$ and prove linear $O(\varepsilon)$ convergence.
- **Statement**:
  Consider Bini's 5 bilinear products for $X, Y \in \mathbb{F}^{2\times 2}$:
  $$P_1 = (x_{12}+\varepsilon x_{22})y_{21},\; P_2 = x_{11}(y_{11}+\varepsilon y_{12}),\; P_3 = x_{12}(y_{11}+y_{21}+\varepsilon y_{22}),$$
  $$P_4 = (x_{11}+x_{12}+\varepsilon x_{21})y_{11},\; P_5 = (x_{12}+\varepsilon x_{21})(y_{11}+\varepsilon y_{22}).$$
  1. Expand $\tilde{z}_{11} = P_1 + P_2$, $\tilde{z}_{12} = (P_2 + P_5 - P_4)/\varepsilon$, and $\tilde{z}_{21} = (P_1 + P_5 - P_3)/\varepsilon$ in powers of $\varepsilon$ and derive the exact error coefficients of $\varepsilon^1$ in all three outputs.
  2. Verify in Python over exact `Fraction` across $\varepsilon \in \{10^{-1}, 10^{-2}, 10^{-3}, 10^{-4}\}$ that all three errors scale strictly linearly as $O(\varepsilon)$.
- **Links**: [Hint 4](./hints.md#hint-4) | [Solution 4](./solutions.md#solution-4)

---

### Problem 5: Ryser's Inclusion-Exclusion Permanent Formula <a id="problem-5"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [26.1 Arithmetic Circuits, VP & VNP](../01-arithmetic-circuits-vp-and-vnp/README.md)
- **Problem Focus**: Prove Ryser's $\Theta(n 2^n)$ inclusion-exclusion identity and test exact agreement with brute-force permutation enumeration.
- **Statement**:
  1. Prove that $\operatorname{perm}(A) = \sum_{\emptyset \neq S \subseteq [n]} (-1)^{n - |S|} \prod_{i=1}^n \sum_{j \in S} A_{ij}$ for any $n \times n$ matrix $A$ over any commutative ring.
  2. Count the exact number of arithmetic operations of Ryser's algorithm vs. brute-force $n!$ expansion, and explain how Gray-code ordering improves the constant factor from $O(n^2 2^n)$ to $O(n 2^n)$.
  3. Implement `ryser_perm` in Python and verify exact equality against $n!$ summation on $4\times 4$ and $5\times 5$ matrices.
- **Links**: [Hint 5](./hints.md#hint-5) | [Solution 5](./solutions.md#solution-5)

---

### Problem 6: Schwartz–Zippel Induction & Finite-Field Error Tightness <a id="problem-6"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [26.3 PIT, Algebraic Lower Bounds & GCT](../03-pit-algebraic-lower-bounds-and-gct/README.md)
- **Problem Focus**: Prove the Schwartz–Zippel bound by induction on $n$ and evaluate empirical zero fractions on explicit multivariate polynomials over $\mathbb{F}_p$.
- **Statement**:
  1. Prove by induction on the number of variables $n$ that any nonzero polynomial $P \in \mathbb{F}[x_1, \dots, x_n]$ of total degree $d$ vanishes on at most $d \cdot |S|^{n-1}$ points of $S^n$.
  2. Construct an explicit polynomial $P(x_1, \dots, x_n)$ achieving the bound $\frac{d}{|S|}$ **tightly** when $d \le |S|$ (and contrast against $P(x_1, x_2, x_3) = (x_1 - x_2)(x_2 - x_3)(x_3 - x_1)$).
  3. Exhaustively enumerate roots of $P(x_1, x_2, x_3)$ over $\mathbb{F}_p^3$ for $p \in \{5, 7, 11\}$ in Python and verify the exact ratio against $3/p$.
- **Links**: [Hint 6](./hints.md#hint-6) | [Solution 6](./solutions.md#solution-6)

---

## Level 3 — Intermediate Synthesis & Structural Analysis (2 Problems)

### Problem 7: Division-Free Berkowitz Determinant & Samuelson–Toeplitz Recurrence <a id="problem-7"></a>
- **Difficulty**: `Level 3`
- **Sub-Branch**: [26.1 Arithmetic Circuits, VP & VNP](../01-arithmetic-circuits-vp-and-vnp/README.md)
- **Problem Focus**: Derive Berkowitz's Toeplitz characteristic-polynomial recurrence $p_A(x) = T^{(n)} p_M(x)$ without divisions and verify $\det(A)$ over $\mathbb{Z}$ and polynomial rings.
- **Statement**:
  Partition $A = \begin{pmatrix} a_{11} & R \\ C & M \end{pmatrix} \in \mathcal{R}^{n \times n}$ over an arbitrary commutative ring $\mathcal{R}$.
  1. Using the formal Laurent series expansion of $(x I_{n-1} - M)^{-1} = \sum_{k=0}^\infty M^k x^{-(k+1)}$ in the Schur complement identity $\det(x I_n - A) = \big(x - a_{11} - R(x I_{n-1} - M)^{-1} C\big)\det(x I_{n-1} - M)$, derive the $(n+1) \times n$ lower-triangular Toeplitz matrix $T^{(n)}$ with first column $(1, -a_{11}, -RC, -RMC, \dots, -R M^{n-2} C)^T$ such that $\vec{c}(p_A) = T^{(n)} \vec{c}(p_M)$.
  2. Show how parallel matrix squaring places Berkowitz's algorithm in $\mathbf{VNC}^2 \subseteq \mathbf{VP}$ using $O(n^4)$ ring operations and $O(\log^2 n)$ depth.
  3. Implement division-free `berkowitz_det` in Python and verify exact determinant and characteristic polynomial against Gaussian elimination (and on singular matrices with zero leading minors where naive LU fails!).
- **Links**: [Hint 7](./hints.md#hint-7) | [Solution 7](./solutions.md#solution-7)

---

### Problem 8: Strict Border-Rank Separation on the $W$-State Tensor <a id="problem-8"></a>
- **Difficulty**: `Level 3`
- **Sub-Branch**: [26.2 Tensor Rank, Border Rank & $\omega$](../02-tensor-rank-border-rank-and-omega/README.md)
- **Problem Focus**: Prove unconditionally that $R(T_W) = 3$ while $\underline{R}(T_W) = 2$, demonstrating that rank-$2$ tensors do not form a closed set.
- **Statement**:
  Let $T_W = e_1 \otimes e_1 \otimes e_2 + e_1 \otimes e_2 \otimes e_1 + e_2 \otimes e_1 \otimes e_1 \in \mathbb{F}^2 \otimes \mathbb{F}^2 \otimes \mathbb{F}^2$.
  1. Prove $\underline{R}(T_W) = 2$ by constructing an explicit 2-term $\varepsilon$-approximation and proving $\underline{R}(T_W) > 1$.
  2. Using the two $z$-slices $S_1 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $S_2 = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ of $T_W$, prove via matrix-pencil determinants $\det(S_1 - \alpha S_2) \neq 0$ that $R(T_W) \ge 3$ (and conclude $R(T_W) = 3$).
  3. Verify the exact $O(\varepsilon)$ convergence of the border-rank-2 approximation over `Fraction` in Python.
- **Links**: [Hint 8](./hints.md#hint-8) | [Solution 8](./solutions.md#solution-8)

---

## Level 4 — Advanced Reductions, Approximation & Operator Analysis (3 Problems)

### Problem 9: Schönhage's Asymptotic Sum Inequality & Rectangular Matrix Bounds <a id="problem-9"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [26.2 Tensor Rank, Border Rank & $\omega$](../02-tensor-rank-border-rank-and-omega/README.md)
- **Problem Focus**: Prove how disjoint-sum tensor decompositions compress $\omega$ below Strassen's $\log_2 7$ and solve exact numerical $\omega$ equations.
- **Statement**:
  1. Prove that if $\underline{R}\big(\bigoplus_{i=1}^s \langle n_i, m_i, p_i \rangle\big) \le r$, then $\sum_{i=1}^s (n_i m_i p_i)^{\omega / 3} \le r$.
  2. Apply Schönhage's inequality to Bini et al.'s (1979) $\underline{R}(\langle 3, 2, 2 \rangle) \le 10$ decomposition to prove $\omega \le 3\log_{12} 10 < 2.7799$, and evaluate Schönhage's 1981 identity $\underline{R}(\langle 4, 1, 4 \rangle \oplus \langle 1, 9, 1 \rangle) \le 17$.
  3. Write a Python bisection solver solving $\sum_i (n_i m_i p_i)^{\tau / 3} = r$ for multiple classic decompositions and assert $\tau < 2.548$ for Schönhage's $17$-rank direct sum.
- **Links**: [Hint 9](./hints.md#hint-9) | [Solution 9](./solutions.md#solution-9)

---

### Problem 10: Strassen Homogenization & Monomial Degree Extraction <a id="problem-10"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [26.1 Arithmetic Circuits, VP & VNP](../01-arithmetic-circuits-vp-and-vnp/README.md)
- **Problem Focus**: Construct a circuit homogenizer splitting any size-$s$ circuit into homogeneous layers up to degree $D$, proving the $O(D^2 s)$ bound.
- **Statement**:
  1. Prove that every polynomial $f = \sum_{d=0}^D f_d$ computed by an arithmetic circuit $C$ of size $s$ admits a homogeneous circuit computing $(f_0, f_1, \dots, f_D)$ simultaneously of size $\le (D+1)^2 s$ (and prove why syntactic degree can exceed semantic degree when cancellations occur).
  2. Implement a Python DAG circuit homogenizer and verify exact homogeneous component extraction on $P(x_1, x_2, x_3) = (1 + x_1 + x_2 x_3)^3$ across degrees $d \in \{0, \dots, 6\}$.
- **Links**: [Hint 10](./hints.md#hint-10) | [Solution 10](./solutions.md#solution-10)

---

### Problem 11: Characteristic-$2$ Collapse & Failure of Valiant's Iff-Gadgets Mod $2$ <a id="problem-11"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [26.1 Arithmetic Circuits, VP & VNP](../01-arithmetic-circuits-vp-and-vnp/README.md)
- **Problem Focus**: Explain structurally why $\operatorname{perm}_n$ is $\mathbf{VNP}$-complete over $\operatorname{char}(\mathbb{F}) \neq 2$ yet collapses into $\mathbf{VP}$ over $\mathbb{F}_2$.
- **Statement**:
  1. Prove that $\det_n(A) \equiv \operatorname{perm}_n(A) \pmod 2$ for every $n \times n$ integer/binary matrix $A$, placing $\operatorname{perm}_n \in \mathbf{VP}$ over fields of characteristic $2$.
  2. Inspect Valiant's cycle-cover **iff-gadget** (which weights valid consistent traversals by $+4$ and invalid inconsistent traversals in cancelling pairs $+1 - 1 = 0$ or $2 \cdot (-1) + \dots$): explain precisely why every iff-gadget factor vanishes modulo $2$, blocking $\mathbf{VNP}$-completeness over $\mathbb{F}_2$.
  3. Verify $\operatorname{perm}(A) \equiv \det(A) \pmod 2$ across random $5 \times 5$ integer matrices in Python and contrast against $\operatorname{perm}(A) \bmod 3 \neq \det(A) \bmod 3$.
- **Links**: [Hint 11](./hints.md#hint-11) | [Solution 11](./solutions.md#solution-11)

---

## Level 5 — Doctoral-Level Research Preparation (2 Problems)

### Problem 12: Coppersmith–Winograd Tensor ($T_{\text{CW}, q}$) & $\underline{R}(T_{\text{CW}, q}) \le q + 2$ Proof <a id="problem-12"></a>
- **Difficulty**: `Level 5`
- **Sub-Branch**: [26.2 Tensor Rank, Border Rank & $\omega$](../02-tensor-rank-border-rank-and-omega/README.md)
- **Problem Focus**: Prove the exact border-rank upper bound $\underline{R}(T_{\text{CW}, q}) \le q + 2$ for both the little and big Coppersmith–Winograd tensors and verify $\varepsilon$-cancellation numerically.
- **Statement**:
  Define the Coppersmith–Winograd tensor $T_{\text{CW}, q} = \sum_{i=1}^q (x_0 y_i z_i + x_i y_0 z_i + x_i y_i z_0) + x_0 y_0 z_{q+1} + x_0 y_{q+1} z_0 + x_{q+1} y_0 z_0$.
  1. Prove that the $(q+2)$-term approximation:
     $$P_\varepsilon(X, Y, Z) = \sum_{i=1}^q \varepsilon^{-2}(x_0 + \varepsilon x_i)(y_0 + \varepsilon y_i)(z_0 + \varepsilon z_i) - \varepsilon^{-3}\left(x_0 + \varepsilon^2 \sum_{i=1}^q x_i\right)\left(y_0 + \varepsilon^2 \sum_{i=1}^q y_i\right)\left(z_0 + \varepsilon^2 \sum_{i=1}^q z_i\right) + (\varepsilon^{-3} - q\varepsilon^{-2})(x_0 + \varepsilon^3 x_{q+1})(y_0 + \varepsilon^3 y_{q+1})(z_0 + \varepsilon^3 z_{q+1})$$
     converges to $T_{\text{CW}, q}$ as $\varepsilon \to 0$ with $O(\varepsilon)$ error, proving $\underline{R}(T_{\text{CW}, q}) \le q + 2$.
  2. Derive the zero-th level Laser Method bound on $T_{\text{CW}, q}^{\otimes 1}$ (without Salem–Spencer powering) and verify $\underline{R}(T_{\text{CW}, 3}) \le 5$ over exact `Fraction` in Python across $\varepsilon \in \{10^{-2}, 10^{-4}, 10^{-6}\}$.
- **Links**: [Hint 12](./hints.md#hint-12) | [Solution 12](./solutions.md#solution-12)

---

### Problem 13: Partial-Derivative & Shifted-Partial-Derivative Rank Lower Bounds (`LST 2025`) <a id="problem-13"></a>
- **Difficulty**: `Level 5`
- **Sub-Branch**: [26.3 PIT, Algebraic Lower Bounds & GCT](../03-pit-algebraic-lower-bounds-and-gct/README.md)
- **Problem Focus**: Prove subadditivity of the shifted partial-derivative dimension $\Gamma_{k,\ell}(P) = \dim \mathcal{M}_{k,\ell}(P)$ and separate depth-3 $\Sigma\Pi\Sigma$ circuits from $\mathbf{IMM}_{n,d}$ / elementary symmetric polynomials.
- **Statement**:
  For $P \in \mathbb{F}[x_1, \dots, x_n]$, define $\mathcal{M}_{k,\ell}(P) = \operatorname{span}\{ \vec{x}^\beta \cdot \partial^\alpha P : |\alpha| = k, \; |\beta| \le \ell \}$ and $\Gamma_{k,\ell}(P) = \dim_{\mathbb{F}} \mathcal{M}_{k,\ell}(P)$.
  1. Prove subadditivity $\Gamma_{k,\ell}(P + Q) \le \Gamma_{k,\ell}(P) + \Gamma_{k,\ell}(Q)$ and upper bound $\Gamma_{k,\ell}(T)$ for a single depth-2 product gate $T = \prod_{j=1}^D L_j(\vec{x})$ of linear forms $L_j$: show $\Gamma_{k,\ell}(T) \le \binom{D}{k} \binom{n + \ell}{\ell}$ (and compare with $D$-fold set-multilinear word-design relative rank in Limaye–Srinivasan–Tavenas *J. ACM* 2025, `10.1145/3734215`).
  2. Compute exact ranks of the $(k, \ell)$-shifted-partial matrix over $\mathbb{F}_{101}$ in Python for a sum of $s$ products of linear forms versus the elementary symmetric polynomial $e_4(x_1, \dots, x_8)$, confirming strict rank separation.
- **Links**: [Hint 13](./hints.md#hint-13) | [Solution 13](./solutions.md#solution-13)

---

## Level 6 — Frontier Research Challenges (2 Problems)

### Problem 14: Laser Method Barriers (`AFL 2015`, `AW 2018`) & Asymmetric Optimization (`Alman et al. 2025` / `Dupont et al. 2026`) <a id="problem-14"></a>
- **Difficulty**: `Level 6`
- **Sub-Branch**: [26.2 Tensor Rank, Border Rank & $\omega$](../02-tensor-rank-border-rank-and-omega/README.md) / [Dossier 7](../../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md#dossier-7-matrix-multiplication-exponent-omega--2-and-the-laser-method-barrier)
- **Problem Focus**: Analyze why CW-power Laser Method analysis stalls above $2.168$ (`Alman–Williams`) and $2.3078$ (`Ambainis–Filmus–Le Gall`), and compute the single-power $k=1,2$ entropy optimization vs. asymmetric block combination loss.
- **Statement**:
  1. Explain the two-step Laser Method on $T_{\text{CW}, q}^{\otimes k}$: (a) how Salem–Spencer 3-AP-free hashing isolates compatible sub-tensor blocks $(T_{ijk})$ without losing more than $2^{o(k)}$ terms, and (b) why in **Ambainis–Filmus–Le Gall (STOC 2015)** / **Alman–Williams (FOCS 2018)**, forcing the same marginal distribution over the three tensor modes $(X, Y, Z)$ leaves excess "broken" sub-tensors whose entropy cannot convert into matrix multiplication, creating the $2.3078$ and $2.168$ barriers.
  2. Summarize how **Alman et al. (SODA 2025, $\omega < 2.371339$)** and **`[Preprint (arXiv)]` Dupont et al. (2026, `arXiv:2608.16884`, $\omega < 2.371177$)** recover extra exponent savings via asymmetric marginal probabilities and Sinkhorn combination-loss optimization without breaking the CW tensor family.
  3. Implement a convex/grid optimizer in Python computing the exact 1st-power Coppersmith–Winograd laser exponent $\omega(q)$ across $q \in \{1, \dots, 12\}$ via $\min_{p_0, p_1, p_2} \dots$ and verify the optimal $q = 6$ ($1$-st power) minimum $< 2.388$ vs. symmetric/asymmetric tradeoffs.
- **Links**: [Hint 14](./hints.md#hint-14) | [Solution 14](./solutions.md#solution-14)

---

### Problem 15: Kabanets–Impagliazzo PIT Equivalence & GCT Multiplicity vs. Occurrence Obstructions (`BIP 2019`) <a id="problem-15"></a>
- **Difficulty**: `Level 6`
- **Sub-Branch**: [26.3 PIT, Algebraic Lower Bounds & GCT](../03-pit-algebraic-lower-bounds-and-gct/README.md) / [Dossier 13](../../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md#dossier-13-deterministic-polynomial-identity-testing-and-algebraic-circuit-lower-bounds)
- **Problem Focus**: Reconstruct the downward self-reducibility PIT check of $\operatorname{perm}_n$ in Kabanets–Impagliazzo (2004) and contrast GCT occurrence obstructions (`Bürgisser–Ikenmeyer–Panova 2019`) against multiplicity separations.
- **Statement**:
  1. Show precisely how a deterministic polynomial-time white-box $\mathrm{PIT}$ oracle allows an $\mathrm{NP}$ verifier to certify that a guessed arithmetic circuit $C_n$ computes $\operatorname{perm}_n(X)$ identically for all $X$ (using Laplace expansion $\operatorname{perm}_k(X) = \sum_{j=1}^k X_{1j} \operatorname{perm}_{k-1}(X_{1,j})$), and explain why this bridges $\mathrm{PIT} \in \mathrm{P}$ to circuit lower bounds.
  2. State the **Bürgisser–Ikenmeyer–Panova (*J. AMS* 2019, DOI `10.1090/jams/908`)** No-Occurrence Theorem ($m \ge n^{25}$) and explain why every representation $V_\lambda$ occurring in $\mathbb{C}[\overline{\mathrm{GL}_{m^2}\cdot x_{11}^{m-n}\operatorname{perm}_n}]$ also occurs in $\mathbb{C}[\overline{\mathrm{GL}_{m^2}\cdot \det_m}]$, forcing GCT to test strict **multiplicity** inequalities $m_\lambda(\operatorname{perm}) > m_\lambda(\det)$.
  3. Implement a deterministic white-box symbolic downward-self-reducibility verifier in Python (via randomized Schwartz–Zippel / exact polynomial check on $n = 2, 3, 4$) detecting injected sign bugs in faulty permanent circuits, and check $\mathfrak{sl}_2$-weight multiplicities on symmetric powers $\operatorname{Sym}^d(\operatorname{Sym}^2 \mathbb{C}^2)$ as a finite-dimensional toy analogue of plethysm multiplicities vs. support.
- **Links**: [Hint 15](./hints.md#hint-15) | [Solution 15](./solutions.md#solution-15)
