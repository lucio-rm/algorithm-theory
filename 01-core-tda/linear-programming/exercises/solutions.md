# Linear Programming — Complete Solutions (`solutions.md`)

**Module**: `01.05` — Linear Programming  
**Reference Document**: [`exercises/problems.md`](problems.md)

---

## Level 0 — Foundational Mechanics & Traces

### Solution 1: Graphical Solution of a 2D Linear Program

#### 1. Extreme Points (Vertices) of Feasible Region $\mathcal{P}$:
Constraints:
1. $x_1 + 2 x_2 \le 12 \implies x_2 \le 6 - 0.5 x_1$
2. $3 x_1 + 2 x_2 \le 24 \implies x_2 \le 12 - 1.5 x_1$
3. $x_1 \le 7$
4. $x_1 \ge 0, x_2 \ge 0$

Vertices of the convex polygon:
- **$V_0 = (0, 0)$**: Origin.
- **$V_1 = (0, 6)$**: $x_1 = 0$ with constraint 1 ($x_1 + 2x_2 = 12$).
- **$V_2 = (6, 3)$**: Intersection of constraint 1 ($x_1 + 2x_2 = 12$) and constraint 2 ($3x_1 + 2x_2 = 24$).
  Subtracting: $2x_1 = 12 \implies x_1 = 6$. Then $2x_2 = 12 - 6 = 6 \implies x_2 = 3$.
  Check constraint 3: $x_1 = 6 \le 7$ (feasible!).
- **$V_3 = (7, 1.5)$**: Intersection of constraint 2 ($3x_1 + 2x_2 = 24$) with $x_1 = 7$.
  $3(7) + 2x_2 = 24 \implies 2x_2 = 3 \implies x_2 = 1.5$.
  Check constraint 1: $7 + 2(1.5) = 10 \le 12$ (feasible!).
- **$V_4 = (7, 0)$**: Intersection of $x_1 = 7$ with $x_2 = 0$.

#### 2. Objective Value $z = 5 x_1 + 4 x_2$ at Vertices:
- $z(V_0) = 5(0) + 4(0) = 0$
- $z(V_1) = 5(0) + 4(6) = 24$
- $z(V_2) = 5(6) + 4(3) = 30 + 12 = \mathbf{42}$  $\leftarrow$ **GLOBAL MAXIMUM**
- $z(V_3) = 5(7) + 4(1.5) = 35 + 6 = 41$
- $z(V_4) = 5(7) + 4(0) = 35$

#### 3. Gradient and Optimal Contour:
Gradient vector is $\nabla z = (5, 4)$.
Optimal contour line: $5 x_1 + 4 x_2 = 42 \implies x_2 = 10.5 - 1.25 x_1$.
The normal vector $(5, 4)$ points in the direction of steepest increase; the contour line touches the polygon last at vertex $V_2 = (6, 3)$ before exiting the feasible set.

---

### Solution 2: Standard and Slack Form Conversions

Given:
$$\min 2 x_1 - 3 x_2 + x_3 \quad \text{s.t.} \quad x_1 + x_2 - 2 x_3 \ge -4, \; 2 x_1 - x_2 + x_3 = 5, \; x_1 - 4 x_3 \le 6, \; x_1 \ge 0, x_2 \le 0, x_3 \in \mathbb{R}$$

#### Part (a): Standard Inequality Form ($\max c^T x, Ax \le b, x \ge 0$)
1. **Objective**: Minimize $f(x) \iff$ Maximize $-f(x) = -2 x_1 + 3 x_2 - x_3$.
2. **Variable Substitutions**:
   - $x_1 \ge 0$ (keep).
   - $x_2 \le 0 \implies x_2 = -x_2'$ with $x_2' \ge 0$.
   - $x_3 \in \mathbb{R} \implies x_3 = x_3^+ - x_3^-$ with $x_3^+, x_3^- \ge 0$.
   New objective: $\text{Maximize } -2 x_1 - 3 x_2' - x_3^+ + x_3^-$.
3. **Constraints**:
   - Constraint 1: $x_1 - x_2' - 2(x_3^+ - x_3^-) \ge -4$. Negate by $-1$:
     $$-x_1 + x_2' + 2 x_3^+ - 2 x_3^- \le 4$$
   - Constraint 2: Equality $2 x_1 + x_2' + x_3^+ - x_3^- = 5$. Split into two inequalities:
     $$\begin{aligned}
     2 x_1 + x_2' + x_3^+ - x_3^- &\le 5 \\
     -2 x_1 - x_2' - x_3^+ + x_3^- &\le -5
     \end{aligned}$$
   - Constraint 3: $x_1 - 4(x_3^+ - x_3^-) \le 6 \implies x_1 - 4 x_3^+ + 4 x_3^- \le 6$.
All variables $x_1, x_2', x_3^+, x_3^- \ge 0$.

#### Part (b): Equational Slack Form ($\max c^T x, \bar{A} \bar{x} = b, \bar{x} \ge 0$)
Add slack variables $s_1, s_3 \ge 0$:
$$\begin{aligned}
-x_1 + x_2' + 2 x_3^+ - 2 x_3^- + s_1 &= 4 \\
2 x_1 + x_2' + x_3^+ - x_3^- &= 5 \quad (\text{already equality}) \\
x_1 - 4 x_3^+ + 4 x_3^- + s_3 &= 6 \\
x_1, x_2', x_3^+, x_3^-, s_1, s_3 &\ge 0
\end{aligned}$$

---

### Solution 3: Manual Step-by-Step Simplex Tableau Pivot

Initial system:
Row 1: $2 x_1 + x_2 + s_1 = 100$
Row 2: $x_1 + x_2 + s_2 = 80$
Row 3 (Obj): $z - 3 x_1 - 2 x_2 = 0$

#### Initial Tableau $T_0$:
| Basis | $x_1$ | $x_2$ | $s_1$ | $s_2$ | RHS |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $s_1$ | 2 | 1 | 1 | 0 | 100 |
| $s_2$ | 1 | 1 | 0 | 1 | 80 |
| $z$ | **-3** | -2 | 0 | 0 | 0 |

#### Pivot 1:
- Entering: $x_1$ (most negative reduced cost $-3$).
- Ratio test:
  Row 1: $100 / 2 = 50$.
  Row 2: $80 / 1 = 80$.
  Leaving: $s_1$ (minimum ratio 50). Pivot element: 2 in Row 1.
- Elementary row operations:
  $R_1 \leftarrow R_1 / 2$: $[1, 1/2, 1/2, 0 \mid 50]$.
  $R_2 \leftarrow R_2 - R_1$: $[0, 1/2, -1/2, 1 \mid 30]$.
  $R_3 \leftarrow R_3 + 3 R_1$: $[0, -1/2, 3/2, 0 \mid 150]$.

#### Tableau $T_1$:
| Basis | $x_1$ | $x_2$ | $s_1$ | $s_2$ | RHS |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $x_1$ | 1 | 1/2 | 1/2 | 0 | 50 |
| $s_2$ | 0 | **1/2** | -1/2 | 1 | 30 |
| $z$ | 0 | **-1/2** | 3/2 | 0 | 150 |

#### Pivot 2:
- Entering: $x_2$ (negative reduced cost $-1/2$).
- Ratio test:
  Row 1: $50 / (1/2) = 100$.
  Row 2: $30 / (1/2) = 60$.
  Leaving: $s_2$ (minimum ratio 60). Pivot element: $1/2$ in Row 2.
- Elementary row operations:
  $R_2 \leftarrow 2 R_2$: $[0, 1, -1, 2 \mid 60]$.
  $R_1 \leftarrow R_1 - (1/2) R_2$: $[1, 0, 1, -1 \mid 20]$.
  $R_3 \leftarrow R_3 + (1/2) R_2$: $[0, 0, 1, 1 \mid 180]$.

#### Final Tableau $T_2$:
| Basis | $x_1$ | $x_2$ | $s_1$ | $s_2$ | RHS |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $x_1$ | 1 | 0 | 1 | -1 | 20 |
| $x_2$ | 0 | 1 | -1 | 2 | 60 |
| $z$ | 0 | 0 | **1** | **1** | **180** |

All reduced costs in objective row are $\ge 0$ ($s_1$ has 1, $s_2$ has 1).
**Optimal Solution**: $x_1^* = 20, x_2^* = 60$, with $z^* = 180$.
Dual shadow prices: $y_1^* = 1, y_2^* = 1$.

---

## Level 1 — Duality Formulation & Verification

### Solution 4: Writing the Dual of a General Linear Program

Primal:
$$\max 4 x_1 + x_2 + 3 x_3 \quad \text{s.t.} \quad x_1 - x_2 + 2 x_3 \le 6, \; 2 x_1 + 3 x_2 - x_3 \ge 4, \; 3 x_1 + x_2 + x_3 = 8, \; x_1 \ge 0, x_2 \le 0, x_3 \in \mathbb{R}$$

Dual Variables:
- $y_1$ corresponds to constraint 1 ($\le$ in max) $\implies y_1 \ge 0$.
- $y_2$ corresponds to constraint 2 ($\ge$ in max) $\implies y_2 \le 0$.
- $y_3$ corresponds to constraint 3 ($=$ in max) $\implies y_3 \in \mathbb{R}$.

Dual Objective:
$$\text{Minimize } 6 y_1 + 4 y_2 + 8 y_3$$

Dual Constraints (columns of primal):
- Column 1 ($x_1 \ge 0$): $1 y_1 + 2 y_2 + 3 y_3 \ge 4$.
- Column 2 ($x_2 \le 0$): $-1 y_1 + 3 y_2 + 1 y_3 \le 1$.
- Column 3 ($x_3 \in \mathbb{R}$): $2 y_1 - 1 y_2 + 1 y_3 = 3$.

**Complete Dual LP**:
$$\begin{aligned}
\text{Minimize} \quad & 6 y_1 + 4 y_2 + 8 y_3 \\
\text{Subject to} \quad & y_1 + 2 y_2 + 3 y_3 \ge 4 \\
& -y_1 + 3 y_2 + y_3 \le 1 \\
& 2 y_1 - y_2 + y_3 = 3 \\
& y_1 \ge 0, \; y_2 \le 0, \; y_3 \in \mathbb{R}
\end{aligned}$$

---

### Solution 5: Verification of Weak Duality and Duality Gap

1. **Dual LP**:
   $$\begin{aligned}
   \text{Minimize} \quad & 8 y_1 + 7 y_2 \\
   \text{Subject to} \quad & y_1 + 2 y_2 \ge 2 \\
   & 2 y_1 + y_2 \ge 3 \\
   & y_1, y_2 \ge 0
   \end{aligned}$$
2. **Primal Feasibility of $x = (1, 2)$**:
   - $1 + 2(2) = 5 \le 8$ (Holds).
   - $2(1) + 2 = 4 \le 7$ (Holds).
   - $x_1, x_2 \ge 0$ (Holds).
   Primal Objective: $z = 2(1) + 3(2) = 8$.
3. **Dual Feasibility of $y = (1, 1)$**:
   - $1 + 2(1) = 3 \ge 2$ (Holds).
   - $2(1) + 1 = 3 \ge 3$ (Holds).
   - $y_1, y_2 \ge 0$ (Holds).
   Dual Objective: $w = 8(1) + 7(1) = 15$.
4. **Weak Duality Verification**:
   $$z_{\text{primal}}(x) = 8 \le 15 = w_{\text{dual}}(y)$$
   Duality gap: $15 - 8 = 7$.

---

### Solution 6: Complementary Slackness Optimality Verification

Primal:
$$\max 7 x_1 + 6 x_2 + 5 x_3 - 2 x_4 \quad \text{s.t.} \quad x_1 + 3 x_2 + 5 x_3 - 2 x_4 \le 4, \; 2 x_1 - 2 x_2 + 3 x_3 + 8 x_4 \le 3$$
Candidate $x^* = (0, 4/3, 0, 0)$.

1. **Primal Feasibility**:
   - Constraint 1: $0 + 3(4/3) + 0 - 0 = 4 \le 4$ (**Tight! Slack = 0**).
   - Constraint 2: $0 - 2(4/3) + 0 + 0 = -8/3 \le 3$ (**Strictly Slack! Slack = $3 - (-8/3) = 17/3 > 0$**).
   - All $x_i^* \ge 0$. Feasible.
2. **Complementary Slackness Conditions**:
   - Primal constraint 2 has strictly positive slack ($17/3 > 0$).
     Complementary slackness requires $y_2^* \times \text{slack}_2 = 0 \implies \mathbf{y_2^* = 0}$.
   - Primal variable $x_2^* = 4/3 > 0$.
     Complementary slackness requires the 2nd dual constraint to be tight:
     $3 y_1^* - 2 y_2^* = 6$.
3. **Solving for Dual Variables**:
   Since $y_2^* = 0$, $3 y_1^* - 0 = 6 \implies \mathbf{y_1^* = 2}$.
   Candidate dual: $y^* = (2, 0)$.
   Now check if $y^*$ satisfies all 4 dual constraints:
   - Constraint 1: $1 y_1 + 2 y_2 = 1(2) + 0 = 2 \not\ge 7$ (**VIOLATION!** Requires $\ge 7$).
4. **Conclusion**:
   The unique dual candidate $y^*$ violates the dual constraint for $x_1$. By Complementary Slackness, $x^*$ **CANNOT BE OPTIMAL**!
   (In fact, $x_1$ has positive reduced cost $7 - 2 = 5$, meaning increasing $x_1$ strictly improves the objective).

---

## Level 2 — FIUBA TDA Canonical Problems & LP Modeling

### Solution 7: Stigler's Diet Problem

1. **Primal LP**:
   Let $x_j \ge 0$ be the quantity of food $j$ purchased daily.
   $$\begin{aligned}
   \text{Minimize} \quad & \sum_{j=1}^n c_j x_j \\
   \text{Subject to} \quad & \sum_{j=1}^n a_{ij} x_j \ge N_i \quad \forall i \in \{1, \dots, m\} \\
   & x_j \ge 0 \quad \forall j \in \{1, \dots, n\}
   \end{aligned}$$
2. **Dual LP**:
   Let $y_i \ge 0$ be the price of nutrient $i$.
   $$\begin{aligned}
   \text{Maximize} \quad & \sum_{i=1}^m N_i y_i \\
   \text{Subject to} \quad & \sum_{i=1}^m a_{ij} y_i \le c_j \quad \forall j \in \{1, \dots, n\} \\
   & y_i \ge 0 \quad \forall i \in \{1, \dots, m\}
   \end{aligned}$$
3. **Economic Interpretation**:
   Imagine a pharmaceutical company selling synthetic nutrient pills. It sets a unit price $y_i$ for each nutrient $i$.
   - The consumer needs $N_i$ units of nutrient $i$, so buying all nutrients from the pill company costs $\sum N_i y_i$.
   - The constraint $\sum_{i=1}^m a_{ij} y_i \le c_j$ states that the pill company cannot price nutrients so high that extracting nutrients from real food $j$ (at cost $c_j$) is cheaper.
   - Strong Duality proves that the pill company's maximum achievable revenue equals the consumer's minimum possible food budget!

---

### Solution 8: Multi-Period Production Planning with Storage

1. **Variables**:
   - $x_t \ge 0$: Regular production in period $t$ ($t = 1 \dots T$).
   - $y_t \ge 0$: Overtime production in period $t$.
   - $I_t \ge 0$: Inventory stored at the end of period $t$ (with $I_0 = 0$).
2. **Linear Program**:
   $$\begin{aligned}
   \text{Minimize} \quad & \sum_{t=1}^T (c_t x_t + o_t y_t + h_t I_t) \\
   \text{Subject to} \quad & I_t = I_{t-1} + x_t + y_t - d_t \quad \forall t \in \{1, \dots, T\} \\
   & x_t \le C_t \quad \forall t \in \{1, \dots, T\} \\
   & y_t \le O_t \quad \forall t \in \{1, \dots, T\} \\
   & I_t \le W \quad \forall t \in \{1, \dots, T\} \\
   & x_t, y_t, I_t \ge 0 \quad \forall t
   \end{aligned}$$
3. **Conservation of Flow**:
   Rearranging $I_t - I_{t-1} = x_t + y_t - d_t$, each period $t$ acts as a node in a network flow graph:
   Inflow from previous inventory $I_{t-1}$ plus new production $x_t + y_t$ exactly equals outflow into customer demand $d_t$ plus stored surplus $I_t$.

---

### Solution 9: Maximum Weight Bipartite Matching as an LP

1. **Primal LP**:
   Let edge variable $x_{uv} \in [0, 1]$ represent inclusion of edge $(u, v) \in E$:
   $$\begin{aligned}
   \text{Maximize} \quad & \sum_{(u, v) \in E} w_{uv} x_{uv} \\
   \text{Subject to} \quad & \sum_{v \in N(u)} x_{uv} \le 1 \quad \forall u \in L \\
   & \sum_{u \in N(v)} x_{uv} \le 1 \quad \forall v \in R \\
   & x_{uv} \ge 0 \quad \forall (u, v) \in E
   \end{aligned}$$
2. **Dual LP**:
   Let dual variable $p_u \ge 0$ for each $u \in L$, and $q_v \ge 0$ for each $v \in R$:
   $$\begin{aligned}
   \text{Minimize} \quad & \sum_{u \in L} p_u + \sum_{v \in R} q_v \\
   \text{Subject to} \quad & p_u + q_v \ge w_{uv} \quad \forall (u, v) \in E \\
   & p_u, q_v \ge 0
   \end{aligned}$$
3. **König's Theorem Proof**:
   When $w_{uv} = 1$ for all edges:
   - The primal integer program is Maximum Cardinality Bipartite Matching.
   - The dual integer program chooses vertex indicators $p_u, q_v \in \{0, 1\}$ such that for every edge $(u, v)$, $p_u + q_v \ge 1$ (at least one endpoint is chosen). This is the exact definition of **Minimum Vertex Cover**!
   - Because the bipartite incidence matrix is Totally Unimodular (TUM), the LP relaxation has integer extreme points for both primal and dual.
   - By Strong Duality:
     $$\text{Max Matching} = \text{Optimal Primal LP} = \text{Optimal Dual LP} = \text{Min Vertex Cover}$$
   This proves König's Theorem directly! $\blacksquare$

---

## Level 3 — Degeneracy, Two-Phase Simplex & Geometric Applications

### Solution 10: Phase 1 Simplex Execution on a Non-Trivial LP

LP: $\max 2 x_1 + 3 x_2$ s.t. $x_1 + x_2 \ge 4$, $x_1 + 2 x_2 \le 8$, $x_1, x_2 \ge 0$.

1. **Origin Infeasibility**:
   At $x_1 = 0, x_2 = 0$: $0 + 0 = 0 \not\ge 4$. The standard slack variables would require $s_1 = -4 < 0$, which is infeasible.
2. **Phase 1 Setup**:
   Convert constraint 1: $x_1 + x_2 - s_1 + a_1 = 4$, with $s_1, a_1 \ge 0$.
   Convert constraint 2: $x_1 + 2 x_2 + s_2 = 8$.
   Phase 1 objective: Minimize $a_1 \iff$ Maximize $-a_1$.
   Initial basis: $a_1$ and $s_2$.
   Objective row: $w + a_1 = 0 \implies w + (4 - x_1 - x_2 + s_1) = 0 \implies w - x_1 - x_2 + s_1 = -4$.
3. **Phase 1 & Phase 2 Pivots**:
   - Phase 1 pivot: Enter $x_2$.
     Ratios: Row 1 ($a_1$): $4/1 = 4$. Row 2 ($s_2$): $8/2 = 4$.
     Pivot on Row 1: $x_2$ enters, $a_1$ leaves.
     Tableau becomes canonical with $a_1 = 0$. Phase 1 terminates with optimal objective $w^* = 0$. Feasible BFS discovered: $x_2 = 4, x_1 = 0$.
   - Phase 2:
     Restore original objective $z = 2 x_1 + 3 x_2$.
     With $x_2$ basic: $x_2 = 4 - x_1 + s_1$.
     Objective becomes $z = 2 x_1 + 3(4 - x_1 + s_1) = 12 - x_1 + 3 s_1$.
     Continuing Simplex pivots yields the global optimum at $(x_1^* = 0, x_2^* = 4)$ with $z^* = 12$.

---

### Solution 11: Beale's Cycling Example & Bland's Anti-Cycling Rule

1. **Initial Tableau Degeneracy**:
   Basic variables $s_1, s_2, s_3$:
   Row 1: $s_1 = 0$
   Row 2: $s_2 = 0$
   Row 3: $s_3 = 1$
   Because basic variables $s_1$ and $s_2$ are zero, any pivot with positive pivot element will have ratio $\theta^* = 0 / a_{ie} = 0$. The objective value does not change ($z = 0$).

2. **Dantzig's Rule Cycling**:
   Dantzig's rule picks the entering variable with the largest positive reduced cost:
   Iteration 1: enters $x_1$, leaves $s_1$.
   Iteration 2: enters $x_2$, leaves $s_2$.
   Iteration 3: enters $x_3$, leaves $x_1$.
   Iteration 4: enters $x_4$, leaves $x_2$.
   Iteration 5: enters $s_1$, leaves $x_3$.
   Iteration 6: enters $s_2$, leaves $x_4$.
   After 6 pivots, the tableau is **identically equal to the initial tableau**! The algorithm is trapped in an infinite cycle.

3. **Bland's Rule Termination**:
   Bland's rule mandates choosing the candidate entering variable with the **smallest index**.
   Whenever a ratio tie occurs at 0, the leaving variable with the **smallest index** is chosen.
   Because Bland's rule eliminates cycling, the sequence of bases never repeats. After a finite number of pivots, Simplex pivots out of the degenerate vertex and terminates with optimal objective value $z^* = 1$.

---

### Solution 12: Chebyshev Center of a Polyhedron

1. **Geometric Ball Containment Proof**:
   The Euclidean ball of radius $r$ centered at $x_c$ is $\mathcal{B}(x_c, r) = \{x_c + u \mid \|u\|_2 \le r\}$.
   For this ball to be contained in the half-space $a_i^T x \le b_i$, every point in the ball must satisfy the inequality:
   $$\max_{\|u\|_2 \le r} a_i^T (x_c + u) \le b_i \iff a_i^T x_c + \max_{\|u\|_2 \le r} a_i^T u \le b_i$$
   By Cauchy-Schwarz inequality, the maximum of the linear function $a_i^T u$ over the ball $\|u\|_2 \le r$ occurs when $u$ is aligned with $a_i$:
   $$\max_{\|u\|_2 \le r} a_i^T u = r \|a_i\|_2$$
   Therefore, $\mathcal{B}(x_c, r) \subseteq \mathcal{P}$ if and only if:
   $$a_i^T x_c + r \|a_i\|_2 \le b_i \quad \forall i \in \{1, \dots, m\}.$$

2. **Linear Program Formulation**:
   Notice that for each constraint $i$, $\|a_i\|_2$ is a **known constant scalar**!
   The decision variables are the center coordinates $x_c \in \mathbb{R}^n$ and the radius $r \in \mathbb{R}$:
   $$\begin{aligned}
   \text{Maximize} \quad & r \\
   \text{Subject to} \quad & a_i^T x_c + r \|a_i\|_2 \le b_i \quad \forall i \in \{1, \dots, m\} \\
   & r \ge 0
   \end{aligned}$$
   Both the objective and constraints are strictly linear in $(x_c, r)$. This is an exact Linear Program! $\blacksquare$

---

## Level 4 — Combinatorial Reductions & Polyhedral Theory

### Solution 13: Max-Flow Min-Cut Theorem via Strong LP Duality

1. **Primal Max-Flow LP**:
   $$\begin{aligned}
   \text{Maximize} \quad & F \\
   \text{Subject to} \quad & \sum_{v \in N^+(s)} f_{sv} - \sum_{u \in N^-(s)} f_{us} - F = 0 \\
   & \sum_{v \in N^+(w)} f_{wv} - \sum_{u \in N^-(w)} f_{uw} = 0 \quad \forall w \in V \setminus \{s, t\} \\
   & f_{uv} \le u_{uv} \quad \forall (u, v) \in E \\
   & f_{uv} \ge 0
   \end{aligned}$$
2. **Dual Formulation**:
   Assign node potentials $p_v$ to flow conservation constraints ($p_s = 1, p_t = 0$) and edge variables $d_{uv} \ge 0$ to capacity constraints.
   $$\begin{aligned}
   \text{Minimize} \quad & \sum_{(u, v) \in E} u_{uv} d_{uv} \\
   \text{Subject to} \quad & d_{uv} + p_u - p_v \ge 0 \quad \forall (u, v) \in E \\
   & d_{uv} \ge 0, \quad p_s = 1, \; p_t = 0
   \end{aligned}$$
3. **Integrality of Dual Vertices**:
   The constraint matrix is the transpose of the node-arc incidence matrix, which is Totally Unimodular (TUM).
   Because the RHS is integer, every basic feasible solution has $p_v \in \{0, 1\}$ and $d_{uv} \in \{0, 1\}$.
4. **Max-Flow Min-Cut Equivalence**:
   Any dual integer solution defines a partition $(S, V \setminus S)$ where $S = \{v \in V \mid p_v = 1\}$.
   Since $p_s = 1$ and $p_t = 0$, $s \in S$ and $t \in V \setminus S$, forming a valid $s$-$t$ cut.
   The constraint $d_{uv} \ge p_u - p_v$ forces $d_{uv} = 1$ whenever $u \in S$ and $v \notin S$ (an edge crossing the cut).
   The dual objective value is therefore:
   $$\sum_{(u, v) \in E} u_{uv} d_{uv} = \sum_{u \in S, v \notin S} u_{uv} = \text{Capacity}(S, V \setminus S)$$
   By Strong Duality:
   $$\text{Maximum Flow Value} = \text{Optimal Primal} = \text{Optimal Dual} = \text{Minimum Cut Capacity}. \quad \blacksquare$$

---

### Solution 14: Shortest Paths LP Duality and Bellman-Ford Potentials

1. **Primal LP (Sending 1 unit of flow from $s$ to $t$)**:
   $$\min \sum_{e \in E} w_e f_e \quad \text{s.t.} \quad \text{div}(f) = \mathbf{1}_t - \mathbf{1}_s, \; f \ge 0$$
2. **Dual LP**:
   Let dual variables be node potentials $d_v \in \mathbb{R}$:
   $$\begin{aligned}
   \text{Maximize} \quad & d_t - d_s \\
   \text{Subject to} \quad & d_v - d_u \le w_{uv} \quad \forall (u, v) \in E
   \end{aligned}$$
3. **Triangle Inequality Meaning**:
   The dual constraints $d_v \le d_u + w_{uv}$ are the classical triangle inequalities: the shortest path distance to $v$ cannot exceed the distance to $u$ plus the edge length $(u, v)$.
4. **Bellman-Ford Connection**:
   Bellman-Ford iteratively applies $d_v \leftarrow \min(d_v, d_u + w_{uv})$.
   If any edge has $d_v > d_u + w_{uv}$, the dual constraint is violated.
   The relaxation step updates $d_v$ to restore dual feasibility along that edge. When all edges satisfy $d_v - d_u \le w_{uv}$, the potentials form a feasible dual solution, certifying the shortest path distances!

---

### Solution 15: Total Unimodularity (TUM) of Bipartite Incidence Matrices

1. **Definition**: A matrix $A$ is Totally Unimodular (TUM) if every square submatrix $M$ of $A$ has determinant $\det(M) \in \{0, 1, -1\}$.
2. **Induction Proof**:
   Let $M$ be a $k \times k$ submatrix of the bipartite vertex-edge incidence matrix $A$.
   - *Base Case ($k=1$)*: Entries of $A$ are $0$ or $1$, so $\det(M) \in \{0, 1\}$.
   - *Inductive Step*: Assume true for $(k-1) \times (k-1)$.
     Examine the columns of $M$. Each column represents an edge and contains at most two 1s (at most one in $L$, at most one in $R$).
     - **Case 1**: A column has zero 1s. Then $\det(M) = 0$.
     - **Case 2**: A column has exactly one 1. Expand $\det(M)$ along that column by Laplace cofactor expansion:
       $$\det(M) = \pm 1 \cdot \det(M')$$
       where $M'$ is a $(k-1) \times (k-1)$ submatrix. By induction hypothesis, $\det(M') \in \{0, 1, -1\}$, so $\det(M) \in \{0, 1, -1\}$.
     - **Case 3**: Every column has exactly two 1s (one in rows belonging to $L$, one in rows belonging to $R$).
       Summing all rows belonging to $L$ gives a row vector of all 1s.
       Summing all rows belonging to $R$ also gives a row vector of all 1s.
       Therefore:
       $$\sum_{i \in L \cap \text{rows}} \text{Row}_i - \sum_{j \in R \cap \text{rows}} \text{Row}_j = \mathbf{0}$$
       The rows of $M$ are linearly dependent! Hence $\det(M) = 0$.
   In all cases, $\det(M) \in \{0, 1, -1\}$. Hence $A$ is TUM. $\blacksquare$
3. **Integrality**: By the Hoffman–Kruskal Theorem, for any integer vector $b$, every basic feasible solution $x_B = B^{-1} b$ is integer because by Cramer's rule, $B^{-1} = \frac{\text{adj}(B)}{\det(B)}$ where $\det(B) = \pm 1$.

---

## Level 5 — Research-Grade Linear Programming & Complexity

### Solution 16: Complete Proof of Farkas' Lemma via Separating Hyperplanes

1. **Mutually Exclusive**:
   Suppose both statements held.
   Then $\exists x \ge 0$ such that $A x = b$, and $\exists y$ such that $A^T y \ge 0$ and $b^T y < 0$.
   Multiply $A x = b$ by $y^T$:
   $$b^T y = (A x)^T y = x^T (A^T y)$$
   Since $x \ge 0$ and $A^T y \ge 0$, their inner product must be non-negative:
   $$x^T (A^T y) \ge 0 \implies b^T y \ge 0$$
   This directly contradicts $b^T y < 0$. Thus, both cannot hold simultaneously.

2. **At Least One Holds**:
   Let $\mathcal{K} = \{A x \mid x \ge 0\} \subset \mathbb{R}^m$.
   $\mathcal{K}$ is the cone generated by the columns of $A$. By Weyl-Minkowski theorem, $\mathcal{K}$ is a closed convex set.
   - If $b \in \mathcal{K}$, statement 1 holds immediately.
   - If $b \notin \mathcal{K}$, we apply the **Strict Separating Hyperplane Theorem**:
     Since $\mathcal{K}$ is closed and convex and $\{b\}$ is compact, there exists a hyperplane with normal vector $y \in \mathbb{R}^m$ and scalar $\alpha \in \mathbb{R}$ strictly separating $b$ from $\mathcal{K}$:
     $$y^T v > \alpha \quad \forall v \in \mathcal{K}, \quad \text{and} \quad y^T b < \alpha$$
     Since $\mathbf{0} \in \mathcal{K}$, $y^T \mathbf{0} = 0 > \alpha$, which implies $\alpha < 0$.
     Therefore $y^T b < \alpha < 0 \implies b^T y < 0$.
     Furthermore, for any $x \ge 0$ and any scalar $\lambda > 0$, $\lambda A x \in \mathcal{K}$, so $y^T (\lambda A x) = \lambda (A^T y)^T x > \alpha$.
     Dividing by $\lambda \to \infty$ forces $(A^T y)^T x \ge 0$ for all $x \ge 0$.
     Choosing $x = e_j$ (standard basis vector) forces $(A^T y)_j \ge 0$ for all $j$, meaning $A^T y \ge 0$.
   Hence statement 2 holds. Exactly one statement holds. $\blacksquare$

---

### Solution 17: The Klee-Minty Cube: Exponential Worst-Case for Simplex

1. **Perturbed Polytope Geometry**:
   In dimension $n$, consider the unit hypercube $[0, 1]^n$.
   Klee and Minty deform the hypercube by replacing constraints $0 \le x_i \le 1$ with:
   $$\epsilon x_{i-1} \le x_i \le 1 - \epsilon x_{i-1}$$
   This tilts the faces so that all $2^n$ vertices have distinct coordinates in the objective direction $x_n$.
2. **Hamiltonian Path of Vertices**:
   The objective $x_n$ is strictly increasing along a path that visits **every single one of the $2^n$ vertices**:
   The sequence of visited vertices corresponds to the $n$-bit **reflected binary Gray code**.
   At each vertex, exactly one constraint becomes active and one becomes inactive.
3. **Dantzig Pivot Rule Trap**:
   Dantzig's rule selects the entering variable with the largest positive reduced cost.
   On the Klee-Minty cube, the gradient of the tilted faces ensures that at every vertex, the pivot with the largest reduced cost points to the *immediate next vertex* in the Gray code sequence, rather than taking a shortcut across the polytope!
   Consequently, the Simplex algorithm performs $2^n - 1$ pivot steps, visiting all $2^n$ vertices before reaching the optimum.
   For $n = 50$, $2^{50} \approx 1.1 \times 10^{15}$ pivots, establishing the $\Omega(2^n)$ worst-case lower bound. $\blacksquare$

---

### Solution 18: $L_1$ and $L_\infty$ Robust Linear Regression via Linear Programming

Model: $f(x) = \beta^T x + \beta_0$. Residual for point $i$: $r_i = y_i - (\beta^T x_i + \beta_0)$.

#### 1. $L_1$ Norm Regression (Least Absolute Deviations):
$$\min_{\beta, \beta_0} \sum_{i=1}^N |y_i - (\beta^T x_i + \beta_0)|$$
Introduce slack variable $u_i \ge 0$ for each data point $i$:
We enforce $|r_i| \le u_i$, which splits into two linear inequalities:
$$r_i \le u_i \implies y_i - \beta^T x_i - \beta_0 \le u_i \implies -x_i^T \beta - \beta_0 - u_i \le -y_i$$
$$-r_i \le u_i \implies -(y_i - \beta^T x_i - \beta_0) \le u_i \implies x_i^T \beta + \beta_0 - u_i \le y_i$$
Linear Program:
$$\begin{aligned}
\text{Minimize} \quad & \sum_{i=1}^N u_i \\
\text{Subject to} \quad & -x_i^T \beta - \beta_0 - u_i \le -y_i \quad \forall i \in \{1, \dots, N\} \\
& x_i^T \beta + \beta_0 - u_i \le y_i \quad \forall i \in \{1, \dots, N\} \\
& u_i \ge 0 \quad \forall i \in \{1, \dots, N\}, \quad \beta \in \mathbb{R}^d, \; \beta_0 \in \mathbb{R}
\end{aligned}$$
Variables: $d + 1 + N$. Constraints: $2N$.

#### 2. $L_\infty$ Norm Regression (Minimax Chebyshev Fit):
$$\min_{\beta, \beta_0} \max_{1 \le i \le N} |y_i - (\beta^T x_i + \beta_0)|$$
Introduce a single scalar variable $t \ge 0$ representing the maximum residual bound:
$$\begin{aligned}
\text{Minimize} \quad & t \\
\text{Subject to} \quad & -x_i^T \beta - \beta_0 - t \le -y_i \quad \forall i \in \{1, \dots, N\} \\
& x_i^T \beta + \beta_0 - t \le y_i \quad \forall i \in \{1, \dots, N\} \\
& t \ge 0, \quad \beta \in \mathbb{R}^d, \; \beta_0 \in \mathbb{R}
\end{aligned}$$
Variables: $d + 2$. Constraints: $2N$.

3. **Exactness Proof**:
   At optimality, minimizing the sum $\sum u_i$ forces $u_i = |r_i|$ because if $u_i > |r_i|$, reducing $u_i$ to $|r_i|$ maintains feasibility while strictly lowering the objective.
   Similarly, minimizing $t$ forces $t = \max_i |r_i|$. Both reductions are exact, non-convex-free, and linear. $\blacksquare$
