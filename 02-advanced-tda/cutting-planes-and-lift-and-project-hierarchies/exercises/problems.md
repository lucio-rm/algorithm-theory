# Cutting Planes & Lift-and-Project Hierarchies — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Chvatal-Gomory Cut Manual Derivation
- **Difficulty**: `Level 0`
- **Problem Focus**: Given an optimal simplex tableau row with fractional coefficients, decompose into integer and fractional parts $a = \lfloor a \rfloor + f$, derive the Gomory fractional cut $\sum f_j x_j \ge f_0$, and verify separation and integer validity.
- **Audit Criteria**: Integer rounding, slack variable generation, and fractional cut separation verified.
- **Statement**:
  In an optimal simplex tableau of a mixed-integer program, a basic integer variable $x_1$ satisfies the row equality:
  $$x_1 + \frac{7}{4} x_3 - \frac{2}{3} x_4 = \frac{11}{3}$$
  where $x_1, x_3, x_4 \ge 0$ and $x_1, x_3, x_4 \in \mathbb{Z}$.
  1. **(a)** Decompose each coefficient into its integer floor $\lfloor a \rfloor$ and fractional part $f = a - \lfloor a \rfloor \in [0, 1)$. Compute the exact fractional values $f_0, f_3, f_4$ for the right-hand side $11/3$ and non-basic variables $x_3, x_4$.
  2. **(b)** State Gomory's fractional cutting plane theorem and derive the valid fractional cut:
     $$\frac{3}{4} x_3 + \frac{1}{3} x_4 \ge \frac{2}{3}$$
     Introduce a non-negative integer slack variable $s \in \mathbb{Z}_{\ge 0}$ to express the cut in standard tableau form $-s + \frac{3}{4} x_3 + \frac{1}{3} x_4 = \frac{2}{3}$.
  3. **(c)** Evaluate the cut on the fractional basic solution $x^* = (11/3, 0, 0, 0)^T$ to prove that $x^*$ is strictly separated (violates the cut). Prove that any non-negative integer point $(x_1, x_3, x_4) \in \mathbb{Z}_{\ge 0}^3$ satisfying the original equation satisfies the Gomory cut.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Decompose $11/3 = 3 + 2/3 \implies f_0 = 2/3$. Decompose $7/4 = 1 + 3/4 \implies f_3 = 3/4$. For the negative coefficient, $-2/3 = \lfloor -2/3 \rfloor + f_4 = -1 + 1/3 \implies f_4 = 1/3$. The cut is $\sum f_j x_j \ge f_0$. At the basic solution, $x_3 = 0, x_4 = 0$, giving LHS $= 0 < 2/3$, violating the cut.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Pure Gomory Cutting Plane Solver on Small IP
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement a pure rational simplex cutting plane loop: solve LP relaxation, generate Gomory cut, add slack, re-optimize via Dual Simplex to reach integer optimum.
- **Audit Criteria**: Dual simplex pivots and finite termination on 2D integer program verified.
- **Statement**:
  Consider the 2D integer linear program:
  $$\max x_1 + x_2 \quad \text{s.t.} \quad 2 x_1 + x_2 \le 5, \quad x_1 + 2 x_2 \le 5, \quad x_1, x_2 \ge 0, \quad x \in \mathbb{Z}^2$$
  1. **(a)** Solve the continuous LP relaxation using slack variables $s_1, s_2 \ge 0$. Prove that the unique LP optimum is $x^* = (5/3, 5/3)$ with objective value $10/3$.
  2. **(b)** From the optimal tableau of the continuous relaxation, write out the row corresponding to $x_1$. Generate the Gomory fractional cut from this row and express it in terms of the original variables $x_1, x_2$.
  3. **(c)** Append the generated cut to the tableau, perform a dual simplex pivot, and show that the algorithm terminates at an integer optimum ($x = (2, 1)$ or $x = (1, 2)$) with optimal objective value 3.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Inverting $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ gives $\frac{1}{3} \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$. The solution is $x_1 = 5/3 - \frac{2}{3} s_1 + \frac{1}{3} s_2$ and $x_2 = 5/3 + \frac{1}{3} s_1 - \frac{2}{3} s_2$. The Gomory cut from the $x_1$ row is $\frac{1}{3} s_1 + \frac{1}{3} s_2 \ge \frac{2}{3} \iff s_1 + s_2 \ge 2$. Substituting $s_1 = 5 - 2x_1 - x_2$ and $s_2 = 5 - x_1 - 2x_2$ yields $10 - 3(x_1 + x_2) \ge 2 \iff x_1 + x_2 \le 8/3 \to x_1 + x_2 \le 2$? No, $10 - 3(x_1 + x_2) \ge 2 \iff 3(x_1 + x_2) \le 8 \iff x_1 + x_2 \le 2.66 \implies x_1 + x_2 \le 2$.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Chvatal Rank & Chvatal Closure Polytope
- **Difficulty**: `Level 2`
- **Problem Focus**: Audit Correction U26-1: Prove that the fractional vertex cover polytope on $K_n$ has $\text{val}_{\text{LP}} = n/2$, 1st CG closure bound $\lceil n/2 \rceil$, true integer optimum $\text{OPT} = n - 1$, and exact Chvátal rank $\lceil \log_2(n - 1) \rceil$.
- **Audit Criteria**: Audit Correction U26-1 verified across $K_3, K_5, K_n$, proving 1st CG closure equals $\lceil n/2 \rceil$ while Chvátal rank is $\lceil \log_2(n - 1) \rceil$.
- **Statement**:
  Let $P = \{x \in [0, 1]^n : x_u + x_v \ge 1 \; \forall (u, v) \in E(K_n)\}$ be the fractional vertex cover polytope on the complete graph $K_n$ ($n \ge 3$).
  1. **(a)** Prove that the unique fractional LP optimum minimizing $\sum_{v \in V} x_v$ is $x^* = (1/2, \dots, 1/2)^T$, with objective value $\text{val}_{\text{LP}}(K_n) = n/2$.
  2. **(b)** The first Chvátal-Gomory closure $P^{(1)}$ is obtained by intersecting all valid halfspaces $\lfloor c^T x \rfloor \ge \lceil c_0 \rceil$ for valid inequalities $c^T x \ge c_0$ of $P$ with $c \in \mathbb{Z}^n$. Prove Audit Correction U26-1: the minimum of $\sum_{v \in V} x_v$ over $P^{(1)}$ is equal to $\lceil n/2 \rceil$. Compute this value for $K_3$ (giving 2) and $K_5$ (giving 3).
  3. **(c)** The true integer optimum is $\text{OPT}(K_n) = n - 1$ (any vertex cover must include all but one vertex). Show that for $K_5$, $\text{OPT}(K_5) = 4$, whereas $P^{(1)}$ only achieves 3, proving that a single round of cutting planes is insufficient. Prove that the exact Chvátal rank of the vertex cover polytope of $K_n$ is $\lceil \log_2(n - 1) \rceil$.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Summing $x_u + x_v \ge 1$ over all $\binom{n}{2}$ edges of $K_n$ gives $(n - 1) \sum_{v \in V} x_v \ge \binom{n}{2} = \frac{n(n-1)}{2}$. Dividing by $n-1$ gives $\sum x_v \ge n/2$. Rounding gives $\sum x_v \ge \lceil n/2 \rceil$. For $K_5$, $n/2 = 2.5 \implies \lceil 2.5 \rceil = 3 < \text{OPT} = 4$. In each subsequent round $k$, the bound increases by contracting uncovered pairs, doubling the gap reduction, yielding rank $\lceil \log_2(n - 1) \rceil$.
</details>

---

### Exercise 4: Balas Disjunctive Programming & Lift-and-Project
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate Balas' disjunctive programming lift-and-project for $(x_i \le 0) \lor (x_i \ge 1)$ on a bounded polytope.
- **Audit Criteria**: Higher-dimensional extended formulation and projection back to original space verified.
- **Statement**:
  Let $P = \{x \in [0, 1]^n : A x \ge b\}$ be a bounded linear relaxation of a 0-1 integer program, and let $x^* \in P$ be a fractional vertex with $x_k^* \in (0, 1)$. Balas (1979) lift-and-project considers the disjunction $(x_k \le 0) \lor (x_k \ge 1)$.
  1. **(a)** Formulate the extended formulation in $\mathbb{R}^{2n + 2}$ with variables $(u, v, \lambda_0, \lambda_1)$:
     $$x = u + v, \quad \lambda_0 + \lambda_1 = 1, \quad \lambda_0, \lambda_1 \ge 0$$
     $$A u \ge \lambda_0 b, \quad 0 \le u \le \lambda_0 \mathbf{1}, \quad u_k \le 0$$
     $$A v \ge \lambda_1 b, \quad 0 \le v \le \lambda_1 \mathbf{1}, \quad v_k \ge \lambda_1$$
     Prove that projecting this system onto $x$ yields the convex hull $\text{conv}( (P \cap \{x : x_k \le 0\}) \cup (P \cap \{x : x_k \ge 1\}) )$.
  2. **(b)** Formulate the Cut Generating Linear Program (CGLP) that finds the deepest valid inequality $\alpha^T x \ge \beta$ separating $x^*$, normalized by $\|\alpha\|_1 \le 1$ or $\sum |\alpha_j| + |\beta| \le 1$.
  3. **(c)** Consider $P = \{x \in [0, 1]^2 : x_1 + x_2 \ge 1/2\}$ and fractional point $x^* = (1/4, 1/4)$. Apply the disjunction on $x_1 \in \{0, 1\}$, solve the projection, and show that the generated cut is $x_1 + x_2 \ge 1$ or $x_2 \ge 1/2$, strictly cutting off $x^*$.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
If $x_1 \le 0$, then $x_1 = 0$, so $x_1 + x_2 \ge 1/2 \implies x_2 \ge 1/2$. If $x_1 \ge 1$, then $x_1 = 1$, and $x_2 \ge 0$. The convex hull of $\{(0, x_2) : x_2 \ge 1/2\} \cup \{(1, x_2) : x_2 \ge 0\}$ enforces the valid cut $x_2 \ge \frac{1}{2}(1 - x_1) \iff x_1 + 2x_2 \ge 1$. At $x^* = (1/4, 1/4)$, $x_1^* + 2x_2^* = 1/4 + 2/4 = 3/4 < 1$, separating $x^*$.
</details>

---

### Exercise 5: Lovasz-Schrijver $N$ and $N_+$ Operator Geometric Action
- **Difficulty**: `Level 2`
- **Problem Focus**: Compare the polyhedral operator $N(P)$ against the semidefinite operator $N_+(P)$ on $K_3$ and $K_n$.
- **Audit Criteria**: 1-round $N_+$ PSD convergence on $K_3$ vs. multi-round $N$ persistence verified.
- **Statement**:
  Let $P \subseteq [0, 1]^n$ be a polytope. The homogenization cone is $K(P) = \{(x_0, x) \in \mathbb{R}^{n+1} : x_0 \ge 0, x \in x_0 P\}$.  
  The Lovász-Schrijver matrix cone $M(P)$ consists of symmetric $(n+1) \times (n+1)$ matrices $Y \in \mathbb{S}^{n+1}$ satisfying:
  $$Y_{00} = 1, \quad Y_{0i} = Y_{ii} = x_i \; (\forall i \in [n])$$
  $$Y e_i \in K(P), \quad (Y e_0 - Y e_i) \in K(P) \; (\forall i \in [n])$$
  The polyhedral operator is $N(P) = \{x \in \mathbb{R}^n : \exists Y \in M(P) \text{ with } Y_{0i} = x_i\}$.  
  The semidefinite operator is $N_+(P) = \{x \in \mathbb{R}^n : \exists Y \in M(P) \text{ with } Y \succeq 0 \text{ and } Y_{0i} = x_i\}$.
  1. **(a)** For the vertex cover polytope on the triangle $K_3$ ($x_1 + x_2 \ge 1, x_2 + x_3 \ge 1, x_1 + x_3 \ge 1$), show that the fractional point $x^* = (1/2, 1/2, 1/2)^T$ belongs to $N(P)$, proving that $N(P) \ne P_I$ after 1 round.
  2. **(b)** For any $Y \in M(P)$, the PSD condition $Y \succeq 0$ implies that for any vector $v = (-1, 1, 1, 1)^T$:
     $$v^T Y v \ge 0$$
     Evaluate this quadratic form on $Y$ and prove that $Y \succeq 0$ forces $\sum_{i=1}^3 x_i \ge 2$.
  3. **(c)** Deduce that $N_+(P) = P_I$ in exactly **1 round** for $K_3$, while $N(P)$ requires $n - 2 = 1$ additional round. Explain why adding the positive semidefiniteness constraint $Y \succeq 0$ collapses the Chvátal rank.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Expanding $v^T Y v$ with $v = (-1, 1, 1, 1)^T$:
$v^T Y v = Y_{00} - 2 \sum_{i=1}^3 Y_{0i} + \sum_{i=1}^3 \sum_{j=1}^3 Y_{ij} = 1 - 2 \sum x_i + \sum_{i} Y_{ii} + 2 \sum_{i < j} Y_{ij}$.
Since $Y_{ii} = x_i$ and edge constraints enforce $Y_{ij} \ge x_i + x_j - 1$ or similar, the PSD condition guarantees that $( \sum x_i - 1 )^2 \ge 0$, eliminating fractional solutions where all $x_i = 1/2$.
</details>

---

### Exercise 6: Sherali-Adams Reformulation-Linearization Technique (RLT)
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate level-1 and level-$r$ Sherali-Adams hierarchies on 0-1 polytopes and analyze linearization variables $y_S$.
- **Audit Criteria**: Multiplier generation, linearization consistency $y_S \le y_T$ for $T \subseteq S$, and odd-cycle constraints verified.
- **Statement**:
  The Reformulation-Linearization Technique (RLT) of Sherali and Adams (1990) generates a hierarchy of linear programming relaxations for 0-1 programs $P = \{x \in [0, 1]^n : A x \ge b\}$.
  1. **(a)** Detail the two-step mechanism of Sherali-Adams level $r$:
     - **Reformulation**: For each constraint $\sum a_j x_j \ge b_k$ and each subset $I, J \subseteq [n]$ with $|I \cup J| \le r$ and $I \cap J = \emptyset$, multiply the constraint by $\prod_{i \in I} x_i \prod_{j \in J} (1 - x_j) \ge 0$.
     - **Linearization**: Substitute $x_i^2 = x_i$ and replace each monomial $\prod_{i \in S} x_i$ by a new continuous variable $y_S \in [0, 1]$.
  2. **(b)** For the 5-cycle $C_5$ with vertex cover constraints $x_u + x_v \ge 1$, write down the level-1 Sherali-Adams constraints obtained by multiplying by $x_w$ and $(1 - x_w)$ for $w \in V$.
  3. **(c)** Prove that level-1 Sherali-Adams implies the odd cycle inequality $\sum_{u=1}^5 x_u \ge 3$, cutting off the fractional point $x = (1/2, \dots, 1/2)^T$.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
Multiply $x_1 + x_2 \ge 1$ by $x_3$ to get $y_{13} + y_{23} \ge y_3$. Summing such inequalities along the cycle and using the fact that independent sets on odd cycles have maximum size 2 forces $\sum y_i \ge 3$.
</details>

---

### Exercise 7: Branch-and-Cut Integration & Separation Oracles
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the subtour elimination separation problem for the Traveling Salesperson Problem (TSP) using min-cut.
- **Audit Criteria**: Stoer-Wagner / Edmonds-Karp min-cut separation oracle and cut generation verified.
- **Statement**:
  In the symmetric Traveling Salesperson Problem on complete graph $K_n = (V, E)$, the Dantzig-Fulkerson-Johnson (DFJ 1954) LP relaxation is:
  $$\min \sum_{e \in E} c_e x_e \quad \text{s.t.} \quad \sum_{e \in \delta(v)} x_e = 2 \; (\forall v \in V), \quad 0 \le x_e \le 1$$
  $$\sum_{e \in \delta(S)} x_e \ge 2 \quad \forall S \subset V, \; 2 \le |S| \le n - 2$$
  1. **(a)** Count the number of subtour elimination constraints for an $n$-vertex graph. Explain why they cannot be explicitly loaded into the initial LP tableau for $n \ge 30$.
  2. **(b)** Formulate the polynomial-time separation oracle: given a fractional solution $x^* \in [0, 1]^E$ satisfying degree constraints, define an undirected flow network with capacities $w_e = x_e^*$. Prove that a subtour constraint is violated if and only if the global minimum cut in this network has capacity strictly less than 2.
  3. **(c)** Consider $V = \{1, 2, 3, 4, 5, 6\}$ where $x^*$ consists of two disconnected triangles: $x_{12}^* = x_{23}^* = x_{31}^* = 1$ and $x_{45}^* = x_{56}^* = x_{64}^* = 1$, with all other edge weights 0. Trace the separation oracle, compute the capacity of the minimum cut, and write down the violated subtour inequality.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
The number of subtour constraints is $2^n - 2$. In part (c), the graph consists of two components $\{1, 2, 3\}$ and $\{4, 5, 6\}$. The cut $\delta(\{1, 2, 3\})$ has edge sum $\sum_{e \in \delta(S)} x_e^* = 0 < 2$. The separation oracle detects this cut with capacity 0 and adds the constraint $\sum_{e \in \delta(\{1, 2, 3\})} x_e \ge 2$, or equivalently $x_{12} + x_{23} + x_{13} \le 2$.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Chvatal Rank Lower Bound for the Pigeonhole Principle
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that any Chvátal-Gomory refutation of the Pigeonhole Principle $\text{PHP}_n^{n+1}$ requires Chvátal rank $\Omega(n^2)$.
- **Audit Criteria**: Fractional assignment $x_{ij} = 1/n$ and quadratic rank lower bound verified.
- **Statement**:
  The Pigeonhole Principle $\text{PHP}_n^{n+1}$ asserts that $n+1$ pigeons cannot be placed into $n$ holes without at least one hole containing two pigeons. Formulated as an integer linear program with variables $x_{ij} \in \{0, 1\}$ for $i \in [n+1], j \in [n]$:
  $$\sum_{j=1}^n x_{ij} \ge 1 \quad \forall i \in [n+1] \quad (\text{each pigeon is in a hole})$$
  $$\sum_{i=1}^{n+1} x_{ij} \le 1 \quad \forall j \in [n] \quad (\text{each hole holds at most one pigeon})$$
  $$x_{ij} \ge 0 \quad \forall i, j$$
  1. **(a)** Prove that the continuous LP relaxation is feasible by verifying that $x_{ij}^* = \frac{1}{n}$ for all $i, j$ satisfies all pigeon constraints, all hole constraints, and non-negativity.
  2. **(b)** Summing all pigeon constraints gives $\sum_{i=1}^{n+1} \sum_{j=1}^n x_{ij} \ge n + 1$, while summing all hole constraints gives $\sum_{j=1}^n \sum_{i=1}^{n+1} x_{ij} \le n$, proving discrete infeasibility.
  3. **(c)** State the Chvátal-Cook-Hartmann (1989) rank theorem: any cutting planes derivation of $0 \ge 1$ from $\text{PHP}_n^{n+1}$ requires Chvátal rank $\Omega(n^2)$. Detail why small linear combinations of constraints fail to round up the fractional slack.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
At $x_{ij}^* = 1/n$, each pigeon constraint has LHS $= n \times (1/n) = 1$, and each hole constraint has LHS $= (n+1) \times (1/n) = 1 + 1/n > 1$. Any valid CG cut derived from a non-negative combination $\lambda$ must have $\sum \lambda_i \ge \Omega(n)$. By induction on the rank of the derived inequalities, each round can increase the coefficient density by at most $O(1/n)$, necessitating $\Omega(n^2)$ rounds to reach $0 \ge 1$.
</details>

---

### Exercise 9: Sherali-Adams Integrality Gap for Vertex Cover
- **Difficulty**: `Level 4`
- **Problem Focus**: Dissect Charikar-Makarychev-Makarychev (2009) theorem: $\Omega(n)$ rounds of Sherali-Adams have integrality gap $2 - \epsilon$ for Vertex Cover.
- **Audit Criteria**: High-girth expander graph construction and local distribution consistency verified.
- **Statement**:
  For Vertex Cover, standard LP relaxation has integrality gap 2. It was long conjectured that lifting via Sherali-Adams would close this gap.
  1. **(a)** Let $G = (V, E)$ be a $d$-regular graph with girth $g = \Omega(\log n)$ and independence number $\alpha(G) \le \epsilon n$. Prove that the minimum integer vertex cover size is $\text{OPT} \ge (1 - \epsilon) n$.
  2. **(b)** Explain why any induced subgraph on $k < g$ vertices is acyclic (a forest of trees). Prove that on any tree $T$, the fractional vertex cover polytope is integral.
  3. **(c)** Show how Charikar et al. construct a consistent local probability distribution on all subsets of size $r = \Omega(g)$ with marginals $\Pr[x_v = 1] = 1/2$. Conclude that level-$r$ Sherali-Adams achieves objective value $n/2$, maintaining the integrality gap $\frac{(1 - \epsilon)n}{n/2} = 2 - 2\epsilon$.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
The local distribution on a tree $T$ is obtained by picking an independent set uniformly at random among maximal independent sets or by 2-coloring the tree components with probability 1/2. Because there are no cycles of length $\le g$, no cycle contradiction can be detected by any test inspecting fewer than $g$ vertices.
</details>

---

### Exercise 10: Split Cuts, MIR Inequalities & Generalized Chvatal-Gomory
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove the equivalence between Mixed-Integer Rounding (MIR) inequalities and split cuts.
- **Audit Criteria**: Split disjunction $(\pi^T x \le \pi_0) \lor (\pi^T x \ge \pi_0 + 1)$ and MIR closure identity verified.
- **Statement**:
  Let $P = \{x \in \mathbb{R}^n : A x \le b\}$ with $x_1, \dots, x_p \in \mathbb{Z}$ and $x_{p+1}, \dots, x_n \ge 0$.  
  A **split disjunction** is defined by an integer vector $\pi \in \mathbb{Z}^n$ with $\pi_{p+1} = \dots = \pi_n = 0$ and $\pi_0 \in \mathbb{Z}$:
  $$\pi^T x \le \pi_0 \quad \lor \quad \pi^T x \ge \pi_0 + 1$$
  1. **(a)** Define the split closure $\text{Split}(P)$ as the intersection of $\text{conv}( (P \cap \{x : \pi^T x \le \pi_0\}) \cup (P \cap \{x : \pi^T x \ge \pi_0 + 1\}) )$ over all split disjunctions $(\pi, \pi_0)$.
  2. **(b)** For a base inequality $x + y \le b$ where $x \in \mathbb{Z}, y \ge 0$, write $b = \lfloor b \rfloor + f$ with $f \in (0, 1)$. Prove the Mixed-Integer Rounding (MIR) inequality:
     $$x + \frac{y}{1 - f} \le \lfloor b \rfloor$$
  3. **(c)** Prove Cook, Kannan, and Schrijver's (1990) Theorem: the split closure of any polyhedron equals its MIR closure. Verify this equivalence by deriving the intersection cut for $x + y \le 4.75$ using the disjunction $x \le 4 \lor x \ge 5$.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
For part (b), if $x \le \lfloor b \rfloor$, then $x \le \lfloor b \rfloor$ and $y \ge 0 \implies x + \frac{y}{1-f} \le \lfloor b \rfloor + \frac{y}{1-f}$. If $x \ge \lfloor b \rfloor + 1$, then $y \ge b - x \ge \lfloor b \rfloor + f - (\lfloor b \rfloor + 1) = f - 1 < 0$ is trivial, but $x - \lfloor b \rfloor \ge 1 \implies y \ge 1 - f + (b - x - (\lfloor b \rfloor + f - x))$. The line passing through $(\lfloor b \rfloor, 0)$ and $(\lfloor b \rfloor + 1, -(1-f))$ has slope $-(1-f)$, yielding the cut.
</details>

---

### Exercise 11: Total Dual Integrality (TDI) & Edmonds Polytopes
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate Total Dual Integrality (TDI) and prove that Edmonds' matching polytope and bipartite vertex cover are TDI.
- **Audit Criteria**: Total unimodularity vs. TDI, dual integer solutions for integer objective vectors verified.
- **Statement**:
  A rational linear system $A x \le b$ is **Totally Dual Integral (TDI)** if for every integer vector $c \in \mathbb{Z}^n$ for which the LP $\max\{c^T x : A x \le b\}$ is finite, the dual problem:
  $$\min \{b^T y : A^T y = c, \; y \ge 0\}$$
  has an optimal solution $y^* \in \mathbb{Z}^m$ that is entirely integral.
  1. **(a)** State and prove the Edmonds-Giles (1977) Theorem: if $A x \le b$ is TDI and $b$ is an integer vector, then the polyhedron $P = \{x : A x \le b\}$ is integral (every vertex of $P$ is an integer vector).
  2. **(b)** Contrast TDI with Total Unimodularity (TU): show that while TU requires every square submatrix of $A$ to have determinant in $\{0, \pm 1\}$, TDI depends on the specific linear representation $A x \le b$.
  3. **(c)** Consider the bipartite matching polytope on $K_{2,2}$ with edge weights $c = (2, 3, 1, 4)^T$. Write down the dual linear program, compute the optimal dual solution $y^*$, and verify that $y^*$ is strictly integer-valued, confirming the TDI property.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
For (a), let $x^*$ be any vertex of $P$. There exists $c \in \mathbb{Z}^n$ such that $x^*$ is the unique maximizer of $c^T x$. By strong duality and complementary slackness, $c^T x^* = b^T y^*$ for an integral dual optimum $y^*$. Perturbing $c$ shows that $x^*$ must be integral. For (c), $K_{2,2}$ matching dual is vertex cover with node weights.
</details>

---

### Exercise 12: Extended Formulations: Yannakakis Factorization Theorem
- **Difficulty**: `Level 4`
- **Problem Focus**: State and prove Yannakakis' (1991) Factorization Theorem relating extension complexity to non-negative matrix rank.
- **Audit Criteria**: Slack matrix $S_{ij} = b_i - a_i^T v_j$ non-negative rank $\text{rank}_+(S)$ factorization verified.
- **Statement**:
  Let $P = \{x \in \mathbb{R}^d : A x \le b\} = \text{conv}(v_1, \dots, v_v)$ be a polytope with $m$ facets and $v$ vertices. An **extended formulation** of $P$ is a higher-dimensional polytope $Q = \{y \in \mathbb{R}^e : C y \le d\}$ with $k$ facets and a linear projection $\pi : \mathbb{R}^e \to \mathbb{R}^d$ such that $\pi(Q) = P$.  
  The **extension complexity** $\text{xc}(P)$ is the minimum number of facets of any extended formulation of $P$.
  1. **(a)** Define the slack matrix $S \in \mathbb{R}_{\ge 0}^{m \times v}$ of $P$ by $S_{ij} = b_i - a_i^T v_j$. Explain why all entries of $S$ are non-negative.
  2. **(b)** State Yannakakis' Factorization Theorem:
     $$\text{xc}(P) = \text{rank}_+(S)$$
     where $\text{rank}_+(S)$ is the non-negative rank of $S$ (the smallest $r$ such that $S = U V$ with $U \in \mathbb{R}_{\ge 0}^{m \times r}$ and $V \in \mathbb{R}_{\ge 0}^{r \times v}$).
  3. **(c)** For the regular hexagon $P_6$ in $\mathbb{R}^2$ (which has $m = 6$ facets and $v = 6$ vertices), construct its slack matrix. Prove that $\text{xc}(P_6) \le 5$ by finding an explicit non-negative factorization $S = U V$ with $r = 5$, and describe the corresponding 3D polytope $Q$ projecting to $P_6$.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
The regular hexagon can be viewed as the intersection of a 3D cube with an affine plane, or projected from a 5-simplex / prism. The slack matrix has zeros along the diagonal and for adjacent vertices. A rank-5 non-negative factorization exists because one facet can be expressed as a non-negative combination of the other 5.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Exponential Extension Complexity of the TSP Polytope
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit the landmark Fiorini-Massar-Pokutta-Tiwary-de Wolf (2012, 2015) theorem: $\text{xc}(\text{TSP}_n) = 2^{\Omega(n^{1/2})}$.
- **Audit Criteria**: Correlation polytope reduction, rectangle corruption bound, and non-negative rank lower bound verified.
- **Statement**:
  In 1988, Yannakakis proved that any *symmetric* extended formulation of the TSP polytope requires $2^{\Omega(n)}$ facets, leaving open whether asymmetric extended formulations could be polynomial-sized. In 2012, Fiorini et al. proved that ANY extended formulation requires exponential size.
  1. **(a)** Define the Correlation Polytope $\text{CORR}_n = \text{conv}\{b b^T : b \in \{0, 1\}^n\} \subset \mathbb{R}^{n \times n}$. Describe the linear reduction showing that an extended formulation for $\text{TSP}_n$ with size $r$ implies an extended formulation for $\text{CORR}_{\sqrt{n}}$ of size $O(r)$.
  2. **(b)** Define the non-deterministic communication complexity model for a slack matrix $S$. Explain why $\text{rank}_+(S) \ge 2^{C_{\text{ND}}(S)}$.
  3. **(c)** Explain the **rectangle corruption bound** (Razborov 1992): show that any monochromatic combinatorial rectangle in the slack matrix of the Unique Disjointness / Correlation problem has size at most $2^{-\Omega(n)}$ times the total weight, proving that $\text{xc}(\text{TSP}_n) = 2^{\Omega(n^c)}$ for $c \ge 1/2$.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
The slack matrix of $\text{CORR}_n$ contains the Unique Disjointness matrix $M(a, b) = (1 - 2 a^T b)^2$ or $(1 - a^T b)^2$. By Razborov's corruption lemma, any rectangle that does not intersect 0-entries must have exponentially small measure under a hard distribution. Covering the support requires $2^{\Omega(n)}$ rectangles.
</details>

---

### Exercise 14: Rothvoss's Exponential Lower Bound for the Matching Polytope
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit Rothvoss's (STOC 2014) proof that Edmonds' perfect matching polytope has extension complexity $2^{\Omega(n)}$.
- **Audit Criteria**: Hyperplane arrangement counting and Gaussian volume measure bound verified.
- **Statement**:
  Edmonds (1965) showed that the maximum weight matching problem is solvable in polynomial time, yet the perfect matching polytope $P_{\text{PM}}(K_{2n})$ requires an exponential number of odd-set blossom constraints:
  $$x(\delta(S)) \ge 1 \quad \forall S \subset V, \; |S| \text{ odd}$$
  For 25 years it remained open whether a compact linear extended formulation existed. Rothvoss (2014) proved $\text{xc}(P_{\text{PM}}(K_{2n})) = 2^{\Omega(n)}$.
  1. **(a)** Contrast the matching polytope with TSP: why do fooling set arguments and rectangle corruption bounds fail for the matching polytope slack matrix?
  2. **(b)** Describe Rothvoss's geometric approach: instead of factoring the slack matrix, bound the number of faces of projections of high-dimensional polyhedra using hyperplane arrangement counting (Zaslavsky's theorem).
  3. **(c)** Explain the role of the Gaussian measure: Rothvoss proves that if $Q \subset \mathbb{R}^r$ is a polytope with $m$ facets projecting to $P$, then the Gaussian surface area of $P$ imposes a lower bound $m \ge 2^{\Omega(n)}$.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Rothvoss analyzes the shift-operator on random directions $\theta \sim \mathcal{N}(0, I)$. For matching on $K_{2n}$, the variance of the support function is high across exponentially many directions corresponding to cuts with odd components. A polytope with $r$ facets can only approximate this Gaussian width if $r = 2^{\Omega(n)}$.
</details>

---

### Exercise 15: Automated Cut Generation via Neural Divergence Oracles
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate machine learning cut selection, cut orthogonality, and numerical stability in branch-and-cut solvers.
- **Audit Criteria**: Cut parallelism / orthogonality metrics and directed divergence cut manager verified.
- **Statement**:
  Modern integer programming solvers generate thousands of valid cuts per node, but adding too many cuts leads to ill-conditioned tableaus, slow simplex pivots, and stalling.
  1. **(a)** Define the **cut efficacy** of a valid cut $\alpha^T x \le \beta$ with respect to a fractional LP solution $x^*$:
     $$\text{eff}(\alpha, \beta, x^*) = \frac{\alpha^T x^* - \beta}{\|\alpha\|_2}$$
     Explain its geometric interpretation as Euclidean distance from $x^*$ to the cut hyperplane.
  2. **(b)** Define the **parallelism** between two cuts $\alpha_1^T x \le \beta_1$ and $\alpha_2^T x \le \beta_2$:
     $$\text{par}(\alpha_1, \alpha_2) = \frac{|\langle \alpha_1, \alpha_2 \rangle|}{\|\alpha_1\|_2 \|\alpha_2\|_2}$$
     Explain why adding two nearly parallel cuts ($\text{par} \approx 1$) causes catastrophic cancellation in the simplex basis inverse.
  3. **(c)** Formulate a greedy orthogonal cut selector: given a candidate pool $\mathcal{C}$ of cuts, select a subset $S \subset \mathcal{C}$ maximizing total efficacy while enforcing $\text{par}(\alpha_i, \alpha_j) \le \tau$ for all $i, j \in S$. Simulate this procedure on a pool of 6 cuts, and verify that orthogonal cut filtering selects a diverse, stable subset.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
Sort cuts in descending order of efficacy. Greedily accept a cut if its parallelism with all previously accepted cuts is strictly below threshold $\tau$ (e.g. $\tau = 0.5$).
</details>

---
