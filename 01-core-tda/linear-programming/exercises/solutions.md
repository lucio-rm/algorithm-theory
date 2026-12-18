# Linear Programming — Complete Solutions (`solutions.md`)

**Module**: `01.05` — Linear Programming  
**Reference Document**: [`exercises/problems.md`](problems.md)  
**Distribution**: Exactly 15 solutions matching the 15-exercise pedagogical scale (1 L0, 1 L1, 5 L2, 5 L4, 3 L5).

---

## Level 0 — Foundational Mechanics & Traces

### Solution 1: Graphical 2D Linear Program Solution, Polytope Geometry, and Vertices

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
  Check constraint 3: $x_1 = 6 \le 7$ (feasible).
- **$V_3 = (7, 1.5)$**: Intersection of constraint 2 ($3x_1 + 2x_2 = 24$) with $x_1 = 7$.  
  $3(7) + 2x_2 = 24 \implies 2x_2 = 3 \implies x_2 = 1.5$.  
  Check constraint 1: $7 + 2(1.5) = 10 \le 12$ (feasible).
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

## Level 1 — Standard Baseline Implementation

### Solution 2: Baseline Implementation: Simplex Tableau Pivot and Canonical Form Conversion

#### Part 1: Conversion to Equational Slack Form
Given:
$$\min 2 x_1 - 3 x_2 + x_3 \quad \text{s.t.} \quad x_1 + x_2 - 2 x_3 \ge -4, \; 2 x_1 - x_2 + x_3 = 5, \; x_1 - 4 x_3 \le 6, \; x_1 \ge 0, x_2 \le 0, x_3 \in \mathbb{R}$$

1. **Objective Transformation**: Minimize $f(x) \iff$ Maximize $-f(x) = -2 x_1 + 3 x_2 - x_3$.
2. **Variable Substitutions**:
   - $x_1 \ge 0$ (unchanged).
   - $x_2 \le 0 \implies x_2 = -x_2'$ with $x_2' \ge 0$.
   - $x_3 \in \mathbb{R} \implies x_3 = x_3^+ - x_3^-$ with $x_3^+, x_3^- \ge 0$.
   Objective becomes: $\text{Maximize } -2 x_1 - 3 x_2' - x_3^+ + x_3^-$.
3. **Constraint Transformation & Slacks**:
   - Constraint 1: $x_1 - x_2' - 2(x_3^+ - x_3^-) \ge -4 \implies -x_1 + x_2' + 2 x_3^+ - 2 x_3^- \le 4$.  
     Add slack $s_1 \ge 0$:
     $$-x_1 + x_2' + 2 x_3^+ - 2 x_3^- + s_1 = 4$$
   - Constraint 2: $2 x_1 + x_2' + x_3^+ - x_3^- = 5$ (already an equality; no slack needed).
   - Constraint 3: $x_1 - 4(x_3^+ - x_3^-) \le 6$. Add slack $s_2 \ge 0$:
     $$x_1 - 4 x_3^+ + 4 x_3^- + s_2 = 6$$
   All variables $(x_1, x_2', x_3^+, x_3^-, s_1, s_2) \ge 0$.

#### Part 2: Manual Tableau Pivot Step
Given:
$$\max 3 x_1 + 2 x_2 \quad \text{s.t.} \quad 2 x_1 + x_2 + s_1 = 100, \; x_1 + x_2 + s_2 = 80, \; x_1, x_2, s_1, s_2 \ge 0$$
Initial Tableau:
$$\begin{array}{c|cccc|c}
\text{Basis} & x_1 & x_2 & s_1 & s_2 & \text{RHS} \\
\hline
s_1 & 2 & 1 & 1 & 0 & 100 \\
s_2 & 1 & 1 & 0 & 1 & 80 \\
\hline
z & -3 & -2 & 0 & 0 & 0
\end{array}$$

1. **Entering Variable**: Column with most negative reduced cost is $x_1$ ($-3$).
2. **Leaving Variable (Minimum Ratio Test)**:
   - Row $s_1$: $\theta = 100 / 2 = 50$.
   - Row $s_2$: $\theta = 80 / 1 = 80$.
   Minimum is $50$ at row 1. Thus $s_1$ leaves, $x_1$ enters. Pivot element is $A_{1, 1} = 2$.
3. **Pivoting**:
   - Divide Row 1 by 2: $[1, 0.5, 0.5, 0 \mid 50]$.
   - Row 2 $\gets$ Row 2 - $1 \times$ Row 1: $[0, 0.5, -0.5, 1 \mid 30]$.
   - Row $z \gets$ Row $z + 3 \times$ Row 1: $[0, -0.5, 1.5, 0 \mid 150]$.

Updated Tableau:
$$\begin{array}{c|cccc|c}
\text{Basis} & x_1 & x_2 & s_1 & s_2 & \text{RHS} \\
\hline
x_1 & 1 & 0.5 & 0.5 & 0 & 50 \\
s_2 & 0 & 0.5 & -0.5 & 1 & 30 \\
\hline
z & 0 & -0.5 & 1.5 & 0 & 150
\end{array}$$

#### Part 3: Python Implementation of Tableau Pivot
```python
def pivot(table: list[list[float]], pivot_row: int, pivot_col: int):
    """Performs an in-place Gaussian elimination pivot on table."""
    p_val = table[pivot_row][pivot_col]
    # Normalize pivot row
    table[pivot_row] = [x / p_val for x in table[pivot_row]]
    # Eliminate other rows
    for r in range(len(table)):
        if r != pivot_row:
            factor = table[r][pivot_col]
            table[r] = [table[r][c] - factor * table[pivot_row][c] for c in range(len(table[0]))]

if __name__ == "__main__":
    tab = [
        [2.0, 1.0, 1.0, 0.0, 100.0],
        [1.0, 1.0, 0.0, 1.0, 80.0],
        [-3.0, -2.0, 0.0, 0.0, 0.0],
    ]
    pivot(tab, 0, 0)
    assert [round(x, 6) for x in tab[0]] == [1.0, 0.5, 0.5, 0.0, 50.0]
    assert [round(x, 6) for x in tab[1]] == [0.0, 0.5, -0.5, 1.0, 30.0]
    assert [round(x, 6) for x in tab[2]] == [0.0, -0.5, 1.5, 0.0, 150.0]
```

---

## Level 2 — Structural Variants & Core Problem Solving

### Solution 3: Dual Linear Program Formulation with Mixed Constraints

Given Primal:
$$\begin{aligned}
\text{Maximize} \quad & 4 x_1 + x_2 + 3 x_3 \\
\text{Subject to} \quad & x_1 - x_2 + 2 x_3 \le 6 \quad (\to y_1) \\
& 2 x_1 + 3 x_2 - x_3 \ge 4 \quad (\to y_2) \\
& 3 x_1 + x_2 + x_3 = 8 \quad (\to y_3) \\
& x_1 \ge 0, \; x_2 \le 0, \; x_3 \in \mathbb{R}
\end{aligned}$$

Using the canonical primal-dual mapping rules:
- **Dual Objective**: $\text{Minimize } 6 y_1 + 4 y_2 + 8 y_3$.
- **Dual Variable Sign Restrictions**:
  - Primal constraint 1 is $\le \implies y_1 \ge 0$.
  - Primal constraint 2 is $\ge \implies y_2 \le 0$.
  - Primal constraint 3 is $= \implies y_3 \in \mathbb{R}$ (unrestricted).
- **Dual Constraints (derived from primal variable types)**:
  - $x_1 \ge 0 \implies 1 y_1 + 2 y_2 + 3 y_3 \ge 4$.
  - $x_2 \le 0 \implies -1 y_1 + 3 y_2 + 1 y_3 \le 1$.
  - $x_3 \in \mathbb{R} \implies 2 y_1 - 1 y_2 + 1 y_3 = 3$.

Complete Dual LP:
$$\begin{aligned}
\text{Minimize} \quad & 6 y_1 + 4 y_2 + 8 y_3 \\
\text{Subject to} \quad & y_1 + 2 y_2 + 3 y_3 \ge 4 \\
& -y_1 + 3 y_2 + y_3 \le 1 \\
& 2 y_1 - y_2 + y_3 = 3 \\
& y_1 \ge 0, \; y_2 \le 0, \; y_3 \in \mathbb{R}
\end{aligned}$$

---

### Solution 4: Weak Duality Verification and Duality Gap Calculation

Given Primal:
$$\max 2 x_1 + 3 x_2 \quad \text{s.t.} \quad x_1 + 2 x_2 \le 8, \; 2 x_1 + x_2 \le 7, \; x_1, x_2 \ge 0$$

#### 1. Dual LP:
$$\min 8 y_1 + 7 y_2 \quad \text{s.t.} \quad y_1 + 2 y_2 \ge 2, \; 2 y_1 + y_2 \ge 3, \; y_1, y_2 \ge 0$$

#### 2. Primal Feasibility of $x = (1, 2)$:
- $1 + 2(2) = 5 \le 8$ (satisfied).
- $2(1) + 2 = 4 \le 7$ (satisfied).
- $x_1, x_2 \ge 0$ (satisfied).
- Primal objective: $z(x) = 2(1) + 3(2) = 8$.

#### 3. Dual Feasibility of $y = (1, 1)$:
- $1 + 2(1) = 3 \ge 2$ (satisfied).
- $2(1) + 1 = 3 \ge 3$ (satisfied).
- $y_1, y_2 \ge 0$ (satisfied).
- Dual objective: $w(y) = 8(1) + 7(1) = 15$.

#### 4. Weak Duality & Gap:
$z(x) = 8 \le 15 = w(y)$, confirming Weak Duality.  
Duality gap: $\Delta = w(y) - z(x) = 15 - 8 = 7$.

---

### Solution 5: Complementary Slackness Optimality Verification

Given Primal:
$$\max 7 x_1 + 6 x_2 + 5 x_3 - 2 x_4 \quad \text{s.t.} \quad x_1 + 3 x_2 + 5 x_3 - 2 x_4 \le 4, \; 2 x_1 - 2 x_2 + 3 x_3 + 8 x_4 \le 3, \; x \ge 0$$

Candidate: $x^* = (0, 4/3, 0, 0)$.

#### 1. Primal Feasibility & Slack:
- Constraint 1: $0 + 3(4/3) + 0 - 0 = 4 \le 4$ $\implies$ **TIGHT** (slack $s_1 = 0$).
- Constraint 2: $0 - 2(4/3) + 0 + 0 = -8/3 \le 3$ $\implies$ **STRICT SLACK** ($s_2 = 3 - (-8/3) = 17/3 > 0$).
- $x^* \ge 0$. Thus $x^*$ is primal-feasible.

#### 2. Dual Formulation & Complementary Slackness Equations:
Dual variables $y_1, y_2 \ge 0$:
$$\min 4 y_1 + 3 y_2 \quad \text{s.t.} \quad y_1 + 2 y_2 \ge 7, \; 3 y_1 - 2 y_2 \ge 6, \; 5 y_1 + 3 y_2 \ge 5, \; -2 y_1 + 8 y_2 \ge -2$$

By Complementary Slackness:
- Primal slack $s_2 > 0 \implies \mathbf{y_2^* = 0}$.
- Primal variable $x_2^* = 4/3 > 0 \implies$ Dual constraint 2 must be tight:
  $$3 y_1^* - 2 y_2^* = 6$$

#### 3. Solving for $y^*$:
Substituting $y_2^* = 0$ into $3 y_1^* - 0 = 6 \implies \mathbf{y_1^* = 2}$.  
Candidate dual vector: $y^* = (2, 0)$.

Check all dual constraints for $y^* = (2, 0)$:
1. $1(2) + 2(0) = 2 \not\ge 7$ **VIOLATION!** ($2 < 7$).

#### 4. Conclusion:
$y^*$ is dual-infeasible because it violates the first dual constraint. By the Karush-Kuhn-Tucker / Complementary Slackness Theorem, there exists no dual-feasible vector $y^*$ satisfying complementary slackness with $x^*$. Therefore, **$x^*$ is NOT an optimal solution**.

```python
from fractions import Fraction

def verify_complementary_slackness() -> None:
    x = [Fraction(0), Fraction(4, 3), Fraction(0), Fraction(0)]
    # Check primal feasibility
    c1 = x[0] + 3 * x[1] + 5 * x[2] - 2 * x[3]
    c2 = 2 * x[0] - 2 * x[1] + 3 * x[2] + 8 * x[3]
    assert c1 == 4 and c2 < 3
    # CS forces y2 = 0 and 3*y1 - 2*y2 = 6 -> y1 = 2
    y = [Fraction(2), Fraction(0)]
    assert 3 * y[0] - 2 * y[1] == 6
    # Dual constraint 1: y1 + 2*y2 >= 7 fails!
    assert y[0] + 2 * y[1] < 7

if __name__ == "__main__":
    verify_complementary_slackness()
```

---

### Solution 6: Stigler's 1945 Diet Problem and Shadow Prices

#### 1. Primal Formulation:
Let $x_j \ge 0$ denote the number of units of food $j \in \{1, \dots, n\}$ consumed per day.
$$\begin{aligned}
\text{Minimize} \quad & \sum_{j=1}^n c_j x_j \\
\text{Subject to} \quad & \sum_{j=1}^n a_{ij} x_j \ge N_i \quad \forall i \in \{1, \dots, m\} \\
& x_j \ge 0 \quad \forall j \in \{1, \dots, n\}
\end{aligned}$$

#### 2. Dual Formulation:
Assign dual variable $y_i \ge 0$ to nutritional requirement $i$:
$$\begin{aligned}
\text{Maximize} \quad & \sum_{i=1}^m N_i y_i \\
\text{Subject to} \quad & \sum_{i=1}^m a_{ij} y_i \le c_j \quad \forall j \in \{1, \dots, n\} \\
& y_i \ge 0 \quad \forall i \in \{1, \dots, m\}
\end{aligned}$$

#### 3. Economic Interpretation (Shadow Prices):
- Suppose a pharmaceutical company manufactures synthetic nutrient pills, charging unit price $y_i$ for nutrient $i$.
- If a customer buys synthetic pills to satisfy their entire daily requirement $N$, their total expenditure is $\sum_{i=1}^m N_i y_i$ (the dual objective).
- The pharmaceutical company wants to maximize revenue, but must ensure that for every food $j$, buying the equivalent bundle of synthetic nutrients does not exceed the cost of the actual food $j$: $\sum_{i=1}^m a_{ij} y_i \le c_j$ (the dual constraints). If this were violated, customers would simply eat food $j$ instead of buying pills.
- By Strong Duality, the maximum synthetic pill revenue equals the minimum cost of a natural diet: $y_i^*$ represents the exact **marginal value (shadow price)** of nutrient $i$.

---

### Solution 7: Multi-Period Production Planning with Inventory Dynamics

#### 1. Linear Program Formulation:
Decision variables for each period $t \in \{1, \dots, T\}$:
- $x_t \ge 0$: Regular production quantity in period $t$.
- $y_t \ge 0$: Overtime production quantity in period $t$.
- $I_t \ge 0$: Inventory held at the end of period $t$.

Objective:
$$\text{Minimize} \quad \sum_{t=1}^T \left( c_t x_t + o_t y_t + h_t I_t \right)$$

Subject to:
$$\begin{aligned}
I_t - I_{t-1} - x_t - y_t &= -d_t \quad \forall t \in \{1, \dots, T\} \quad (\text{with } I_0 = 0) \\
x_t &\le C_t \quad \forall t \in \{1, \dots, T\} \\
y_t &\le O_t \quad \forall t \in \{1, \dots, T\} \\
I_t &\le W \quad \forall t \in \{1, \dots, T\} \\
x_t, y_t, I_t &\ge 0 \quad \forall t \in \{1, \dots, T\}
\end{aligned}$$

#### 2. Conservation of Flow Proof:
The inventory balance constraint can be rearranged as:
$$\text{Inflow} - \text{Outflow} = (I_{t-1} + x_t + y_t) - (I_t + d_t) = 0$$
This is precisely Kirchhoff's Current Law / flow conservation at node $t$ in a directed network where:
- Inflow consists of inventory from period $t-1$ plus production in period $t$.
- Outflow consists of customer demand $d_t$ (sink) plus inventory $I_t$ carried forward to node $t+1$.  
The constraint matrix formed by these balance equations is an incidence matrix, preserving network structure.

---

## Level 4 — Rigorous Mathematical Proofs, Hardness, & Structural Invariants

### Solution 8: Phase 1 Simplex Execution on Infeasible and Non-Trivial LPs ($b_i < 0$)

Given LP:
$$\max 2 x_1 + 3 x_2 \quad \text{s.t.} \quad x_1 + x_2 \ge 4, \; x_1 + 2 x_2 \le 8, \; x_1, x_2 \ge 0$$

#### 1. Origin Infeasibility:
At $(x_1, x_2) = (0, 0)$, $0 + 0 = 0 < 4$, violating constraint 1. Standard slack variables yield $s_1 = -4$, which violates non-negativity $s_1 \ge 0$.

#### 2. Phase 1 Formulation:
Introduce surplus variable $s_1 \ge 0$ and artificial variable $a_1 \ge 0$ for constraint 1, and slack $s_2 \ge 0$ for constraint 2:
$$x_1 + x_2 - s_1 + a_1 = 4 \implies a_1 = 4 - x_1 - x_2 + s_1$$
$$x_1 + 2 x_2 + s_2 = 8$$
Phase 1 Objective: $\text{Minimize } w = a_1 \iff \text{Maximize } -a_1 = -4 + x_1 + x_2 - s_1$.

Initial Phase 1 Tableau (Basis: $a_1, s_2$):
$$\begin{array}{c|ccccc|c}
\text{Basis} & x_1 & x_2 & s_1 & a_1 & s_2 & \text{RHS} \\
\hline
a_1 & 1 & 1 & -1 & 1 & 0 & 4 \\
s_2 & 1 & 2 & 0 & 0 & 1 & 8 \\
\hline
-w & -1 & -1 & 1 & 0 & 0 & -4
\end{array}$$

#### 3. Execution & Transition to Phase 2:
- Entering: $x_2$ (or $x_1$). Ratio test: for $x_2$, $4/1 = 4$ ($a_1$), $8/2 = 4$ ($s_2$). Pivot on row $a_1$:
  Row 1: $[1, 1, -1, 1, 0 \mid 4]$.
  Row 2 $\gets$ Row 2 - $2 \times$ Row 1: $[-1, 0, 2, -2, 1 \mid 0]$.
  Row $-w \gets$ Row $-w + 1 \times$ Row 1: $[0, 0, 0, 1, 0 \mid 0]$.
- Optimal Phase 1 objective: $w^* = 0$. Since $a_1$ has left the basis and $w^* = 0$, the LP is feasible!
- Phase 2 starts with BFS $(x_1 = 0, x_2 = 4, s_1 = 0, s_2 = 0)$.
  Original objective: $z = 2 x_1 + 3 x_2 = 2 x_1 + 3(4 - x_1 + s_1) = 12 - x_1 + 3 s_1$.
  Pivoting on $s_1$ gives the optimal solution at vertex $(0, 4)$ or $(8, 0)$ with $z^* = 16$.

#### 4. General Infeasibility Condition:
If Phase 1 terminates with an optimal objective $w^* > 0$, the artificial variables cannot all be driven to zero. This mathematically certifies that the original system of constraints possesses **no feasible solution** ($P = \emptyset$).

---

### Solution 9: Beale's Degenerate Cycling Example & Bland's Anti-Cycling Rule Trace

Given Beale's LP:
$$\max 10 x_1 - 57 x_2 - 9 x_3 - 24 x_4 \quad \text{s.t.}$$
Row 1: $0.5 x_1 - 5.5 x_2 - 2.5 x_3 + 9 x_4 + s_1 = 0$  
Row 2: $0.5 x_1 - 1.5 x_2 - 0.5 x_3 + x_4 + s_2 = 0$  
Row 3: $x_1 + s_3 = 1$

#### 1. Degeneracy of the Initial BFS:
Basic variables: $s_1 = 0, s_2 = 0, s_3 = 1$.  
Because two basic variables equal zero ($s_1 = 0, s_2 = 0$), the basic solution is **degenerate**: multiple distinct bases correspond to the exact same geometric vertex (the origin in $\mathbb{R}^4$).

#### 2. Dantzig's Rule Cycling (6-Tableau Loop):
Under Dantzig's pivot rule (choose entering variable with largest positive reduced cost):
1. **Basis 1 $\{s_1, s_2, s_3\}$**: $x_1$ enters (coeff 10). Ratios: $0/0.5 = 0, 0/0.5 = 0$. Arbitrary tie-breaker picks $s_1$ to leave. New basis: $\{x_1, s_2, s_3\}$. Objective $z = 0$.
2. **Basis 2 $\{x_1, s_2, s_3\}$**: $x_2$ enters (reduced cost $+53$). Ratios tie at 0; $s_2$ leaves. New basis: $\{x_1, x_2, s_3\}$. $z = 0$.
3. **Basis 3 $\{x_1, x_2, s_3\}$**: $x_3$ enters. Ratio test forces $x_1$ to leave. New basis: $\{x_3, x_2, s_3\}$. $z = 0$.
4. **Basis 4 $\{x_3, x_2, s_3\}$**: $x_4$ enters. $x_2$ leaves. New basis: $\{x_3, x_4, s_3\}$. $z = 0$.
5. **Basis 5 $\{x_3, x_4, s_3\}$**: $s_1$ enters. $x_3$ leaves. New basis: $\{s_1, x_4, s_3\}$. $z = 0$.
6. **Basis 6 $\{s_1, x_4, s_3\}$**: $s_2$ enters. $x_4$ leaves. New basis: $\{s_1, s_2, s_3\}$. $z = 0$.  
The tableau has returned exactly to **Basis 1** after 6 zero-progress pivots! Dantzig's Simplex rule cycles infinitely.

#### 3. Bland's Smallest-Index Rule:
- *Entering Rule*: Choose non-basic variable $j$ with positive reduced cost having the **smallest index**.
- *Leaving Rule*: In case of ratio ties, choose the basic variable with the **smallest index**.
- Trace: At Basis 1, candidates are $x_1$ (index 1). Smallest index is $x_1$. Tie between $s_1$ (index 5) and $s_2$ (index 6). Smallest is $s_1$, so $s_1$ leaves.
- Bland's rule guarantees that a variable that has entered cannot leave until all higher-index variables cycle out, creating a strict well-founded ordering. The cycle is broken, leading to finite termination at $z^* = 1$ with $x^* = (1, 0, 1, 0)$.

---

### Solution 10: Chebyshev Center of a Polyhedron

#### 1. Inscribed Ball Condition:
A Euclidean ball of radius $r \ge 0$ centered at $x_c$ is:
$$\mathcal{B}(x_c, r) = \{x \in \mathbb{R}^n \mid x = x_c + r u, \; \|u\|_2 \le 1\}$$
For $\mathcal{B}(x_c, r) \subseteq \mathcal{P}$, every point in the ball must satisfy constraint $i$:
$$\sup_{\|u\|_2 \le 1} a_i^T (x_c + r u) \le b_i$$
Expanding the inner product:
$$\sup_{\|u\|_2 \le 1} \left( a_i^T x_c + r a_i^T u \right) = a_i^T x_c + r \sup_{\|u\|_2 \le 1} (a_i^T u)$$
By the Cauchy-Schwarz inequality, $\sup_{\|u\|_2 \le 1} (a_i^T u) = \|a_i\|_2$, achieved when $u = \frac{a_i}{\|a_i\|_2}$.  
Therefore, the ball is contained in $\mathcal{P}$ if and only if:
$$a_i^T x_c + r \|a_i\|_2 \le b_i \quad \forall i \in \{1, \dots, m\}$$

#### 2. Linear Program Formulation:
Notice that $\|a_i\|_2$ is a **known constant scalar** computed beforehand from the problem input:
$$\begin{aligned}
\text{Maximize} \quad & r \\
\text{Subject to} \quad & a_i^T x_c + r \|a_i\|_2 \le b_i \quad \forall i \in \{1, \dots, m\} \\
& r \ge 0
\end{aligned}$$
This is a standard Linear Program with $n+1$ variables $(x_c \in \mathbb{R}^n, r \in \mathbb{R})$ and $m$ linear inequality constraints.

---

### Solution 11: Max-Flow Min-Cut Theorem via Strong LP Duality

#### 1. Primal Max-Flow LP:
Let $G = (V, E)$ with source $s$, sink $t$, capacities $u_e \ge 0$.  
Add a feedback edge $(t, s)$ with capacity $\infty$ carrying flow $F$:
$$\begin{aligned}
\text{Maximize} \quad & F \\
\text{Subject to} \quad & \sum_{w: (v, w) \in E} f_{vw} - \sum_{u: (u, v) \in E} f_{uv} = \begin{cases} F & \text{if } v = s \\ -F & \text{if } v = t \\ 0 & \text{otherwise} \end{cases} \quad (\to p_v) \\
& 0 \le f_e \le u_e \quad \forall e \in E \quad (\to d_e \ge 0)
\end{aligned}$$

#### 2. Dual Formulation:
Assign dual potential $p_v$ to each node $v$, and $d_e \ge 0$ to each edge capacity $u_e$:
$$\begin{aligned}
\text{Minimize} \quad & \sum_{e = (u, v) \in E} u_e d_e \\
\text{Subject to} \quad & d_{uv} + p_u - p_v \ge 0 \quad \forall (u, v) \in E \\
& p_s - p_t \ge 1 \\
& d_e \ge 0 \quad \forall e \in E
\end{aligned}$$
By setting arbitrary reference potential $p_t = 0$, the constraint forces $p_s \ge 1$.

#### 3. Integrality of Dual Extreme Points:
The constraint matrix of the dual LP is the transpose of a network flow conservation matrix, which is **Totally Unimodular (TUM)**.  
Therefore, every extreme point solution $(p^*, d^*)$ of the dual LP is integer:
$$p_v^* \in \{0, 1\} \quad \forall v \in V, \quad d_e^* \in \{0, 1\} \quad \forall e \in E$$

#### 4. Derivation of Min-Cut:
Define cut $(S, T)$ where $S = \{v \in V \mid p_v^* = 1\}$ and $T = \{v \in V \mid p_v^* = 0\}$.  
Since $p_s^* = 1$ and $p_t^* = 0$, this is a valid $s$-$t$ cut.  
Dual constraint $d_{uv} \ge p_u - p_v$ forces:
- If $u \in S$ and $v \in T$, then $p_u - p_v = 1 - 0 = 1 \implies d_{uv} \ge 1 \implies d_{uv}^* = 1$.
- Otherwise, $p_u - p_v \le 0 \implies d_{uv}^* = 0$ minimizes the objective.

The optimal dual objective value is:
$$\sum_{e \in E} u_e d_e^* = \sum_{e \in \delta^+(S)} u_e = C(S, T) = \text{Capacity of Cut } (S, T)$$
By Strong LP Duality, $F^* = \min_{(S, T)} C(S, T)$, proving the **Max-Flow Min-Cut Theorem**. $\blacksquare$

---

### Solution 12: Shortest Paths LP Duality and Bellman-Ford Node Potentials

#### 1. Primal LP (Unit $s$-$t$ Flow):
$$\begin{aligned}
\text{Minimize} \quad & \sum_{(u, v) \in E} w_{uv} f_{uv} \\
\text{Subject to} \quad & \sum_{v} f_{uv} - \sum_{v} f_{vu} = \begin{cases} 1 & \text{if } u = s \\ -1 & \text{if } u = t \\ 0 & \text{otherwise} \end{cases} \quad (\to d_u) \\
& f_{uv} \ge 0 \quad \forall (u, v) \in E
\end{aligned}$$

#### 2. Dual LP:
Assign dual potential $d_u$ to each node conservation constraint:
$$\begin{aligned}
\text{Maximize} \quad & d_t - d_s \\
\text{Subject to} \quad & d_v - d_u \le w_{uv} \quad \forall (u, v) \in E
\end{aligned}$$
Fixing gauge $d_s = 0$, the objective maximizes $d_t$.

#### 3. Triangle Inequality Interpretation:
The dual constraint $d_v \le d_u + w_{uv}$ is precisely the **triangle inequality** for shortest paths: the distance to $v$ cannot exceed the distance to $u$ plus the direct edge length $(u, v)$.

#### 4. Bellman-Ford as Dual Relaxation:
If an edge $(u, v)$ violates the dual constraint ($d_v > d_u + w_{uv}$), the system is dual-infeasible.
The Bellman-Ford relaxation step:
$$d_v \gets \min(d_v, d_u + w_{uv})$$
directly updates the dual vector to restore dual feasibility for edge $(u, v)$. Bellman-Ford is fundamentally a dual coordinate descent algorithm that enforces all dual constraints until reaching the optimal feasible potential vector $d^*$.

---

## Level 5 — Research Frontier Challenge / State-of-the-Art / Open Barriers

### Solution 13: Total Unimodularity (TUM) of Bipartite Incidence Matrices (Hoffman-Kruskal Theorem)

#### 1. Definition of Total Unimodularity:
A matrix $A \in \mathbb{R}^{m \times n}$ is **Totally Unimodular (TUM)** if every square submatrix $B$ of $A$ has $\det(B) \in \{0, 1, -1\}$.

#### 2. Proof by Induction on Submatrix Size $k$:
Let $A$ be the vertex-edge incidence matrix of an undirected bipartite graph $G = (L \cup R, E)$. Every column $e = (u, v)$ has exactly two non-zero entries: $+1$ at row $u \in L$ and $+1$ at row $v \in R$.  
Let $B$ be an arbitrary $k \times k$ submatrix of $A$. We prove $\det(B) \in \{0, 1, -1\}$ by induction on $k$:

- **Base Case ($k=1$)**: Each $1 \times 1$ submatrix is a single entry of $A$, which is either $0$ or $1$. $\det(B) \in \{0, 1\} \subset \{0, \pm 1\}$.
- **Inductive Step**: Assume true for all $(k-1) \times (k-1)$ submatrices. Consider column $j$ of $B$:
  - **Case 1: Column $j$ contains all zeros**. Then $\det(B) = 0$.
  - **Case 2: Column $j$ contains exactly one 1** (at row $i$). Expand $\det(B)$ along column $j$:
    $$\det(B) = (-1)^{i+j} \cdot 1 \cdot \det(B_{ij})$$
    where $B_{ij}$ is a $(k-1) \times (k-1)$ submatrix. By the induction hypothesis, $\det(B_{ij}) \in \{0, \pm 1\}$, so $\det(B) \in \{0, \pm 1\}$.
  - **Case 3: Every column of $B$ contains exactly two 1s**.  
    By the bipartite property, one 1 must lie in a row corresponding to $L$ and the other in a row corresponding to $R$.  
    Partition the row indices of $B$ into $I_L = \{i \mid \text{row } i \in L\}$ and $I_R = \{i \mid \text{row } i \in R\}$.  
    Summing the rows in $I_L$: $\sum_{i \in I_L} \text{row}_i = [1, 1, \dots, 1]$.  
    Summing the rows in $I_R$: $\sum_{i \in I_R} \text{row}_i = [1, 1, \dots, 1]$.  
    Subtracting the two sums yields: $\sum_{i \in I_L} \text{row}_i - \sum_{i \in I_R} \text{row}_i = \mathbf{0}$.  
    Thus the rows of $B$ are linearly dependent, which implies $\det(B) = 0$.

In all cases, $\det(B) \in \{0, 1, -1\}$. By induction, $A$ is Totally Unimodular. $\blacksquare$

#### 3. Hoffman-Kruskal Implication:
*Hoffman-Kruskal Theorem*: If $A$ is TUM and $b$ is integer, then every vertex of the polyhedron $\mathcal{P} = \{x \ge 0 \mid Ax \le b\}$ has integer coordinates.  
For bipartite graphs, this guarantees that LP relaxations for Bipartite Matching and Vertex Cover solve the discrete combinatorial problems **without any integrality gap**.

---

### Solution 14: Complete Proof of Farkas' Lemma via the Strict Separating Hyperplane Theorem

#### 1. Statement:
Let $A \in \mathbb{R}^{m \times n}$ and $b \in \mathbb{R}^m$. Exactly one of the following holds:
1. $\exists x \ge 0$ such that $A x = b$.
2. $\exists y \in \mathbb{R}^m$ such that $A^T y \ge 0$ and $b^T y < 0$.

#### 2. Mutual Exclusivity:
Suppose both held simultaneously. Then:
$$0 > b^T y = (A x)^T y = x^T (A^T y)$$
Since $x \ge 0$ and $A^T y \ge 0$, the inner product $x^T (A^T y) = \sum_{j=1}^n x_j (A^T y)_j \ge 0$.  
This yields $0 > x^T (A^T y) \ge 0$, a contradiction! Both cannot hold.

#### 3. Separating Hyperplane Construction:
Suppose Statement 1 is false: there is no $x \ge 0$ with $A x = b$.  
Define the set $\mathcal{K} = \{A x \mid x \ge 0\} \subset \mathbb{R}^m$.
- $\mathcal{K}$ is a finitely generated convex cone (linear combination of columns $A_{:, j}$ with non-negative weights).
- By Weyl-Minkowski theorem, $\mathcal{K}$ is a **closed, convex set**.
- Since Statement 1 is false, the vector $b \notin \mathcal{K}$.

By the **Strict Separating Hyperplane Theorem**, there exists a hyperplane with normal $y \in \mathbb{R}^m$ and scalar $\alpha \in \mathbb{R}$ separating the point $b$ from the closed convex set $\mathcal{K}$:
$$b^T y < \alpha \quad \text{and} \quad z^T y \ge \alpha \quad \forall z \in \mathcal{K}$$
- Since $\mathbf{0} \in \mathcal{K}$ (setting $x = \mathbf{0}$), we have $\mathbf{0}^T y = 0 \ge \alpha \implies \alpha \le 0$. Since $b^T y < \alpha$, this implies $\mathbf{b^T y < 0}$.
- For any $x \ge 0$ and any scalar $\lambda > 0$, $\lambda A x \in \mathcal{K}$. Therefore:
  $$\lambda (A x)^T y \ge \alpha \implies x^T (A^T y) \ge \frac{\alpha}{\lambda}$$
  Taking the limit as $\lambda \to \infty$, the right side goes to 0: $x^T (A^T y) \ge 0$ for all $x \ge 0$.
- Choosing $x = e_j$ (standard basis vector) yields $(A^T y)_j \ge 0$ for all $j \in \{1, \dots, n\}$, which means $\mathbf{A^T y \ge 0}$.

Thus vector $y$ satisfies Statement 2. Exactly one statement holds. $\blacksquare$

---

### Solution 15: The Klee-Minty Cube: Proof of Exponential $\Theta(2^n)$ Pivots for Dantzig's Simplex Rule

#### 1. Polytope Geometry:
The Klee-Minty polyhedron $\mathcal{P} \subset \mathbb{R}^n$ is defined by:
$$\epsilon \le x_1 \le 1$$
$$\epsilon x_{i-1} \le x_i \le 1 - \epsilon x_{i-1} \quad (i = 2, \dots, n)$$
for small $\epsilon \in (0, 1/2)$.  
This polyhedron is combinatorially isomorphic to an $n$-dimensional hypercube $[0, 1]^n$, possessing exactly $2^n$ vertices and $2n$ facet facets.

#### 2. Gray Code Hamiltonian Path:
The perturbation factors $\epsilon$ slightly tilt each face so that no two vertices share the same value of $x_n$.  
The vertices can be ordered into a sequence $v_0, v_1, v_2, \dots, v_{2^n - 1}$ such that:
1. Every adjacent pair $(v_k, v_{k+1})$ is connected by an edge of the polyhedron.
2. The objective function strictly increases along this edge: $x_n(v_{k+1}) > x_n(v_k)$ for all $k$.  
This sequence of edges traces a **Hamiltonian path** across all $2^n$ vertices of the hypercube, corresponding to an $n$-bit binary reflected Gray code.

#### 3. Dantzig Rule Behavior & Smoothed Analysis:
- *Dantzig's Rule*: At each vertex, Dantzig's Simplex rule selects the edge with the largest positive reduced cost (the steepest local edge). By construction of the Klee-Minty cube, the steepest outgoing edge from $v_k$ always points directly to $v_{k+1}$ along the Gray code path!
- Consequently, starting at vertex $v_0 = (\epsilon, \epsilon^2, \dots)$, Dantzig's Simplex visits **every single vertex** before reaching the global optimum at $v_{2^n - 1}$, performing exactly $2^n - 1$ pivot steps.
- *Spielman–Teng Smoothed Analysis (2004)*: Why does this exponential catastrophe not occur in practice? Spielman and Teng proved that the Klee-Minty construction is extremely fragile: adding even slight Gaussian noise $\sigma$ to constraint coefficients $(A, b)$ disrupts the delicate adversarial tilts that line up the Gray code path. Under perturbations of magnitude $\sigma$, the expected number of pivots drops to $\text{poly}(n, m, \sigma^{-1})$, explaining why the Simplex algorithm runs in polynomial time on practical engineering instances. $\blacksquare$
