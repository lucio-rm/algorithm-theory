# Convex Hierarchies: SDP & Sum-of-Squares (SoS) — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/convex-hierarchies-sdp-and-sos`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Positive Semidefinite Matrix Verification & Gram Factorization
- **Difficulty**: `Level 0`
- **Problem Focus**: Verify PSD property for a 3x3 matrix via Sylvester's criterion, Cholesky factorization, and Gram vectors.
- **Audit Criteria**: Trace, determinant, and Cholesky matrix L verified.
- **Statement**:
  Let $A \in \mathbb{S}^3$ be the symmetric matrix:
  $$A = \begin{pmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{pmatrix}$$
  1. **(a)** Apply Sylvester's criterion to verify that $A \succ 0$ (strictly positive definite) by computing all three leading principal minors $\Delta_1, \Delta_2, \Delta_3$. Compute the trace $\text{Tr}(A)$ and determinant $\det(A)$.
  2. **(b)** Compute the exact lower-triangular Cholesky factor $L = (L_{ij})$ with positive diagonal entries such that $A = L L^T$.
  3. **(c)** Extract the Gram vectors $v_1, v_2, v_3 \in \mathbb{R}^3$ given by the rows of $L$. Verify that $\langle v_i, v_j \rangle = A_{ij}$ for all $1 \le i, j \le 3$, and determine the lengths $\|v_i\|$ and angles $\theta_{ij} = \arccos(\frac{\langle v_i, v_j \rangle}{\|v_i\| \|v_j\|})$.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Compute $\Delta_1 = 4$, $\Delta_2 = 4 \cdot 5 - 2^2 = 16$, and $\Delta_3 = \det(A) = 4(30 - 9) - 2(12 - 6) + 2(6 - 10) = 84 - 12 - 8 = 64$. For the Cholesky factor $L$, solve $L_{11} = \sqrt{4} = 2$, $L_{21} = A_{21}/L_{11} = 1$, $L_{22} = \sqrt{A_{22} - L_{21}^2} = \sqrt{5 - 1} = 2$, and proceed sequentially.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Goemans-Williamson 0.87856 Hyperplane Rounding
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the randomized hyperplane rounding algorithm for Max-Cut, proving the Grothendieck angle identity and bounding the approximation ratio.
- **Audit Criteria**: Sign vector extraction and expected edge cut probability $\frac{\arccos(\langle v_u, v_v \rangle)}{\pi}$ verified.
- **Statement**:
  Let $G = (V, E)$ be an undirected graph with unit edge weights, and let $\{v_u\}_{u \in V} \subset S^{d-1}$ be an optimal solution to the Goemans-Williamson vector Max-Cut relaxation:
  $$\text{val}_{\text{SDP}} = \max_{\{v_u \in S^{d-1}\}} \frac{1}{2} \sum_{(u, v) \in E} (1 - \langle v_u, v_v \rangle)$$
  The randomized rounding algorithm samples $r \sim \mathcal{N}(0, I_d)$ uniformly from the Gaussian distribution on $\mathbb{R}^d$ and assigns discrete cuts $x_u = \text{sgn}(\langle v_u, r \rangle) \in \{-1, +1\}$.
  1. **(a)** Prove Grothendieck's angle identity: for any two unit vectors $u, v \in S^{d-1}$ with angle $\theta = \arccos(\langle u, v \rangle)$, the probability that the random hyperplane separates $u$ and $v$ is:
     $$\Pr[\text{sgn}(\langle u, r \rangle) \ne \text{sgn}(\langle v, r \rangle)] = \frac{\theta}{\pi} = \frac{\arccos(\langle u, v \rangle)}{\pi}$$
  2. **(b)** Analyze the rounding ratio function $g(\theta) = \frac{2\theta}{\pi(1 - \cos\theta)}$ for $\theta \in (0, \pi]$. Prove that $g(\theta)$ achieves its unique minimum on $(0, \pi)$ at the root of $1 - \cos\theta = \theta\sin\theta$, and compute the minimum value $\alpha_{\text{GW}} = \min_{\theta \in (0, \pi]} g(\theta) \approx 0.878567$.
  3. **(c)** For the triangle $C_3$, the optimal vector configuration has pairwise angles $\theta = 2\pi/3$. Compute the exact SDP objective $\text{val}_{\text{SDP}}(C_3)$, the expected cut produced by rounding $\mathbb{E}[|\text{Cut}|]$, and compare against the maximum discrete cut $\text{OPT}(C_3) = 2$.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
For part (a), project the random vector $r$ onto the 2D plane spanned by $u$ and $v$. The normalized projection is uniformly distributed on the unit circle $S^1$. The hyperplane separates $u$ and $v$ if and only if the normal falls into the two circular arcs of angle $\theta$ orthogonal to the segment between $u$ and $v$, giving probability $2\theta / (2\pi) = \theta/\pi$. For part (b), differentiate $g(\theta)$ to find $g'(\theta) = \frac{2}{\pi(1-\cos\theta)^2} [1 - \cos\theta - \theta\sin\theta]$.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Max-Cut SDP Relaxation & Dual Formulation
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the Max-Cut primal SDP and derive its dual SDP via Lagrangian multipliers, verifying zero duality gap on C_5.
- **Audit Criteria**: Slater's condition and strong duality gap zero verified.
- **Statement**:
  Let $G = (V, E)$ be an undirected graph with Laplacian matrix $L_G = D - A$. The Goemans-Williamson primal SDP is:
  $$\max \frac{1}{4} \langle L_G, X \rangle \quad \text{s.t.} \quad X_{ii} = 1 \; (\forall i \in V), \quad X \succeq 0$$
  1. **(a)** Derive the Lagrange dual problem by introducing dual multipliers $\gamma \in \mathbb{R}^V$ for the diagonal constraints $X_{ii} = 1$. Show that the dual SDP is:
     $$\min \sum_{i \in V} \gamma_i \quad \text{s.t.} \quad \text{diag}(\gamma) - \frac{1}{4} L_G \succeq 0$$
  2. **(b)** State Slater's constraint qualification for semidefinite programming. Prove that the identity matrix $X = I_n$ is a strictly feasible primal point ($I_n \succ 0$), and construct a strictly feasible dual point $\gamma$, certifying that strong duality holds with zero duality gap.
  3. **(c)** For the 5-cycle $C_5$, the optimal primal Gram matrix has entries $X_{ij} = \cos\left(\frac{4\pi(i - j)}{5}\right)$. Find the optimal analytical dual certificate $\gamma^* \in \mathbb{R}^5$, verify that $\text{diag}(\gamma^*) - \frac{1}{4} L_{C_5} \succeq 0$, and verify that the primal and dual optimal objectives both equal $\frac{5(5 + \sqrt{5})}{8} \approx 4.5225$.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
The Lagrangian is $\mathcal{L}(X, \gamma, Z) = \frac{1}{4} \langle L_G, X \rangle + \sum_i \gamma_i (1 - X_{ii}) + \langle Z, X \rangle = \sum_i \gamma_i + \langle \frac{1}{4}L_G - \text{diag}(\gamma) + Z, X \rangle$. Stationarity requires $Z = \text{diag}(\gamma) - \frac{1}{4} L_G \succeq 0$. For $C_5$, symmetry implies $\gamma_i = \gamma_0$ for all $i$. The eigenvalues of $L_{C_5}$ are $\lambda_k = 2 - 2\cos(2\pi k/5)$, so the maximum eigenvalue of $\frac{1}{4} L_{C_5}$ determines $\gamma_0$.
</details>

---

### Exercise 4: Grothendieck's Inequality & Matrix Bipartitioning
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate Grothendieck's inequality for bipartite graphs and sign matrices, auditing Krivine's rounding.
- **Audit Criteria**: Krivine's rounding function and K_G <= pi/(2 ln(1 + sqrt(2))) analyzed.
- **Statement**:
  Grothendieck's inequality asserts that there exists a universal constant $K_G \in [1, \frac{\pi}{2 \ln(1 + \sqrt{2})}]$ such that for every matrix $A \in \mathbb{R}^{m \times n}$:
  $$\max_{u_i, v_j \in S^{d-1}} \sum_{i=1}^m \sum_{j=1}^n A_{ij} \langle u_i, v_j \rangle \le K_G \max_{x_i, y_j \in \{-1, +1\}} \sum_{i=1}^m \sum_{j=1}^n A_{ij} x_i y_j$$
  1. **(a)** Consider the $2 \times 2$ matrix $A = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$. Compute the exact discrete maximum $\text{OPT}_{\text{disc}} = \max_{x, y \in \{-1, +1\}^2} x^T A y$.
  2. **(b)** Formulate the continuous vector relaxation for matrix $A$. Show that choosing unit vectors $u_1 = (1, 0), u_2 = (0, 1)$ and $v_1 = \frac{1}{\sqrt{2}}(1, 1), v_2 = \frac{1}{\sqrt{2}}(1, -1)$ yields objective value $2\sqrt{2} \approx 2.8284$. Deduce that $K_G \ge \sqrt{2} \approx 1.4142$.
  3. **(c)** In Krivine's (1979) rounding scheme, vectors are mapped via $f(x) = \sin(c x)$ for a scaling parameter $c > 0$. Explain how this choice cancels the non-linear terms in the Taylor series expansion of $\frac{2}{\pi}\arcsin(\langle u_i, v_j \rangle)$ to yield the upper bound $K_G \le \frac{\pi}{2 \ln(1 + \sqrt{2})} \approx 1.7822$.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
For (a), test all 4 combinations of $x \in \{-1, 1\}^2$. For $x = (1, 1)^T$, $x^T A = (2, 0)$, so $\max_y x^T A y = 2$. For $x = (1, -1)^T$, $x^T A = (0, 2)$, so max is 2. For (b), $\langle u_1, v_1 \rangle + \langle u_1, v_2 \rangle + \langle u_2, v_1 \rangle - \langle u_2, v_2 \rangle = \frac{1}{\sqrt{2}}(1 + 1 + 1 - (-1)) = \frac{4}{\sqrt{2}} = 2\sqrt{2}$.
</details>

---

### Exercise 5: Lovasz Theta Function on Pentagram C_5
- **Difficulty**: `Level 2`
- **Problem Focus**: Compute vartheta(C_5) analytically using Lovasz's orthonormal umbrella representation and verify the Sandwich Theorem.
- **Audit Criteria**: Sandwich theorem alpha(G) <= vartheta(G) <= chi(G_bar) verified.
- **Statement**:
  Let $G = (V, E)$ be a graph. An **orthonormal representation** of $G$ is a collection of unit vectors $\{v_i\}_{i \in V} \subset S^{d-1}$ such that $\langle v_i, v_j \rangle = 0$ whenever $(i, j) \notin E$ (non-adjacent vertices are orthogonal). Lovász's theta function is defined as:
  $$\vartheta(G) = \min_{c \in S^{d-1}, \{v_i\}} \max_{i \in V} \frac{1}{\langle c, v_i \rangle^2}$$
  1. **(a)** For the 5-cycle $C_5$, construct the symmetrical 3D umbrella representation: place the handle along the $z$-axis $c = (0, 0, 1)^T$ and let the 5 rib vectors be:
     $$v_k = \begin{pmatrix} \sin\phi \cos\left(\frac{2\pi k}{5}\right) \\ \sin\phi \sin\left(\frac{2\pi k}{5}\right) \\ \cos\phi \end{pmatrix}, \quad k \in \{0, 1, 2, 3, 4\}$$
     Using the orthogonality condition $\langle v_0, v_2 \rangle = 0$ for non-adjacent vertices, prove that $\cos^2\phi = \frac{1}{\sqrt{5}}$.
  2. **(b)** From the handle projection $\langle c, v_k \rangle = \cos\phi$, deduce that $\vartheta(C_5) = \frac{1}{\cos^2\phi} = \sqrt{5} \approx 2.23607$.
  3. **(c)** State the Lovász Sandwich Theorem: $\alpha(G) \le \vartheta(G) \le \chi(\overline{G})$, where $\alpha(G)$ is the independence number and $\chi(\overline{G})$ is the chromatic number of the complement graph. Compute $\alpha(C_5)$ and $\chi(\overline{C_5})$, and verify that the sandwich inequalities hold strictly for $C_5$.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
The non-adjacent vertices 0 and 2 have angle difference $\Delta\theta = 4\pi/5$. Their inner product is $\langle v_0, v_2 \rangle = \sin^2\phi \cos(4\pi/5) + \cos^2\phi = (1 - \cos^2\phi)\cos(4\pi/5) + \cos^2\phi = 0$. Solve for $\cos^2\phi = \frac{-\cos(4\pi/5)}{1 - \cos(4\pi/5)}$. Since $\cos(4\pi/5) = -\frac{\sqrt{5}+1}{4}$, algebraic simplification yields $\cos^2\phi = \frac{1}{\sqrt{5}}$.
</details>

---

### Exercise 6: Level-2 Lasserre / SoS Moment Matrix Construction
- **Difficulty**: `Level 2`
- **Problem Focus**: Construct the pseudo-distribution moment matrix for d=1 and d=2 on 3 boolean variables and audit PSD conditions.
- **Audit Criteria**: Moment matrix positive semidefiniteness M_d >= 0 verified.
- **Statement**:
  Let $x = (x_1, x_2, x_3) \in \{-1, +1\}^3$ be Boolean variables. A degree-2 pseudo-expectation $\tilde{\mathbb{E}} : \mathbb{R}[x]_{\le 2} \to \mathbb{R}$ is a linear functional satisfying $\tilde{\mathbb{E}}[1] = 1$ and $\tilde{\mathbb{E}}[p(x)^2] \ge 0$ for all polynomials $p$ of degree $\le 1$.
  1. **(a)** Let $[x]_{\le 1} = (1, x_1, x_2, x_3)^T$ be the basis of monomials of degree $\le 1$. Define the moment matrix $M_1(\tilde{\mathbb{E}}) = \tilde{\mathbb{E}}\left[ [x]_{\le 1} [x]_{\le 1}^T \right] \in \mathbb{S}^4$. Express all entries of $M_1$ in terms of marginal pseudo-moments $\mu_i = \tilde{\mathbb{E}}[x_i]$ and pairwise pseudo-correlations $\rho_{ij} = \tilde{\mathbb{E}}[x_i x_j]$, using the Boolean identity $x_i^2 = 1$.
  2. **(b)** Suppose the pseudo-distribution is fully symmetric: $\mu_i = 0$ for all $i$, and $\rho_{ij} = \rho$ for all $i \ne j$. Write down the resulting $4 \times 4$ matrix $M_1(\rho)$ and compute its eigenvalues analytically as a function of $\rho$.
  3. **(c)** Determine the exact range of $\rho$ for which $M_1(\rho) \succeq 0$. Prove that while pairwise consistency requires only $\rho \in [-1, 1]$, the PSD condition enforces $\rho \ge -1/2$. Explain how this constraint is equivalent to the Cauchy-Schwarz inequality on $\tilde{\mathbb{E}}\left[\left(\sum_{i=1}^3 x_i\right)^2\right] \ge 0$.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
The moment matrix has block structure $\begin{pmatrix} 1 & 0 \\ 0 & R \end{pmatrix}$, where $R = (1 - \rho) I_3 + \rho J_3$. The eigenvalues of $R$ are $1 + 2\rho$ (with eigenvector $(1, 1, 1)^T$) and $1 - \rho$ (multiplicity 2). For PSDness, we require $1 + 2\rho \ge 0 \implies \rho \ge -1/2$, and $1 - \rho \ge 0 \implies \rho \le 1$.
</details>

---

### Exercise 7: Karger-Motwani-Sudan (KMS) Coloring via SDP Rounding
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the vector 3-coloring SDP relaxation and analyze random hyperplane rounding to color 3-colorable graphs.
- **Audit Criteria**: Vector chromatic number and $O(n^{1 - 3/(k+1)})$ coloring performance analyzed.
- **Statement**:
  A graph $G = (V, E)$ is 3-colorable if there exists a valid coloring $c : V \to \{1, 2, 3\}$. The vector 3-coloring SDP relaxation assigns unit vectors $v_u \in S^{n-1}$ to vertices subject to:
  $$\langle v_u, v_v \rangle \le -\frac{1}{2} \quad \forall (u, v) \in E$$
  1. **(a)** Prove that every valid 3-coloring gives a feasible solution to this SDP: map color 1 to $(1, 0)$, color 2 to $(-1/2, \sqrt{3}/2)$, and color 3 to $(-1/2, -\sqrt{3}/2)$. Show that $\langle v_u, v_v \rangle = \cos(2\pi/3) = -1/2$ for every edge $(u, v) \in E$.
  2. **(b)** In the KMS algorithm, $t$ independent random Gaussian vectors $r_1, \dots, r_t \sim \mathcal{N}(0, I_n)$ are sampled, partitioning the vertices into $2^t$ color classes according to the signature vector $\text{sig}(u) = (\text{sgn}(\langle v_u, r_1 \rangle), \dots, \text{sgn}(\langle v_u, r_t \rangle))$. Prove that for any edge $(u, v) \in E$, the probability that $u$ and $v$ receive the exact same color signature is at most $(1/3)^t$.
  3. **(c)** Let $\Delta$ be the maximum degree of $G$. Show that choosing $t = \lceil \log_3(2\Delta) \rceil$ ensures the expected number of monochromatic edges in each color class is at most $|V|/4$. Explain how combining this with recursive coloring of high-degree vertices yields a polynomial-time coloring with $\tilde{O}(n^{0.386})$ colors.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
For part (b), by Goemans-Williamson angle rounding, two vectors with angle $\theta \ge 2\pi/3$ have probability of being separated by a single random hyperplane equal to $\theta/\pi \ge 2/3$. The probability that a single hyperplane DOES NOT separate them is $1 - \theta/\pi \le 1/3$. Since the $t$ hyperplanes are independent, $\Pr[\text{sig}(u) = \text{sig}(v)] = (1 - \theta/\pi)^t \le (1/3)^t$.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Unique Games Conjecture & Khot's SDP Integrality Gap
- **Difficulty**: `Level 4`
- **Problem Focus**: Dissect Khot-Kindler-Mossel-O'Donnell (2007) integrality gap construction for Max-Cut and the Majority is Stablest theorem.
- **Audit Criteria**: Noise stability $\mathbb{S}_\rho(\text{Maj}) = 1 - \frac{2}{\pi}\arccos(\rho)$ and UGC hardness bound $\alpha_{\text{GW}}$ verified.
- **Statement**:
  The Unique Games Conjecture (UGC, Khot 2002) implies that the Goemans-Williamson approximation ratio $\alpha_{\text{GW}} \approx 0.878567$ is optimal for Max-Cut: approximating Max-Cut within $\alpha_{\text{GW}} + \epsilon$ is NP-hard for any $\epsilon > 0$.
  1. **(a)** For a Boolean function $f : \{-1, +1\}^n \to \{-1, +1\}$ and correlation parameter $\rho \in [-1, 1]$, define the noise stability $\mathbb{S}_\rho(f) = \mathbb{E}_{x, y}[f(x) f(y)]$, where $x \sim \{-1, +1\}^n$ uniformly and $y$ is obtained by setting $y_i = x_i$ with probability $\frac{1+\rho}{2}$ and $y_i = -x_i$ with probability $\frac{1-\rho}{2}$. Express $\mathbb{S}_\rho(f)$ in terms of the Fourier coefficients $\hat{f}(S)$.
  2. **(b)** The Majority function $\text{Maj}_n(x) = \text{sgn}\left(\sum_{i=1}^n x_i\right)$ on $n$ odd variables maximizes noise stability among all balanced functions with low influences. State Sheppard's formula:
     $$\lim_{n \to \infty} \mathbb{S}_\rho(\text{Maj}_n) = 1 - \frac{2}{\pi} \arccos(\rho)$$
     and verify this formula for $\rho = 0$, $\rho = 1$, and $\rho = -1$.
  3. **(c)** Explain how the KKMO reduction constructs a Max-Cut graph from a Unique Games instance such that the SDP relaxation achieves value $\frac{1 - \rho}{2}$, while any discrete cut achieves at most $\frac{1 - \mathbb{S}_\rho(\text{Maj})}{2} = \frac{\arccos(\rho)}{\pi}$. Deduce why the ratio matches the Goemans-Williamson minimum $\alpha_{\text{GW}}$.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
In the Fourier domain, $f(x) = \sum_S \hat{f}(S) \chi_S(x)$. The noise operator acts as $T_\rho \chi_S(x) = \rho^{|S|} \chi_S(x)$, so $\mathbb{S}_\rho(f) = \langle f, T_\rho f \rangle = \sum_S \rho^{|S|} \hat{f}(S)^2$. For Sheppard's formula, at $\rho = 0$, $\arccos(0) = \pi/2$, so $\mathbb{S}_0 = 1 - (2/\pi)(\pi/2) = 0$. At $\rho = 1$, $\arccos(1) = 0$, giving $\mathbb{S}_1 = 1$. At $\rho = -1$, $\arccos(-1) = \pi$, giving $\mathbb{S}_{-1} = -1$.
</details>

---

### Exercise 9: Sum-of-Squares Degree Lower Bound for 3-XOR
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze Grigoriev (2001) and Schoenebeck (2008) degree-Omega(n) SoS lower bound for random 3-XOR.
- **Audit Criteria**: Pseudo-expectation construction over F_2 linear constraints verified.
- **Statement**:
  A random 3-XOR instance $\mathcal{I}$ over $n$ Boolean variables $x_1, \dots, x_n \in \{-1, +1\}$ consists of $m = c n$ constraints of the form $x_{i} x_{j} x_{k} = b_r$, where $b_r \in \{-1, +1\}$ and the triplets are chosen uniformly at random.
  1. **(a)** By an expansion argument, if $c > 1$, an unsatisfiable sub-instance exists with high probability, and any assignment satisfies at most $\frac{1}{2} + o(1)$ of the constraints. Formulate the Sum-of-Squares degree-$d$ refutation program for 3-XOR.
  2. **(b)** Grigoriev and Schoenebeck construct a degree-$d$ pseudo-expectation $\tilde{\mathbb{E}}$ on $\mathcal{I}$ as follows: for any monomial $x_S = \prod_{i \in S} x_i$, if $x_S$ can be derived from $\le d$ constraints in $\mathcal{I}$ via $\mathbb{F}_2$-Gaussian elimination, set $\tilde{\mathbb{E}}[x_S] = b_S$ (the unique derived parity value); otherwise set $\tilde{\mathbb{E}}[x_S] = 0$. Prove that $\tilde{\mathbb{E}}$ satisfies $\tilde{\mathbb{E}}[x_i x_j x_k] = b_r$ for every constraint in $\mathcal{I}$.
  3. **(c)** State why the moment matrix $M_{d/2}(\tilde{\mathbb{E}})$ is positive semidefinite when the constraint hypergraph is a high-girth boundary expander, and deduce that SoS of degree $d = \Omega(n)$ certifies that 100% of the equations are satisfiable, failing to refute unsatisfiability.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
The key property of boundary expanders is that any linear combination of $\le d$ constraints involves a linear number of variables that appear in exactly one constraint. Thus, no linear dependency (contradiction $1 = -1$) can be formed within $d$ steps. Because the kernel of the moment matrix contains no contradictory constraints, the matrix is diagonally dominant / block-diagonal positive semidefinite.
</details>

---

### Exercise 10: Sherali-Adams vs. Lasserre Hierarchy Separation
- **Difficulty**: `Level 4`
- **Problem Focus**: Construct a concrete instance demonstrating that degree-Omega(n) Sherali-Adams fails while degree-2 Lasserre succeeds.
- **Audit Criteria**: Degree-2 Lasserre refutation vs. Omega(n)-round Sherali-Adams persistence verified.
- **Statement**:
  The Sherali-Adams (SA) hierarchy produces linear programming relaxations by multiplying constraints by subsets of variables, while the Lasserre / Sum-of-Squares (SoS) hierarchy incorporates positive semidefinite moment matrix constraints.
  1. **(a)** For the odd cycle $C_5$ with vertices $\{1, 2, 3, 4, 5\}$, formulate the independent set polytope: $x_u + x_v \le 1$ for all $(u, v) \in E$, $x_u \ge 0$. Prove that the level-1 Sherali-Adams LP allows the fractional solution $x_u = 1/2$ for all $u$, yielding objective value $\sum_{u=1}^5 x_u = 2.5 > \alpha(C_5) = 2$.
  2. **(b)** Prove that for any odd cycle $C_{2k+1}$, Sherali-Adams requires at least $k$ rounds of lifting to derive the odd-cycle inequality $\sum_{u \in V(C)} x_u \le k$.
  3. **(c)** In contrast, formulate the level-1 Lasserre (Goemans-Williamson / Lovász theta) relaxation for $C_{2k+1}$. Prove that the PSD condition on the moment matrix $M_1 \succeq 0$ strictly separates the fractional point $x = \mathbf{1}/2$ from the integral hull for every odd cycle in just 1 round!

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
In Sherali-Adams, any local subset of size $\le k$ on an odd cycle looks like a collection of paths, which is bipartite. Bipartite graphs have integral fractional independent set polytopes, so local probability distributions exist that set all marginals to $1/2$. In Lasserre, the moment matrix requires global Gram vector representations; the Gram vectors cannot achieve $\langle v_u, v_v \rangle \le -1$ on a cycle of odd length without violating positive semidefiniteness.
</details>

---

### Exercise 11: SoS Proofs for Tensor PCA & High-Dimensional Robust Statistics
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze certifiable sub-Gaussianity and degree-4 SoS algorithms for robust mean estimation in high dimensions.
- **Audit Criteria**: Certifiable bounded 4th moments and outlier filtering verified.
- **Statement**:
  Let $X_1, \dots, X_N \in \mathbb{R}^d$ be $N$ samples, of which $(1 - \epsilon)N$ are drawn from a standard Gaussian distribution $\mathcal{N}(\mu, I_d)$ and $\epsilon N$ are arbitrary adversarial outliers.
  1. **(a)** A distribution $D$ on $\mathbb{R}^d$ is certifiably sub-Gaussian with degree 4 if for every unit vector $v \in S^{d-1}$, the 4th moment satisfies the polynomial identity $\mathbb{E}_{X \sim D}[\langle v, X - \mu \rangle^4] \le 3 \|v\|^4$. Express this as a Sum-of-Squares certificate in the variable $v$.
  2. **(b)** Formulate the degree-4 SoS program for robust mean estimation: variables $w_1, \dots, w_N \in [0, 1]$ represent sample weights with $\sum_{i=1}^N w_i = (1 - \epsilon)N$, and an indeterminate vector $\mu \in \mathbb{R}^d$ represents the true mean. Formulate the degree-4 moment constraints that enforce certifiable 4th-moment boundedness on the weighted sample set.
  3. **(c)** Detail the spectral filtering rounding algorithm: compute the empirical covariance $\Sigma_w = \frac{1}{(1-\epsilon)N} \sum_{i=1}^N w_i (X_i - \mu_w)(X_i - \mu_w)^T$. Prove that if the top eigenvalue $\lambda_{\max}(\Sigma_w) \le 1 + O(\epsilon)$, the error $\|\mu_w - \mu\|_2 \le O(\epsilon)$, achieving the information-theoretically optimal error rate independent of dimension $d$.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Gaussian 4th moments satisfy $\mathbb{E}[\langle v, X - \mu \rangle^4] = 3 (\mathbb{E}[\langle v, X - \mu \rangle^2])^2 = 3 \|v\|^4$. In SoS, this is certified by showing that $3 \|v\|^4 - \langle v, X - \mu \rangle^4$ is a sum of squares modulo the sample identities. For part (c), if the covariance has eigenvalue $> 1 + c\epsilon$, projecting data onto the principal eigenvector isolates the outliers, which must contribute disproportionately to the variance.
</details>

---

### Exercise 12: Positivstellensatz & Putinar's Strict Positivity Nullstellensatz
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate Putinar's Positivstellensatz, Archimedean quadratic modules, and Gram matrix formulation for polynomial optimization.
- **Audit Criteria**: Gram matrix PSD factorization $p(x) = \sum q_i(x)^2$ verified.
- **Statement**:
  Let $K = \{x \in \mathbb{R}^n : g_1(x) \ge 0, \dots, g_m(x) \ge 0\}$ be a basic closed semi-algebraic set. The **quadratic module** generated by $g = (g_1, \dots, g_m)$ is:
  $$\mathcal{M}(g) = \left\{ \sigma_0(x) + \sum_{j=1}^m \sigma_j(x) g_j(x) : \sigma_0, \dots, \sigma_m \text{ are sums of squares} \right\}$$
  1. **(a)** Define the Archimedean property for $\mathcal{M}(g)$: there exists $R > 0$ such that $R - \|x\|_2^2 \in \mathcal{M}(g)$. State Putinar's Positivstellensatz (1993): if $\mathcal{M}(g)$ is Archimedean and $f(x) > 0$ for all $x \in K$, then $f \in \mathcal{M}(g)$.
  2. **(b)** Contrast Putinar's Positivstellensatz with Schmüdgen's Positivstellensatz (1991). Explain why Putinar's representation uses only $m+1$ SoS multipliers rather than the $2^m$ products of generators in Schmüdgen's preordering, yielding a tractable SDP hierarchy.
  3. **(c)** Consider the univariate polynomial $p(x) = x^4 - 2x^2 + 2$. Formulate the Gram matrix linear equations for $p(x) = (1, x, x^2) Q (1, x, x^2)^T$ over $Q \in \mathbb{S}^3$. Find a positive definite matrix $Q \succ 0$ satisfying these equations, and compute its Cholesky decomposition to write $p(x)$ explicitly as a sum of squares of polynomials.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
Expanding $(1, x, x^2) Q (1, x, x^2)^T$ yields coefficients: $Q_{00} = 2$, $2Q_{01} = 0$, $2Q_{02} + Q_{11} = -2$, $2Q_{12} = 0$, $Q_{22} = 1$. Let $Q_{02} = \lambda$. Then $Q_{11} = -2 - 2\lambda$. For $Q \succeq 0$, we need $Q_{00} > 0$, $Q_{00} Q_{11} > 0$, and $\det(Q) \ge 0$. Choosing $\lambda = -2$ gives $Q_{11} = 2$, and $Q = \begin{pmatrix} 2 & 0 & -2 \\ 0 & 2 & 0 \\ -2 & 0 & 1 \end{pmatrix}$, but $2 \cdot 1 - (-2)^2 = -2 < 0$. Instead, notice $p(x) = (x^2 - 1)^2 + 1$, corresponding to $\lambda = -1$, $Q_{11} = 0$? No, $(x^2 - 1)^2 + 1 = x^4 - 2x^2 + 2$. Its Gram matrix with basis $(1, x^2)$ is $\begin{pmatrix} 2 & -1 \\ -1 & 1 \end{pmatrix} \succ 0$.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Khot's Unique Games Conjecture: Status & Modern Progress
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit the 2-to-2 Games Theorem (Khot, Minzer, Safra 2018), Grassmann graph invariance, and the UGC frontier.
- **Audit Criteria**: 2-to-2 vs. 1-to-1 projection constraints and SDP value gap analyzed.
- **Statement**:
  In a 2-to-2 game instance $\mathcal{G} = (V, E, \Sigma, \Pi)$, each edge $(u, v) \in E$ is equipped with a constraint relation $\pi_{uv} \subset \Sigma \times \Sigma$ such that for every label $\sigma_u \in \Sigma$, there are exactly 2 matching labels $\sigma_v \in \Sigma$, and vice versa.
  1. **(a)** Contrast the 2-to-2 Games problem with the 1-to-1 Unique Games problem. Explain why the presence of 2 matching labels prevents standard local decoding via majority votes, and state the 2-to-2 Games Theorem (Khot-Minzer-Safra 2018): deciding whether $\text{val}(\mathcal{G}) \ge 1 - \epsilon$ or $\text{val}(\mathcal{G}) \le \epsilon$ is NP-hard.
  2. **(b)** Describe the role of the Grassmann graph in the proof of the 2-to-2 Theorem: how subspace inclusion queries in $\mathbb{F}_2^n$ replace the hypercube noise stability analysis, and explain how the Small-Set Expansion Theorem on the Grassmann graph resolves the soundess analysis.
  3. **(c)** Discuss the implications of the 2-to-2 Games Theorem for the Unique Games Conjecture: why does 2-to-2 NP-hardness resolve half of the UGC hardness for Vertex Cover (certifying hardness of $\sqrt{2} - \epsilon$), and what structural hurdles prevent immediately derandomizing 2-to-2 games down to 1-to-1 games?

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
In 1-to-1 Unique Games, the constraint graph has permutations $\pi_{uv}$. In 2-to-2 games, the preimage of a label has size 2, which allows the SDP relaxation to distribute pseudo-mass over 2 elements without contradiction. The Grassmann graph has vertices as $k$-dimensional subspaces of $\mathbb{F}_2^n$. The invariance principle on the Grassmannian shows that non-expanding small sets must correlate with zoom-ins (subspaces contained in a fixed higher-dimensional space).
</details>

---

### Exercise 14: Pseudocalibration Barrier for Average-Case Complexity
- **Difficulty**: `Level 5`
- **Problem Focus**: Dissect Barak et al. (FOCS 2016) pseudo-calibration method for Planted Clique lower bounds in the Sum-of-Squares hierarchy.
- **Audit Criteria**: Truncated Fourier likelihood ratio and spectral correction analyzed.
- **Statement**:
  In the Planted Clique problem, a random graph $G \sim G(n, 1/2)$ has a clique of size $\omega$ planted uniformly at random. Proving that degree-$d$ SoS cannot find planted cliques of size $\omega \ll \sqrt{n}$ requires constructing a valid degree-$d$ pseudo-expectation $\tilde{\mathbb{E}}_G$ on typical random graphs.
  1. **(a)** Formulate the **pseudo-calibration** principle: let $\mu_{\text{planted}}(G, x)$ be the joint distribution where $G$ has a planted clique with indicator vector $x \in \{0, 1\}^n$, and let $\mu_{\text{random}}(G)$ be the null distribution $G(n, 1/2)$. Define the planted-to-random likelihood ratio $L(G, x) = \frac{\mu_{\text{planted}}(G, x)}{\mu_{\text{random}}(G)}$.
  2. **(b)** Explain how pseudo-calibration constructs the pseudo-expectation $\tilde{\mathbb{E}}_G[x_S]$ by taking the orthogonal projection of $L(G, x_S)$ onto the space of low-degree Fourier-Hermite polynomials in the graph adjacency variables $A_{ij} = (-1)^{\mathbf{1}_{(i,j) \notin E}}$.
  3. **(c)** Analyze the spectral repair step: why the raw truncated pseudo-expectation matrix $M_d^{\text{raw}}$ has small negative eigenvalues of order $n^{-c}$, and describe how adding a small multiple of the identity or a ribbon-matrix spectral corrector restores strict positive semidefiniteness $M_d \succeq 0$ while preserving low-degree moments.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
The likelihood ratio is $L(G, x) = \prod_{i < j, x_i x_j = 1} (2 \cdot \mathbf{1}_{(i,j) \in E})$. Pseudo-calibration expands this product in the Fourier basis $\chi_H(G) = \prod_{e \in H} A_e$ and retains only Fourier characters $|H| \le \tau$. This ensures that for all low-degree properties, the pseudo-expectation exactly mimics the planted distribution. The spectral norm of the truncation error is bounded using graph matrices and trace method bounds.
</details>

---

### Exercise 15: Constant-Degree SoS for Planted Clique & Statistical Physics
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate the sqrt(n) information-computation gap for Planted Clique and the Low-Degree Polynomial Conjecture.
- **Audit Criteria**: Lovasz theta bound vartheta(G_bar) approx sqrt(n) and Low-Degree Polynomial conjecture barrier verified.
- **Statement**:
  The Planted Clique problem exhibits a profound information-computation gap: the planted clique is information-theoretically identifiable for $\omega \ge 2 \log_2 n$, but all known polynomial-time algorithms (spectral, SDP, SoS, MCMC) fail when $\omega \ll \sqrt{n}$.
  1. **(a)** Formulate the Lovász $\vartheta$-function SDP relaxation for Maximum Clique on $G \sim G(n, 1/2)$. Using Juhász (1982) and Feige (2000), prove that with high probability $\vartheta(G) = \Theta(\sqrt{n})$. Deduce that degree-2 SoS fails to detect a planted clique of size $\omega = o(\sqrt{n})$.
  2. **(b)** Analyze the statistical physics perspective: describe the **Overlap Gap Property (OGP)** (Gamarnik et al.) for Maximum Clique. Show that any two independent $k$-cliques in $G(n, 1/2)$ have overlap either very small ($\le \epsilon k$) or very large ($\ge (1 - \epsilon)k$), creating a topological barrier for local search and low-degree algorithms.
  3. **(c)** State the **Low-Degree Polynomial Conjecture** (Hopkins, Steurer, Wein et al.): if a distinguishing or estimation problem cannot be solved by polynomials of degree $D = O(\log n)$, then it cannot be solved in polynomial time. Relate this conjecture to the degree-$d$ SoS lower bound for Planted Clique at $\omega \ll \sqrt{n}$.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
For part (a), the adjacency matrix $A$ of $G(n, 1/2)$ has expected eigenvalues: top eigenvalue $n/2$ (with eigenvector $\mathbf{1}$), and all other eigenvalues bounded by $2\sqrt{n/4} = \sqrt{n}$ by Wigner's semicircle law. The Lovász $\vartheta$-function on the random graph is governed by the second eigenvalue: $\vartheta(G) \approx 1 - \frac{\lambda_{\max}(-A)}{\lambda_{\min}(-A)} \approx \sqrt{n}$. A planted clique of size $\omega \ll \sqrt{n}$ creates a rank-1 perturbation of norm $\omega$, which is completely submerged beneath the $\sqrt{n}$ random spectral bulk.
</details>

---
