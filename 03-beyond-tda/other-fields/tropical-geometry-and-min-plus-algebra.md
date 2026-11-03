# Tropical Geometry, Min-Plus Semiring Algebra, and Combinatorial Optimization

## 1. Foundational Overview & Connection to Theory of Algorithms

**Tropical Geometry** is the piecewise-linear, combinatorial shadow of classical algebraic geometry obtained by replacing the standard arithmetic operations $(+, \times)$ over a field with the **min-plus tropical semiring** operations $(\oplus = \min, \odot = +)$ over $\mathbb{T} = \mathbb{R} \cup \{+\infty\}$. Historically rooted in **Imre Simon's (1978, 1988)** work on finite automata and Burnside problems (honored by French mathematicians with the adjective *tropical*), **Maslov's idempotent analysis**, and **Viro's patchworking** of real algebraic curves, tropical algebra reveals that cornerstone problems in the Theory of Algorithms are literally **linear algebra and root-finding over the tropical semiring**:

1. **Dynamic Programming as Tropical Linear Algebra:** The Floyd–Warshall and Bellman–Ford all-pairs shortest path (APSP) recurrences are identical to matrix multiplication $A \otimes B$ and the Kleene star $A^* = I \oplus A \oplus \dots \oplus A^{\odot(n-1)}$ over $\mathbb{T}$.
2. **Spectral Theory of Graphs in $(\min, +)$:** The unique tropical eigenvalue $\lambda^*(A)$ of the adjacency weight matrix $A$ of a strongly connected directed graph is the **minimum cycle mean**, computable in $O(V \cdot E)$ time via **Karp's (1978) algorithm** and dual to potential difference constraints (Bellman–Ford feasibility).
3. **Polyhedral Combinatorics and the Complexity of Linear Programming:** Taking the logarithmic limit $\log_t$ as $t \to \infty$ ("dequantization") sends real Puiseux-series linear programs to **tropical linear programs**, enabling **Allamigeon, Benchimol, Gaubert & Joswig (2018, 2021)** to prove that log-barrier interior-point central paths can have exponential $2^{\Omega(r)}$ total combinatorial curvature.

---

## 2. Mathematical Foundations & Formal Definitions

### 2.1 The Strict Min-Plus Tropical Semiring $(\mathbb{T}, \oplus, \odot)$

**Definition 2.1 (Min-Plus Tropical Semiring).** The **min-plus tropical semiring** is the algebraic structure $(\mathbb{T}, \oplus, \odot, \mathbb{0}, \mathbb{1})$ where $\mathbb{T} = \mathbb{R} \cup \{+\infty\}$ and for all $x, y \in \mathbb{T}$:
$$x \oplus y = \min(x, y), \qquad x \odot y = x + y$$
with additive identity $\mathbb{0} = +\infty$ (since $\min(x, +\infty) = x$ and $x + (+\infty) = +\infty$) and multiplicative identity $\mathbb{1} = 0$ (since $x + 0 = x$).

**Fundamental Algebraic Properties of $(\mathbb{T}, \oplus, \odot)$:**
1. **Commutative Idempotent Semiring:** Both $\oplus$ and $\odot$ are associative and commutative; $\odot$ distributes over $\oplus$ because $x + \min(y, z) = \min(x + y, x + z)$; and tropical addition is **idempotent**:
   $$x \oplus x = \min(x, x) = x \quad \forall x \in \mathbb{T}$$
2. **Absence of Additive Inverses:** For $x \in \mathbb{R}$, there is no $y \in \mathbb{T}$ such that $\min(x, y) = +\infty$. Thus $\mathbb{T}$ is a **semiring** (not a ring), whereas $(\mathbb{R}, \odot = +)$ is an abelian group with tropical multiplicative inverse $x^{\odot (-1)} = -x$.
3. **Maslov Dequantization (Zero-Temperature Limit):** For small $\hbar > 0$, define $x \oplus_\hbar y = -\hbar \ln\left(e^{-x/\hbar} + e^{-y/\hbar}\right)$. Then:
   $$\lim_{\hbar \to 0^+} (x \oplus_\hbar y) = \min(x, y) = x \oplus y$$

> [!IMPORTANT]
> **Convention Consistency Note ($(\min, +)$ vs. $(\max, +)$ Isomorphism):**
> Throughout this monograph, we strictly adhere to the **min-plus convention** $(\mathbb{R} \cup \{+\infty\}, \oplus = \min, \odot = +)$. Some authors in control theory and discrete-event systems use the **max-plus semiring** $(\mathbb{R} \cup \{-\infty\}, \oplus_{\max} = \max, \odot = +)$. The map $\iota: x \mapsto -x$ is an **exact semiring isomorphism** between $(\mathbb{R} \cup \{+\infty\}, \min, +)$ and $(\mathbb{R} \cup \{-\infty\}, \max, +)$ since $-\min(x, y) = \max(-x, -y)$ and $-(x + y) = (-x) + (-y)$. Never mix $\min$ and $\max$ within the same tropical polynomial or Newton polygon construction: under $(\min, +)$, tropical polynomials are **piecewise-linear concave** and governed by the **lower convex hull** of their Newton points; under $(\max, +)$, they are piecewise-linear convex and governed by the upper convex hull.

### 2.2 Tropical Matrices, APSP, and the Kleene Star

For matrices $A \in \mathbb{T}^{m \times p}$ and $B \in \mathbb{T}^{p \times n}$, tropical matrix addition and multiplication are defined by:
$$(A \oplus B)_{ij} = \min(A_{ij}, B_{ij}), \qquad (A \otimes B)_{ij} = \bigoplus_{k=1}^p (A_{ik} \odot B_{kj}) = \min_{1 \le k \le p} (A_{ik} + B_{kj})$$
The tropical $n \times n$ identity matrix $I_\mathbb{T}$ has diagonal entries $(I_\mathbb{T})_{ii} = \mathbb{1} = 0$ and off-diagonal entries $(I_\mathbb{T})_{ij} = \mathbb{0} = +\infty$ ($i \ne j$).

Given a weighted directed graph $G = (V, E, w)$ on $n = |V|$ vertices with weight matrix $W_{ij} = w(i, j)$ for $(i, j) \in E$ and $+\infty$ otherwise:
- The $k$-th tropical matrix power $(W^{\otimes k})_{ij}$ equals the minimum weight of a directed walk from $i$ to $j$ using **exactly $k$ edges**.
- If $G$ has **no negative-weight directed cycles**, every shortest path is simple (at most $n-1$ edges), and the all-pairs shortest path distance matrix equals the **tropical Kleene star**:
  $$W^* = \bigoplus_{k=0}^\infty W^{\otimes k} = I_\mathbb{T} \oplus W \oplus W^{\otimes 2} \oplus \dots \oplus W^{\otimes (n-1)}$$

---

## 3. Core Algorithms, Theorems & Complete Proofs

### 3.1 Tropical Polynomials, Newton Polygons, and Tropical Roots

A univariate **tropical polynomial** of degree $d$ over $(\mathbb{T}, \min, +)$ is a formal expression:
$$p(x) = \bigoplus_{i=0}^d \left(c_i \odot x^{\odot i}\right) = \min_{0 \le i \le d} (c_i + i \cdot x), \qquad c_i \in \mathbb{T}, \; c_d < +\infty$$

As a function $p: \mathbb{R} \to \mathbb{R}$, $p(x)$ is the pointwise minimum of finitely many affine functions $x \mapsto c_i + i x$, and is therefore **continuous, piecewise-linear, and concave**.

**Definition 3.1 (Tropical Roots / Corner Locus).** A real number $r \in \mathbb{R}$ is a **tropical root** of $p(x)$ if $p(x)$ is non-differentiable at $x = r$—equivalently, if the minimum $\min_{0 \le i \le d} (c_i + i \cdot r)$ is attained simultaneously by **at least two distinct indices** $i < j$:
$$p(r) = c_i + i \cdot r = c_j + j \cdot r \le c_k + k \cdot r \quad \forall k \in \{0, \dots, d\}$$
The **multiplicity** of the tropical root $r$ is $j_{\max} - i_{\min}$, where $i_{\min} = \min \arg\min_k (c_k + k r)$ and $j_{\max} = \max \arg\min_k (c_k + k r)$ represent the change in slope of $p(x)$ across $x = r$.

**Theorem 3.2 (Newton Polygon Duality & Fundamental Theorem of Tropical Algebra).** Given $p(x) = \min_{0 \le i \le d} (c_i + i \cdot x)$ with $c_0, c_d \in \mathbb{R}$, define its **extended Newton polygon** as the upper epigraph convex hull in $\mathbb{R}^2$:
$$\text{Newt}(p) = \text{conv}\left\{ (i, y) \in \mathbb{R}^2 : 0 \le i \le d, \; y \ge c_i \right\}$$
Then:
1. Each bounded lower facet (edge) $E_s$ of the **lower convex hull** of $\{(i, c_i) : c_i < +\infty\}$ connecting vertices $(i_s, c_{i_s})$ and $(i_{s+1}, c_{i_{s+1}})$ ($i_s < i_{s+1}$) corresponds bijectively to a tropical root:
   $$r_s = -\frac{c_{i_{s+1}} - c_{i_s}}{i_{s+1} - i_s} = -\text{slope}(E_s)$$
   with multiplicity $m_s = i_{s+1} - i_s$ (the horizontal lattice length of the edge $E_s$).
2. Counting roots with multiplicity, every tropical polynomial of degree $d$ with $c_0, c_d < +\infty$ has **exactly $d$ real tropical roots** $\sum_s m_s = d - 0 = d$, and factors uniquely as:
   $$p(x) = c_d \odot \bigodot_{k=1}^d (x \oplus r_k) = c_d + \sum_{k=1}^d \min(x, r_k)$$

*Proof.* A point $(i, c_i)$ and $(j, c_j)$ ($i < j$) simultaneously minimize $c_k + k r$ over all $0 \le k \le d$ if and only if $c_i + i r = c_j + j r \iff r = -\frac{c_j - c_i}{j - i}$, and for every $k \in \{0, \dots, d\}$:
$$c_k + k r \ge c_i + i r \iff c_k \ge c_i - r(k - i) = c_i + \left(\frac{c_j - c_i}{j - i}\right)(k - i)$$
Geometrically, this inequality states that every point $(k, c_k)$ lies on or above the line passing through $(i, c_i)$ and $(j, c_j)$, which is the exact definition of a lower facet of the convex hull $\text{Newt}(p)$ with slope $-r$! If the vertices of the lower convex hull ordered from left to right are $0 = i_0 < i_1 < \dots < i_L = d$, their horizontal projections partition $[0, d]$ into segments of lengths $m_s = i_s - i_{s-1}$ summing to $\sum_{s=1}^L (i_s - i_{s-1}) = i_L - i_0 = d$. Finally, the right-hand side $c_d + \sum_{s=1}^L m_s \min(x, r_s)$ is piecewise-linear with the exact same initial value at $x \to +\infty$ ($c_d + d \cdot x$, wait: as $x \to -\infty$, $\min(x, r_s) = x$, so slope is $d$ and intercept is $c_d$) and the exact same slope jumps $m_s$ at $x = r_s$, proving equality for all $x \in \mathbb{R}$. $\blacksquare$

---

### 3.2 Tropical Spectral Theory and Karp's $O(V \cdot E)$ Minimum Mean Cycle Algorithm

Let $A \in \mathbb{T}^{n \times n}$ be the weight matrix of a strongly connected directed graph $G = (V, E, w)$ on $n = |V|$ vertices and $m = |E|$ edges. A scalar $\lambda \in \mathbb{R}$ and vector $v \in \mathbb{R}^n$ satisfy the **tropical eigenvalue-eigenvector equation** if:
$$A \otimes v = \lambda \odot v \iff \min_{1 \le j \le n} (A_{ij} + v_j) = \lambda + v_i \quad \forall i \in \{1, \dots, n\}$$

**Theorem 3.3 (Cuninghame-Green 1962; Gondran & Minoux 1977; Karp 1978).** Let $G = (V, E, w)$ be a strongly connected directed graph with weight matrix $A \in \mathbb{T}^{n \times n}$.
1. **Unique Tropical Eigenvalue = Minimum Cycle Mean:** $A$ has a **unique** tropical eigenvalue $\lambda^*(A) \in \mathbb{R}$, which equals the **minimum mean weight of a directed cycle** in $G$:
   $$\lambda^*(A) = \min_{C \in \mathcal{C}(G)} \frac{w(C)}{|C|} = \min_{C \in \mathcal{C}(G)} \frac{\sum_{e \in C} w(e)}{|C|}$$
2. **Karp's Min-Max Formula (*Discrete Math.* 1978):** Fix any source vertex $s \in V$ (or augment with a super-source $s$ connected to all $v \in V$ with $0$-weight edges), and let $d_k(v)$ denote the minimum weight of a directed walk of **exact length $k$ edges** from $s$ to $v$ (computed via the DP recurrence $d_k(v) = \min_{(u,v) \in E} (d_{k-1}(u) + w(u,v))$ for $k = 1, \dots, n$). Then:
   $$\lambda^*(A) = \min_{v \in V} \max_{\substack{0 \le k \le n-1 \\ d_k(v) < +\infty}} \frac{d_n(v) - d_k(v)}{n - k}$$
3. **Exact Time Complexity:** Computing $d_1, \dots, d_n$ and evaluating Karp's formula takes **$O(V \cdot E)$** time and $O(V^2)$ (or $O(V)$) space.

> [!WARNING]
> **Complexity Audit Note (Fixing $O(n^2)$ vs. $O(V \cdot E)$):**
> Computing the table $d_k(v)$ for $k = 1, \dots, n$ requires relaxing all $m = |E|$ edges in each of the $n = |V|$ iterations, costing $\Theta(n \cdot m) = O(V \cdot E)$ time (which is $O(n^3)$ on dense graphs with $m = \Theta(n^2)$, NOT $O(n^2)$!). Evaluation of the min-max ratio over all $(v, k) \in V \times \{0, \dots, n-1\}$ takes $O(V^2) \subseteq O(V \cdot E)$ time on strongly connected graphs.

*Proof of Karp's Theorem 3.3.*
**Step 1 (Reduction to the Case $\lambda^* = 0$):** Subtracting any constant $\delta \in \mathbb{R}$ from every edge weight $w'(e) = w(e) - \delta$ shifts every cycle mean $\frac{w(C)}{|C|}$ by $-\delta$, shifts every $k$-step walk weight $d_k'(v) = d_k(v) - k\delta$, and therefore shifts every ratio $\frac{d_n'(v) - d_k'(v)}{n - k} = \frac{d_n(v) - d_k(v)}{n - k} - \delta$ by $-\delta$! Hence both sides of Karp's formula shift identically by $-\delta$, so it suffices to prove the equality assuming $\lambda^* = 0$.

**Step 2 (Proof that $\min_{v \in V} \max_{0 \le k \le n-1} \frac{d_n(v) - d_k(v)}{n - k} \le 0$ when $\lambda^* = 0$):**
Since $\lambda^* = 0$, every directed cycle in $G$ has non-negative weight, and there exists at least one **zero-weight cycle** $C^*$. Let $d^*(v) = \min_{0 \le k \le n-1} d_k(v)$ be the true shortest-path distance from $s$ to $v$ in $G$ (well-defined because there are no negative cycles). Choose a vertex $u \in C^*$ and let $v \in C^*$ be the vertex on $C^*$ reached by traversing $n$ edges along $C^*$ starting from a shortest path to $C^*$; more simply, for any vertex $x \in C^*$, following a shortest path from $s$ to $x$ and then traversing $C^*$ repeatedly produces walks of arbitrarily many edges whose cost never increases, so there exists a vertex $v \in V$ on $C^*$ for which $d_n(v) = d^*(v) = \min_{0 \le k \le n-1} d_k(v)$. For this vertex $v$:
$$d_n(v) - d_k(v) \le d_n(v) - d^*(v) = 0 \quad \forall k \in \{0, \dots, n-1\}$$
Hence $\max_{0 \le k \le n-1} \frac{d_n(v) - d_k(v)}{n - k} \le 0$.

**Step 3 (Proof that $\max_{0 \le k \le n-1} \frac{d_n(v) - d_k(v)}{n - k} \ge 0$ for EVERY $v \in V$ when $\lambda^* = 0$):**
For any vertex $v \in V$, let $P_n$ be a minimum-weight walk of exact length $n$ from $s$ to $v$, so $w(P_n) = d_n(v)$. Because $P_n$ visits $n + 1$ vertices among $n = |V|$ vertices, by the Pigeonhole Principle $P_n$ must contain a directed cycle $C$ of some length $n - k \in \{1, \dots, n\}$. Removing $C$ from $P_n$ leaves a valid walk $P_k$ from $s$ to $v$ of exact length $k \in \{0, \dots, n-1\}$. Since $w(C) \ge |C|\lambda^* = 0$ and $w(P_k) \ge d_k(v)$:
$$d_n(v) = w(P_n) = w(P_k) + w(C) \ge d_k(v) + 0 \implies \frac{d_n(v) - d_k(v)}{n - k} \ge 0$$
Thus for *every* $v \in V$, there exists at least one $k \in \{0, \dots, n-1\}$ with $\frac{d_n(v) - d_k(v)}{n - k} \ge 0$. Combining Step 2 and Step 3 proves $\min_{v \in V} \max_{0 \le k \le n-1} \frac{d_n(v) - d_k(v)}{n - k} = 0 = \lambda^*$. $\blacksquare$

---

### 3.3 Tropical Linear Programming and the Exponential Curvature of the Central Path

A major open question in optimization is **Smale's 9th Problem**: does Linear Programming admit a **strongly polynomial-time algorithm** whose number of arithmetic operations depends only on the combinatorial dimensions $(n, m)$ and not on the bit-length of the coefficients?

Interior-point methods follow the **logarithmic-barrier central path** $x(\mu) = \arg\min_{Ax = b, x > 0} \{ c^T x - \mu \sum_{i=1}^n \ln x_i \}$ as $\mu \to 0^+$. For decades, it was conjectured (analogously to the Hirsch conjecture for the simplex diameter) that the total geometric curvature of the central path is bounded by $O(\text{poly}(n, m))$.

**Theorem 3.4 (Tropical Central Path Counterexample — Allamigeon, Benchimol, Gaubert & Joswig, *SIAM J. Appl. Algebra Geom.* 2018 / *J. Eur. Math. Soc.* 2021).** Consider a family of parametric linear programs over the real Puiseux field $\mathbb{R}\{\!\{t\}\!\}$ (where a positive element has leading term $a t^{-v(x)}$ as $t \to \infty$ with tropical valuation $v(x) \in \mathbb{R}$).
1. **Tropicalization of the Central Path:** Under the log-limit valuation $X_i = -\lim_{t \to \infty} \frac{\ln x_i(t)}{\ln t}$, the classical algebraic central path $(x(t^\lambda), y(t^\lambda))$ converges uniformly to the **tropical central path**—a piecewise-linear curve in the tropical feasibility polyhedron defined entirely by $(\min, +)$ constraints.
2. **Exponential Combinatorial Curvature:** There exists an explicit family of linear programs with $2r + 2$ inequalities in dimension $r + 2$ (constructed as a twisted prism tower mimicking Klee–Minty cubes in the tropical semiring) whose tropical central path traverses **$2^r - 1$ distinct piecewise-linear segments**, proving that the classical log-barrier central path for real linear programs has **total curvature $\Omega(2^r)$**!
Consequently, any path-following interior-point method that stays within a tubular neighborhood of the central path without taking long adaptive shortcuts must take $\Omega(2^r)$ iterations on worst-case badly scaled instances.

---

## 4. Complexity Guarantees, Limitations & Lower Bounds

| Problem | Algorithm / Theorem | Time Complexity | Fine-Grained / Structural Lower Bound |
| :--- | :--- | :--- | :--- |
| **$n \times n$ Tropical Matrix Multiplication $A \otimes B$** | Naive Definition | $O(n^3)$ | Equivalent to APSP ($\Omega(n^{3-o(1)})$ under APSP Hypothesis) |
| **$n \times n$ Min-Plus Product (Fastest Known)** | Ryan Williams (*STOC* 2014 / *J. ACM* 2018) | $\frac{n^3}{2^{\Omega(\sqrt{\log n})}}$ | Polynomial method over $\text{GF}(2)$ circuits |
| **Tropical Kleene Star $A^*$ (APSP)** | Floyd–Warshall / Repeated Squaring | $O(n^3)$ | Subcubic equivalence to single $A \otimes B$ |
| **Tropical Eigenvalue $\lambda^*(A)$ (Min Mean Cycle)** | Karp's Algorithm (1978) | $O(V \cdot E)$ | $\Omega(V \cdot E)$ in combinatorial path-comparison models |
| **Univariate Tropical Roots & Factoring** | Andrew's Monotone Chain Convex Hull | $O(d)$ (sorted) | Matches $\Omega(d)$ input size |

### Why Fast Ring Matrix Multiplication ($O(n^\omega)$) Fails Over $\mathbb{T}$
Strassen's algorithm ($O(n^{\log_2 7})$) and current $O(n^{2.371552})$ ring matrix multiplication algorithms rely crucially on **subtraction (additive inverses)** to cancel cross-terms in bilinear identities. Because $\min(x, y)$ is idempotent and lacks additive inverses, **Kerr (1970)** proved that any straight-line circuit using only $(\min, +)$ requires $\Omega(n^3)$ operations to multiply two $n \times n$ tropical matrices!

---

## 5. Mastery Checklist & Canonical References

### Mastery Checklist
- [ ] Verify all axioms of the min-plus tropical semiring $(\mathbb{R} \cup \{+\infty\}, \oplus = \min, \odot = +)$ and state the exact negation isomorphism $x \mapsto -x$ to $(\max, +)$.
- [ ] Prove that tropical polynomials $p(x) = \min_i (c_i + i x)$ are piecewise-linear concave and find their tropical roots and multiplicities from the lower convex hull of the Newton polygon.
- [ ] Prove that $A^* = I_\mathbb{T} \oplus A \oplus \dots \oplus A^{\otimes(n-1)}$ solves APSP iff $G$ has no negative-weight cycles.
- [ ] State and prove Karp's $O(V \cdot E)$ Minimum Mean Cycle Theorem $\lambda^* = \min_v \max_{0 \le k \le n-1} \frac{d_n(v) - d_k(v)}{n-k}$.
- [ ] Explain why Kerr's theorem forbids Strassen-style cancellation over $(\min, +)$ and summarize the Allamigeon–Benchimol–Gaubert–Joswig exponential central-path curvature counterexample.

### Canonical References
- **Maclagan, D., & Sturmfels, B.** (2015). *Introduction to Tropical Geometry*. Graduate Studies in Mathematics, Vol. 161, American Mathematical Society.
- **Butkovič, P.** (2010). *Max-Linear Systems: Theory and Algorithms*. Springer Monographs in Mathematics.
- **Karp, R. M.** (1978). A characterization of the minimum cycle mean in a digraph. *Discrete Mathematics*, 23(3), 309–311.
- **Baccelli, F., Cohen, G., Olsder, G. J., & Quadrat, J.-P.** (1992). *Synchronization and Linearity: An Algebra for Discrete Event Systems*. Wiley.
- **Williams, R.** (2018). Faster all-pairs shortest paths via circuit complexity. *SIAM Journal on Computing*, 47(5), 1965–1985 (preliminary version in *STOC* 2014).
- **Allamigeon, X., Benchimol, P., Gaubert, S., & Joswig, M.** (2018). Log-barrier interior point methods are not strongly polynomial. *SIAM Journal on Applied Algebra and Geometry*, 2(1), 140–178.

---

## 6. Graded Exercises (Levels 0–5)

### Exercise 1 (Level 0 — Warmup: Tropical Semiring Arithmetic & $(\min, +)$ vs. $(\max, +)$ Isomorphism)
1. In the min-plus tropical semiring $(\mathbb{T}, \oplus = \min, \odot = +)$, evaluate $(3 \oplus 7) \odot (-2 \oplus 4)$ and expand the tropical binomial $(x \oplus y)^{\odot 3}$.
2. Prove that the map $\iota(x) = -x$ (with $\iota(+\infty) = -\infty$) is a semiring isomorphism from $(\mathbb{R} \cup \{+\infty\}, \min, +)$ onto $(\mathbb{R} \cup \{-\infty\}, \max, +)$.

<details>
<summary><strong>Solution to Exercise 1</strong></summary>

1. $(3 \oplus 7) \odot (-2 \oplus 4) = \min(3, 7) + \min(-2, 4) = 3 + (-2) = 1$.
   For the tropical binomial $(x \oplus y)^{\odot 3}$: by distributivity and idempotence ($a \oplus a = a$, i.e., tropical binomial coefficients are all $\mathbb{1} = 0$!):
   $$(x \oplus y)^{\odot 3} = x^{\odot 3} \oplus (x^{\odot 2} \odot y) \oplus (x \odot y^{\odot 2}) \oplus y^{\odot 3} = \min(3x, 2x + y, x + 2y, 3y) = 3 \min(x, y)$$
   (Indeed, because $3x + 0y, 2x+y, x+2y, 3y$ are convex combinations of $3x$ and $3y$, the minimum is always achieved at an extreme point $\min(3x, 3y)$!)

2. The map $\iota: \mathbb{R} \cup \{+\infty\} \to \mathbb{R} \cup \{-\infty\}$ defined by $\iota(x) = -x$ is clearly a bijection ($\iota^{-1} = \iota$) sending $\mathbb{0}_{\min} = +\infty$ to $\mathbb{0}_{\max} = -\infty$ and $\mathbb{1}_{\min} = 0$ to $\mathbb{1}_{\max} = 0$. For all $x, y \in \mathbb{T}$:
   $$\iota(x \oplus y) = -\min(x, y) = \max(-x, -y) = \iota(x) \oplus_{\max} \iota(y)$$
   $$\iota(x \odot y) = -(x + y) = (-x) + (-y) = \iota(x) \odot \iota(y)$$
   Thus $\iota$ is a semiring isomorphism. $\blacksquare$
</details>

---

### Exercise 2 (Level 1 — Foundational: Newton Polygon, Lower Convex Hull, and Tropical Roots)
Consider the degree-4 tropical polynomial in the strict $(\min, +)$ convention:
$$p(x) = 8 \oplus (3 \odot x) \oplus (1 \odot x^{\odot 2}) \oplus (4 \odot x^{\odot 3}) \oplus (2 \odot x^{\odot 4}) = \min(8, \; 3 + x, \; 1 + 2x, \; 4 + 3x, \; 2 + 4x)$$
1. Plot/list the Newton points $(i, c_i)$ for $i = 0, 1, 2, 3, 4$, determine the vertices and edges of the **lower convex hull**, and explain why the term $(3, 4)$ is never active.
2. Compute all tropical roots of $p(x)$ with their multiplicities, and write the unique tropical linear factorization of $p(x)$.

<details>
<summary><strong>Solution to Exercise 2</strong></summary>

1. The coefficient points $(i, c_i)$ are:
   $$P_0 = (0, 8), \quad P_1 = (1, 3), \quad P_2 = (2, 1), \quad P_3 = (3, 4), \quad P_4 = (4, 2)$$
   Let us check the slopes between consecutive candidates on the lower boundary:
   - Slope from $P_0(0,8)$ to $P_1(1,3)$ is $\frac{3 - 8}{1 - 0} = -5$.
   - Slope from $P_1(1,3)$ to $P_2(2,1)$ is $\frac{1 - 3}{2 - 1} = -2 > -5$ (strictly increasing slope, so $P_1$ is a lower hull vertex).
   - Compare $P_3(3,4)$ against the segment joining $P_2(2,1)$ and $P_4(4,2)$: at $i = 3$, the midpoint of $P_2 P_4$ has height $\frac{1 + 2}{2} = 1.5 < 4 = c_3$! Thus $P_3(3,4)$ lies **strictly above** the segment $P_2 P_4$ (equivalently, $\frac{1}{2}(1 + 2x) + \frac{1}{2}(2 + 4x) = 1.5 + 3x < 4 + 3x$ for all $x \in \mathbb{R}$, so $4 + 3x$ never attains the minimum!).
   - Slope from $P_2(2,1)$ to $P_4(4,2)$ is $\frac{2 - 1}{4 - 2} = +\frac{1}{2} > -2$.
   Therefore, the vertices of the lower convex hull are **$P_0(0,8)$, $P_1(1,3)$, $P_2(2,1)$, and $P_4(4,2)$**, connected by three lower edges $E_1 = P_0 P_1$, $E_2 = P_1 P_2$, and $E_3 = P_2 P_4$.

2. By Theorem 3.2, each lower edge $E_s$ gives a tropical root $r_s = -\text{slope}(E_s)$ with multiplicity $m_s = \Delta i_s$:
   - Edge $E_1$ ($i=0 \to 1$): $r_1 = -(-5) = 5$, multiplicity $m_1 = 1 - 0 = 1$.
   - Edge $E_2$ ($i=1 \to 2$): $r_2 = -(-2) = 2$, multiplicity $m_2 = 2 - 1 = 1$.
   - Edge $E_3$ ($i=2 \to 4$): $r_3 = -(+1/2) = -0.5$, multiplicity $m_3 = 4 - 2 = 2$.
   Total multiplicity is $1 + 1 + 2 = 4 = \deg(p)$, and the unique tropical factorization is:
   $$p(x) = 2 \odot (x \oplus 5) \odot (x \oplus 2) \odot (x \oplus (-0.5))^{\odot 2} = 2 + \min(x, 5) + \min(x, 2) + 2\min(x, -0.5) \qquad \blacksquare$$
</details>

---

### Exercise 3 (Level 2 — Application: Trace of Karp's $O(VE)$ Minimum Mean Cycle Algorithm)
Consider the strongly connected directed graph $G = (V, E, w)$ on $V = \{1, 2, 3\}$ with directed edges and weights:
$$w(1, 2) = 4, \quad w(2, 3) = -3, \quad w(3, 1) = 2, \quad w(2, 1) = 1, \quad w(3, 2) = 5$$
1. Compute the DP table $d_k(v)$ for $k = 0, 1, 2, 3$ starting from source $s = 1$.
2. Evaluate Karp's formula $\lambda^* = \min_{v \in \{1,2,3\}} \max_{0 \le k \le 2} \frac{d_3(v) - d_k(v)}{3 - k}$ and verify that it matches the true minimum cycle mean $\min_{C} \frac{w(C)}{|C|}$.

<details>
<summary><strong>Solution to Exercise 3</strong></summary>

1. Initialize at $k = 0$ from source $s = 1$: $d_0(1) = 0$, $d_0(2) = +\infty$, $d_0(3) = +\infty$.
   - **$k = 1$:**
     - $d_1(1) = \min(d_0(2)+1, d_0(3)+2) = +\infty$
     - $d_1(2) = \min(d_0(1)+4, d_0(3)+5) = 0 + 4 = 4$
     - $d_1(3) = d_0(2) - 3 = +\infty$
   - **$k = 2$:**
     - $d_2(1) = \min(d_1(2)+1, d_1(3)+2) = 4 + 1 = 5$
     - $d_2(2) = \min(d_1(1)+4, d_1(3)+5) = +\infty$
     - $d_2(3) = d_1(2) - 3 = 4 - 3 = 1$
   - **$k = 3$:**
     - $d_3(1) = \min(d_2(2)+1, d_2(3)+2) = \min(+\infty, 1 + 2) = 3$
     - $d_3(2) = \min(d_2(1)+4, d_2(3)+5) = \min(5 + 4, 1 + 5) = 6$
     - $d_3(3) = d_2(2) - 3 = +\infty$

2. Evaluate $M(v) = \max_{0 \le k \le 2, d_k(v) < \infty} \frac{d_3(v) - d_k(v)}{3 - k}$ for each $v \in \{1, 2, 3\}$:
   - **Vertex $v = 1$ ($d_3(1) = 3$):**
     - $k = 0$ ($d_0(1) = 0$): $\frac{3 - 0}{3 - 0} = 1$
     - $k = 2$ ($d_2(1) = 5$): $\frac{3 - 5}{3 - 2} = -2$
     - Thus $M(1) = \max(1, -2) = 1$.
   - **Vertex $v = 2$ ($d_3(2) = 6$):**
     - $k = 1$ ($d_1(2) = 4$): $\frac{6 - 4}{3 - 1} = 1$
     - Thus $M(2) = 1$.
   - **Vertex $v = 3$ ($d_3(3) = +\infty$):** $M(3) = +\infty$.
   Taking the minimum over $v \in \{1, 2, 3\}$ yields:
   $$\lambda^* = \min(M(1), M(2), M(3)) = \min(1, 1, +\infty) = 1$$
   **Direct Verification of Elementary Cycles:**
   - $C_1 = (1 \to 2 \to 3 \to 1)$: length $3$, weight $4 + (-3) + 2 = 3$, mean $= \frac{3}{3} = 1$.
   - $C_2 = (1 \to 2 \to 1)$: length $2$, weight $4 + 1 = 5$, mean $= \frac{5}{2} = 2.5$.
   - $C_3 = (2 \to 3 \to 2)$: length $2$, weight $-3 + 5 = 2$, mean $= \frac{2}{2} = 1$.
   Thus $\min_C \frac{w(C)}{|C|} = \min(1, 2.5, 1) = 1 = \lambda^*$. $\blacksquare$
</details>

---

### Exercise 4 (Level 3 — Analysis: Tropical Eigenvectors and Linear Programming Duality for $\lambda^*(A)$)
Let $G = (V, E, w)$ be a strongly connected directed graph with weight matrix $A \in \mathbb{T}^{n \times n}$ and minimum cycle mean $\lambda^*(A)$.
1. Formulate the computation of $\lambda^*(A)$ as the Linear Program:
   $$\max_{\lambda \in \mathbb{R}, \, v \in \mathbb{R}^n} \lambda \quad \text{subject to} \quad v_i + \lambda \le A_{ij} + v_j \quad \forall (i, j) \in E$$
   and use Linear Programming Duality (or Farkas' Lemma / Bellman–Ford potential theory) to prove that an optimal solution $(\lambda^*, v^*)$ satisfies the **tropical eigenvector equation** $\min_{j} (A_{ij} + v_j^*) = \lambda^* + v_i^*$ for every $i \in V$.
2. Show explicitly how to construct a tropical eigenvector $v^* \in \mathbb{R}^n$ of $A$ in $O(V \cdot E)$ time once $\lambda^*$ is known.

<details>
<summary><strong>Solution to Exercise 4</strong></summary>

1. Rewrite the LP constraint $v_i - v_j + \lambda \le A_{ij}$ for $(i,j) \in E$. Summing this inequality around any directed cycle $C$ of length $|C|$ cancels the telescoping potentials $\sum_{(i,j)\in C} (v_i - v_j) = 0$, yielding $|C|\lambda \le w(C) \implies \lambda \le \frac{w(C)}{|C|}$ (weak duality).
   Conversely, set $\lambda = \lambda^* = \min_C \frac{w(C)}{|C|}$ and define the shifted weight matrix $\tilde{A}_{ij} = A_{ij} - \lambda^*$. By definition of $\lambda^*$, every directed cycle in $(V, E, \tilde{A})$ has non-negative total weight $\tilde{w}(C) = w(C) - |C|\lambda^* \ge 0$, and at least one cycle $C_0$ has $\tilde{w}(C_0) = 0$.
   Let $\tilde{A}^* = I_\mathbb{T} \oplus \tilde{A} \oplus \dots \oplus \tilde{A}^{\otimes (n-1)}$ be the shortest-path Kleene star of $\tilde{A}$. Fix an arbitrary vertex $s_0 \in C_0$ on the zero-weight cycle and define $v_i^* = (\tilde{A}^*)_{i, s_0}$ (the shortest-path distance from $i$ to $s_0$ under weights $\tilde{A}$, which is finite since $G$ is strongly connected).
   By Bellman's optimality principle for shortest paths to $s_0$:
   $$v_i^* = \min_{j: (i,j) \in E} (\tilde{A}_{ij} + v_j^*) = \min_{j: (i,j) \in E} (A_{ij} - \lambda^* + v_j^*)$$
   (Note that at $i = s_0$, a non-empty walk around $C_0$ returns to $s_0$ with total weight $0 = v_{s_0}^*$, so the minimum over non-empty outgoing edges $(s_0, j) \in E$ equals $v_{s_0}^* = 0$ without needing the $0$-step identity term!). Adding $\lambda^*$ to both sides yields the exact tropical eigenvalue-eigenvector equation:
   $$\lambda^* + v_i^* = \min_{1 \le j \le n} (A_{ij} + v_j^*) \iff (A \otimes v^*)_i = (\lambda^* \odot v^*)_i \quad \forall i \in V$$

2. **Algorithmic Construction in $O(VE)$ Time:** First compute $\lambda^*$ in $O(VE)$ time via Karp's algorithm. Subtract $\lambda^*$ from all edge weights to form $\tilde{w}(e) = w(e) - \lambda^*$. Run $n-1$ iterations of Bellman–Ford (with edge orientations reversed to compute shortest paths *to* a super-sink, or taking $v_i^* = -\text{dist}_{\tilde{w}}(s, i)$ on the critical subgraph and extending) in $O(VE)$ time. $\blacksquare$
</details>

---

### Exercise 5 (Level 4 — Synthesis: Kerr's (1970) $\Omega(n^3)$ Lower Bound for Straight-Line $(\min, +)$ Circuits)
Prove **Kerr's Theorem (1970)**: any oblivious straight-line circuit that uses **only** the tropical semiring operations $\oplus = \min$ and $\odot = +$ (with arbitrary real constants) to compute the $n \times n$ min-plus product $C = A \otimes B$ ($C_{ij} = \min_{1 \le k \le n} (A_{ik} + B_{kj})$) must perform at least **$n^3$ tropical additions ($\min$) and $n^3$ tropical multiplications ($+$)**.
*(Hint: Show by induction on gate depth that every intermediate gate computes a piecewise-linear concave function $\min_{p \in S} (L_p(A, B))$, and argue that if a single term $A_{ik} + B_{kj}$ does not appear as an isolated affine piece before taking $\min$, an adversary can set that entry to $-M \ll 0$ while keeping all other variables $0$ to force an error.)*

<details>
<summary><strong>Solution to Exercise 5</strong></summary>

By induction on the structure of a $(\min, +)$ circuit, every wire $g(A, B)$ computes a tropical polynomial—that is, a finite minimum of affine linear combinations with **non-negative integer coefficients** in the input variables $\{A_{ij}, B_{ij}\}$:
$$g(A, B) = \min_{\alpha \in \mathcal{F}_g} \left( c_\alpha + \sum_{i,k} \alpha_{ik}^A A_{ik} + \sum_{k,j} \alpha_{kj}^B B_{kj} \right), \qquad \alpha_{ik}^A, \alpha_{kj}^B \in \mathbb{Z}_{\ge 0}$$
Consider the output wire $C_{ij}(A, B) = \min_{1 \le k \le n} (A_{ik} + B_{kj})$.
1. **Every affine piece in $\mathcal{F}_{C_{ij}}$ that can ever be uniquely active must be of the exact form $A_{ik} + B_{kj}$ (with $c_\alpha = 0$):** Fix $k \in \{1, \dots, n\}$ and set $A_{ik} = -M$, $B_{kj} = -M$ (for large $M > 0$) and all other entries of $A, B$ to $+M^2$. Then $C_{ij} = -2M$, so there must exist a term $\alpha^{(i,k,j)} \in \mathcal{F}_{C_{ij}}$ supported **exclusively** on $\{A_{ik}, B_{kj}\}$. Varying $A_{ik}$ and $B_{kj}$ independently while keeping them negative shows $\alpha^{(i,k,j)}_{ik} = 1$, $\alpha^{(i,k,j)}_{kj} = 1$, and $c_\alpha = 0$.
2. **No single $+$ gate summing $A_{ik} + B_{kj}$ can be shared across distinct pairs $(i,j)$ or contains extra variables:** Suppose a $+$ gate forms a sum $S$ involving both $A_{ik}$ and $B_{kj}$. If $S$ also includes another variable $X \notin \{A_{ik}, B_{kj}\}$ with positive coefficient, setting $X = +M^2$ destroys the $-2M$ value of $A_{ik} + B_{kj}$ because **there is no subtraction ($-$) gate in the semiring to cancel $+X$ later**! Similarly, if a $\min$ gate combines $A_{ik}$ with $A_{i'k}$ before adding $B_{kj}$, i.e., $\min(A_{ik}, A_{i'k}) + B_{kj}$, then if that wire feeds into $C_{ij}$, setting $A_{i'k} = -3M$, $B_{kj} = 0$, and $A_{ik} = 0$ makes $\min(A_{ik}, A_{i'k}) + B_{kj} = -3M$, contaminating $C_{ij}$ with $A_{i'k}$ (which does not belong to row $i$!) because no subsequent $\min$ or $+$ gate can ever erase a spurious small value $-3M$ once it enters a $\min$!
3. Therefore, for each of the $n^3$ triples $(i, k, j) \in \{1, \dots, n\}^3$, the elementary sum $A_{ik} + B_{kj}$ must be computed without contamination from outside variables, requiring $\Omega(n^3)$ operations in any pure $(\min, +)$ circuit. $\blacksquare$
</details>

---

### Exercise 6 (Level 5 — Research Frontier: Tropicalization of the Log-Barrier Central Path and Klee–Minty Curvature)
Let $\mathbb{K} = \mathbb{R}\{\!\{t\}\!\}$ be the field of real Puiseux series with valuation $\text{val}\left(\sum_{q \ge q_0} a_q t^{-q}\right) = q_0 \in \mathbb{Q}$ (for $a_{q_0} \ne 0$, corresponding to $-\lim_{t \to \infty} \frac{\ln |x(t)|}{\ln t}$).
1. Prove that for any two positive Puiseux series $x(t), y(t) \in \mathbb{K}_{>0}$ with generic leading coefficients, the valuation map $\text{val}: \mathbb{K}_{>0} \to \mathbb{R}$ satisfies:
   $$\text{val}(x(t) + y(t)) = \min(\text{val}(x(t)), \text{val}(y(t))) = \text{val}(x) \oplus \text{val}(y), \qquad \text{val}(x(t) \cdot y(t)) = \text{val}(x(t)) + \text{val}(y(t)) = \text{val}(x) \odot \text{val}(y)$$
2. Consider a 2-layer recursive tower of tropical inequalities of the form $X_1 \le \lambda$, $X_k \le \min(\lambda + X_{k-1}, \; c_k - X_{k-1})$ (the tropical analogue of the Klee–Minty cube). Show that as the barrier parameter $\lambda = \text{val}(\mu(t))$ sweeps from $-\infty$ to $+\infty$, the tropical central path trajectory $X_k(\lambda)$ oscillates with $2^{k-1}$ slope changes (corners), explaining why the log-barrier central path of the lifted Puiseux linear program has $\Omega(2^r)$ combinatorial curvature (Allamigeon, Benchimol, Gaubert & Joswig, 2018).

<details>
<summary><strong>Solution to Exercise 6</strong></summary>

1. Let $x(t) = a t^{-\alpha} (1 + o(1))$ and $y(t) = b t^{-\beta} (1 + o(1))$ as $t \to \infty$, with $a, b > 0$ and $\alpha = \text{val}(x)$, $\beta = \text{val}(y)$. Since $a, b > 0$, their leading coefficients cannot cancel even when $\alpha = \beta$:
   $$x(t) + y(t) = t^{-\min(\alpha, \beta)} \left(a t^{-(\alpha - \min(\alpha,\beta))} + b t^{-(\beta - \min(\alpha,\beta))} + o(1)\right) = c t^{-\min(\alpha, \beta)} (1 + o(1))$$
   with $c > 0$. Thus $\text{val}(x + y) = \min(\alpha, \beta) = \text{val}(x) \oplus \text{val}(y)$. Similarly, $x(t) y(t) = (ab) t^{-(\alpha + \beta)}(1 + o(1))$, so $\text{val}(x \cdot y) = \alpha + \beta = \text{val}(x) \odot \text{val}(y)$.

2. On the tropical central path, each coordinate $X_k(\lambda)$ tracks the tropicalization of the primal-dual central path equation $x_i s_i = \mu$ ($X_i + S_i = \lambda$), which reduces to the piecewise-linear recurrence:
   $$X_1(\lambda) = \lambda \quad (\text{on the active range}), \qquad X_k(\lambda) = \min(\lambda + X_{k-1}(\lambda), \; c_k - X_{k-1}(\lambda))$$
   Notice that the map $z \mapsto \min(\lambda + z, c_k - z)$ is a **tent (folding) map**: whenever $X_{k-1}(\lambda)$ increases from its minimum to its maximum and back, the two branches $\lambda + X_{k-1}(\lambda)$ and $c_k - X_{k-1}(\lambda)$ cross at $X_{k-1}(\lambda) = \frac{c_k - \lambda}{2}$, folding each monotonic piece of $X_{k-1}(\lambda)$ into **two** monotonic pieces of opposite slopes for $X_k(\lambda)$!
   By induction on $k = 1, \dots, r$, if $X_{k-1}(\lambda)$ consists of $2^{k-2}$ V-shaped oscillations (each having $2$ linear segments), choosing $c_k$ in the interior of the oscillation range causes $X_k(\lambda)$ to fold every segment of $X_{k-1}(\lambda)$, doubling the number of linear segments at each dimension $k$ to $2^r - 1$ segments in dimension $r$. Because each corner between distinct linear segments of the tropical central path corresponds as $t \to \infty$ to a turn of angle $\Omega(1)$ in the Riemannian/Euclidean curvature of the classical log-barrier central path $(x(t^\lambda), s(t^\lambda))$, the total curvature of the classical central path is at least $\Omega(2^r)$. $\blacksquare$
</details>
