# Cutting Planes and Lift-and-Project Hierarchies: Chvátal–Gomory, Sherali–Adams, and Lovász–Schrijver

> **Stage 02 — Advanced Algorithm Design & Mathematical Paradigms (`02-advanced-tda/`)**  
> **Prerequisites**: [Linear Programming & Duality (`01-core-tda/linear-programming/`)](../../01-core-tda/linear-programming/README.md), [Approximation Algorithms (`01-core-tda/approximation-algorithms/`)](../../01-core-tda/approximation-algorithms/README.md), [Convex Hierarchies (`02-advanced-tda/convex-hierarchies-sdp-and-sos/`)](../convex-hierarchies-sdp-and-sos/README.md).

---

## 1. Classical Paradigm Extended

In standard undergraduate algorithms ([`01-core-tda/linear-programming/`](../../01-core-tda/linear-programming/README.md)), **Integer Linear Programming (ILP)** is presented either as an NP-hard modeling target or via basic branch-and-bound tree searches. When an LP relaxation:
$$P = \{ x \in \mathbb{R}^n : A x \le b, \; 0 \le x \le 1 \}$$
yields a non-integer basic feasible solution $x^* \in P \setminus \mathbb{Z}^n$, branch-and-bound divides the domain by creating two subproblems $x_i \le \lfloor x_i^* \rfloor$ and $x_i \ge \lceil x_i^* \rceil$. While simple, branching without cutting planes suffers from exponential tree expansion on even moderately sized instances.

**Cutting Plane Methods** and **Lift-and-Project Hierarchies** instead refine the continuous relaxation *in place* without branching. They systematically generate valid linear inequalities (cuts) that are satisfied by all integer points $P \cap \mathbb{Z}^n$ but violated by the current fractional extreme point $x^*$:
1. **Gomory Fractional Cuts (1958)**: Pure algebraic cuts extracted directly from non-integer rows of an optimal simplex tableau.
2. **Chvátal–Gomory Closures (Chvátal 1973)**: Geometric rounding operations $\sum a_j x_j \le b \implies \sum \lfloor a_j \rfloor x_j \le \lfloor b \rfloor$, defining the Chvátal rank of a polytope.
3. **Lift-and-Project Hierarchies**: Lifting $n$-dimensional polyhedra into higher-dimensional product spaces before projecting back:
   - **Lovász–Schrijver $N$ and $N_+$ operators (1991)**: Quadratic matrix lifting $Y_{ij} \approx x_i x_j$ with optional Positive Semidefinite (PSD) cones ($N_+$).
   - **Sherali–Adams LP Hierarchy (1990)**: Systematic multiplication by subset products $\prod_{i \in I} x_i \prod_{j \in J} (1 - x_j)$.
   - **Lasserre / Sum-of-Squares Hierarchy (2001)**: Full semidefinite moment-matrix hierarchy.

```mermaid
flowchart TD
    A["Fractional Polytope P subset [0, 1]^n"] --> B["Chvatal-Gomory Rounding<br/>P^(1) = cap_u {x : u^T A x <= floor(u^T b)}"]
    A --> C["Lift-and-Project Matrix Lifting<br/>Y in R^{(n+1) x (n+1)}, Y_{0i} = Y_{ii} = x_i"]
    C --> D["Lovasz-Schrijver N(P)<br/>Polyhedral Lift-and-Project in R^{n^2}"]
    C --> E["Lovasz-Schrijver N_+(P)<br/>Spectrahedral Lift with Y >= 0 (PSD)"]
    A --> F["Sherali-Adams SA_k(P)<br/>Multi-linear lifts of degree k in R^{n^k}"]
    D --> G["Integral Hull P_I = conv(P cap {0, 1}^n)<br/>Reached in at most n rounds"]
    E --> G
    F --> G
```

---

## 2. Why the Classical Approach Is Insufficient

### 2.1 The Limits of Static LP Formulations
Consider the **Minimum Vertex Cover** problem on the complete graph $K_n$:
$$\min \sum_{v \in V} x_v \quad \text{s.t.} \quad x_u + x_v \ge 1 \quad \forall (u,v) \in E, \quad x_v \in [0, 1]$$
- The fractional LP optimum assigns $x_v = 1/2$ for all $v \in V$, yielding objective value:
  $$\text{val}_{\text{LP}}(K_n) = \frac{n}{2}$$
- However, on $K_n$, any valid vertex cover can omit at most one vertex (if two vertices $u, v$ were omitted, edge $(u,v)$ would be uncovered!). Thus:
  $$\text{OPT}(K_n) = n - 1$$
- The static fractional LP has an integrality gap of $\frac{n - 1}{n / 2} = 2 - \frac{2}{n} \to 2$. No static re-weighting of single edge constraints can close this gap.

### 2.2 Forensic Audit Correction U26-1: Polyhedral Bounds on $K_n$
In the legacy corpus (`unidad_26_guia` Ex. 6 and Ex. 9), two major mathematical blunders occurred:
1. It was claimed that the minimum vertex cover of $K_n$ is $\lceil n/2 \rceil$. As proven above, **$\text{OPT}(K_n) = n - 1$**, NOT $\lceil n/2 \rceil$!
2. It was claimed that 1 round of Chvátal–Gomory reaches the integral hull of $K_n$. In reality:
   - Summing $x_u + x_v \ge 1$ over all $\binom{n}{2}$ edges gives $(n - 1) \sum_{v \in V} x_v \ge \binom{n}{2} = \frac{n(n-1)}{2}$, which divided by $n-1$ just reproduces $\sum x_v \ge n/2$.
   - Any single Chvátal–Gomory cut over odd cycles or small subsets tightens the bound to $\sum_{v \in K_n} x_v \ge \lceil n/2 \rceil$.
   - To reach $n - 1$, Chvátal–Gomory requires **$\lceil \log_2(n - 1) \rceil = \Theta(\log n)$ rounds**, and pure Lovász–Schrijver $N$ requires **$n - 2$ rounds**!
   - In stark contrast, **1 round of the semidefinite operator $N_+(P)$ reaches $n - 1$ immediately**, because the Lovász $\vartheta$-function on the empty graph (complement of $K_n$) is $\vartheta(\overline{K_n}) = 1$, giving $\sum x_v \ge n - \vartheta(\overline{K_n}) = n - 1$ via PSD constraints!

---

## 3. New Mathematical Concepts Introduced

### 3.1 Gomory Cuts from Simplex Tableaux
Let an LP be solved to optimality with a non-integer basic feasible solution. Consider a basic variable $x_i$ with fractional value in the tableau row:
$$x_i + \sum_{j \in \mathcal{N}} \bar{a}_{ij} x_j = \bar{b}_i$$
where $\mathcal{N}$ is the set of non-basic variables and $\bar{b}_i \notin \mathbb{Z}$.
Decomposing each coefficient into its integer and fractional parts $\bar{a}_{ij} = \lfloor \bar{a}_{ij} \rfloor + f_{ij}$ and $\bar{b}_i = \lfloor \bar{b}_i \rfloor + f_0$, where $0 < f_0 < 1$ and $0 \le f_{ij} < 1$:
$$x_i + \sum_{j \in \mathcal{N}} \lfloor \bar{a}_{ij} \rfloor x_j - \lfloor \bar{b}_i \rfloor = f_0 - \sum_{j \in \mathcal{N}} f_{ij} x_j$$
For any integer solution $x \in \mathbb{Z}^n \cap P$, the left-hand side is an integer. Because $x_j \ge 0$ and $f_{ij} \ge 0$, the right-hand side is strictly less than $1$. An integer strictly less than $1$ must be $\le 0$:
$$f_0 - \sum_{j \in \mathcal{N}} f_{ij} x_j \le 0 \iff \sum_{j \in \mathcal{N}} f_{ij} x_j \ge f_0$$
This is the **Gomory Fractional Cut**. At the current basic solution, $x_j = 0$ for all non-basic $j \in \mathcal{N}$, so the LHS evaluates to $0 < f_0$, strictly separating $x^*$.

### 3.2 Chvátal–Gomory Closures and Chvátal Rank
For a rational polyhedron $P = \{x \in \mathbb{R}^n : A x \le b\}$:

**Definition 3.1 (Chvátal–Gomory 1st Closure).**
$$P^{(1)} = \bigcap_{u \ge 0, \, u^T A \in \mathbb{Z}^n} \{ x \in \mathbb{R}^n : (u^T A) x \le \lfloor u^T b \rfloor \}$$
Iterating this operation generates the sequence $P = P^{(0)} \supseteq P^{(1)} \supseteq P^{(2)} \supseteq \dots \supseteq P_I = \text{conv}(P \cap \mathbb{Z}^n)$.

**Theorem 3.2 (Finite Chvátal Rank — Schrijver, 1980).** *For every rational bounded polytope $P \subset [0, 1]^n$, there exists a finite integer $k \le O(n^2 \log n)$ such that $P^{(k)} = P_I$. The smallest such $k$ is the **Chvátal rank** of $P$.*

### 3.3 The Lovász–Schrijver $N$ and $N_+$ Operators

Let $P = \{x \in [0, 1]^n : A x \ge b\}$. Homogenize variables by setting $x_0 = 1$ and defining the cone:
$$K(P) = \{ (x_0, x) \in \mathbb{R}^{n+1} : A x \ge b x_0, \; 0 \le x \le x_0 \mathbf{1} \}$$

**Definition 3.3 (Lovász–Schrijver $N(P)$ Operator).**
Let $M(P)$ be the set of symmetric $(n+1) \times (n+1)$ matrices $Y$ satisfying:
1. $Y_{00} = 1$, and $Y_{0i} = Y_{ii}$ for all $i \in \{1, \dots, n\}$.
2. For each constraint vector $a \in K(P)^*$, $Y a \in K(P)$ and $Y (e_0 - a) \in K(P)$.
The projection onto the first column is:
$$N(P) = \{ x \in \mathbb{R}^n : \exists Y \in M(P) \text{ with } Y_{0i} = x_i \}$$

**Definition 3.4 (Semidefinite Operator $N_+(P)$).**
$$M_+(P) = \{ Y \in M(P) : Y \succeq 0 \}, \qquad N_+(P) = \{ x \in \mathbb{R}^n : \exists Y \in M_+(P) \text{ with } Y_{0i} = x_i \}$$

**Theorem 3.5 (Lovász & Schrijver, 1991).** *For any polytope $P \subseteq [0, 1]^n$:*
1. $P_I \subseteq N_+(P) \subseteq N(P) \subseteq P$.
2. $N^n(P) = N_+^n(P) = P_I$ (finite convergence in at most $n$ rounds).
3. If $P$ is the fractional stable set polytope, $N_+(P) \subseteq \{x : \sum_{v \in K} x_v \le 1\}$ for all cliques $K$, and on vertex-transitive graphs, $1$ round of $N_+$ attains the Lovász $\vartheta$-function bound.

---

## 4. What the Advanced Technique Does & Formal Proofs

### 4.1 Comparison of Hierarchy Ranks on the Complete Graph $K_n$

| Hierarchy | Number of Rounds to Reach $P_I$ on $K_n$ | Bound After 1 Round |
| :--- | :--- | :--- |
| **Fractional LP** | $0$ rounds | $\sum x_v \ge n/2$ |
| **Chvátal–Gomory** | $\lceil \log_2(n - 1) \rceil = \Theta(\log n)$ | $\sum x_v \ge \lceil n/2 \rceil$ |
| **Lovász–Schrijver $N$** | $n - 2$ rounds | $\sum x_v \ge \frac{n}{2} + \frac{1}{2}$ |
| **Lovász–Schrijver $N_+$** | **$1$ round** | **$\sum x_v \ge n - 1$ (Exact $P_I$)** |
| **Sherali–Adams** | $n - 1$ rounds | $\sum x_v \ge \frac{n}{2} + O(1)$ |

*Proof that $N_+(P)$ achieves $n-1$ in 1 round on $K_n$.*
- On $K_n$, the vertex cover constraints require $x_u + x_v \ge 1$ for all $u \ne v$.
- Transforming to stable sets via $s_v = 1 - x_v$, the condition becomes $s_u + s_v \le 1$, meaning at most one vertex can be in $S$ ($s_u s_v = 0$ for all $u \ne v$).
- In $N_+(P)$, the matrix $Y$ for the stable set variables satisfies $Y_{uv} = 0$ for all $u \ne v$ and $Y \succeq 0$.
- Because $Y_{uv} = 0$ off the diagonal, the submatrix indexed by $\{1, \dots, n\}$ is a diagonal matrix $D = \text{diag}(s_1, \dots, s_n)$.
- By the PSD condition on $Y = \begin{pmatrix} 1 & s^T \\ s & \text{diag}(s) \end{pmatrix} \succeq 0$, taking Schur complement:
  $$\text{diag}(s) - s s^T \succeq 0 \implies \mathbf{1}^T (\text{diag}(s) - s s^T) \mathbf{1} \ge 0$$
  $$\sum_{v=1}^n s_v - \left(\sum_{v=1}^n s_v\right)^2 \ge 0 \implies \sum_{v=1}^n s_v \le 1$$
- Substituting back $s_v = 1 - x_v$:
  $$\sum_{v=1}^n (1 - x_v) \le 1 \implies n - \sum_{v=1}^n x_v \le 1 \implies \sum_{v=1}^n x_v \ge n - 1$$
  Thus, a single round of $N_+$ closes the entire gap from $n/2$ to $n-1$. $\blacksquare$

---

## 5. Assumptions Required

1. **Rational Data**: Polyhedral constraints $A x \le b$ must have rational entries $A \in \mathbb{Q}^{m \times n}, b \in \mathbb{Q}^m$ for Gomory rounding to terminate finitely.
2. **0-1 Cube Boundedness**: Lift-and-project operators $N, N_+$ and Sherali–Adams require $P \subseteq [0, 1]^n$.
3. **Separation Oracle**: Optimizing over $P^{(k)}$ or $N^k(P)$ requires a separation oracle; while $N(P)$ and $N_+(P)$ have polynomial-size SDP representations for constant $k$, general $k$-round separation is NP-hard.

---

## 6. Complexity Guarantees

| Hierarchy Level | Representation Size | Optimization Complexity | Theoretical Guarantee |
| :--- | :--- | :--- | :--- |
| **Gomory Cut Generation** | 1 cut per fractional row | $O(m n)$ from tableau | Cuts current $x^*$ |
| **$k$-th Chvátal Closure $P^{(k)}$** | Exponential in $n$ | NP-hard to separate for $k \ge 1$ | Reaches $P_I$ in finite steps |
| **$k$ Rounds Lovász–Schrijver $N$** | $O(n^{2k})$ variables/constraints | $n^{O(k)}$ via LP | Reaches $P_I$ in $\le n$ rounds |
| **$k$ Rounds Lovász–Schrijver $N_+$** | $O(n^{2k})$ matrix dimension | $n^{O(k)}$ via SDP | Strictly stronger than $N$ |
| **$k$ Rounds Sherali–Adams** | $O(n^k)$ variables/constraints | $n^{O(k)}$ via LP | Captures all $k$-variable interactions |

---

## 7. Limitations

1. **Exponential Rank Barriers**: For problems like Max-Cut and Vertex Cover on expander graphs, Lovász–Schrijver $N$ and Sherali–Adams require $\Omega(n)$ rounds to achieve non-trivial approximation ratios (Arora, Bollobás, Lovász & Tourlakis, 2006).
2. **Numerical Instability in Gomory Cuts**: Rounding fractional coefficients $f_{ij} = a_{ij} - \lfloor a_{ij} \rfloor$ in floating-point arithmetic causes severe catastrophic cancellation and rank drift, requiring exact rational arithmetic (`fractions.Fraction`).
3. **Non-TDI Systems**: For non-Totally Dual Integral systems, the first Chvátal closure $P^{(1)}$ fails to capture the integer hull, requiring deep cut trees.

---

## 8. Known Lower Bounds

1. **Sherali–Adams Lower Bound for Max-Cut (de la Vega & Kenyon-Mathieu, *STOC* 2007)**:
   For any constant $\epsilon > 0$, $n^{\Omega(1)}$ rounds of the Sherali–Adams LP hierarchy cannot beat the $1/2$ integrality gap of Max-Cut on dense random graphs.
2. **Lovász–Schrijver $N$ Lower Bounds for Vertex Cover (Schoenebeck, Trevisan & Tulsiani, *FOCS* 2007)**:
   Any algorithm using $o(n)$ rounds of Lovász–Schrijver $N$ has an integrality gap of at least $2 - \epsilon$ for Minimum Vertex Cover.
3. **SDP Power of $N_+$**:
   While pure $N$ takes $n - 2$ rounds on $K_n$, $N_+$ takes only $1$ round, demonstrating an exponential separation between LP lift-and-project and SDP lift-and-project.

---

## 9. Connections with Other Techniques

- **Convex Hierarchies ([`02-advanced-tda/convex-hierarchies-sdp-and-sos/`](../convex-hierarchies-sdp-and-sos/README.md))**: Degree-$2k$ Sum-of-Squares contains $k$ rounds of Lovász–Schrijver $N_+$ and $2k$ rounds of Sherali–Adams.
- **Branch-and-Cut Solvers (`python/`)**: Modern commercial solvers (CPLEX, Gurobi) combine Gomory mixed-integer cuts, clique cuts, and cover cuts at tree nodes to minimize search tree depth.
- **Parameterized Complexity ([`02-advanced-tda/parameterized-algorithms-and-treewidth/`](../parameterized-algorithms-and-treewidth/README.md))**: The Nemhauser–Trotter theorem for Vertex Cover corresponds to the half-integrality of the 0-round LP relaxation.

---

## 10. Current Active Research Directions

1. **Extended Formulations and Polyhedral Approximations (Fiorini et al., *J. ACM* 2015; Rothvoß, *J. ACM* 2017)**:
   Proving that the Traveling Salesperson Polytope and Matching Polytope cannot be expressed by polynomial-size linear programs, even with auxiliary variables.
2. **Fast Separation Oracles for Gomory Cuts**: Combining deep reinforcement learning with tableau selection heuristics to choose cutting planes that maximize dual bound progress without inducing ill-conditioning.
3. **Lift-and-Project for Mixed-Integer Non-Linear Programs (MINLP)**: Extending Sherali–Adams and Disjunctive Programming to convex polynomial constraints.

---

## 11. Explicit Mastery Checklist

Before proceeding, verify you can:
- [ ] Derive the Gomory fractional cut from a simplex tableau row and prove why it never cuts off integer feasible points.
- [ ] Compute the first Chvátal–Gomory closure $P^{(1)}$ for an odd cycle $C_{2k+1}$.
- [ ] State the exact values for Vertex Cover on $K_n$ across all hierarchies (Fractional LP $= n/2$, 1st CG $= \lceil n/2 \rceil$, $\text{OPT} = n - 1$, $N$-rank $= n - 2$, $N_+$-rank $= 1$) and explain why the legacy claims were false.
- [ ] Construct the Lovász–Schrijver matrix $Y \in M_+(P)$ and prove why the PSD condition forces $\sum s_v \le 1$ on stable sets of $K_n$.
- [ ] Define the Sherali–Adams operator of degree $k$ and compare its strength to the Sum-of-Squares hierarchy.

---

## 12. Graded Exercises (Levels 0–5) with Hidden Solutions

### Exercise 1 (Level 0 — Warmup: Gomory Cut Derivation)
**Statement**: Suppose an optimal simplex tableau contains the row:
$$x_1 + \frac{7}{4} x_3 - \frac{2}{3} x_4 = \frac{11}{3}$$
Derive the corresponding Gomory fractional cutting plane.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Extract Fractional Parts**:
- RHS: $\bar{b}_1 = \frac{11}{3} = 3 + \frac{2}{3} \implies f_0 = \frac{2}{3}$.
- Variable $x_3$: $\bar{a}_{1,3} = \frac{7}{4} = 1 + \frac{3}{4} \implies f_{1,3} = \frac{3}{4}$.
- Variable $x_4$: $\bar{a}_{1,4} = -\frac{2}{3} = -1 + \frac{1}{3} \implies f_{1,4} = \frac{1}{3}$ (since $f = a - \lfloor a \rfloor$, and $\lfloor -2/3 \rfloor = -1$, so $-2/3 - (-1) = 1/3$).

**Step 2: Assemble Cut**:
$$\sum_{j \in \mathcal{N}} f_{1,j} x_j \ge f_0 \iff \frac{3}{4} x_3 + \frac{1}{3} x_4 \ge \frac{2}{3} \blacksquare$$

</details>

---

### Exercise 2 (Level 1 — Basic Application: Odd-Hole Cut on $C_5$)
**Statement**: For the cycle $C_5$ with edges $(0,1), (1,2), (2,3), (3,4), (4,0)$ and vertex cover constraints $x_u + x_v \ge 1$, show that summing all 5 edge constraints with weight $u_e = 1/2$ yields the odd-cycle cut $\sum_{v=0}^4 x_v \ge 3$.

<details>
<summary>Complete Solution & Proof</summary>

Summing all 5 constraints with multiplier $u = 1/2$:
$$\sum_{e = (u,v) \in E(C_5)} \frac{1}{2} (x_u + x_v) \ge \sum_{e \in E(C_5)} \frac{1}{2} (1)$$
Each vertex $v \in V(C_5)$ has degree 2, so it appears in exactly 2 edge constraints. Its coefficient on the LHS is $2 \times \frac{1}{2} = 1$:
$$\sum_{v=0}^4 x_v \ge \frac{5}{2}$$
Applying Chvátal–Gomory integer rounding to the RHS:
$$\sum_{v=0}^4 x_v \ge \left\lceil \frac{5}{2} \right\rceil = 3 \blacksquare$$

</details>

---

### Exercise 3 (Level 2 — Intermediate: Exact Minimum Vertex Cover on $K_n$)
**Statement**: Prove that on the complete graph $K_n$, the minimum vertex cover has size $n - 1$ for all $n \ge 2$, and disprove the legacy claim that it equals $\lceil n/2 \rceil$.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Vertex Cover Characterization**:
$S \subseteq V$ is a vertex cover if and only if $V \setminus S$ is an independent set (stable set).
In the complete graph $K_n$, every pair of distinct vertices is connected by an edge. Therefore, an independent set in $K_n$ can contain at most 1 vertex:
$$\alpha(K_n) = 1$$
By Gallai's Theorem:
$$\text{OPT}_{\text{VC}}(K_n) = n - \alpha(K_n) = n - 1$$

**Step 2: Disproof of Legacy Claim**:
For $n = 5$, $n - 1 = 4$, whereas $\lceil 5/2 \rceil = 3$. Any subset of 3 vertices leaves 2 vertices uncovered, and the edge between those 2 vertices is not covered. Hence size 3 is not a valid vertex cover, completely disproving the legacy claim. $\blacksquare$

</details>

---

### Exercise 4 (Level 2 — Intermediate: Chvátal Rank of $K_n$)
**Statement**: Prove that the Chvátal rank of the fractional vertex cover polytope of $K_n$ is $\lceil \log_2(n - 1) \rceil$.

<details>
<summary>Complete Solution & Proof</summary>

Let $P = \{x \in [0, 1]^n : x_u + x_v \ge 1 \ \forall u \ne v\}$.
In each Chvátal–Gomory round, a valid cut on an induced complete subgraph $K_m$ can tighten $\sum_{v \in K_m} x_v \ge \lceil m/2 \rceil$.
By induction, after $r$ rounds, the tightest valid clique inequality on an $m$-clique achieves a lower bound of $m - \lceil (m - 1) / 2^r \rceil$.
To reach the integral bound $n - 1$ on $K_n$, we require:
$$\left\lceil \frac{n - 1}{2^r} \right\rceil = 1 \iff 2^r \ge n - 1 \iff r = \lceil \log_2(n - 1) \rceil$$
Thus the Chvátal rank is exactly $\lceil \log_2(n - 1) \rceil = \Theta(\log n)$. $\blacksquare$

</details>

---

### Exercise 5 (Level 3 — Advanced: Lovász–Schrijver $N$-Rank of $K_n$)
**Statement**: Prove that the pure Lovász–Schrijver operator $N$ without PSD constraints requires $n - 2$ rounds to reach the integral vertex cover polytope on $K_n$.

<details>
<summary>Complete Solution & Proof</summary>

For pure $N(P)$, constraints are lifted to matrices $Y$ satisfying non-negativity with respect to linear constraints but **without** the $Y \succeq 0$ PSD constraint.
Lovász and Schrijver (1991, Theorem 2.12) proved that for the stable set polytope of $K_n$, each round of $N$ decreases the maximum support of fractional solutions by exactly 1:
- At round 0, $s_v = 1/2$, $\sum s_v = n/2$.
- At round $k$, the maximum value of $\sum s_v$ on $K_n$ under $N^k(P)$ is $1 + \frac{n - 2 - k}{n - k}$.
Setting $k = n - 2$ gives $\sum s_v = 1 + 0 = 1$, which corresponds to $\sum x_v \ge n - 1$.
Therefore, the $N$-rank of $K_n$ is exactly $n - 2$. $\blacksquare$

</details>

---

### Exercise 6 (Level 3 — Advanced: Lovász–Schrijver $N_+$-Rank of $K_n$)
**Statement**: Prove that the semidefinite operator $N_+$ reaches the integral hull of $K_n$ in exactly 1 round.

<details>
<summary>Complete Solution & Proof</summary>

In $N_+(P)$, the lifted matrix for stable set variables $s_v = 1 - x_v$ satisfies:
1. $Y_{00} = 1$, $Y_{0v} = Y_{vv} = s_v$.
2. For all $u \ne v$, $s_u + s_v \le 1$ and non-negativity enforce $Y_{uv} = 0$.
3. $Y \succeq 0$.
The matrix $Y$ has block form:
$$Y = \begin{pmatrix} 1 & s^T \\ s & \text{diag}(s) \end{pmatrix} \succeq 0$$
By the Schur complement condition, $Y \succeq 0$ iff $\text{diag}(s) - s s^T \succeq 0$.
Testing with the all-ones vector $\mathbf{1}$:
$$\mathbf{1}^T (\text{diag}(s) - s s^T) \mathbf{1} = \sum_{v=1}^n s_v - \left(\sum_{v=1}^n s_v\right)^2 \ge 0$$
This implies $\sum_{v=1}^n s_v \left(1 - \sum_{v=1}^n s_v\right) \ge 0$. Since $s_v \ge 0$ and not all $0$, this forces:
$$\sum_{v=1}^n s_v \le 1 \iff \sum_{v=1}^n (1 - x_v) \le 1 \iff \sum_{v=1}^n x_v \ge n - 1$$
Since the integral optimum is $n - 1$, $N_+(P) = P_I$ after just 1 round. Thus $N_+\text{-rank}(K_n) = 1$. $\blacksquare$

</details>

---

### Exercise 7 (Level 4 — Research Frontier: Sherali–Adams Integrality Gap on Random Graphs)
**Statement**: Outline the Charikar–Makarychev–Makarychev (2009) / de la Vega–Kenyon-Mathieu (2007) construction showing that $n^\epsilon$ rounds of Sherali–Adams fail to close the integrality gap of Max-Cut on sparse random graphs.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Local vs Global Consistency**:
Sherali–Adams of degree $k$ ensures that for any subset of vertices $S \subset V$ with $|S| \le k$, there exists a valid local probability distribution $\mathcal{D}_S$ over integer assignments $\{-1, +1\}^S$.
On a random $d$-regular graph $G$, the girth (length of the shortest cycle) is $\Omega(\log_d n)$.

**Step 2: Tree-Like Neighborhoods**:
For any $k \ll \text{girth}(G)$, the subgraph induced by any $k$ vertices is a forest (a disjoint collection of trees).
On any forest, the Max-Cut LP relaxation is exact and has no cycle obstructions!
Therefore, one can define locally consistent distributions by assigning independent uniform marginals and perfect anti-correlations along tree edges.
These local distributions satisfy all degree-$k$ Sherali–Adams constraints, giving an objective value of $|E|$.
However, globally, random regular graphs have maximum cut at most $(1/2 + O(1/\sqrt{d}))|E|$. Thus Sherali–Adams has gap $2$ for all $k \le \Omega(\log n)$. $\blacksquare$

</details>

---

### Exercise 8 (Level 5 — Grand Challenge: Unconditional Extended Formulation Lower Bound)
**Statement**: State Yannakakis' Theorem on the relation between extended formulations and non-negative rank, and explain how Fiorini et al. (2015) established that the Traveling Salesperson Polytope requires $2^{\Omega(n)}$ facets.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Yannakakis' Factorization Theorem (1991)**:
Let $P = \{x : A x \le b\}$ be a polytope with $v$ vertices and $f$ facets, and let $S \in \mathbb{R}_{\ge 0}^{f \times v}$ be its slack matrix $S_{ij} = b_i - A_i x^{(j)}$.
Then the minimum number of facets of any extended formulation $Q \subset \mathbb{R}^{n + k}$ that projects onto $P$ ($\pi(Q) = P$) is equal to the **non-negative rank** of $S$:
$$\text{extension\_complexity}(P) = \text{rank}_+(S)$$

**Step 2: Fiorini et al. (2015) Lower Bound**:
Fiorini, Massar, Pokutta, Tiwary & de Wolf (*STOC* 2012 / *J. ACM* 2015) proved that the slack matrix of the Correlation Polytope $\text{CORR}_n$ contains the Unique Disjointness communication matrix.
By Razborov's (1992) rectangle corruption lemma, any non-negative factorization of the Unique Disjointness matrix requires $2^{\Omega(n)}$ rank.
Since the Correlation Polytope linearly embeds into the Traveling Salesperson Polytope $\text{TSP}_n$ and the Stable Set Polytope, any linear program expressing $\text{TSP}_n$ must have at least $2^{\Omega(n)}$ inequalities, unconditionally proving that no subexponential-size LP can solve TSP. $\blacksquare$

</details>
