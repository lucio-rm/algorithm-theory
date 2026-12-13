# Linear Programming: Polyhedral Geometry, Two-Phase Simplex, and Duality Theory

**Module**: `01.05` — Linear Programming  
**Stage**: [`01-core-tda`](../README.md)  
**Prerequisites**: [`00.1 Mathematical Foundations`](../../../00-prerequisites/mathematical-foundations/README.md), [`01.04 Dynamic Programming`](../../dynamic-programming/README.md)  
**Unlocks**: [`01.06 Network Flows`](../../network-flows/README.md), [`01.08 Approximation Algorithms`](../../approximation-algorithms/README.md), [`02.01 Matroid & Submodular Optimization`](../../../02-advanced-tda/matroid-and-submodular-optimization/README.md)

---

## 1. Motivation

**Linear Programming (LP)** is the crowning achievement of continuous constrained optimization, serving as the universal mathematical modeling language for operations research, algorithmic game theory, network routing, and theoretical computer science. Formulated during World War II by George Dantzig, Leonid Kantorovich, and John von Neumann, Linear Programming optimizes a linear objective function subject to a system of linear equality and inequality constraints.

Linear Programming holds a unique status in algorithms:
1. **Unifying Bridge**: Maximum Flow, Minimum-Cost Flow, Bipartite Matching, Shortest Paths, Two-Player Zero-Sum Matrix Games, and Markowitz portfolio optimization all reduce to Linear Programs.
2. **Total Unimodularity (TUM)**: When the constraint matrix $A$ is totally unimodular, the continuous linear relaxation **automatically guarantees integral extreme points**, solving discrete combinatorial problems in polynomial continuous time.
3. **Duality Theory**: The **Strong Duality Theorem** proves that every optimization problem has a companion dual problem whose optimal value is identical, delivering **mathematical certificates of optimality, unboundedness, and infeasibility**.
4. **Relaxation Engine**: For NP-hard problems, LP relaxations provide the foundational bounding tool for Branch-and-Bound and approximation algorithms via randomized rounding and primal-dual schemas.

```mermaid
flowchart TD
    Primal["Primal Problem\nMaximize cᵀ x\ns.t. Ax ≤ b, x ≥ 0"] <-->|Strong Duality\ncᵀ x* = bᵀ y*| Dual["Dual Problem\nMinimize bᵀ y\ns.t. Aᵀ y ≥ c, y ≥ 0"]
    Primal --> Simplex["Two-Phase Simplex\n(Edge-walking along vertices)"]
    Primal --> Interior["Interior Point / Ellipsoid\n(Polynomial interior trajectory)"]
    Simplex --> CertOpt["Certificate of Optimality\n(Complementary Slackness)"]
    Simplex --> CertInfeas["Certificate of Infeasibility\n(Farkas' Lemma)"]
    Simplex --> CertUnbound["Certificate of Unboundedness\n(Infinite Extreme Ray)"]
```

### 1.1 Historical Genesis and Foundational Breakthroughs

The mathematical architecture of Linear Programming emerged through military logistics, economic planning, and game-theoretic breakthroughs:

- **1939 — Leonid Kantorovich (Economic Planning in the USSR)**: Tasked with optimizing the distribution of raw materials for plywood production at the Leningrad Plywood Trust, Kantorovich formulated the first linear programming models in *"Mathematical Methods in the Organization and Planning of Production"*. He recognized that resolving resource allocation yielded Lagrange multipliers with economic interpretations as "shadow prices" or objectively determined valuations, work for which he was awarded the 1975 Nobel Memorial Prize in Economic Sciences.
- **1947 — George Dantzig (The Simplex Algorithm)**: Working for the U.S. Air Force on Project SCOOP (Scientific Computation of Optimum Programs) to mechanize military deployment planning, Dantzig invented the **Simplex Method**. Instead of inspecting all exponential combinations of constraints, Dantzig realized that moving along the 1-skeleton (edges) of the feasible polyhedron from vertex to adjacent improving vertex converged rapidly to the global optimum.
- **1947 — John von Neumann (Duality Theory & Matrix Games)**: In October 1947, Dantzig visited Princeton to present the Simplex method to John von Neumann. Within minutes, von Neumann connected Dantzig's formulation to his 1928 Minimax Theorem for zero-sum two-player games. Von Neumann formulated **Linear Programming Duality**, proving that every maximization problem has an equivalent minimization dual whose optimum value coincides identically ($c^T x^* = b^T y^*$).
- **1956 — Alan Hoffman & Joseph Kruskal (Total Unimodularity)**: In *"Integral Boundary Points of Convex Polyhedra"*, Hoffman and Kruskal characterized the precise condition under which a continuous linear program is guaranteed to produce an integer solution: a matrix $A$ is **Totally Unimodular (TUM)** if every square subdeterminant is in $\{0, 1, -1\}$. This bridged continuous linear optimization and discrete combinatorics, proving why network flow and bipartite matching LPs always yield integer optima.
- **1977 — Robert G. Bland (Anti-Cycling Pivot Rules)**: In degenerate linear programs, standard pivot rules can visit the same sequence of bases infinitely without progressing (cycling). In *"New Finite Pivoting Rules for the Simplex Method"*, Bland proved that choosing the entering and leaving variables with the **smallest index** mathematically guarantees termination and prevents cycling without perturbation.
- **1979 — Leonid Khachiyan (The Ellipsoid Algorithm)**: In *"A Polynomial Algorithm in Linear Programming"*, Khachiyan resolved one of the foremost open questions in computer science: whether Linear Programming lies in the complexity class $\mathbf{P}$. By adapting Soviet convex optimization techniques (Nemirovski and Yudin) using shrinking multidimensional ellipsoids enclosing the feasible region, Khachiyan proved LP is solvable in $O(n^4 L)$ operations in the Turing model.
- **1984 — Narendra Karmarkar (Interior Point Methods)**: At AT&T Bell Laboratories, Karmarkar introduced a revolutionary polynomial-time projective scaling algorithm (*"A New Polynomial-Time Algorithm for Linear Programming"*). Unlike the Simplex method which crawls along the exterior boundary vertices, and unlike the Ellipsoid method which is slow in practice, Karmarkar's method cut through the **interior** of the polytope, achieving $O(n^{3.5} L)$ worst-case bounds while competing with Simplex on large-scale real-world industrial instances.
- **2004 — Daniel Spielman & Shang-Hua Teng (Smoothed Analysis of the Simplex Method)**: Despite worst-case exponential bounds (such as Klee-Minty cubes requiring $2^n - 1$ pivots), Simplex consistently terminates in linear to quadratic pivots in practice. Spielman and Teng resolved this long-standing paradox by inventing **Smoothed Analysis**: they proved that under slight Gaussian noise perturbations ($\sigma$), the shadow-vertex Simplex algorithm has polynomial expected runtime $O(\text{poly}(n, m, \sigma^{-1}))$, a breakthrough recognized with the Gödel Prize.

---

## 2. Mathematical Foundations: Polyhedral Geometry & Basic Feasible Solutions

### 2.1 Standard and Canonical Forms

A linear program can be represented in several mathematically equivalent formulations:

1. **Standard Inequality Form (Canonical Primal)**:
   $$\begin{aligned}
   \text{Maximize} \quad & z = c^T x = \sum_{j=1}^n c_j x_j \\
   \text{Subject to} \quad & A x \le b \\
   & x \ge 0
   \end{aligned}$$
   where $A \in \mathbb{R}^{m \times n}, b \in \mathbb{R}^m, c \in \mathbb{R}^n$.

2. **Equational / Slack Form**:
   By introducing non-negative slack variables $s \in \mathbb{R}^m$ ($s = b - Ax \ge 0$):
   $$\begin{aligned}
   \text{Maximize} \quad & c^T x \\
   \text{Subject to} \quad & A x + I_m s = b \\
   & x \ge 0, \; s \ge 0
   \end{aligned}$$
   Setting $\bar{A} = [A \mid I_m] \in \mathbb{R}^{m \times (n+m)}$ and $\bar{x} = \begin{bmatrix} x \\ s \end{bmatrix} \ge 0$, the constraints become $\bar{A} \bar{x} = b, \bar{x} \ge 0$.

### 2.2 Polyhedral Geometry, Extreme Points, and the Fundamental Theorem

Let $\mathcal{P} = \{x \in \mathbb{R}^n \mid A x \le b, x \ge 0\}$ be the **feasible region**.
- Each linear inequality defines an affine half-space in $\mathbb{R}^n$.
- The feasible region $\mathcal{P}$ is the intersection of finitely many half-spaces, forming a **convex polyhedron** (or a **polytope** if bounded).

**Definitions**:
- A point $x \in \mathcal{P}$ is an **extreme point (vertex)** if it cannot be expressed as a strict convex combination of two distinct points in $\mathcal{P}$:
  $$x = \lambda y + (1 - \lambda) z \text{ with } y, z \in \mathcal{P}, \lambda \in (0, 1) \implies x = y = z$$
- In the equational system $A x = b, x \ge 0$ with $\text{rank}(A) = m \le n$:
  Choose $m$ linearly independent columns of $A$ to form an $m \times m$ invertible **basis matrix** $B$. The remaining $n - m$ variables are **non-basic** ($N$).
  Setting all non-basic variables to zero ($x_N = 0$), the unique solution for the basic variables is:
  $$x_B = B^{-1} b$$
  The vector $x = (x_B, x_N)$ is a **Basic Solution**. If $x_B \ge 0$, it is a **Basic Feasible Solution (BFS)**.

> **Fundamental Theorem of Linear Programming**:
> 1. If the feasible region $\mathcal{P}$ is non-empty, there exists at least one Basic Feasible Solution (extreme point).
> 2. If an optimal solution exists, at least one optimal solution is attained at a Basic Feasible Solution (extreme point).
> 3. If the objective function is unbounded on $\mathcal{P}$, $\mathcal{P}$ contains an infinite extreme ray along which $c^T x \to \infty$.

---

## 3. Intuition Through a Small Example: Graphical 2D Linear Program

Maximize $z = 3 x_1 + 2 x_2$ subject to:
1. $2 x_1 + x_2 \le 100$
2. $x_1 + x_2 \le 80$
3. $x_1 \le 40$
4. $x_1 \ge 0, x_2 \ge 0$

```
  x2 ^
 100 +        (0, 80)
     |          \
  80 +           *-----------\  (20, 60) <-- OPTIMUM (z = 180)
     |           |            \
     |           |  FEASIBLE   \
     |           |   REGION     * (40, 20)
     |           |              |
     +-----------+--------------+--------> x1
    (0, 0)      (40, 0)        (50, 0)
```

1. **Feasible Region Vertices**:
   - $(0, 0) \implies z = 0$
   - $(40, 0) \implies z = 120$
   - Intersection of $x_1 = 40$ and $2x_1 + x_2 = 100 \implies (40, 20) \implies z = 3(40) + 2(20) = 160$
   - Intersection of $2x_1 + x_2 = 100$ and $x_1 + x_2 = 80 \implies (20, 60) \implies z = 3(20) + 2(60) = \mathbf{180}$
   - $(0, 80) \implies z = 3(0) + 2(80) = 160$
2. **Objective Contour**: The level curves $3x_1 + 2x_2 = k$ have normal gradient $\nabla z = (3, 2)$. Sliding the contour line outward, the last vertex of $\mathcal{P}$ it touches before exiting is $(20, 60)$, yielding maximum value $z^* = 180$.

---

## 4. Naive Approaches across Canonical LP Domains

How might a naive algorithm search for the optimum?
In an equational system with $m$ constraints and $n$ variables, a Basic Feasible Solution corresponds to selecting a subset of $m$ basic columns out of $n$.

A naive brute-force algorithm would:
1. Enumerate all $\binom{n}{m}$ possible column subsets of size $m$.
2. For each subset $B$, invert $B$ and compute $x_B = B^{-1} b$.
3. Check feasibility: test if $x_B \ge 0$.
4. Evaluate objective $c_B^T x_B$ and take the maximum.

---

## 5. Why Naive Approaches Fail: Combinatorial Vertex Explosion

For moderate industrial instances:
- With $n = 100$ variables and $m = 50$ constraints:
  $$\binom{100}{50} = \frac{100!}{50! \, 50!} \approx 1.008 \times 10^{29} \text{ basic subsets}$$
  Even evaluating 1 trillion bases per second would require **3.2 billion years**.
- With $n = 1000$ and $m = 500$: $\binom{1000}{500} \approx 2.7 \times 10^{299}$, dwarfing the number of atoms in the observable universe ($10^{80}$).

The **Simplex Algorithm** avoids combinatorial enumeration by walking along the 1-dimensional edges of the polytope from vertex to adjacent vertex, strictly improving the objective at each step. In practice, Simplex visits only a tiny fraction (often $O(m)$ to $O(m \log n)$) of all vertices.

---

## 6. Formal Problem Definitions & Duality Transformations

### 6.1 The Canonical Primal-Dual Pair

| Characteristic | Primal LP ($\mathcal{P}$) | Dual LP ($\mathcal{D}$) |
| :--- | :--- | :--- |
| **Optimization Sense** | $\text{Maximize } c^T x$ | $\text{Minimize } b^T y$ |
| **Constraint Matrix** | $A x \le b$ ($m$ inequalities) | $A^T y \ge c$ ($n$ inequalities) |
| **Variables** | $x \in \mathbb{R}^n, \; x \ge 0$ | $y \in \mathbb{R}^m, \; y \ge 0$ |
| **Objective Coefficients** | $c \in \mathbb{R}^n$ | $b \in \mathbb{R}^m$ |
| **RHS Constants** | $b \in \mathbb{R}^m$ | $c \in \mathbb{R}^n$ |

### 6.2 The General Recipe: Transformation Rules

For general linear programs with mixed constraints and unrestricted variables:

| Primal Constraint / Variable | Dual Variable / Constraint |
| :--- | :--- |
| $i$-th constraint is $\le$ | $y_i \ge 0$ |
| $i$-th constraint is $\ge$ | $y_i \le 0$ |
| $i$-th constraint is $=$ | $y_i \in \mathbb{R}$ (unrestricted) |
| $x_j \ge 0$ | $j$-th dual constraint is $\ge$ |
| $x_j \le 0$ | $j$-th dual constraint is $\le$ |
| $x_j \in \mathbb{R}$ (unrestricted) | $j$-th dual constraint is $=$ |

*Rule of Thumb*: Every constraint in the primal becomes a variable in the dual; every variable in the primal becomes a constraint in the dual.

---

## 7. Algorithmic Model: The Two-Phase Simplex Method

### 7.1 The Simplex Tableau and Reduced Costs

Partition variables into basic variables $x_B$ and non-basic variables $x_N$:
$$B x_B + N x_N = b \implies x_B = B^{-1} b - B^{-1} N x_N$$
The objective function can be expressed purely in terms of non-basic variables:
$$z = c_B^T x_B + c_N^T x_N = c_B^T B^{-1} b + (c_N^T - c_B^T B^{-1} N) x_N$$
The vector $\bar{c}_N^T = c_N^T - c_B^T B^{-1} N$ contains the **reduced costs**.
- In maximization: if $\bar{c}_j \le 0$ for all $j \in N$, increasing any non-basic variable cannot increase $z$. The current BFS is **globally optimal**!
- If some $\bar{c}_e > 0$, increasing $x_e$ increases $z$. Variable $x_e$ is an **entering variable**.

### 7.2 The Ratio Test (Preserving Feasibility)
As $x_e$ increases from 0, basic variables adjust: $x_B = B^{-1} b - (B^{-1} A_{\cdot, e}) x_e$.
To maintain non-negativity $x_B \ge 0$, $x_e$ can increase at most to:
$$\theta^* = \min_{i: d_i > 0} \frac{(B^{-1} b)_i}{d_i}, \quad \text{where } d = B^{-1} A_{\cdot, e}$$
The basic variable achieving this minimum ratio is the **leaving variable** $x_l$.
If $d \le 0$ (all entries non-positive), $x_e$ can increase to $\infty$ without violating feasibility: the LP is **unbounded**.

### 7.3 Degeneracy, Cycling, and Bland's Anti-Cycling Rule
When a basic variable has value 0 ($(B^{-1} b)_i = 0$), the ratio test gives $\theta^* = 0$. The pivot changes the basis without changing the physical vertex or objective value. Under standard pivot rules (like Dantzig's largest coefficient rule), Simplex can cycle endlessly through degenerate bases (e.g., Beale's example).

> **Bland's Rule (Smallest-Index Rule)**:
> 1. **Entering Variable**: Choose the candidate non-basic variable with the **smallest index** $j$:
>    $$e = \min \{j \mid \bar{c}_j > 0\}$$
> 2. **Leaving Variable**: If multiple basic variables tie in the minimum ratio test, choose the basic variable with the **smallest index** $i$.
> 
> *Theorem (Bland 1977)*: Under Bland's rule, the Simplex algorithm never cycles and is guaranteed to terminate in finite steps.

### 7.4 The Two-Phase Simplex Method
If any $b_i < 0$, the origin $x = 0$ is not feasible, and slack variables do not provide an initial BFS.
- **Phase 1**: Formulate an auxiliary LP:
  Let $D = \text{diag}(d_1, \dots, d_m)$ with $d_i = -1$ whenever $b_i < 0$ and $d_i = +1$ otherwise, so that multiplying row $i$ of $A x + I s = b$ by $d_i$ makes every right-hand side non-negative ($D b = |b| \ge 0$, flipping the signs of $A_i$ and $s_i$ on negated rows). Introduce non-negative artificial variables $a_i \ge 0$ (on negated/equality rows, or all $m$ rows) to obtain an immediate feasible basis:
  $$\text{Minimize } \sum_{i} a_i \quad \text{subject to } (D A) x + D s + I a = |b|, \; x, s, a \ge 0.$$
  Solve via Simplex starting with artificial variables as the initial basis.
  - If optimal value $> 0$: The original LP is **Infeasible**.
  - If optimal value $= 0$: All artificial variables are zero. Drop artificial columns to recover an initial BFS for Phase 2.
- **Phase 2**: Solve the original LP starting from the BFS found in Phase 1.

---

## 8. Core Theoretical Theorems and Mathematical Proofs

### 8.1 Theorem 8.1 — The Weak Duality Theorem

**Theorem 8.1**: If $x$ is feasible for the Primal LP ($\max c^T x, Ax \le b, x \ge 0$) and $y$ is feasible for the Dual LP ($\min b^T y, A^T y \ge c, y \ge 0$), then:
$$c^T x \le b^T y$$

**Proof**:
Since $x \ge 0$ and $A^T y \ge c$, taking the inner product with $x$:
$$c^T x \le (A^T y)^T x = y^T A x$$
Since $y \ge 0$ and $A x \le b$, taking the inner product with $y$:
$$y^T (A x) \le y^T b = b^T y$$
Combining both inequalities:
$$c^T x \le y^T A x \le b^T y \implies c^T x \le b^T y. \quad \blacksquare$$

**Immediate Corollaries**:
1. *Duality Gap*: The gap $b^T y - c^T x \ge 0$ is non-negative for all feasible pairs.
2. *Unboundedness Certificate*: If the Primal is unbounded ($z \to \infty$), the Dual must be **Infeasible**.
3. *Optimality Certificate*: If feasible vectors $x^*$ and $y^*$ satisfy $c^T x^* = b^T y^*$, then $x^*$ is optimal for the Primal and $y^*$ is optimal for the Dual.

---

### 8.2 Theorem 8.2 — The Strong Duality Theorem

**Theorem 8.2 (Strong Duality)**: If a linear program is feasible and has a bounded optimal objective value, then its dual is also feasible, bounded, and their optimal objective values are strictly equal:
$$\max_{x \in \mathcal{P}} c^T x = \min_{y \in \mathcal{D}} b^T y.$$

#### The Tripartite Duality Classification
The relationship between primal and dual linear programs falls into exactly one of three mutually exclusive possibilities:
1. **Finite Optimum**: Both Primal and Dual are feasible; both have finite optimal solutions with matching objectives: $c^T x^* = b^T y^*$.
2. **Unboundedness**: If the Primal is unbounded ($z \to +\infty$), the Dual must be **Infeasible**. Conversely, if the Dual is unbounded ($w \to -\infty$), the Primal must be **Infeasible**.
3. **Mutual Infeasibility**: It is possible for **both** Primal and Dual to be simultaneously infeasible.  
   *Concrete Example*: Consider $\max 2x_1 - x_2$ subject to $x_1 - x_2 \le 1$, $-x_1 + x_2 \le -2$, $x_1, x_2 \ge 0$. Adding constraints gives $0 \le -1$ (primal infeasible). Its dual is $\min y_1 - 2y_2$ subject to $y_1 - y_2 \ge 2$, $-y_1 + y_2 \ge -1$, $y_1, y_2 \ge 0$, which simplifies to $y_1 - y_2 \ge 2$ and $y_1 - y_2 \le 1$ (dual infeasible).

**Proof of Strong Duality via the Final Simplex Tableau**:
Suppose the Primal has an optimal solution found by the Simplex method with optimal basis $B$.
At optimality, the reduced costs of all non-basic variables are non-positive (in maximization):
$$c^T - c_B^T B^{-1} \bar{A} \le 0$$
Let $\bar{A} = [A \mid I_m]$. For the slack columns $I_m$ (where $c_{\text{slack}} = 0$):
$$0 - c_B^T B^{-1} I_m \le 0 \implies c_B^T B^{-1} \ge 0$$
Define the candidate dual vector:
$$y^* = (B^{-1})^T c_B \implies (y^*)^T = c_B^T B^{-1}$$
We verify that $y^*$ satisfies all conditions of the Dual LP:
1. *Dual Non-negativity*: $(y^*)^T = c_B^T B^{-1} \ge 0 \implies y^* \ge 0$.
2. *Dual Feasibility*: For the original columns $A$, the reduced costs satisfy:
   $$c^T - c_B^T B^{-1} A \le 0 \implies c^T - (y^*)^T A \le 0 \implies A^T y^* \ge c$$
   Thus $y^*$ is dual-feasible!
3. *Objective Equality*: The dual objective evaluated at $y^*$ is:
   $$b^T y^* = (y^*)^T b = (c_B^T B^{-1}) b = c_B^T (B^{-1} b) = c_B^T x_B^* = c^T x^*$$
By Weak Duality, since $c^T x^* = b^T y^*$, $y^*$ must be an optimal solution to the Dual LP. $\blacksquare$

---

### 8.3 Theorem 8.3 — The Complementary Slackness Theorem

**Theorem 8.3 (Complementary Slackness)**: Let $x^*$ be primal-feasible ($A x^* \le b, x^* \ge 0$) and $y^*$ be dual-feasible ($A^T y^* \ge c, y^* \ge 0$). Then $x^*$ and $y^*$ are optimal for their respective problems if and only if both vector dot-products vanish:
$$(y^*)^T (b - A x^*) = 0 \qquad \text{and} \qquad (A^T y^* - c)^T x^* = 0.$$
Component-wise, this is equivalent to:
1. $x_j^* (A^T y^* - c)_j = 0$ for all $j \in \{1, \dots, n\}$ (If $x_j^* > 0$, the $j$-th dual constraint is tight: $(A^T y^*)_j = c_j$).
2. $y_i^* (b - A x^*)_i = 0$ for all $i \in \{1, \dots, m\}$ (If $y_i^* > 0$, the $i$-th primal constraint is tight: $(A x^*)_i = b_i$).

**Proof**:
Examine the chain of identities connecting the dual and primal objectives:
$$(y^*)^T b - c^T x^* = (y^*)^T (b - A x^*) + (A^T y^* - c)^T x^*.$$
Because $x^* \ge 0, y^* \ge 0, b - A x^* \ge 0$, and $A^T y^* - c \ge 0$:
- Each component $y_i^* (b_i - (A x^*)_i)$ is the product of two non-negative scalars, so $y_i^* (b_i - (A x^*)_i) \ge 0$.
- Each component $((A^T y^*)_j - c_j) x_j^*$ is the product of two non-negative scalars, so $((A^T y^*)_j - c_j) x_j^* \ge 0$.
By Weak Duality, $(y^*)^T b - c^T x^* \ge 0$. Under Strong Duality, equality holds if and only if the sum of these non-negative terms equals zero. A sum of non-negative reals is zero if and only if every single term is zero. $\blacksquare$

---

### 8.4 Theorem 8.4 — Farkas' Lemma (The Fundamental Theorem of Infeasibility)

Farkas' Lemma provides an exact geometric and algebraic certificate of infeasibility: a convex polyhedral system has no solution if and only if an explicit linear witness separates the right-hand side from the feasible set.

#### Variant 1: Canonical Inequality Form
Let $A \in \mathbb{R}^{m \times n}$ and $b \in \mathbb{R}^m$. Exactly one of the following two systems has a solution:
1. **System (I)**: $\exists x \in \mathbb{R}^n$ such that $A x \le b$ and $x \ge 0$.
2. **System (II)**: $\exists y \in \mathbb{R}^m$ such that $A^T y \ge 0, y \ge 0$, and $b^T y < 0$.

*Proof via Slack Reduction*:
Introduce non-negative slack variables $s \in \mathbb{R}^m, s \ge 0$ into System (I), converting it into the augmented equality cone:
$$[A \mid I_m] \begin{bmatrix} x \\ s \end{bmatrix} = b, \qquad \begin{bmatrix} x \\ s \end{bmatrix} \ge 0.$$
Applying the separating hyperplane theorem (Variant 2) to matrix $\tilde{A} = [A \mid I_m]$:
$$\tilde{A}^T y \ge 0 \iff \begin{bmatrix} A^T \\ I_m \end{bmatrix} y \ge 0 \iff A^T y \ge 0 \quad \text{and} \quad y \ge 0,$$
with $b^T y < 0$. This rigorously proves Variant 1. $\blacksquare$

#### Variant 2: Standard Equality Cone Form
Let $A \in \mathbb{R}^{m \times n}$ and $b \in \mathbb{R}^m$. Exactly one of the following two systems has a solution:
1. $\exists x \in \mathbb{R}^n$ such that $A x = b$ and $x \ge 0$.
2. $\exists y \in \mathbb{R}^m$ such that $A^T y \ge 0$ and $b^T y < 0$.

*Geometric Interpretation*: Vector $b$ either belongs to the convex polyhedral cone $\text{cone}(A_1, \dots, A_n)$ generated by the columns of $A$, or there exists a separating hyperplane with normal vector $y$ strictly separating $b$ from $\text{cone}(A)$ (such that $A^T y \ge 0$ while $b^T y < 0$).

---

## 9. Reference Python Implementation

See [`python/simplex_and_duality.py`](../python/simplex_and_duality.py) for the exact rational Two-Phase Simplex solver:
- Pure-Python standard library implementation using `fractions.Fraction`.
- Complete Phase 1 and Phase 2 simplex loops with Bland's anti-cycling rule.
- Direct extraction of primal solution $x^*$, dual shadow prices $y^*$, unbounded rays, and infeasibility certificates.
- Self-test suite verifying exact rational solutions and strong duality.

---

## 10. Canonical Modeling Reductions to Linear Programs

### 10.1 Maximum Flow as a Linear Program
Given directed network $G = (V, E)$ with capacities $u(e) \ge 0$, source $s$, sink $t$:
$$\begin{aligned}
\text{Maximize} \quad & \sum_{(s, v) \in E} f_{sv} - \sum_{(v, s) \in E} f_{vs} \\
\text{Subject to} \quad & \sum_{(u, v) \in E} f_{uv} - \sum_{(v, w) \in E} f_{vw} = 0 \quad \forall v \in V \setminus \{s, t\} \\
& 0 \le f_{uv} \le u(u, v) \quad \forall (u, v) \in E
\end{aligned}$$
*Dual Interpretation*: The dual of the Max-Flow LP is the **Minimum $s$-$t$ Cut** problem! Strong Duality proves the **Max-Flow Min-Cut Theorem**!

### 10.2 Shortest Paths as an LP (Bellman Potentials)
Find shortest path from $s$ to $t$ with edge lengths $w_{uv} \ge 0$:
$$\begin{aligned}
\text{Maximize} \quad & d_t - d_s \\
\text{Subject to} \quad & d_v - d_u \le w_{uv} \quad \forall (u, v) \in E \\
& d_s = 0
\end{aligned}$$
The constraints $d_v \le d_u + w_{uv}$ are exactly the triangle inequality / relaxation invariants of Dijkstra and Bellman-Ford!

### 10.3 Total Unimodularity (TUM) and Bipartite Matching
A matrix $A$ is **Totally Unimodular (TUM)** if the determinant of every square submatrix is $0, 1$, or $-1$.
> **Hoffman–Kruskal Theorem (1956)**: If $A$ is totally unimodular and $b$ is integer, then every basic feasible solution (extreme point) of $A x \le b, x \ge 0$ is strictly **integer-valued**.

Because the node-arc incidence matrix of bipartite graphs and network flow graphs is totally unimodular, solving the continuous LP relaxation guarantees an optimal integer solution without needing integer programming!

---

## 11. Complexity Analysis Summary

| Algorithm / Method | Paradigm | Worst-Case Time | Practical Performance | Guarantees |
| :--- | :--- | :--- | :--- | :--- |
| **Simplex (Dantzig / Bland)** | Extreme Point (Edge-walking) | Exponential ($\Omega(2^n)$ pivots on Klee–Minty cubes; $\le \binom{m+n}{m}$ bases) | Outstanding ($O(m)$ pivots typically) | Exact rational solution |
| **Khachiyan's Ellipsoid (1979)** | Shrinking ellipsoids | $O(n^4 L)$ arithmetic ops ($O(n^6 L^2)$ Turing bit ops) | Slow in practice | First proof that LP is in $\mathbf{P}$ |
| **Karmarkar's Interior Point (1984)** | Projective barrier trajectory | $O(n^{3.5} L)$ (Polynomial) | Extremely fast on massive sparse LPs | Polynomial-time bound |
| **PDHG (First-Order)** | Primal-Dual Hybrid Gradient | Iterative $O(1/\epsilon)$ | Scales to billions of variables | Low/medium precision |

---

## 12. Limitations, Counterexamples, and Classic Traps

### 12.1 Klee-Minty Cube: Exponential Worst-Case for Simplex
In 1972, Victor Klee and George Minty constructed a deformed $n$-dimensional hypercube where the standard Dantzig pivot rule visits all $2^n$ vertices:
$$\begin{aligned}
\text{Maximize} \quad & \sum_{j=1}^n 10^{n-j} x_j \\
\text{Subject to} \quad & 2 \sum_{j=1}^{i-1} 10^{i-j} x_j + x_i \le 100^{i-1} \quad (i = 1 \dots n), \quad x \ge 0
\end{aligned}$$
For $n = 30$, Simplex visits $2^{30} \approx 10^9$ vertices, proving Simplex is exponential in the worst case.

### 12.2 The Infeasible-Infeasible Duality Trap
Students often assume: "If the primal is infeasible, the dual must be unbounded."
**This is FALSE!**
It is entirely possible for **both** the Primal and the Dual to be simultaneously **Infeasible**:
$$\begin{aligned}
\text{Primal:} \quad & \text{Maximize } 2 x_1 - x_2 \quad \text{s.t.} \quad x_1 - x_2 \le 1, \; -x_1 + x_2 \le -2, \; x_1, x_2 \ge 0 \\
\text{Dual:} \quad & \text{Minimize } y_1 - 2 y_2 \quad \text{s.t.} \quad y_1 - y_2 \ge 2, \; -y_1 + y_2 \ge -1, \; y_1, y_2 \ge 0
\end{aligned}$$
Both systems have empty feasible regions!

---

## 13. Alternative Approaches and Trade-Offs

- **Simplex vs. Interior Point Methods**:
  - Simplex maintains exact basic feasible solutions (vertices) at all iterations. It excels at warm-starting during Branch-and-Bound (adding a cut constraint takes 1-2 dual simplex pivots).
  - Interior Point methods travel through the interior of the polytope along the central path. They excel on massive, sparse, single-shot linear programs, but are difficult to warm-start.

---

## 14. Connections with Other Paradigms and Stages

- **Stage `01.06` (Network Flows)**: Strong Duality proves Max-Flow Min-Cut and establishes the cycle-canceling optimality condition.
- **Stage `01.08` (Approximation Algorithms)**: The LP relaxation provides a fractional lower bound $\text{OPT}_{\text{LP}} \le \text{OPT}_{\text{IP}}$, and randomized rounding or primal-dual schemas produce certified approximation guarantees.
- **Stage `02.01` (Matroid & Submodular Optimization)**: Matroid intersection polytopes and polymatroids have integral vertices, connecting greedy algorithms to linear programming polyhedra.

---

## 15. Self-Assessment Checkpoints

1. Why does an optimal solution to a linear program always occur at an extreme point (vertex)?
2. What is the economic interpretation of the dual variables $y_i^*$ (shadow prices)?
3. State the Complementary Slackness conditions and explain how they certify that a candidate solution is optimal.
4. Give a concrete example where both the Primal and Dual LPs are infeasible.
5. Why does Bland's rule prevent cycling in degenerate linear programs?
