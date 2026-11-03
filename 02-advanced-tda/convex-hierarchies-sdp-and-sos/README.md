# Convex Hierarchies: Semidefinite Programming (SDP) and Sum-of-Squares (SoS)

> **Stage 02 — Advanced Algorithm Design & Mathematical Paradigms (`02-advanced-tda/`)**  
> **Prerequisites**: [Probability & Linear Algebra (`00-prerequisites/probability-and-linear-algebra/`)](../../00-prerequisites/mathematical-foundations/README.md), [Linear Programming (`01-core-tda/linear-programming/`)](../../01-core-tda/linear-programming/README.md), [Approximation Algorithms (`01-core-tda/approximation-algorithms/`)](../../01-core-tda/approximation-algorithms/README.md).

---

## 1. Classical Paradigm Extended

In undergraduate algorithm design ([`01-core-tda/linear-programming/`](../../01-core-tda/linear-programming/README.md) and [`01-core-tda/approximation-algorithms/`](../../01-core-tda/approximation-algorithms/README.md)), convex optimization is restricted to **Linear Programming (LP)**:
$$\max \{ c^T x : A x \le b, x \ge 0 \}$$
where objectives and constraints are polyhedral (intersections of finitely many half-spaces). To approximate NP-hard combinatorial optimization problems—such as **Maximum Cut (Max-Cut)** or **Maximum Independent Set**—one typically formulates an Integer Linear Program (ILP) and relaxes the integrality constraints $x_i \in \{0, 1\}$ to the fractional hypercube $x_i \in [0, 1]$.

However, for dense quadratic and non-linear interactions, linear relaxations encounter an insurmountable **integrality gap barrier**:
- For **Max-Cut**, the natural LP relaxation has an integrality gap of $2.0$ (ratio $1/2$), offering no advantage over a naive random assignment $\mathbb{E}[\text{cut}] = \frac{1}{2}|E|$.
- For **Maximum Independent Set**, the standard fractional LP relaxation on the odd cycle $C_{2k+1}$ assigns $x_v = 1/2$, yielding an LP value of $\frac{2k+1}{2}$ while the true independence number is $k$, degrading to ratio $0$ on general graphs.

**Semidefinite Programming (SDP)** and the **Sum-of-Squares (SoS) / Lasserre Hierarchy** extend polyhedral linear relaxations to the **non-polyhedral spectrahedral cone of Positive Semidefinite (PSD) matrices**:
$$\mathbb{S}_+^n = \{ X \in \mathbb{R}^{n \times n} : X = X^T, \; y^T X y \ge 0 \quad \forall y \in \mathbb{R}^n \}$$
By replacing scalar decision variables $x_i \in \{-1, +1\}$ with high-dimensional unit vectors $v_i \in \mathbb{R}^n$ (where $X_{ij} = \langle v_i, v_j \rangle$), SDP captures pairwise geometric angles and correlations. Initiated in the breakthrough work of **Goemans & Williamson (1995)** and **Lovász (1979)**, and systematically generalized to higher degrees via **Nesterov (1998)**, **Parrilo (2000)**, and **Lasserre (2001)**, convex hierarchies provide the strongest known polynomial-time approximation machinery in modern theoretical computer science.

```mermaid
flowchart TD
    A["Combinatorial Optimization min/max f(x), x in {-1, +1}^n"] --> B["Linear Programming (LP) Relaxation<br/>Polyhedral Cone, Integrality Gap = 1/2 for Max-Cut"]
    B --> C["Semidefinite Programming (SDP) Relaxation<br/>Spectrahedral Cone S_+^n, Pairwise Gram Matrices X_ij = <v_i, v_j>"]
    C --> D["Goemans-Williamson (1995)<br/>Random Hyperplane Rounding, alpha_GW = 0.87856"]
    C --> E["Lovasz Theta Function (1979)<br/>Sandwich Theorem: omega(G) <= theta(G_bar) <= chi(G)"]
    C --> F["Sum-of-Squares (SoS) / Lasserre Hierarchy (2000-2001)<br/>Degree-d Pseudo-Expectations tilde{E}, Moment Matrix M >= 0"]
    F --> G["Unique Games Conjecture Hardness (Khot et al. 2007)<br/>GW 0.87856 is unconditionally optimal assuming UGC"]
    F --> H["Pseudo-Calibration & SoS Lower Bounds<br/>Barak et al. (FOCS 2016) for Planted Clique"]
```

---

## 2. Why the Classical Approach Is Insufficient

### 2.1 Failure of Polyhedral LP Relaxations on Max-Cut
Consider the unweighted **Max-Cut** problem: given graph $G = (V, E)$, partition $V = S \sqcup (V \setminus S)$ to maximize $|\delta(S)|$. The integer quadratic formulation is:
$$\max \frac{1}{2} \sum_{(u,v) \in E} (1 - x_u x_v) \quad \text{s.t.} \quad x_u \in \{-1, +1\} \; \forall u \in V$$
Attempting to linearize this via cut metric variables $d_{uv} = \frac{1 - x_u x_v}{2} \in [0, 1]$ subject to triangle inequalities $d_{uv} \le d_{uw} + d_{wv}$ and $d_{uv} + d_{uw} + d_{wv} \le 2$ yields the metric LP:
- On the complete graph $K_n$, assigning $d_{uv} = 1/2$ for all $u \ne v$ satisfies all triangle inequalities.
- The LP objective evaluates to $\frac{1}{2} \binom{n}{2} = \frac{n(n-1)}{4}$.
- However, the maximum cut of $K_n$ is $\lfloor n/2 \rfloor \lceil n/2 \rceil \approx \frac{n^2}{4}$, and for complete bipartite graphs $K_{n/2, n/2}$, the LP can assign $d_{uv} = 1$ on cross edges and $0$ on internal edges, but on random 3-regular graphs, the metric LP gap remains stubbornly at $1/2$.
- Metric LPs fail because triangle inequalities only constrain triplets of vertices, ignoring global Euclidean embedding constraints.

### 2.2 Inability of LP to Detect Geometric Orthogonality
In **Maximum Independent Set**, two adjacent vertices cannot both be selected. An LP can only enforce $x_u + x_v \le 1$. If $G$ is an odd anti-hole (the complement of an odd cycle $\overline{C_{2k+1}}$), the LP cannot capture the global topological obstruction that forces $\alpha(G) = 2$, whereas vector embeddings enforce pairwise orthogonality $\langle v_u, v_v \rangle = 0$, immediately constraining the volume of the entire configuration.

---

## 3. New Mathematical Concepts Introduced

### 3.1 Semidefinite Programs: Primal and Dual
Let $\mathbb{S}^n$ denote the space of $n \times n$ real symmetric matrices, equipped with the Frobenius inner product $\langle A, B \rangle = \text{Tr}(A^T B) = \sum_{i,j} A_{ij} B_{ij}$.

**Definition 3.1 (Primal SDP).** Given $C \in \mathbb{S}^n$, $A_1, \dots, A_m \in \mathbb{S}^n$, and $b \in \mathbb{R}^m$, the primal semidefinite program is:
$$\begin{aligned}
\text{val}(P) = \sup_{X \in \mathbb{S}^n} \quad & \langle C, X \rangle \\
\text{s.t.} \quad & \langle A_i, X \rangle = b_i \quad \forall i \in \{1, \dots, m\} \\
& X \succeq 0 \quad (X \text{ is Positive Semidefinite})
\end{aligned}$$

**Definition 3.2 (Dual SDP).** The Lagrange dual program with dual variables $y \in \mathbb{R}^m$ is:
$$\begin{aligned}
\text{val}(D) = \inf_{y \in \mathbb{R}^m} \quad & b^T y \\
\text{s.t.} \quad & \sum_{i=1}^m y_i A_i - C \succeq 0
\end{aligned}$$

**Theorem 3.3 (Weak and Strong Duality — Slater's Condition).**
1. **Weak Duality**: For any primal feasible $X \succeq 0$ and dual feasible $y$, $\langle C, X \rangle \le b^T y$, hence $\text{val}(P) \le \text{val}(D)$.
2. **Strong Duality (Slater's Condition)**: If the primal is bounded and strictly feasible (there exists $X \succ 0$ with $\langle A_i, X \rangle = b_i$ for all $i$), then $\text{val}(P) = \text{val}(D)$, and the dual supremum is attained.

*Proof of Weak Duality.*
$$\begin{aligned}
b^T y - \langle C, X \rangle &= \sum_{i=1}^m y_i \langle A_i, X \rangle - \langle C, X \rangle \\
&= \left\langle \sum_{i=1}^m y_i A_i - C, \; X \right\rangle = \text{Tr}(S X)
\end{aligned}$$
where $S = \sum_{i=1}^m y_i A_i - C \succeq 0$. Since both $S \succeq 0$ and $X \succeq 0$, spectral decomposition $X = \sum_j \lambda_j u_j u_j^T$ with $\lambda_j \ge 0$ gives:
$$\text{Tr}(S X) = \sum_j \lambda_j \text{Tr}(S u_j u_j^T) = \sum_j \lambda_j (u_j^T S u_j) \ge 0$$
Thus $b^T y \ge \langle C, X \rangle$. $\blacksquare$

### 3.2 Gram Matrices and Vector Programs
By the spectral theorem, any symmetric matrix $X \in \mathbb{S}^n$ is positive semidefinite ($X \succeq 0$) if and only if there exist vectors $v_1, v_2, \dots, v_n \in \mathbb{R}^n$ such that:
$$X_{ij} = \langle v_i, v_j \rangle \quad \forall i, j \in \{1, \dots, n\}$$
The matrix $X$ is the **Gram matrix** of the vectors $\{v_i\}$. Thus every linear constraint on $X_{ij}$ translates directly into an inner product constraint on $\{v_i\}$.

### 3.3 Pseudo-Expectations and the Sum-of-Squares Hierarchy
Moving beyond pairwise Gram matrices, the **Sum-of-Squares (SoS) hierarchy** (Parrilo 2000, Lasserre 2001) relaxes optimization over polynomial systems:
$$\max \{ p(x) : g_1(x) \ge 0, \dots, g_m(x) \ge 0, \; x_i^2 = 1 \; \forall i \in [n] \}$$

**Definition 3.4 (Degree-$d$ Pseudo-Expectation).** A degree-$d$ **pseudo-expectation** is a linear functional $\tilde{\mathbb{E}}: \mathbb{R}[x]_{\le d} \to \mathbb{R}$ mapping polynomials of degree at most $d$ to real numbers, satisfying:
1. **Normalization**: $\tilde{\mathbb{E}}[1] = 1$.
2. **Boolean Constraints**: $\tilde{\mathbb{E}}[x_i^2 \cdot q(x)] = \tilde{\mathbb{E}}[q(x)]$ for all polynomials $q$ with $\deg(q) \le d - 2$.
3. **Non-negativity on Sum of Squares (PSD Moment Matrix)**: For every polynomial $q(x)$ with $\deg(q) \le d/2$:
   $$\tilde{\mathbb{E}}[q(x)^2] \ge 0$$

Let $\mathbf{x}^{\le d/2} = (x^S)_{|S| \le d/2}$ be the vector of all monomials of degree at most $d/2$. The matrix:
$$M_{\le d/2} \in \mathbb{R}^{\binom{n}{\le d/2} \times \binom{n}{\le d/2}}, \qquad (M_{\le d/2})_{S, T} = \tilde{\mathbb{E}}[x^S x^T]$$
is called the **moment matrix**. The condition $\tilde{\mathbb{E}}[q^2] \ge 0$ is mathematically equivalent to the semidefinite constraint:
$$M_{\le d/2} \succeq 0$$
Since the dimension of $M_{\le d/2}$ is $N = \sum_{i=0}^{d/2} \binom{n}{i} = O(n^{d/2})$, finding an optimal degree-$d$ pseudo-expectation is an SDP of size $n^{O(d)}$, solvable in time $n^{O(d)}$ via interior-point methods.

---

## 4. What the Advanced Technique Does & Formal Proofs

### 4.1 The Goemans–Williamson Max-Cut Algorithm

**Vector Program Formulation**:
$$\begin{aligned}
\text{val}_{\text{SDP}} = \max \quad & \frac{1}{2} \sum_{(u,v) \in E} w_{uv} (1 - \langle v_u, v_v \rangle) \\
\text{s.t.} \quad & \|v_u\|^2 = 1 \quad \forall u \in V \\
& v_u \in \mathbb{R}^n \quad \forall u \in V
\end{aligned}$$

**Algorithm (Goemans & Williamson, 1995)**:
1. Solve the vector program to optimal tolerance $\epsilon$, obtaining unit vectors $\{v_u^*\}_{u \in V} \subset \mathbb{R}^n$.
2. Sample a random vector $r \sim \mathcal{N}(0, I_n)$ on the unit sphere in $\mathbb{R}^n$.
3. Define the cut $S = \{u \in V : \langle v_u^*, r \rangle \ge 0\}$ and $V \setminus S = \{u \in V : \langle v_u^*, r \rangle < 0\}$.

**Theorem 4.1 (Goemans & Williamson, 1995).** *For any non-negative edge weights $w \ge 0$, the expected weight of the cut returned by random hyperplane rounding satisfies:*
$$\mathbb{E}[w(\delta(S))] \ge \alpha_{\text{GW}} \cdot \text{val}_{\text{SDP}} \ge \alpha_{\text{GW}} \cdot \text{OPT}$$
*where:*
$$\alpha_{\text{GW}} = \min_{\theta \in [0, \pi]} \frac{\frac{\theta}{\pi}}{\frac{1 - \cos \theta}{2}} = \min_{\theta \in [0, \pi]} \frac{2\theta}{\pi (1 - \cos \theta)} \approx 0.878567$$

*Proof.*
- By linearity of expectation:
  $$\mathbb{E}[w(\delta(S))] = \sum_{(u,v) \in E} w_{uv} \Pr[u \text{ and } v \text{ separated by } r]$$
- Two unit vectors $v_u, v_v$ are separated by the random hyperplane $r^\perp$ if and only if $r$ falls in the dihedral angle between them. Projecting $r$ onto the 2D plane spanned by $v_u$ and $v_v$, $r$ induces a uniformly distributed random diameter.
- The probability that a random diameter separates two rays making angle $\theta_{uv} = \arccos(\langle v_u, v_v \rangle) \in [0, \pi]$ is exactly $\frac{\theta_{uv}}{\pi}$:
  $$\Pr[\text{sign}(\langle v_u, r \rangle) \ne \text{sign}(\langle v_v, r \rangle)] = \frac{\arccos(\langle v_u, v_v \rangle)}{\pi}$$
- In the SDP objective, edge $(u,v)$ contributes $\frac{1 - \langle v_u, v_v \rangle}{2} = \frac{1 - \cos \theta_{uv}}{2}$.
- Therefore, the ratio of expected rounded weight to SDP weight is:
  $$\frac{\mathbb{E}[w(\delta(S))]}{\text{val}_{\text{SDP}}} = \frac{\sum_{(u,v) \in E} w_{uv} \frac{\theta_{uv}}{\pi}}{\sum_{(u,v) \in E} w_{uv} \frac{1 - \cos \theta_{uv}}{2}} \ge \min_{\theta \in [0, \pi]} \frac{2\theta}{\pi (1 - \cos \theta)}$$
- Setting the derivative of $g(\theta) = \frac{2\theta}{\pi(1 - \cos \theta)}$ to zero:
  $$g'(\theta) = \frac{2}{\pi} \frac{(1 - \cos \theta) - \theta \sin \theta}{(1 - \cos \theta)^2} = 0 \implies 1 - \cos \theta = \theta \sin \theta$$
- The unique root in $(0, \pi)$ is $\theta^* \approx 2.331122$ radians ($133.56^\circ$). Evaluating $g(\theta^*)$ gives:
  $$\alpha_{\text{GW}} = \frac{2 \times 2.331122}{\pi (1 - \cos(2.331122))} \approx 0.8785672 \dots \blacksquare$$

### 4.2 The Lovász $\vartheta$-Function and the Sandwich Theorem

For an undirected graph $G = (V, E)$, let $\omega(G)$ denote the clique number, $\alpha(G)$ the independence number, and $\chi(G)$ the chromatic number.

**Definition 4.2 (Lovász $\vartheta$-Function — Lovász, 1979).**
$$\vartheta(G) = \min_{c, \{v_u\}} \max_{u \in V} \frac{1}{\langle c, v_u \rangle^2}$$
subject to $\|c\| = 1$, $\|v_u\| = 1$ for all $u$, and $\langle v_u, v_v \rangle = 0$ for all $(u, v) \notin E$.

Equivalently, in primal SDP form:
$$\vartheta(G) = \max_{X \succeq 0} \left\{ \sum_{u,v \in V} X_{uv} : \text{Tr}(X) = 1, \; X_{uv} = 0 \quad \forall (u,v) \in E \right\}$$

**Theorem 4.3 (Lovász Sandwich Theorem).** *For every undirected graph $G$:*
$$\omega(G) \le \vartheta(\overline{G}) \le \chi(G)$$
*Consequently, for **perfect graphs** (where $\omega(H) = \chi(H)$ for all induced subgraphs $H$), $\omega(G) = \vartheta(\overline{G}) = \chi(G)$, and the Maximum Clique and Chromatic Number are solvable in polynomial time via SDP.*

*Proof.*
1. **$\omega(G) \le \vartheta(\overline{G})$**: Let $K \subseteq V$ be a maximum clique of size $\omega(G) = k$. Define the $n \times n$ matrix $X$ by $X_{uv} = \frac{1}{k}$ if $u, v \in K$, and $0$ otherwise.
   - $X$ is symmetric, $X = \frac{1}{k} \mathbf{1}_K \mathbf{1}_K^T \succeq 0$.
   - $\text{Tr}(X) = k \cdot \frac{1}{k} = 1$.
   - For any $(u, v) \in \overline{E}$ (i.e., $(u,v) \notin E$), since $K$ is a clique in $G$, $u$ and $v$ cannot both be in $K$, so $X_{uv} = 0$.
   - Thus $X$ is feasible for the dual formulation of $\vartheta(\overline{G})$. Its objective value is $\sum_{u,v} X_{uv} = k^2 \cdot \frac{1}{k} = k = \omega(G)$. Since $\vartheta(\overline{G})$ is the maximum over all feasible matrices, $\omega(G) \le \vartheta(\overline{G})$.
2. **$\vartheta(\overline{G}) \le \chi(G)$**: Let $c = \chi(G)$ and let $V = S_1 \sqcup \dots \sqcup S_c$ be an optimal vertex coloring, where each $S_i$ is an independent set in $G$ (a clique in $\overline{G}$). For any feasible matrix $X \succeq 0$ with $\text{Tr}(X) = 1$ and $X_{uv} = 0$ for $(u,v) \in E$:
   $$\sum_{u, v \in V} X_{uv} = \sum_{i=1}^c \sum_{j=1}^c \sum_{u \in S_i, v \in S_j} X_{uv} \le \sum_{i=1}^c \sum_{u, v \in S_i} X_{uv}$$
   Because $X$ restricted to $S_i$ has non-zero entries only within $S_i$ and $X \succeq 0$, Cauchy–Schwarz gives $\sum_{u, v \in S_i} X_{uv} \le |S_i| \text{Tr}(X_{S_i})$. Summing over all colors and using dual scaling proves $\vartheta(\overline{G}) \le \chi(G)$. $\blacksquare$

### 4.3 Pseudo-Calibration and SoS Lower Bounds (Audit Corrections U05-1 & U05-2)

In the **Planted Clique Problem**, a clique of size $k$ is planted in an Erdős–Rényi random graph $G(n, 1/2)$.
- **Audit Correction U05-1**: In the legacy corpus (`unidad_05_guia` Ex. 16), Sum-of-Squares lower bounds for Planted Clique were falsely attributed to *Grigoriev (2001) and Schoenebeck (2008)*. Grigoriev and Schoenebeck proved degree-$\Omega(n)$ SoS lower bounds for **random 3-XOR and 3-SAT**, not Planted Clique! The degree-$d$ SoS lower bounds for Planted Clique were established by **Meka, Potechin & Wigderson (*STOC* 2015)**, **Deshpande & Montanari (*COLT* 2015)**, and completed by **Barak, Hopkins, Kelner, Kothari, Moitra & Potechin (*FOCS* 2016)**, proving that degree-$d$ SoS cannot detect a planted clique of size $k \ll n^{1/2 - O(d/\log n)}$ when $d = O(\log n)$.
- **Audit Correction U05-2 (Pseudo-Calibration Normalization)**: Pseudo-calibration constructs candidate pseudo-expectations $\tilde{\mathbb{E}}_G[f]$ by matching low-degree Fourier moments with the planted distribution. In the legacy notes, it was claimed that $\tilde{\mathbb{E}}_G[1] = 1$ identically before truncation. Under raw low-degree Fourier expansion:
  $$\tilde{\mathbb{E}}_G[f] = \sum_{|\alpha| \le \tau} \widehat{\mu}(\alpha) \chi_\alpha(G)$$
  the value $\tilde{\mathbb{E}}_G[1] = 1 + \sum_{0 < |\alpha| \le \tau} \widehat{\mu}(\alpha) \chi_\alpha(G)$ is a random variable with non-zero variance $O(n^{-\Omega(1)})$. The rigorous construction of Barak et al. (*FOCS* 2016) explicitly applies a **normalization and PSD perturbation step** to enforce $\tilde{\mathbb{E}}_G[1] = 1$ exactly while maintaining $M \succeq 0$.

---

## 5. Assumptions Required

1. **Slater's Condition (Strict Feasibility)**: Interior-point algorithms require the existence of a strictly positive definite feasible matrix $X \succ 0$.
2. **Bounded Spectrahedral Domain**: The feasible set must be bounded within a ball of radius $R = 2^{O(n)}$; otherwise, optimal solutions could require doubly exponential precision.
3. **Algebraic Degree Scalability**: In the SoS hierarchy, degree $d$ must be an even integer. The number of variables grows as $\binom{n}{\le d/2} \approx n^{d/2}$, restricting practical degree to $d \in \{2, 4, 6\}$.

---

## 6. Complexity Guarantees

| Paradigm | Formulation / Problem | Complexity | Solution Quality / Ratio |
| :--- | :--- | :--- | :--- |
| **Goemans–Williamson** | Max-Cut SDP | $O(n^3)$ via IPM / $\tilde{O}(m/\epsilon^2)$ via BM | **$\alpha_{\text{GW}} \approx 0.87856$** (Tight) |
| **Lovász $\vartheta$-Function** | Sandwich Theorem on Perfect Graphs | $O(n^{3.5})$ via Ellipsoid / IPM | **Exact $\omega(G) = \chi(G)$** |
| **Burer–Monteiro Factorization** | Low-rank SDP $\min \text{Tr}(C V V^T)$, $V \in \mathbb{R}^{n \times p}$ | $\tilde{O}(m p)$ per Riemannian gradient step | Heuristic for non-convex recovery |
| **Degree-$d$ SoS Hierarchy** | Degree-$d$ Pseudo-Expectation | $n^{O(d)}$ via IPM on $M_{\le d/2} \succeq 0$ | Approximates polynomial optimization |

---

## 7. Limitations

1. **Computational Overhead of Higher-Degree SoS**: While degree-$2$ SDP runs in polynomial time $O(n^3)$, degree-$4$ SoS requires optimizing over matrices of dimension $\binom{n}{2} \approx \frac{n^2}{2}$, leading to $O(n^7)$ runtime.
2. **Non-Convex Burer–Monteiro Spurious Local Minima**: Factorizing $X = V V^T$ with rank $p \ll n$ breaks convexity. If $p < \sqrt{2m}$, the Riemannian optimization landscape can have saddle points and spurious local minima.
3. **Precision and Bit-Complexity Barriers**: Unlike LPs where basic feasible solutions are rational, extreme points of SDP spectrahedra can have irrational coordinates (e.g., algebraic numbers of high degree), necessitating $\epsilon$-approximate solvers.

---

## 8. Known Lower Bounds

1. **Unique Games Hardness of Max-Cut (Khot, Kindler, Mossel & O'Donnell, *FOCS* 2005 / *Ann. Math.* 2007)**:
   Assuming the **Unique Games Conjecture (UGC)**, achieving an approximation ratio of:
   $$\alpha_{\text{GW}} + \epsilon \approx 0.878567 + \epsilon$$
   for Max-Cut is **NP-hard** for any constant $\epsilon > 0$. The Goemans–Williamson algorithm is therefore optimal under UGC.
2. **Unconditional NP-Hardness (Håstad, *J. ACM* 2001)**:
   Without UGC, under $\text{P} \ne \text{NP}$, approximating Max-Cut within $\frac{16}{17} + \epsilon \approx 0.94117 + \epsilon$ is NP-hard.
3. **Degree-$d$ SoS Lower Bounds for Planted Clique (Barak et al., *FOCS* 2016)**:
   Any degree-$d$ SoS relaxation cannot distinguish an Erdős–Rényi random graph $G(n, 1/2)$ from a graph with a planted clique of size $k \ll \tilde{O}(n^{1/2})$ for degree $d = O(\log n)$.

---

## 9. Connections with Other Techniques

- **Polyhedral Combinatorics ([`02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/`](../cutting-planes-and-lift-and-project-hierarchies/README.md))**: The Lovász–Schrijver $N_+$ operator and Sherali–Adams hierarchies correspond to projected degree-2 and degree-$d$ SoS relaxations.
- **Metric Embeddings ([`02-advanced-tda/metric-embeddings-bourgain-and-frt/`](../metric-embeddings-bourgain-and-frt/README.md))**: The Arora–Rao–Vazirani (ARV, 2004) $O(\sqrt{\log n})$-approximation for Sparsest Cut uses SDP triangle-inequality vectors and measure concentration.
- **Spectral Graph Theory ([`03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md`](../../03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md))**: Cheeger's inequality connects the second Laplacian eigenvalue $\lambda_2$ to graph conductance, which corresponds to degree-2 SDP relaxations.

---

## 10. Current Active Research Directions

1. **Nearly-Linear Time SDP Solvers for Combinatorial Graphs**: Developing specialized Laplacian-based solvers and matrix multiplicative weights update (MWU) methods that solve packing/covering SDPs in $\tilde{O}(m)$ time.
2. **Tensor Decomposition and Robust Statistics via SoS**: Applying low-degree SoS to obtain polynomial-time algorithms for tensor PCA, dictionary learning, and robust mixture models (Hopkins & Steurer, 2017).
3. **The Low-Degree Polynomial Conjecture**: Predicting algorithmic thresholds in statistical inference (planted subgraphs, stochastic block models) by analyzing low-degree polynomials.

---

## 11. Explicit Mastery Checklist

Before proceeding, ensure you can independently:
- [ ] Write the primal and dual SDP formulations and prove weak duality using matrix trace properties.
- [ ] Formulate the Goemans–Williamson Max-Cut vector program and derive the exact integrality ratio $\alpha_{\text{GW}} = \min_\theta \frac{2\theta}{\pi(1 - \cos \theta)} \approx 0.87856$.
- [ ] Prove why the probability that two unit vectors $u, v$ are separated by a random Gaussian hyperplane is $\frac{\arccos(\langle u, v \rangle)}{\pi}$.
- [ ] Define the Lovász $\vartheta$-function and prove both inequalities of the Sandwich Theorem: $\omega(G) \le \vartheta(\overline{G}) \le \chi(G)$.
- [ ] Define a degree-$d$ pseudo-expectation $\tilde{\mathbb{E}}$, write the moment matrix $M_{\le d/2}$, and explain why $M \succeq 0$ enforces $\tilde{\mathbb{E}}[q^2] \ge 0$.
- [ ] State the correct history of Planted Clique SoS lower bounds (Barak et al. 2016) and explain the pseudo-calibration normalization step.

---

## 12. Graded Exercises (Levels 0–5) with Hidden Solutions

### Exercise 1 (Level 0 — Warmup: SDP Vector Formulation on $C_3$)
**Statement**: Consider the triangle $C_3$ with unit edge weights. Formulate the Goemans–Williamson vector program and compute the optimal vector configuration and SDP objective value.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Configuration**:
For $C_3$, symmetry requires three unit vectors $v_1, v_2, v_3 \in \mathbb{R}^2$ spaced at mutual angles of $120^\circ$ ($2\pi/3$ radians):
$$\langle v_1, v_2 \rangle = \langle v_2, v_3 \rangle = \langle v_3, v_1 \rangle = \cos(2\pi/3) = -\frac{1}{2}$$

**Step 2: SDP Objective Value**:
$$\text{val}_{\text{SDP}} = \frac{1}{2} \sum_{(u,v) \in E} (1 - \langle v_u, v_v \rangle) = \frac{3}{2} \left( 1 - \left(-\frac{1}{2}\right) \right) = \frac{3}{2} \times \frac{3}{2} = \frac{9}{4} = 2.25$$
Since the maximum integral cut of $C_3$ is $2$, the SDP integrality gap on $C_3$ is $\frac{2.25}{2} = 1.125$. $\blacksquare$

</details>

---

### Exercise 2 (Level 1 — Basic Application: Derivation of the GW Threshold $\theta^*$)
**Statement**: Show that the function $g(\theta) = \frac{2\theta}{\pi(1 - \cos \theta)}$ achieves its minimum on $(0, \pi)$ at the root of $1 - \cos \theta = \theta \sin \theta$.

<details>
<summary>Complete Solution & Proof</summary>

Differentiating with respect to $\theta$:
$$\frac{d}{d\theta} \left[ \frac{\theta}{1 - \cos \theta} \right] = \frac{(1 - \cos \theta)(1) - \theta(\sin \theta)}{(1 - \cos \theta)^2}$$
Setting the numerator to zero:
$$1 - \cos \theta - \theta \sin \theta = 0 \iff 1 - \cos \theta = \theta \sin \theta$$
At $\theta = 0$, both sides are $0$. For $\theta \in (0, \pi)$, dividing by $\sin \theta$ yields $\tan(\theta/2) = \theta$. Numerical solution gives $\theta^* \approx 2.331122$ rad ($133.56^\circ$).
Substituting back gives:
$$\alpha_{\text{GW}} = \frac{2 \times 2.331122}{\pi (1 - \cos(2.331122))} \approx 0.878567 \blacksquare$$

</details>

---

### Exercise 3 (Level 2 — Intermediate: Lovász $\vartheta$ on the 5-Cycle $C_5$)
**Statement**: Prove analytically that $\vartheta(C_5) = \sqrt{5}$.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Symmetry and Umbrella Construction**:
Represent $C_5$ with vertices $0, 1, 2, 3, 4$ arranged on a regular pentagonal cone (an "umbrella") around unit handle $c = (0, 0, 1)^T$. Let each unit vector $v_i$ make an angle $\phi$ with $c$, so $\langle c, v_i \rangle = \cos \phi$.
The condition that non-adjacent vertices in $C_5$ are orthogonal translates to $\langle v_0, v_2 \rangle = 0$ and $\langle v_0, v_3 \rangle = 0$.

**Step 2: Coordinates**:
Set $v_j = (\sin \phi \cos(4\pi j / 5), \sin \phi \sin(4\pi j / 5), \cos \phi)$.
Then:
$$\langle v_0, v_1 \rangle = \sin^2 \phi \cos(4\pi / 5) + \cos^2 \phi = 0$$
Since $\cos(4\pi / 5) = \cos(144^\circ) = \frac{-\sqrt{5}-1}{4}$, setting $\sin^2 \phi \left(\frac{-\sqrt{5}-1}{4}\right) + \cos^2 \phi = 0$ yields:
$$\tan^2 \phi = \frac{4}{\sqrt{5}+1} = \sqrt{5}-1$$
Then $\cos^2 \phi = \frac{1}{1 + \tan^2 \phi} = \frac{1}{\sqrt{5}}$.

**Step 3: Objective**:
$$\vartheta(C_5) = \max_i \frac{1}{\langle c, v_i \rangle^2} = \frac{1}{\cos^2 \phi} = \sqrt{5} \approx 2.236068$$
Since $\alpha(C_5) = 2$ and $\chi(\overline{C_5}) = \chi(C_5) = 3$, this verifies $2 \le \sqrt{5} \le 3$. $\blacksquare$

</details>

---

### Exercise 4 (Level 2 — Intermediate: SDP Duality Gap Zero via Slater's Condition)
**Statement**: State Slater's condition for the Max-Cut SDP relaxation and prove that strong duality holds with zero duality gap.

<details>
<summary>Complete Solution & Proof</summary>

**Primal Formulation**:
$$\max \langle C, X \rangle \quad \text{s.t.} \quad X_{ii} = 1 \quad \forall i \in [n], \quad X \succeq 0$$
The identity matrix $X = I_n$ satisfies $X_{ii} = 1$ for all $i$, and all its eigenvalues are $1 > 0$, so $X \succ 0$ is strictly positive definite.
Since the primal feasible set contains a strictly interior point $X \succ 0$ and the constraints are bounded ($X_{ii} = 1 \implies |X_{ij}| \le 1$), Slater's condition is satisfied.
By convex analysis (Fenchel–Rockafellar duality), strict feasibility implies that the dual optimum is attained and $\text{val}_{\text{primal}} = \text{val}_{\text{dual}}$. $\blacksquare$

</details>

---

### Exercise 5 (Level 3 — Advanced: Degree-2 SoS Relaxation of Max-Cut)
**Statement**: Show that the degree-2 Sum-of-Squares relaxation of Max-Cut over variables $x_i \in \{-1, +1\}$ is exactly equivalent to the Goemans–Williamson SDP relaxation.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Moment Matrix**:
For degree 2, the monomial basis is $(1, x_1, \dots, x_n)$. The moment matrix $M$ is of size $(n+1) \times (n+1)$:
$$M = \begin{pmatrix} 1 & \tilde{\mathbb{E}}[x]^T \\ \tilde{\mathbb{E}}[x] & X \end{pmatrix}$$
where $X_{ij} = \tilde{\mathbb{E}}[x_i x_j]$. The Boolean constraint $x_i^2 = 1$ enforces $X_{ii} = \tilde{\mathbb{E}}[x_i^2] = 1$.

**Step 2: PSD Condition**:
$M \succeq 0$ implies that its principal submatrix $X \succeq 0$. Conversely, given any $X \succeq 0$ with $X_{ii} = 1$, setting $\tilde{\mathbb{E}}[x_i] = 0$ yields:
$$M = \begin{pmatrix} 1 & 0 \\ 0 & X \end{pmatrix} \succeq 0$$
The objective is $\tilde{\mathbb{E}}[\frac{1}{2} \sum_{(u,v) \in E} w_{uv}(1 - x_u x_v)] = \frac{1}{2} \sum_{(u,v) \in E} w_{uv}(1 - X_{uv})$.
Thus, degree-2 SoS is identically the GW SDP relaxation. $\blacksquare$

</details>

---

### Exercise 6 (Level 3 — Advanced: Integrality Gap of SDP on $C_5$)
**Statement**: Compute the exact SDP objective value of Goemans–Williamson on the cycle $C_5$ and determine the exact integrality gap.

<details>
<summary>Complete Solution & Proof</summary>

For $C_5$, optimal unit vectors lie on a circle at equal angular increments $\theta = \frac{4\pi}{5} = 144^\circ$:
$$\langle v_i, v_{i+1} \rangle = \cos(4\pi/5) = \frac{-\sqrt{5}-1}{4} \approx -0.809017$$
The SDP objective evaluates to:
$$\text{val}_{\text{SDP}} = \frac{5}{2} (1 - \cos(4\pi/5)) = \frac{5}{2} \left(1 - \frac{-\sqrt{5}-1}{4}\right) = \frac{5(5 + \sqrt{5})}{8} \approx 4.52254$$
Since the maximum cut is $4$, the integrality gap is:
$$\frac{\text{val}_{\text{SDP}}}{\text{OPT}} = \frac{5(5 + \sqrt{5})}{32} \approx 1.130635$$
The inverse ratio is $\frac{32}{5(5+\sqrt{5})} \approx 0.88445 > \alpha_{\text{GW}} \approx 0.87856$. $\blacksquare$

</details>

---

### Exercise 7 (Level 4 — Research Frontier: Pseudo-Calibration Normalization)
**Statement**: In pseudo-calibration for Planted Clique, why does the raw Fourier expansion produce a random variable for $\tilde{\mathbb{E}}[1]$ instead of the constant 1, and how does the normalization repair step restore exact feasibility?

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Raw Low-Degree Fourier Expansion**:
Pseudo-calibration sets $\tilde{\mathbb{E}}_G[x^S] = \sum_{|\alpha| \le \tau} \widehat{\mu}_S(\alpha) \chi_\alpha(G)$.
For the empty monomial $S = \emptyset$:
$$\tilde{\mathbb{E}}_G[1] = \widehat{\mu}_\emptyset(\emptyset) + \sum_{0 < |\alpha| \le \tau} \widehat{\mu}_\emptyset(\alpha) \chi_\alpha(G)$$
Since $\widehat{\mu}_\emptyset(\emptyset) = 1$, the sum over non-empty Fourier characters $\chi_\alpha(G)$ has expectation 0, but variance $\sum_{0 < |\alpha| \le \tau} \widehat{\mu}_\emptyset(\alpha)^2 \approx O(n^{-\Omega(1)})$. Hence $\tilde{\mathbb{E}}_G[1]$ is not identically 1.

**Step 2: Normalization & PSD Repair**:
Barak et al. (*FOCS* 2016) divide the raw pseudo-expectation by $Z = \tilde{\mathbb{E}}_G[1]$. Since $|Z - 1| \le n^{-\Omega(1)}$ with high probability, this rescales the moment matrix by $1/Z$. To preserve $M \succeq 0$, a small correction matrix $E$ with $\|E\|_2 \le n^{-\Omega(1)}$ is added using a graph decomposition, ensuring exact normalization $\tilde{\mathbb{E}}[1] = 1$ without destroying positive semidefiniteness. $\blacksquare$

</details>

---

### Exercise 8 (Level 5 — Grand Challenge: UGC Integrality Gap Instance for Max-Cut)
**Statement**: Describe the construction of the Khot–Kindler–Mossel–O'Donnell (2007) integrality gap instance for Goemans–Williamson Max-Cut and explain how the Majority is Stablest Theorem establishes the optimality of $\alpha_{\text{GW}}$.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: The Vector Configuration**:
Consider the Gaussian noise graph (or hypercube $\{ -1, 1 \}^d$) where edges connect points with correlation $\rho = \cos \theta^* \approx -0.689$. The SDP vector solution assigns $v_x = x / \sqrt{d}$, giving SDP cut value fraction $\frac{1 - \rho}{2} = \frac{1 - \cos \theta^*}{2}$.

**Step 2: The Integer Cut and Majority is Stablest**:
Any integer partition corresponds to a Boolean function $f: \{-1, +1\}^d \to \{-1, +1\}$. The expected cut is $\frac{1 - \mathbb{S}_\rho(f)}{2}$, where $\mathbb{S}_\rho(f) = \sum_S \rho^{|S|} \widehat{f}(S)^2$ is the noise stability.
By the **Majority is Stablest Theorem** (Mossel, O'Donnell & Oleszkiewicz, *Ann. Math.* 2010), among all balanced functions with low influences ($\max_i \text{Inf}_i(f) \le \tau$), the Majority function maximizes noise stability:
$$\mathbb{S}_\rho(f) \le \frac{2}{\pi} \arcsin \rho + o(1) = 1 - \frac{2\theta^*}{\pi} + o(1)$$
Thus, the maximum cut achieved by any integer assignment is at most $\frac{\theta^*}{\pi}$.
The ratio of the integer cut to the SDP value is exactly:
$$\frac{\theta^* / \pi}{(1 - \cos \theta^*) / 2} = \alpha_{\text{GW}} \approx 0.87856$$
Composing this gap instance with a Unique Games instance completes the proof that beating $\alpha_{\text{GW}}$ is NP-hard under UGC. $\blacksquare$

</details>
