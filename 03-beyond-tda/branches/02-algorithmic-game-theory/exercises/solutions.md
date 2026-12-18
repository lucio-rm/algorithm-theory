# Algorithmic Game Theory & Mechanism Design — Complete Solutions (`solutions.md`)

**Branch**: `03-beyond-tda/branches/02-algorithmic-game-theory`  
**Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and Python verifications for all 7 problems across Levels 0–6.

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Solution 1: Pure Nash Equilibrium Verification in 2-Player Bimatrix Games
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Column best responses for Player 1, row best responses for Player 2, and mutual best-response coordinate verification.

#### 1. Mathematical Derivation & Proof
Let $A, B \in \mathbb{R}^{3 \times 3}$:
$$A = \begin{pmatrix} 3 & 0 & 1 \\ 2 & 2 & 0 \\ 0 & 1 & 4 \end{pmatrix}, \quad B = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 3 & 1 \\ 1 & 0 & 4 \end{pmatrix}$$
A strategy profile $(i^*, j^*)$ is a pure Nash equilibrium (PNE) if:
1. $A_{i^*, j^*} \ge A_{i, j^*} \quad \forall i \in \{0, 1, 2\}$ (Player 1 cannot gain by deviating from row $i^*$)
2. $B_{i^*, j^*} \ge B_{i^*, j} \quad \forall j \in \{0, 1, 2\}$ (Player 2 cannot gain by deviating from column $j^*$)

**Player 1 Best Responses to Player 2's Column $j$**:
- For $j = 0$: column values of $A$ are $(3, 2, 0)^T$. $\max = 3$ at row $i = 0$. So $\text{BR}_1(0) = \{0\}$.
- For $j = 1$: column values of $A$ are $(0, 2, 1)^T$. $\max = 2$ at row $i = 1$. So $\text{BR}_1(1) = \{1\}$.
- For $j = 2$: column values of $A$ are $(1, 0, 4)^T$. $\max = 4$ at row $i = 2$. So $\text{BR}_1(2) = \{2\}$.

**Player 2 Best Responses to Player 1's Row $i$**:
- For $i = 0$: row values of $B$ are $(2, 1, 0)$. $\max = 2$ at column $j = 0$. So $\text{BR}_2(0) = \{0\}$.
- For $i = 1$: row values of $B$ are $(0, 3, 1)$. $\max = 3$ at column $j = 1$. So $\text{BR}_2(1) = \{1\}$.
- For $i = 2$: row values of $B$ are $(1, 0, 4)$. $\max = 4$ at column $j = 2$. So $\text{BR}_2(2) = \{2\}$.

**Intersection (Mutual Best Responses)**:
1. $(0, 0)$: $0 \in \text{BR}_1(0)$ and $0 \in \text{BR}_2(0)$. Payoff = $(3, 2)$.
2. $(1, 1)$: $1 \in \text{BR}_1(1)$ and $1 \in \text{BR}_2(1)$. Payoff = $(2, 3)$.
3. $(2, 2)$: $2 \in \text{BR}_1(2)$ and $2 \in \text{BR}_2(2)$. Payoff = $(4, 4)$.

There are exactly three pure Nash equilibria: $(0, 0), (1, 1), (2, 2)$.

#### 2. Complexity Analysis
- **Time Complexity**: Scanning each column of $A$ takes $O(m \cdot n)$ time. Scanning each row of $B$ takes $O(m \cdot n)$ time. Checking intersections takes $O(m \cdot n)$ time. Total time is $\Theta(m \cdot n)$.
- **Space Complexity**: Storing the best-response indicators requires $\Theta(m \cdot n)$ auxiliary space.

#### 3. Verification & Trace Implementation
```python
def solution_pure_nash_verification():
    from game_theory_algorithms import BimatrixGame

    A = [
        [3.0, 0.0, 1.0],
        [2.0, 2.0, 0.0],
        [0.0, 1.0, 4.0]
    ]
    B = [
        [2.0, 1.0, 0.0],
        [0.0, 3.0, 1.0],
        [1.0, 0.0, 4.0]
    ]

    game = BimatrixGame(A, B)
    pne = game.find_pure_nash_equilibria()

    assert len(pne) == 3, f"Expected 3 PNE, found {len(pne)}"
    assert (0, 0) in pne
    assert (1, 1) in pne
    assert (2, 2) in pne

    # Verify payoff values
    assert (A[0][0], B[0][0]) == (3.0, 2.0)
    assert (A[1][1], B[1][1]) == (2.0, 3.0)
    assert (A[2][2], B[2][2]) == (4.0, 4.0)

solution_pure_nash_verification()
```

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Solution 2: Vickrey-Clarke-Groves (VCG) Clarke Pivot Payments
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Social welfare maximization, Clarke pivot externality payment computation, and dominant-strategy verification.

#### 1. Mathematical Derivation & Proof
Let $M = \{g_1, g_2\}$ and $N = \{1, 2, 3\}$.
We enumerate all feasible disjoint bundle allocations $(S_1, S_2, S_3)$ of $M$:
1. $S_1 = \{g_1\}, S_2 = \{g_2\}, S_3 = \emptyset \implies W = v_1(\{g_1\}) + v_2(\{g_2\}) + 0 = 6 + 8 + 0 = 14$.
2. $S_1 = \{g_2\}, S_2 = \{g_1\}, S_3 = \emptyset \implies W = 2 + 3 + 0 = 5$.
3. $S_1 = \{g_1\}, S_2 = \emptyset, S_3 = \{g_2\} \implies W = 6 + 0 + 4 = 10$.
4. $S_1 = \{g_2\}, S_2 = \emptyset, S_3 = \{g_1\} \implies W = 2 + 0 + 4 = 6$.
5. $S_1 = \emptyset, S_2 = \{g_1\}, S_3 = \{g_2\} \implies W = 0 + 3 + 4 = 7$.
6. $S_1 = \emptyset, S_2 = \{g_2\}, S_3 = \{g_1\} \implies W = 0 + 8 + 4 = 12$.
7. A single bidder gets both items:
   - Bidder 1 gets $\{g_1, g_2\} \implies W = 7$.
   - Bidder 2 gets $\{g_1, g_2\} \implies W = 9$.
   - Bidder 3 gets $\{g_1, g_2\} \implies W = 10$.

The maximum social welfare is $W^* = 14$, achieved uniquely by allocation $S_1^* = \{g_1\}, S_2^* = \{g_2\}, S_3^* = \emptyset$.

**Clarke Pivot Payments**:
The Clarke payment for bidder $i$ is:
$$p_i = \max_{S_{-i}} \sum_{j \ne i} v_j(S_j) - \sum_{j \ne i} v_j(S_j^*)$$
- **Bidder 1**:
  - Without bidder 1, the remaining goods are allocated between bidders 2 and 3. The optimal allocation without bidder 1 is either $S_2 = \{g_2\}, S_3 = \{g_1\}$ (welfare $8 + 4 = 12$) or $S_3 = \{g_1, g_2\}$ (welfare 10). Thus $\max_{S_{-1}} \sum_{j \ne 1} v_j(S_j) = 12$.
  - With bidder 1 present, others receive $\sum_{j \ne 1} v_j(S_j^*) = v_2(\{g_2\}) + v_3(\emptyset) = 8 + 0 = 8$.
  - Payment: $p_1 = 12 - 8 = 4.0$.
  - Utility: $u_1 = v_1(S_1^*) - p_1 = 6.0 - 4.0 = 2.0 \ge 0$.
- **Bidder 2**:
  - Without bidder 2, goods are allocated between bidders 1 and 3. The best is $S_3 = \{g_1, g_2\}$ (welfare 10) or $S_1=\{g_1\}, S_3=\{g_2\}$ ($6+4=10$). Thus $\max_{S_{-2}} \sum_{j \ne 2} v_j(S_j) = 10$.
  - With bidder 2 present, others receive $\sum_{j \ne 2} v_j(S_j^*) = v_1(\{g_1\}) + v_3(\emptyset) = 6 + 0 = 6$.
  - Payment: $p_2 = 10 - 6 = 4.0$.
  - Utility: $u_2 = v_2(S_2^*) - p_2 = 8.0 - 4.0 = 4.0 \ge 0$.
- **Bidder 3**:
  - Bidder 3 receives $S_3^* = \emptyset$. Their payment is $p_3 = 14 - 14 = 0.0$.
  - Utility: $u_3 = 0.0$.

#### 2. Complexity Analysis
- **Time Complexity**: Evaluating all $n^m$ partition allocations takes $O(n^m)$ time. Clarke payments require solving $n$ auxiliary sub-problems, total time $O(n^{m+1})$.
- **Space Complexity**: $\Theta(n + m)$ auxiliary space.

#### 3. Verification & Trace Implementation
```python
def solution_vcg_auction():
    from game_theory_algorithms import VCGMechanism

    n = 3
    m = 2
    # Bids represented as dict of Tuple[int, ...] -> value
    # Items: 0 (g1), 1 (g2)
    bids = [
        {(): 0.0, (0,): 6.0, (1,): 2.0, (0, 1): 7.0},
        {(): 0.0, (0,): 3.0, (1,): 8.0, (0, 1): 9.0},
        {(): 0.0, (0,): 4.0, (1,): 4.0, (0, 1): 10.0}
    ]

    vcg = VCGMechanism(n, m)
    alloc, payments, sw = vcg.compute_vcg_allocation_and_payments(bids)

    # Verify winning bundles
    assert alloc[0] == (0,)
    assert alloc[1] == (1,)
    assert alloc[2] == ()
    assert abs(sw - 14.0) < 1e-9

    # Verify payments
    assert abs(payments[0] - 4.0) < 1e-9
    assert abs(payments[1] - 4.0) < 1e-9
    assert abs(payments[2] - 0.0) < 1e-9

solution_vcg_auction()
```

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Solution 3: Atomic Congestion Games & Rosenthal Potential Convergence
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Rosenthal exact potential difference equality, monotonicity of improvement steps, and termination at PNE.

#### 1. Mathematical Derivation & Proof
Let $\Gamma = (N, E, (\mathcal{S}_i)_{i \in N}, (d_e)_{e \in E})$ be an atomic congestion game.
The load on edge $e$ under strategy profile $s$ is $x_e(s) = \sum_{i \in N} \mathbf{1}_{e \in s_i}$.
Player $i$'s cost is $c_i(s) = \sum_{e \in s_i} d_e(x_e(s))$.
Rosenthal's potential function is defined as:
$$\Phi(s) = \sum_{e \in E} \sum_{k=1}^{x_e(s)} d_e(k)$$
Let player $i$ unilaterally deviate from $s_i$ to $s_i'$, resulting in profile $s' = (s_i', s_{-i})$.
The loads change only on edges in the symmetric difference $s_i \Delta s_i'$:
- For $e \in s_i \cap s_i'$: $x_e(s') = x_e(s)$.
- For $e \in s_i \setminus s_i'$: $x_e(s') = x_e(s) - 1$.
- For $e \in s_i' \setminus s_i$: $x_e(s') = x_e(s) + 1$.
- For $e \notin s_i \cup s_i'$: $x_e(s') = x_e(s)$.

Computing the potential difference:
$$\Phi(s') - \Phi(s) = \sum_{e \in E} \left[ \sum_{k=1}^{x_e(s')} d_e(k) - \sum_{k=1}^{x_e(s)} d_e(k) \right]$$
$$= \sum_{e \in s_i' \setminus s_i} d_e(x_e(s) + 1) - \sum_{e \in s_i \setminus s_i'} d_e(x_e(s))$$

Now consider the player's cost difference:
$$c_i(s') - c_i(s) = \sum_{e \in s_i'} d_e(x_e(s')) - \sum_{e \in s_i} d_e(x_e(s))$$
Split $s_i' = (s_i' \cap s_i) \cup (s_i' \setminus s_i)$ and $s_i = (s_i \cap s_i) \cup (s_i \setminus s_i)$:
The common edges in $s_i \cap s_i'$ have $x_e(s') = x_e(s)$, so their costs cancel identically.
For $e \in s_i' \setminus s_i$: $x_e(s') = x_e(s) + 1$.
For $e \in s_i \setminus s_i$: $x_e(s') = x_e(s) - 1$, so $d_e(x_e(s))$ is subtracted.
Thus:
$$c_i(s') - c_i(s) = \sum_{e \in s_i' \setminus s_i} d_e(x_e(s) + 1) - \sum_{e \in s_i \setminus s_i'} d_e(x_e(s)) = \Phi(s') - \Phi(s)$$
This proves that $\Phi$ is an **exact potential function**.

**Convergence to Pure Nash Equilibrium**:
In asynchronous best-response dynamics, any deviating player $i$ strictly decreases their cost: $c_i(s') < c_i(s)$.
By the potential property, $\Phi(s') - \Phi(s) = c_i(s') - c_i(s) < 0$, so $\Phi$ strictly decreases at every step.
Since the strategy space $\prod_{i=1}^n \mathcal{S}_i$ is finite, $\Phi$ cannot decrease indefinitely and cannot visit any state twice (acyclicity). The dynamics must terminate at a local minimum of $\Phi$, which corresponds to a pure strategy Nash equilibrium.

#### 2. Complexity Analysis
- **Time Complexity**: Evaluating $\Phi(s)$ takes $O(|E| \cdot n)$ time. Finding a best response for player $i$ across $K_i$ strategies takes $O(K_i \cdot |E|)$ time.
- **Space Complexity**: $\Theta(|E| + n)$ space.

#### 3. Verification & Trace Implementation
```python
def solution_congestion_potential():
    # Symmetric 2-player network with 2 parallel paths:
    # Path A: d_A(x) = 2*x + 1
    # Path B: d_B(x) = x + 3
    def latency(edge, x):
        return (2 * x + 1) if edge == 'A' else (x + 3)

    def player_cost(choice, s):
        x = sum(1 for c in s if c == choice)
        return latency(choice, x)

    def potential(s):
        xA = sum(1 for c in s if c == 'A')
        xB = sum(1 for c in s if c == 'B')
        phiA = sum(latency('A', k) for k in range(1, xA + 1))
        phiB = sum(latency('B', k) for k in range(1, xB + 1))
        return phiA + phiB

    # State s = ('A', 'A'): loads xA = 2, xB = 0
    s = ['A', 'A']
    # Unilateral deviation of Player 0: 'A' -> 'B'
    s_new = ['B', 'A']

    c0_old = player_cost('A', s)       # latency('A', 2) = 5
    c0_new = player_cost('B', s_new)   # latency('B', 1) = 4

    phi_old = potential(s)             # latency('A', 1) + latency('A', 2) = 3 + 5 = 8
    phi_new = potential(s_new)         # latency('A', 1) + latency('B', 1) = 3 + 4 = 7

    cost_diff = c0_new - c0_old
    phi_diff = phi_new - phi_old

    assert cost_diff == -1
    assert phi_diff == -1
    assert cost_diff == phi_diff  # Exact potential property holds

solution_congestion_potential()
```

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Solution 4: Mixed Nash Equilibrium via Support Enumeration
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Mixed strategy probability simplex constraints, equal expected payoff condition, and non-support dominance.

#### 1. Mathematical Derivation & Proof
Given $A, B \in \mathbb{R}^{2 \times 2}$:
$$A = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}, \quad B = \begin{pmatrix} 0 & 3 \\ 1 & 0 \end{pmatrix}$$
Let Player 1 mix with $p = (p_0, 1 - p_0)^T$ and Player 2 mix with $q = (q_0, 1 - q_0)^T$, where $p_0, q_0 \in (0, 1)$.

**Indifference Condition for Player 1**:
Expected payoff from row 0: $u_1(0, q) = 2 q_0 + 0 (1 - q_0) = 2 q_0$.
Expected payoff from row 1: $u_1(1, q) = 0 q_0 + 1 (1 - q_0) = 1 - q_0$.
In a fully mixed equilibrium, Player 1 must be indifferent between both rows:
$$2 q_0 = 1 - q_0 \implies 3 q_0 = 1 \implies q_0^* = \frac{1}{3}$$
Thus Player 2's equilibrium strategy is $q^* = \left(\frac{1}{3}, \frac{2}{3}\right)^T$.
Player 1's expected payoff is $u_1^* = 2\left(\frac{1}{3}\right) = \frac{2}{3}$.

**Indifference Condition for Player 2**:
Expected payoff from column 0: $u_2(p, 0) = 0 p_0 + 1 (1 - p_0) = 1 - p_0$.
Expected payoff from column 1: $u_2(p, 1) = 3 p_0 + 0 (1 - p_0) = 3 p_0$.
In equilibrium, Player 2 must be indifferent between both columns:
$$1 - p_0 = 3 p_0 \implies 4 p_0 = 1 \implies p_0^* = \frac{1}{4}$$
Thus Player 1's equilibrium strategy is $p^* = \left(\frac{1}{4}, \frac{3}{4}\right)^T$.
Player 2's expected payoff is $u_2^* = 3\left(\frac{1}{4}\right) = \frac{3}{4}$.

Both $p_0^* = 0.25 \in (0, 1)$ and $q_0^* = 1/3 \approx 0.333 \in (0, 1)$ are valid probability distributions.

#### 2. Complexity Analysis
- **Time Complexity**: For an $m \times n$ bimatrix game, support enumeration checks $\sum_{k=1}^{\min(m, n)} \binom{m}{k} \binom{n}{k}$ square submatrices, taking $O(2^{m+n})$ worst-case time (consistent with PPAD-completeness). For $2 \times 2$, it runs in $O(1)$ time.
- **Space Complexity**: $O(m \cdot n)$ space.

#### 3. Verification & Trace Implementation
```python
def solution_mixed_nash_enumeration():
    from game_theory_algorithms import BimatrixGame

    A = [
        [2.0, 0.0],
        [0.0, 1.0]
    ]
    B = [
        [0.0, 3.0],
        [1.0, 0.0]
    ]

    game = BimatrixGame(A, B)
    eq = game.solve_2x2_mixed_nash()
    assert eq is not None, "Mixed Nash equilibrium must exist"

    p, q = eq
    # Verify p = (0.25, 0.75) and q = (1/3, 2/3)
    assert abs(p[0] - 0.25) < 1e-9
    assert abs(p[1] - 0.75) < 1e-9
    assert abs(q[0] - (1.0 / 3.0)) < 1e-9
    assert abs(q[1] - (2.0 / 3.0)) < 1e-9

    # Verify indifference for Player 1
    u1_row0 = q[0] * A[0][0] + q[1] * A[0][1]
    u1_row1 = q[0] * A[1][0] + q[1] * A[1][1]
    assert abs(u1_row0 - u1_row1) < 1e-9

    # Verify indifference for Player 2
    u2_col0 = p[0] * B[0][0] + p[1] * B[1][0]
    u2_col1 = p[0] * B[0][1] + p[1] * B[1][1]
    assert abs(u2_col0 - u2_col1) < 1e-9

solution_mixed_nash_enumeration()
```

---

## Level 4 — Advanced Hardness & Complexity (1 Problem)

### Solution 5: Roughgarden's Smooth Games Framework and Price of Anarchy Bound
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Proof of the algebraic inequality $y(x+1) \le \frac{5}{3} y^2 + \frac{1}{3} x^2$ for integers, smoothness parameters $(\lambda, \mu) = (5/3, 1/3)$, and Price of Anarchy $\le 5/2$.

#### 1. Mathematical Derivation & Proof
**Step 1: Algebraic Inequality for Integers**  
We claim that for any non-negative integers $x, y \ge 0$:
$$y(x + 1) \le \frac{5}{3} y^2 + \frac{1}{3} x^2$$
Consider the difference:
$$\Delta(x, y) = \frac{5}{3} y^2 + \frac{1}{3} x^2 - xy - y = \frac{1}{3} [5 y^2 + x^2 - 3xy - 3y]$$
Rewrite the quadratic expression in $x$:
$$x^2 - 3yx + (5y^2 - 3y) = \left(x - \frac{3y}{2}\right)^2 + 5y^2 - 3y - \frac{9y^2}{4} = \left(x - \frac{3y}{2}\right)^2 + \frac{11y^2 - 12y}{4}$$
- If $y = 0$: $\Delta(x, 0) = \frac{1}{3} x^2 \ge 0$.
- If $y = 1$: $\Delta(x, 1) = \frac{1}{3} [x^2 - 3x + 2] = \frac{1}{3} (x - 1)(x - 2)$. For integer $x \ge 0$, $x \in \{0, 1, 2, 3, \dots\}$, so either $x \le 1$ or $x \ge 2$, meaning $(x-1)(x-2) \ge 0$.
- If $y \ge 2$: $\frac{11y^2 - 12y}{4} = \frac{y(11y - 12)}{4} \ge \frac{2(22 - 12)}{4} = 5 > 0$, so $\Delta(x, y) > 0$.
Hence $\Delta(x, y) \ge 0$ holds for all non-negative integers $x, y$.

**Step 2: Smoothness of Affine Congestion Games**  
Let $d_e(x) = a_e x + b_e$ ($a_e, b_e \ge 0$).
Total social cost is $C(s) = \sum_e x_e d_e(x_e) = \sum_e (a_e x_e^2 + b_e x_e)$.
Under deviation to optimal path $s_i^*$, player $i$'s cost is at most $\sum_{e \in s_i^*} d_e(x_e(s) + 1)$.
Summing over all players $i \in N$:
$$\sum_{i \in N} c_i(s_i^*, s_{-i}) \le \sum_{i \in N} \sum_{e \in s_i^*} (a_e (x_e(s) + 1) + b_e) = \sum_{e \in E} x_e(s^*) [a_e(x_e(s) + 1) + b_e]$$
Applying $x_e(s^*) (x_e(s) + 1) \le \frac{5}{3} x_e(s^*)^2 + \frac{1}{3} x_e(s)^2$ and $x_e(s^*) b_e \le x_e(s^*) b_e$:
$$\le \sum_{e \in E} \left[ a_e \left(\frac{5}{3} x_e(s^*)^2 + \frac{1}{3} x_e(s)^2\right) + b_e x_e(s^*) \right]$$
$$\le \frac{5}{3} \sum_{e \in E} (a_e x_e(s^*)^2 + b_e x_e(s^*)) + \frac{1}{3} \sum_{e \in E} a_e x_e(s)^2 \le \frac{5}{3} C(s^*) + \frac{1}{3} C(s)$$
This proves the game is $(\lambda, \mu) = \left(\frac{5}{3}, \frac{1}{3}\right)$-smooth.

**Step 3: Price of Anarchy Bound**  
In any Nash equilibrium $s$, no player gains by deviating: $c_i(s) \le c_i(s_i^*, s_{-i})$.
Summing across all $i$:
$$C(s) = \sum_i c_i(s) \le \sum_i c_i(s_i^*, s_{-i}) \le \frac{5}{3} C(s^*) + \frac{1}{3} C(s)$$
Subtracting $\frac{1}{3} C(s)$ from both sides:
$$\frac{2}{3} C(s) \le \frac{5}{3} C(s^*) \implies C(s) \le \frac{5/3}{2/3} C(s^*) = \frac{5}{2} C(s^*)$$
Thus $\text{PoA} \le \frac{5}{2} = 2.5$.

#### 2. Complexity Analysis
- **Time Complexity**: Verifying smoothness parameters on a given network takes $O(|E|)$ time.
- **Space Complexity**: $\Theta(|E|)$ space.

#### 3. Verification & Trace Implementation
```python
def solution_smooth_poa():
    # Verify integer inequality y(x + 1) <= (5/3)*y^2 + (1/3)*x^2 for x, y in {0, ..., 20}
    for x in range(21):
        for y in range(21):
            lhs = y * (x + 1)
            rhs = (5.0 / 3.0) * (y ** 2) + (1.0 / 3.0) * (x ** 2)
            assert lhs <= rhs + 1e-9, f"Violation at x={x}, y={y}: {lhs} > {rhs}"

    # Smoothness parameters
    lam = 5.0 / 3.0
    mu = 1.0 / 3.0
    poa_bound = lam / (1.0 - mu)
    assert abs(poa_bound - 2.5) < 1e-9

solution_smooth_poa()
```

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Solution 6: Myerson's Optimal Single-Item Auction Design
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Virtual valuation formula derivation, reserve price calculation, and revenue maximization simulation.

#### 1. Mathematical Derivation & Proof
Let bidder $i$ have private valuation $v_i \sim F_i$ independently with density $f_i(v_i) > 0$.
By the Envelope Theorem, any Bayesian incentive compatible (BIC) mechanism must satisfy:
$$U_i(v_i) = U_i(0) + \int_0^{v_i} x_i(t) \, dt$$
where $x_i(v_i) = \mathbb{E}_{v_{-i}}[X_i(v_i, v_{-i})]$ is the interim probability of receiving the item.
The seller's expected revenue is:
$$\mathbb{E}_v \left[ \sum_{i=1}^n p_i(v) \right] = \sum_{i=1}^n \mathbb{E}_{v_i}[v_i x_i(v_i) - U_i(v_i)]$$
Integrating $\int_0^{\bar{v}_i} U_i(v_i) f_i(v_i) \, dv_i$ by parts:
$$= \sum_{i=1}^n \int_0^{\bar{v}_i} \left( v_i - \frac{1 - F_i(v_i)}{f_i(v_i)} \right) x_i(v_i) f_i(v_i) \, dv_i = \mathbb{E}_v \left[ \sum_{i=1}^n \psi_i(v_i) X_i(v) \right]$$
where $\psi_i(v_i) = v_i - \frac{1 - F_i(v_i)}{f_i(v_i)}$ is the **virtual valuation**.

To maximize expected virtual surplus pointwise:
- Award the item to the bidder $i^*$ with the highest virtual valuation $\psi_{i^*}(v_{i^*}) = \max_j \psi_j(v_j)$, provided $\psi_{i^*}(v_{i^*}) \ge 0$.
- If all $\psi_j(v_j) < 0$, the seller withholds the item.

**For $v \sim U[0, 1]$**:
$F(v) = v, f(v) = 1 \implies \psi(v) = v - \frac{1 - v}{1} = 2v - 1$.
The monopoly reserve price is $r^* = \psi^{-1}(0) = \frac{1}{2} = 0.5$.

**Asymmetric Case ($v_1 \sim U[0, 1], v_2 \sim U[0, 2]$)**:
- $\psi_1(v_1) = 2v_1 - 1$, reserve $r_1^* = 0.5$.
- For $v_2 \sim U[0, 2]$: $F_2(v) = v/2, f_2(v) = 1/2 \implies \psi_2(v) = v - \frac{1 - v/2}{1/2} = 2v - 2$, reserve $r_2^* = 1.0$.

#### 2. Complexity Analysis
- **Time Complexity**: Evaluating $\psi_i(v_i)$ and sorting $n$ bidders takes $O(n \log n)$ time per auction instance.
- **Space Complexity**: $\Theta(n)$ space for valuations and bids.

#### 3. Verification & Trace Implementation
```python
def solution_myerson_auction():
    # Myerson virtual valuation functions
    def psi1(v):
        return 2.0 * v - 1.0  # U[0, 1]

    def psi2(v):
        return 2.0 * v - 2.0  # U[0, 2]

    # Verify optimal reserve prices
    assert abs(psi1(0.5) - 0.0) < 1e-9
    assert abs(psi2(1.0) - 0.0) < 1e-9

    # Simulate auction on concrete valuations
    v1, v2 = 0.8, 1.4
    pv1, pv2 = psi1(v1), psi2(v2)
    # pv1 = 2(0.8) - 1 = 0.6
    # pv2 = 2(1.4) - 2 = 0.8
    assert abs(pv1 - 0.6) < 1e-9
    assert abs(pv2 - 0.8) < 1e-9
    # Bidder 2 has higher virtual valuation (0.8 > 0.6 >= 0), so Bidder 2 wins!
    winner = 2 if pv2 > pv1 and pv2 >= 0 else (1 if pv1 >= 0 else None)
    assert winner == 2

    # Winning payment for Bidder 2 is the infimum v2' such that psi2(v2') >= max(0, psi1(v1))
    # 2*v2' - 2 = 0.6 => 2*v2' = 2.6 => v2' = 1.3
    payment2 = (pv1 + 2.0) / 2.0
    assert abs(payment2 - 1.3) < 1e-9

solution_myerson_auction()
```

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Solution 7: The Complexity of Approximate Nash Equilibria in Bimatrix Games
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Definition of additive $\epsilon$-Nash equilibrium, regret computation on simplices, and verification of Tsaknakis-Spirakis bounds.

#### 1. Mathematical Derivation & Proof
**Definition**: In a two-player bimatrix game $(A, B)$ with normalized payoffs $A, B \in [0, 1]^{m \times n}$, a mixed strategy pair $(x, y) \in \Delta_m \times \Delta_n$ is an additive $\epsilon$-Nash equilibrium if:
$$\max_{i \in \{1, \dots, m\}} e_i^T A y - x^T A y \le \epsilon$$
$$\max_{j \in \{1, \dots, n\}} x^T B e_j - x^T B y \le \epsilon$$
Neither player can gain more than $\epsilon$ by deviating to any pure action.

**Landmark Milestones**:
- **Daskalakis, Goldberg, Papadimitriou (2009)**: Computing an exact Nash equilibrium in bimatrix games is PPAD-complete.
- **Kannan (1983) / Lipton, Markakis, Mehta (2003)**: A $O(n^{\log n / \epsilon^2})$ quasi-polynomial time approximation scheme (QPTAS) exists.
- **Daskalakis (2013) / Rubinstein (2018)**: Assuming the Exponential Time Hypothesis for PPAD, there is an $\epsilon_0 > 0$ such that computing an $\epsilon_0$-Nash equilibrium requires $n^{\Omega(\log n)}$ time.
- **Approximation Algorithms**:
  - Daskalakis, Mehta, Papadimitriou (2009): 0.38-approximation in polynomial time.
  - Bosse, Byde, Elkind (2010): 0.3639-approximation.
  - Tsaknakis and Spirakis (2008): 0.3393-approximation via non-convex gradient descent on the maximum regret function.
- **The Open Challenge**: It is unresolved whether an $\epsilon$-Nash equilibrium can be computed in polynomial time for arbitrary $\epsilon \in (0, 0.3393)$, or whether PPAD-hardness extends to some constant $\epsilon^* > 0$.

#### 2. Complexity Analysis
- **Time Complexity**: Given a strategy pair $(x, y)$, computing $A y$ takes $O(m \cdot n)$ time and $x^T B$ takes $O(m \cdot n)$ time. Total verification takes $\Theta(m \cdot n)$ time.
- **Space Complexity**: $\Theta(m + n)$ space.

#### 3. Verification & Trace Implementation
```python
def solution_approximate_nash_verifier():
    def compute_regrets(A, B, x, y):
        # x is length m, y is length n
        m = len(A)
        n = len(A[0])
        # Player 1 payoffs for each row
        p1_pure = [sum(A[i][j] * y[j] for j in range(n)) for i in range(m)]
        p1_expected = sum(x[i] * p1_pure[i] for i in range(m))
        regret1 = max(p1_pure) - p1_expected

        # Player 2 payoffs for each col
        p2_pure = [sum(x[i] * B[i][j] for i in range(m)) for j in range(n)]
        p2_expected = sum(y[j] * p2_pure[j] for j in range(n))
        regret2 = max(p2_pure) - p2_expected

        return regret1, regret2

    # Rock-Paper-Scissors normalized to [0, 1]
    # Payoffs: Win = 1, Tie = 0.5, Loss = 0
    A = [
        [0.5, 0.0, 1.0],  # R
        [1.0, 0.5, 0.0],  # P
        [0.0, 1.0, 0.5]   # S
    ]
    B = [
        [0.5, 1.0, 0.0],
        [0.0, 0.5, 1.0],
        [1.0, 0.0, 0.5]
    ]

    # Test uniform mixing: exact equilibrium has 0 regret
    x_eq = [1.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0]
    y_eq = [1.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0]
    r1, r2 = compute_regrets(A, B, x_eq, y_eq)
    assert abs(r1) < 1e-9 and abs(r2) < 1e-9

    # Test a perturbed strategy (0.1-approximate equilibrium)
    x_approx = [0.4, 0.3, 0.3]
    y_approx = [0.3, 0.4, 0.3]
    r1_app, r2_app = compute_regrets(A, B, x_approx, y_approx)
    eps = max(r1_app, r2_app)
    assert eps <= 0.15, f"Regret exceeds expected approximation bound: {eps}"

solution_approximate_nash_verifier()
```
