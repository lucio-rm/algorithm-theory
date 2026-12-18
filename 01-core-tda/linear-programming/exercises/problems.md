# Linear Programming — Exercise Set (`problems.md`)

**Module**: `01.05` — Linear Programming  
**Scale**: Internal 6-tier pedagogical scale (`Level 0` through `Level 5`).  
**Distribution**: Exactly 15 exercises (1 Level 0, 1 Level 1, 5 Level 2, 5 Level 4, 3 Level 5).  
**Instructions**: Attempt each problem in your physical notebook before expanding any `<details>` hint or consulting [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces

### Exercise 1: Graphical 2D Linear Program Solution, Polytope Geometry, and Vertices
- **Difficulty**: `Level 0`
- **Learning Objectives**: Plot the feasible region polyhedron, identify all extreme point vertices, and slide the objective gradient to find the optimal solution.
- **Prerequisites**: [`theory/fundamentals.md` §2, §3](../theory/fundamentals.md)
- **Statement**:
  Consider the linear program:
  $$\begin{aligned}
  \text{Maximize} \quad & z = 5 x_1 + 4 x_2 \\
  \text{Subject to} \quad & x_1 + 2 x_2 \le 12 \\
  & 3 x_1 + 2 x_2 \le 24 \\
  & x_1 \le 7 \\
  & x_1 \ge 0, \; x_2 \ge 0
  \end{aligned}$$
  1. Graph the feasible region $\mathcal{P} \subset \mathbb{R}^2$ and list the coordinates of all its extreme point vertices.
  2. Compute the objective value $z$ at each vertex.
  3. Draw the normal gradient vector $\nabla z$ and the optimal contour line $5 x_1 + 4 x_2 = z^*$.

<details>
<summary><strong>Hint 1</strong></summary>
Find intersection points: $(0, 0)$, $(0, 6)$, $(7, 0)$, intersection of $x_1 = 7$ with $3x_1 + 2x_2 = 24$, and intersection of $x_1 + 2x_2 = 12$ with $3x_1 + 2x_2 = 24$.
</details>

---

## Level 1 — Standard Baseline Implementation

### Exercise 2: Baseline Implementation: Simplex Tableau Pivot and Canonical Form Conversion
- **Difficulty**: `Level 1`
- **Learning Objectives**: Convert general LPs into equational slack form and implement/trace the fundamental elementary row operations of a Simplex tableau pivot.
- **Prerequisites**: [`theory/fundamentals.md` §2.1, §7.1, §7.2](../theory/fundamentals.md)
- **Statement**:
  1. Convert the following LP into Equational Slack Form ($\max c^T x$ s.t. $\bar{A} \bar{x} = b, \bar{x} \ge 0$) handling unrestricted variables and $\ge$ inequalities:
     $$\begin{aligned}
     \text{Minimize} \quad & 2 x_1 - 3 x_2 + x_3 \\
     \text{Subject to} \quad & x_1 + x_2 - 2 x_3 \ge -4 \\
     & 2 x_1 - x_2 + x_3 = 5 \\
     & x_1 \ge 0, \; x_2 \le 0, \; x_3 \in \mathbb{R}
     \end{aligned}$$
  2. Given the canonical slack LP:
     $$\begin{aligned}
     \text{Maximize} \quad & z = 3 x_1 + 2 x_2 \\
     \text{Subject to} \quad & 2 x_1 + x_2 + s_1 = 100 \\
     & x_1 + x_2 + s_2 = 80 \\
     & x_1, x_2, s_1, s_2 \ge 0
     \end{aligned}$$
     Set up the initial Simplex tableau, perform the first pivot step by hand (identifying entering variable, theta ratio test, and pivot row), and provide a clean Python function performing an in-place tableau pivot.

<details>
<summary><strong>Hint 1</strong></summary>
Entering variable is $x_1$ with reduced cost $-3$. Ratios: $100/2 = 50$, $80/1 = 80 \implies s_1$ leaves.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving

### Exercise 3: Dual Linear Program Formulation with Mixed Constraints
- **Difficulty**: `Level 2`
- **Learning Objectives**: Systematically apply duality transformation rules to write the dual of an arbitrary linear program with mixed constraint types and unrestricted variables.
- **Prerequisites**: [`theory/fundamentals.md` §6.1, §6.2](../theory/fundamentals.md)
- **Statement**:
  Formulate the exact Dual Linear Program for:
  $$\begin{aligned}
  \text{Maximize} \quad & 4 x_1 + x_2 + 3 x_3 \\
  \text{Subject to} \quad & x_1 - x_2 + 2 x_3 \le 6 \\
  & 2 x_1 + 3 x_2 - x_3 \ge 4 \\
  & 3 x_1 + x_2 + x_3 = 8 \\
  & x_1 \ge 0, \; x_2 \le 0, \; x_3 \in \mathbb{R}
  \end{aligned}$$
  State the domain and sign restrictions for each dual variable $y_1, y_2, y_3$.

<details>
<summary><strong>Hint 1</strong></summary>
Let dual variables be $y_1, y_2, y_3$. The constraints imply: $y_1 \ge 0$ (from $\le$), $y_2 \le 0$ (from $\ge$), $y_3 \in \mathbb{R}$ (from $=$).
</details>

---

### Exercise 4: Weak Duality Verification and Duality Gap Calculation
- **Difficulty**: `Level 2`
- **Learning Objectives**: Evaluate primal and dual objective values at feasible points and verify the Weak Duality inequality $c^T x \le b^T y$.
- **Prerequisites**: [`theory/fundamentals.md` §8.1](../theory/fundamentals.md)
- **Statement**:
  Consider the Primal LP:
  $$\begin{aligned}
  \text{Maximize} \quad & 2 x_1 + 3 x_2 \\
  \text{Subject to} \quad & x_1 + 2 x_2 \le 8 \\
  & 2 x_1 + x_2 \le 7 \\
  & x_1, x_2 \ge 0
  \end{aligned}$$
  1. Write the Dual LP.
  2. Show that $x = (1, 2)$ is primal-feasible, and evaluate $z_{\text{primal}}(x)$.
  3. Show that $y = (1, 1)$ is dual-feasible, and evaluate $w_{\text{dual}}(y)$.
  4. Verify that $z_{\text{primal}}(x) \le w_{\text{dual}}(y)$, and compute the duality gap.

<details>
<summary><strong>Hint 1</strong></summary>
Dual is $\min 8 y_1 + 7 y_2$ s.t. $y_1 + 2 y_2 \ge 2$, $2 y_1 + y_2 \ge 3$, $y_1, y_2 \ge 0$.
</details>

---

### Exercise 5: Complementary Slackness Optimality Verification
- **Difficulty**: `Level 2`
- **Learning Objectives**: Use the Complementary Slackness conditions to verify whether a candidate solution is optimal without solving the full Simplex algorithm.
- **Prerequisites**: [`theory/fundamentals.md` §8.3](../theory/fundamentals.md)
- **Statement**:
  Consider the Primal LP:
  $$\begin{aligned}
  \text{Maximize} \quad & 7 x_1 + 6 x_2 + 5 x_3 - 2 x_4 \\
  \text{Subject to} \quad & x_1 + 3 x_2 + 5 x_3 - 2 x_4 \le 4 \\
  & 2 x_1 - 2 x_2 + 3 x_3 + 8 x_4 \le 3 \\
  & x_1, x_2, x_3, x_4 \ge 0
  \end{aligned}$$
  A candidate claims that $x^* = (0, 4/3, 0, 0)$ is an optimal solution.
  1. Verify that $x^*$ is primal-feasible. Which primal constraints are tight?
  2. Write the Dual LP and apply Complementary Slackness to formulate a system of linear equations for candidate dual variables $y^* = (y_1^*, y_2^*)$.
  3. Solve for $y^*$ and verify whether $y^*$ is dual-feasible ($y^* \ge 0$ and $A^T y^* \ge c$).
  4. Is $x^*$ optimal? State your conclusion.

<details>
<summary><strong>Hint 1</strong></summary>
Since $x_2^* = 4/3 > 0$, the 2nd dual constraint must be tight: $3 y_1 - 2 y_2 = 6$.
Check primal constraint 1: $3(4/3) = 4 == 4$ (tight). Primal constraint 2: $-2(4/3) = -8/3 < 3$ (slack!).
Since constraint 2 is slack, $y_2^* = 0$.
</details>

---

### Exercise 6: Stigler's 1945 Diet Problem and Shadow Prices
- **Difficulty**: `Level 2`
- **Learning Objectives**: Formulate the classical 1945 Stigler Diet Problem and interpret the economic meaning of dual variables as shadow prices.
- **Prerequisites**: [`theory/fundamentals.md` §1, §6.1, §8.3](../theory/fundamentals.md)
- **Statement**:
  A person requires at least $N_i$ units of $m$ nutritional elements (calories, protein, vitamin C, etc.) per day. There are $n$ foods available; 1 unit of food $j$ costs $c_j > 0$ and contains $a_{ij} \ge 0$ units of nutrient $i$.
  1. Formulate the primal LP to minimize total daily food cost while satisfying all nutritional requirements.
  2. Formulate the Dual LP.
  3. Give an economic interpretation of the dual variables $y_i$ as "synthetic nutrient pill prices." Explain why the dual objective represents the maximum price a nutrient pill company can charge without being undercut by real food.

<details>
<summary><strong>Hint 1</strong></summary>
Dual constraints $\sum_{i=1}^m a_{ij} y_i \le c_j$ state that the pill vendor cannot charge more for the nutrient bundle in food $j$ than the cost of buying the actual food $j$.
</details>

---

### Exercise 7: Multi-Period Production Planning with Inventory Dynamics
- **Difficulty**: `Level 2`
- **Learning Objectives**: Model multi-period inventory dynamics, carrying costs, and production capacity bounds as a linear program.
- **Prerequisites**: [`theory/fundamentals.md` §6.1](../theory/fundamentals.md)
- **Statement**:
  A factory must fulfill customer demand $d_t$ for periods $t = 1, \dots, T$.
  In period $t$, regular production cost is $c_t$ per unit up to capacity $C_t$; overtime production cost is $o_t > c_t$ up to capacity $O_t$.
  Units stored in inventory from period $t$ to $t+1$ incur storage cost $h_t$ per unit. Initial inventory is $I_0 = 0$, and maximum warehouse capacity is $W$.
  1. Define decision variables and formulate the Linear Program to minimize total production and inventory costs.
  2. Prove that the inventory balance equations $I_t = I_{t-1} + x_t + y_t - d_t$ preserve conservation of flow.

<details>
<summary><strong>Hint 1</strong></summary>
Let $x_t$ be regular production, $y_t$ overtime production, $I_t$ inventory at the end of period $t$.
</details>

---

## Level 4 — Rigorous Mathematical Proofs, Hardness, & Structural Invariants

### Exercise 8: Phase 1 Simplex Execution on Infeasible and Non-Trivial LPs ($b_i < 0$)
- **Difficulty**: `Level 4`
- **Learning Objectives**: Set up and execute Phase 1 of the Two-Phase Simplex algorithm when the origin is not feasible, and detect infeasibility certificates.
- **Prerequisites**: [`theory/fundamentals.md` §7.4, §8.4](../theory/fundamentals.md)
- **Statement**:
  Consider the LP:
  $$\begin{aligned}
  \text{Maximize} \quad & 2 x_1 + 3 x_2 \\
  \text{Subject to} \quad & x_1 + x_2 \ge 4 \\
  & x_1 + 2 x_2 \le 8 \\
  & x_1, x_2 \ge 0
  \end{aligned}$$
  1. Explain why standard slack variables do not provide an immediate feasible basis.
  2. Formulate the Phase 1 auxiliary problem with artificial variable $a_1$.
  3. Solve Phase 1 to drive $a_1 = 0$, extract the resulting BFS, and execute Phase 2 to find the optimal solution.
  4. State the mathematical condition during Phase 1 that proves an arbitrary LP is infeasible.

<details>
<summary><strong>Hint 1</strong></summary>
Constraint 1 in equational form: $x_1 + x_2 - s_1 + a_1 = 4$. Minimize $a_1$. If optimal Phase 1 objective $w^* > 0$, the LP is infeasible.
</details>

---

### Exercise 9: Beale's Degenerate Cycling Example & Bland's Anti-Cycling Rule Trace
- **Difficulty**: `Level 4`
- **Learning Objectives**: Trace how degeneracy causes Simplex to cycle endlessly under Dantzig's rule, and prove that Bland's rule guarantees finite termination.
- **Prerequisites**: [`theory/fundamentals.md` §1.1, §7.3](../theory/fundamentals.md)
- **Statement**:
  In 1955, E. M. L. Beale constructed the following degenerate linear program:
  $$\begin{aligned}
  \text{Maximize} \quad & 10 x_1 - 57 x_2 - 9 x_3 - 24 x_4 \\
  \text{Subject to} \quad & 0.5 x_1 - 5.5 x_2 - 2.5 x_3 + 9 x_4 \le 0 \\
  & 0.5 x_1 - 1.5 x_2 - 0.5 x_3 + x_4 \le 0 \\
  & x_1 \le 1 \\
  & x_1, x_2, x_3, x_4 \ge 0
  \end{aligned}$$
  1. Show that the initial basic solution has $s_1 = 0, s_2 = 0, s_3 = 1$ (degenerate at the origin).
  2. Explain why Dantzig's rule (entering variable with largest positive reduced cost, breaking ratio ties arbitrarily) cycles through 6 distinct bases and returns to the initial tableau.
  3. Apply **Bland's Smallest-Index Rule** and prove that the algorithm avoids cycling and terminates with optimal objective value $z^* = 1$.

<details>
<summary><strong>Hint 1</strong></summary>
Under Bland's rule, candidate entering variables with positive reduced costs are chosen by minimum index $j$. When ratios tie at 0, the leaving basic variable with smallest index leaves.
</details>

---

### Exercise 10: Chebyshev Center of a Polyhedron
- **Difficulty**: `Level 4`
- **Learning Objectives**: Formulate the geometric problem of finding the largest Euclidean ball inscribed inside a polyhedron as an LP.
- **Prerequisites**: [`theory/fundamentals.md` §2.2, §10](../theory/fundamentals.md)
- **Statement**:
  Let $\mathcal{P} = \{x \in \mathbb{R}^n \mid a_i^T x \le b_i, \; i = 1, \dots, m\}$ be a non-empty bounded polyhedron.
  We want to find the **Chebyshev Center** of $\mathcal{P}$: the center $x_c \in \mathcal{P}$ of the largest Euclidean ball $\mathcal{B}(x_c, r) = \{x \in \mathbb{R}^n \mid \|x - x_c\|_2 \le r\}$ completely contained inside $\mathcal{P}$.
  1. Prove that ball $\mathcal{B}(x_c, r) \subseteq \mathcal{P}$ if and only if:
     $$a_i^T x_c + r \|a_i\|_2 \le b_i \quad \forall i \in \{1, \dots, m\}$$
  2. Formulate the optimization problem over variables $(x_c, r)$ and prove that it is a Linear Program.

<details>
<summary><strong>Hint 1</strong></summary>
The point in $\mathcal{B}(x_c, r)$ that maximizes $a_i^T x$ is $x_c + r \frac{a_i}{\|a_i\|_2}$.
Its inner product is $a_i^T x_c + r \|a_i\|_2$.
</details>

---

### Exercise 11: Max-Flow Min-Cut Theorem via Strong LP Duality
- **Difficulty**: `Level 4`
- **Learning Objectives**: Prove the Max-Flow Min-Cut Theorem rigorously using Linear Programming Duality and total unimodularity.
- **Prerequisites**: [`theory/fundamentals.md` §8.2, §10.1](../theory/fundamentals.md)
- **Statement**:
  Consider a network $G = (V, E)$ with source $s$, sink $t$, and edge capacities $u_e \ge 0$.
  1. Write the Maximum Flow problem as a primal LP with edge flow variables $f_e$.
  2. Write the Dual LP. Show that dual variables correspond to node potentials $p_v$ and edge potentials $d_e \ge 0$.
  3. Prove that at any extreme point solution of the dual LP, $p_v \in \{0, 1\}$ and $d_e \in \{0, 1\}$.
  4. Conclude that the optimal dual value equals the capacity of a Minimum $s$-$t$ Cut, proving the **Max-Flow Min-Cut Theorem** as a direct corollary of Strong Duality!

<details>
<summary><strong>Hint 1</strong></summary>
Dual constraints: $d_{uv} + p_u - p_v \ge 0$ for all $(u, v) \in E$, with $p_s = 1, p_t = 0$.
Objective: minimize $\sum_{e \in E} u_e d_e$.
</details>

---

### Exercise 12: Shortest Paths LP Duality and Bellman-Ford Node Potentials
- **Difficulty**: `Level 4`
- **Learning Objectives**: Relate shortest paths to LP duality, showing that node distances are dual shadow prices and slack variables correspond to edge relaxations.
- **Prerequisites**: [`theory/fundamentals.md` §10.2](../theory/fundamentals.md)
- **Statement**:
  Given a directed graph $G = (V, E)$ with non-negative edge lengths $w_e \ge 0$, we wish to find the shortest path from $s$ to $t$.
  1. Formulate the primal LP as sending 1 unit of flow from $s$ to $t$ minimizing total edge cost $\sum_{e \in E} w_e f_e$.
  2. Write the Dual LP. Show that the dual variables $d_v$ represent node potential distances.
  3. What do the dual constraints $d_v - d_u \le w_{uv}$ represent?
  4. Show how the Bellman-Ford relaxation step $d_v \leftarrow \min(d_v, d_u + w_{uv})$ directly eliminates dual constraint violations.

<details>
<summary><strong>Hint 1</strong></summary>
Dual LP: $\max d_t - d_s$ s.t. $d_v - d_u \le w_{uv}$ for all $(u, v) \in E$.
</details>

---

## Level 5 — Research Frontier Challenge / State-of-the-Art / Open Barriers

### Exercise 13: Total Unimodularity (TUM) of Bipartite Incidence Matrices (Hoffman-Kruskal Theorem)
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove that the vertex-edge incidence matrix of any bipartite graph is totally unimodular, guaranteeing integrality of polyhedra.
- **Prerequisites**: [`theory/fundamentals.md` §1.1, §10.3](../theory/fundamentals.md)
- **Statement**:
  Let $A$ be the $n \times m$ vertex-edge incidence matrix of an undirected bipartite graph $G = (L \cup R, E)$:
  $$A_{v, e} = \begin{cases} 1 & \text{if vertex } v \text{ is an endpoint of edge } e \\ 0 & \text{otherwise} \end{cases}$$
  1. State the definition of a Totally Unimodular (TUM) matrix.
  2. Prove by induction on the size of submatrix $k \times k$ that every square submatrix of $A$ has determinant in $\{0, 1, -1\}$.
  3. Apply the Hoffman–Kruskal Theorem to prove that the polytope $\{x \ge 0 \mid A x \le 1\}$ has purely integer extreme points.

<details>
<summary><strong>Hint 1</strong></summary>
Every column of $A$ contains exactly two 1s (one in $L$, one in $R$).
If a column in the submatrix has zero 1s, det is 0. If it has one 1, expand by minors. If every column has two 1s, sum rows in $L$ equals sum rows in $R \implies$ rows are linearly dependent $\implies$ det is 0.
</details>

---

### Exercise 14: Complete Proof of Farkas' Lemma via the Strict Separating Hyperplane Theorem
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove the foundational theorem of alternative systems using the geometric Hyperplane Separation Theorem.
- **Prerequisites**: [`theory/fundamentals.md` §8.4](../theory/fundamentals.md)
- **Statement**:
  Let $A \in \mathbb{R}^{m \times n}$ and $b \in \mathbb{R}^m$.
  Prove that exactly one of the following two statements holds:
  1. $\exists x \in \mathbb{R}^n$ such that $A x = b$ and $x \ge 0$.
  2. $\exists y \in \mathbb{R}^m$ such that $A^T y \ge 0$ and $b^T y < 0$.
  *Guide*:
  - Prove that both statements cannot hold simultaneously using inner products.
  - Let $\mathcal{K} = \{A x \mid x \ge 0\}$ be the convex cone generated by the columns of $A$. Prove that $\mathcal{K}$ is closed and convex.
  - If $b \notin \mathcal{K}$, apply the Strict Separating Hyperplane Theorem between the closed convex set $\mathcal{K}$ and point $b$ to construct vector $y$.

<details>
<summary><strong>Hint 1</strong></summary>
If both held: $0 > b^T y = (Ax)^T y = x^T (A^T y) \ge 0$, since $x \ge 0$ and $A^T y \ge 0$. Contradiction!
</details>

---

### Exercise 15: The Klee-Minty Cube: Proof of Exponential $\Theta(2^n)$ Pivots for Dantzig's Simplex Rule
- **Difficulty**: `Level 5`
- **Learning Objectives**: Analyze the construction of the deformed hypercube where Dantzig's Simplex rule takes $2^n - 1$ pivots, proving exponential worst-case complexity.
- **Prerequisites**: [`theory/fundamentals.md` §1.1, §11, §12.1](../theory/fundamentals.md)
- **Statement**:
  Consider the Klee-Minty LP in $\mathbb{R}^n$ with perturbation parameter $0 < \epsilon < 1/2$:
  $$\begin{aligned}
  \text{Maximize} \quad & x_n \\
  \text{Subject to} \quad & \epsilon \le x_1 \le 1 \\
  & \epsilon x_{i-1} \le x_i \le 1 - \epsilon x_{i-1} \quad (i = 2, \dots, n)
  \end{aligned}$$
  1. Show that the feasible region is a perturbed $n$-dimensional hypercube with $2^n$ vertices.
  2. Prove that there exists a sequence of $2^n - 1$ pivot steps connecting all $2^n$ vertices such that the objective $x_n$ strictly increases at every single step.
  3. Explain why the standard Dantzig pivot rule follows this Hamiltonian path of vertices, establishing a worst-case lower bound of $\Omega(2^n)$ for Simplex, and how Spielman-Teng Smoothed Analysis resolves this paradox.

<details>
<summary><strong>Hint 1</strong></summary>
The transformation tilts each face of the hypercube slightly so that traveling along the edges visits vertices in Gray code order!
</details>
