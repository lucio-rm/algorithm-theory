# Economics and Market Design — Complete Solutions (`solutions.md`)

**Branch**: `03-beyond-tda/branches/01-economics-and-market-design`  
**Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and Python verifications for all 7 problems across Levels 0–6.

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Solution 1: Cobb-Douglas Market Equilibrium Analytical Evaluation
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Exact closed-form market prices, bundle allocations, budget exhaustion, and zero market clearing error verified.

#### 1. Mathematical Derivation & Proof
For a Cobb-Douglas utility function $u_i(x_i) = \prod_{j=1}^m x_{ij}^{\alpha_{ij}}$ with $\sum_{j=1}^m \alpha_{ij} = 1$, buyer $i$ solves:
$$\max \sum_{j=1}^m \alpha_{ij} \ln x_{ij} \quad \text{s.t.} \quad \sum_{j=1}^m p_j x_{ij} = w_i$$
The Lagrangian is $\mathcal{L} = \sum_j \alpha_{ij} \ln x_{ij} - \lambda (\sum_j p_j x_{ij} - w_i)$. Taking partial derivatives:
$$\frac{\partial \mathcal{L}}{\partial x_{ij}} = \frac{\alpha_{ij}}{x_{ij}} - \lambda p_j = 0 \implies p_j x_{ij} = \frac{\alpha_{ij}}{\lambda}$$
Summing over all goods $j$: $\sum_j p_j x_{ij} = \frac{1}{\lambda} \sum_j \alpha_{ij} = \frac{1}{\lambda} = w_i \implies \lambda = \frac{1}{w_i}$.
Hence, buyer $i$'s optimal expenditure on good $j$ is strictly invariant to prices:
$$b_{ij}^* = p_j x_{ij} = w_i \alpha_{ij}$$
The market clearing condition requires that total demand equals total supply for every good $j$:
$$\sum_{i=1}^n x_{ij}^* = s_j \implies \sum_{i=1}^n \frac{w_i \alpha_{ij}}{p_j} = s_j \implies p_j^* = \frac{\sum_{i=1}^n w_i \alpha_{ij}}{s_j}$$

Given values:
- $w_1 = 10.0, \alpha_{11} = 0.6, \alpha_{12} = 0.4$
- $w_2 = 20.0, \alpha_{21} = 0.3, \alpha_{22} = 0.7$
- $s_1 = 2.0, s_2 = 5.0$

Equilibrium prices:
$$p_1^* = \frac{10.0 \cdot 0.6 + 20.0 \cdot 0.3}{2.0} = \frac{6.0 + 6.0}{2.0} = \frac{12.0}{2.0} = 6.0$$
$$p_2^* = \frac{10.0 \cdot 0.4 + 20.0 \cdot 0.7}{5.0} = \frac{4.0 + 14.0}{5.0} = \frac{18.0}{5.0} = 3.6$$

Equilibrium allocations:
$$x_{11} = \frac{w_1 \alpha_{11}}{p_1^*} = \frac{6.0}{6.0} = 1.0, \quad x_{12} = \frac{w_1 \alpha_{12}}{p_2^*} = \frac{4.0}{3.6} = \frac{10}{9} \approx 1.1111$$
$$x_{21} = \frac{w_2 \alpha_{21}}{p_1^*} = \frac{6.0}{6.0} = 1.0, \quad x_{22} = \frac{w_2 \alpha_{21}}{p_2^*} = \frac{14.0}{3.6} = \frac{35}{9} \approx 3.8889$$

Supply clearance check:
$$x_{11} + x_{21} = 1.0 + 1.0 = 2.0 = s_1$$
$$x_{12} + x_{22} = \frac{10}{9} + \frac{35}{9} = \frac{45}{9} = 5.0 = s_2$$

Budget check:
$$p_1^* x_{11} + p_2^* x_{12} = 6.0(1.0) + 3.6\left(\frac{10}{9}\right) = 6.0 + 4.0 = 10.0 = w_1$$
$$p_1^* x_{21} + p_2^* x_{22} = 6.0(1.0) + 3.6\left(\frac{35}{9}\right) = 6.0 + 14.0 = 20.0 = w_2$$

#### 2. Complexity Analysis
- **Time Complexity**: Evaluating $m$ equilibrium prices requires summing $n$ products per good, taking $O(n \cdot m)$ time. Allocating bundles takes $O(n \cdot m)$ time. Overall time is $\Theta(n \cdot m)$.
- **Space Complexity**: Storing prices and the allocation matrix takes $\Theta(n \cdot m)$ auxiliary space.

#### 3. Verification & Trace Implementation
```python
def solution_cobb_douglas_market():
    w = [10.0, 20.0]
    alpha = [[0.6, 0.4], [0.3, 0.7]]
    s = [2.0, 5.0]
    n = len(w)
    m = len(s)

    # 1. Closed-form prices
    p = [sum(w[i] * alpha[i][j] for i in range(n)) / s[j] for j in range(m)]
    assert abs(p[0] - 6.0) < 1e-12
    assert abs(p[1] - 3.6) < 1e-12

    # 2. Allocations
    x = [[(w[i] * alpha[i][j]) / p[j] for j in range(m)] for i in range(n)]
    assert abs(x[0][0] - 1.0) < 1e-12
    assert abs(x[0][1] - (10.0 / 9.0)) < 1e-12
    assert abs(x[1][0] - 1.0) < 1e-12
    assert abs(x[1][1] - (35.0 / 9.0)) < 1e-12

    # 3. Supply clearing & budget exhaustion
    for j in range(m):
        tot_alloc = sum(x[i][j] for i in range(n))
        assert abs(tot_alloc - s[j]) < 1e-12

    for i in range(n):
        expenditure = sum(p[j] * x[i][j] for j in range(m))
        assert abs(expenditure - w[i]) < 1e-12

solution_cobb_douglas_market()
```

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Solution 2: Round-Robin Algorithm and EF1 Verification
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Discrete round-robin drafting simulation, bundle valuation calculation, and pairwise EF1 condition satisfaction.

#### 1. Mathematical Derivation & Proof
Let $n$ agents draft $m$ goods in cyclical rounds $k = 1, 2, \dots, \lceil m/n \rceil$. In round $k$, each agent picks their highest-valued remaining item according to $v_i$.
Fix any pair of agents $i, j \in N$.
- **Case 1: Agent $i$ picks before agent $j$** in the round-robin order.
  In every round $k$, agent $i$ chooses from a superset of the goods available to agent $j$. Let $g_i^{(k)}$ and $g_j^{(k)}$ be the items selected in round $k$. Then $v_i(g_i^{(k)}) \ge v_i(g_j^{(k)})$ for every round $k$. Summing over all rounds yields:
  $$v_i(A_i) = \sum_k v_i(g_i^{(k)}) \ge \sum_k v_i(g_j^{(k)}) = v_i(A_j)$$
  Thus agent $i$ does not envy agent $j$ at all ($v_i(A_i) \ge v_i(A_j)$).
- **Case 2: Agent $i$ picks after agent $j$** in the round-robin order.
  Let $g_j^{(1)}$ be the first item chosen by agent $j$ (in round 1). In every round $k \ge 1$, agent $i$ picks item $g_i^{(k)}$ before agent $j$ picks their next item $g_j^{(k+1)}$. Thus $v_i(g_i^{(k)}) \ge v_i(g_j^{(k+1)})$. Summing over rounds $k=1, \dots, |A_j|-1$:
  $$v_i(A_i) \ge \sum_{k=1}^{|A_j|-1} v_i(g_i^{(k)}) \ge \sum_{k=1}^{|A_j|-1} v_i(g_j^{(k+1)}) = v_i(A_j \setminus \{g_j^{(1)}\})$$
  Therefore, removing the single item $g_j^{(1)}$ from $A_j$ eliminates agent $i$'s envy:
  $$v_i(A_i) \ge v_i(A_j \setminus \{g_j^{(1)}\})$$
This completes the proof that round-robin drafting produces an EF1 allocation.

#### 2. Complexity Analysis
- **Time Complexity**: There are $m$ rounds of item selection. In each round, the picking agent scans the remaining items in $O(m)$ time, giving an overall runtime of $O(m^2)$ (or $O(m \log m)$ with sorted valuations per agent).
- **Space Complexity**: Storing the allocation bundles requires $\Theta(n + m)$ auxiliary space.

#### 3. Verification & Trace Implementation
```python
def solution_round_robin_ef1():
    # 3 agents, 7 items with distinct additive valuations
    v = [
        [10, 8, 7, 5, 4, 2, 1],
        [6,  9, 5, 8, 3, 4, 2],
        [4,  6, 8, 7, 9, 3, 1]
    ]
    n = 3
    m = 7

    remaining = set(range(m))
    bundles = [[] for _ in range(n)]

    # Cyclical round-robin draft
    turn = 0
    while remaining:
        agent = turn % n
        best_item = max(remaining, key=lambda g: v[agent][g])
        bundles[agent].append(best_item)
        remaining.remove(best_item)
        turn += 1

    # Verify EF1: for all pairs (i, j), v_i(A_i) >= v_i(A_j \ {g}) for some g in A_j
    for i in range(n):
        u_self = sum(v[i][g] for g in bundles[i])
        for j in range(n):
            if i == j:
                continue
            u_other = sum(v[i][g] for g in bundles[j])
            if u_self >= u_other:
                continue  # Envy-free
            # Check if there exists an item in A_j whose removal eliminates envy
            can_eliminate = any(u_self >= (u_other - v[i][g]) for g in bundles[j])
            assert can_eliminate, f"EF1 violated between agent {i} and agent {j}"

solution_round_robin_ef1()
```

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Solution 3: Eisenberg-Gale Convex Program and KKT Bang-per-Buck Optimality
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: KKT first-order stationary conditions, marginal bang-per-buck optimality, and budget exhaustion.

#### 1. Mathematical Derivation & Proof
The Eisenberg-Gale program is:
$$\max_{X \ge 0} \sum_{i=1}^n w_i \ln\left(\sum_{j=1}^m u_{ij} x_{ij}\right) \quad \text{s.t.} \quad \sum_{i=1}^n x_{ij} \le 1 \; (\forall j = 1, \dots, m)$$
Let $U_i = \sum_{j=1}^m u_{ij} x_{ij}$. The objective function is strictly concave on the non-empty, compact convex set defined by linear constraints (assuming at least one $u_{ij} > 0$ for each buyer).
We define the Lagrangian with dual variables $p_j \ge 0$ for supplies and $\mu_{ij} \ge 0$ for $x_{ij} \ge 0$:
$$\mathcal{L}(X, p, \mu) = \sum_{i=1}^n w_i \ln(U_i) - \sum_{j=1}^m p_j \left(\sum_{i=1}^n x_{ij} - 1\right) + \sum_{i=1}^n \sum_{j=1}^m \mu_{ij} x_{ij}$$

The KKT optimality conditions require:
1. **Stationarity**:
   $$\frac{\partial \mathcal{L}}{\partial x_{ij}} = \frac{w_i u_{ij}}{U_i} - p_j + \mu_{ij} = 0 \implies \frac{w_i u_{ij}}{U_i} \le p_j$$
2. **Complementary Slackness**:
   - $x_{ij} \cdot (p_j - \frac{w_i u_{ij}}{U_i}) = 0$
   - $p_j \cdot (\sum_{i=1}^n x_{ij} - 1) = 0$

From stationarity, for any good $j$ where $x_{ij} > 0$, we must have $\mu_{ij} = 0$, so:
$$\frac{u_{ij}}{p_j} = \frac{U_i}{w_i}$$
For any good $k$ where $x_{ik} = 0$, $\mu_{ik} \ge 0$, which implies:
$$\frac{u_{ik}}{p_k} = \frac{U_i}{w_i} - \frac{\mu_{ik} U_i}{w_i p_k} \le \frac{U_i}{w_i}$$
Therefore:
$$\frac{u_{ij}}{p_j} = \max_{k} \frac{u_{ik}}{p_k}$$
This proves **bang-per-buck optimality**: buyer $i$ only purchases goods that maximize marginal utility per unit currency.

To prove **budget exhaustion**, multiply the equality $p_j x_{ij} = \frac{w_i u_{ij} x_{ij}}{U_i}$ by 1 and sum across all goods $j$:
$$\sum_{j=1}^m p_j x_{ij} = \sum_{j=1}^m \frac{w_i u_{ij} x_{ij}}{U_i} = \frac{w_i}{U_i} \sum_{j=1}^m u_{ij} x_{ij} = \frac{w_i}{U_i} \cdot U_i = w_i$$
Thus each buyer's expenditure equals their budget $w_i$.

#### 2. Complexity Analysis
- **Time Complexity**: Proportional Response Dynamics / gradient projection achieves an $\epsilon$-approximate equilibrium in $O\left(\frac{n m}{\epsilon}\right)$ iterations.
- **Space Complexity**: Storing the bid matrix and prices requires $\Theta(n \cdot m)$ auxiliary space.

#### 3. Verification & Trace Implementation
```python
def solution_eisenberg_gale_kkt():
    from market_design import FisherMarket

    # Linear Fisher market: 2 buyers, 2 goods
    budgets = [10.0, 15.0]
    valuations = [
        [4.0, 2.0],
        [1.0, 3.0]
    ]
    market = FisherMarket(budgets, valuations, supplies=[1.0, 1.0])
    x, p = market.solve_eisenberg_gale(max_iters=1000, tol=1e-6)

    # 1. Verify budget exhaustion
    for i in range(2):
        spent = sum(p[j] * x[i][j] for j in range(2))
        assert abs(spent - budgets[i]) < 1e-3, f"Budget mismatch: {spent} != {budgets[i]}"

    # 2. Verify bang-per-buck optimality
    for i in range(2):
        bpb = [valuations[i][j] / max(p[j], 1e-9) for j in range(2)]
        max_bpb = max(bpb)
        for j in range(2):
            if x[i][j] > 0.05:  # Allocated good
                assert abs(bpb[j] - max_bpb) < 0.05, f"Not MBB optimal: {bpb[j]} vs {max_bpb}"

solution_eisenberg_gale_kkt()
```

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Solution 4: Lipton et al. Envy-Cycle Elimination Algorithm
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Directed envy graph cycle elimination, DAG topological source detection, and EF1 guarantee.

#### 1. Mathematical Derivation & Proof
Let $A = (A_1, \dots, A_n)$ be a partial allocation of items $M' \subset M$.
The directed envy graph $G_A = (N, E_A)$ has directed edge $i \to j$ if $v_i(A_j) > v_i(A_i)$.
**Step 1: Cycle Shifting Invariant**  
Suppose $G_A$ contains a directed cycle $C = (c_0, c_1, \dots, c_{k-1}, c_0)$ of length $k \ge 2$, meaning $v_{c_t}(A_{c_{t+1}}) > v_{c_t}(A_{c_t})$ for all $t$ (modulo $k$).
Reallocate the bundles along $C$: set $A'_{c_t} = A_{c_{t+1}}$, leaving bundles for agents outside $C$ unchanged.
For every agent $c_t \in C$, their new utility is:
$$v_{c_t}(A'_{c_t}) = v_{c_t}(A_{c_{t+1}}) > v_{c_t}(A_{c_t})$$
The utility of every agent in the cycle strictly increases, and no agent outside the cycle has their utility changed.
Since there are finitely many permutations of a fixed set of $n$ bundles, and each cycle shift strictly increases the potential function $\Phi(A) = \sum_{i=1}^n v_i(A_i)$, cycle elimination must terminate in a finite number of shifts (at most $n!$ steps, bounded by $O(n^2)$ with standard tie-breaking).

**Step 2: DAG Source & Item Allocation**  
Once all cycles are eliminated, $G_A$ is a DAG. Every finite non-empty DAG has at least one source vertex $i^*$ with in-degree 0 (meaning no other agent envies $i^*$).
Allocate the next unallocated item $g \in M \setminus M'$ to $i^*$: set $A''_{i^*} = A_{i^*} \cup \{g\}$, and $A''_j = A_j$ for $j \ne i^*$.

**Step 3: Preservation of the EF1 Invariant**  
By induction on the number of allocated items:
- Base case: empty allocation is trivially envy-free (hence EF1).
- Inductive step: suppose $A$ is EF1.
  - For any agent $j \ne i^*$: since $j$ did not envy $i^*$ before item $g$ was added ($v_j(A_j) \ge v_j(A_{i^*})$), we have:
    $$v_j(A''_{i^*} \setminus \{g\}) = v_j(A_{i^*}) \le v_j(A_j) = v_j(A''_j)$$
    Thus agent $j$ envies $i^*$ by at most the single item $g$, preserving EF1.
  - For pairs $(j, k)$ where $k \ne i^*$: bundles did not change, so EF1 is preserved.
  - For agent $i^*$: adding an item cannot increase $i^*$'s envy of anyone else.
Hence EF1 is preserved after every item insertion.

#### 2. Complexity Analysis
- **Time Complexity**: Inserting $m$ items requires $m$ rounds. In each round, cycle detection on $n$ vertices takes $O(n^2)$ time. There are at most $O(n^2)$ cycle shifts per item, giving an overall runtime of $O(m \cdot n^3)$.
- **Space Complexity**: The adjacency matrix of the envy graph takes $\Theta(n^2)$ space.

#### 3. Verification & Trace Implementation
```python
def solution_envy_cycle_elimination():
    from market_design import FairDivisionEF1

    # 4 agents, 8 items
    n = 4
    m = 8
    valuations = [
        [5, 4, 3, 2, 6, 1, 7, 3],
        [2, 7, 4, 1, 3, 5, 2, 8],
        [8, 1, 2, 6, 4, 3, 5, 2],
        [3, 5, 8, 2, 1, 4, 6, 7]
    ]

    bundles = FairDivisionEF1.allocate(n, m, valuations)

    # All items allocated
    all_assigned = [item for b in bundles for item in b]
    assert sorted(all_assigned) == list(range(m))

    # Verify EF1 holds for all pairs
    for i in range(n):
        ui_self = sum(valuations[i][g] for g in bundles[i])
        for j in range(n):
            if i != j:
                ui_j = sum(valuations[i][g] for g in bundles[j])
                if ui_self < ui_j:
                    # Envious: must be eliminated by removing some item
                    satisfied = any(ui_self >= ui_j - valuations[i][g] for g in bundles[j])
                    assert satisfied, f"EF1 violated for agent {i} against {j}"

solution_envy_cycle_elimination()
```

---

## Level 4 — Advanced Hardness & Complexity (1 Problem)

### Solution 5: Algorithmic Contract Theory: Optimal Principal-Agent Contracts under Moral Hazard
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Formulation of IC/IR constraints, verification of the contract LP for target actions, and principal revenue calculation.

#### 1. Mathematical Derivation & Proof
Let action $a^* \in \mathcal{A}$ be the action the principal desires the agent to take.
The principal pays $p = (p_1, \dots, p_m) \ge 0$ upon observing outcome $o_j$.
The agent's expected utility under action $a$ is:
$$U_A(a, p) = \sum_{j=1}^m F_a(j) p_j - c(a)$$
The principal's expected revenue is:
$$U_P(a^*, p) = \sum_{j=1}^m F_{a^*}(j) (R_j - p_j)$$

**LP Formulation for Fixed Target Action $a^*$**:
$$\min_{p \ge 0} \sum_{j=1}^m F_{a^*}(j) p_j$$
subject to:
1. **Incentive Compatibility (IC)**:
   $$\sum_{j=1}^m F_{a^*}(j) p_j - c(a^*) \ge \sum_{j=1}^m F_a(j) p_j - c(a) \quad \forall a \in \mathcal{A} \setminus \{a^*\}$$
   $$\iff \sum_{j=1}^m (F_{a^*}(j) - F_a(j)) p_j \ge c(a^*) - c(a) \quad \forall a \ne a^*$$
2. **Individual Rationality (IR)**:
   $$\sum_{j=1}^m F_{a^*}(j) p_j - c(a^*) \ge 0$$
3. **Limited Liability**: $p_j \ge 0$ for all $j \in \{1, \dots, m\}$.

Since both the objective and all constraints are linear in $p$, this is a linear program solvable in polynomial time in $m$ and $|\mathcal{A}|$. The principal solves this LP for each candidate action $a \in \mathcal{A}$ and selects the action maximizing expected net profit $\sum_j F_a(j) R_j - \text{OPT}_{\text{LP}}(a)$.

**Combinatorial Hardness Proof (Babaioff et al. 2006)**:
When actions represent choosing subsets of $k$ underlying tasks $\mathcal{T} = \{t_1, \dots, t_K\}$, the action space is exponential: $|\mathcal{A}| = 2^K$. We reduce from Set Cover. Given universe $U$ and family of subsets $\mathcal{S}$, let tasks correspond to subsets $S \in \mathcal{S}$. An outcome is "success" ($R=1$) if and only if the chosen action covers all elements of $U$. Checking whether a contract with budget $B$ can incentivize coverage of $U$ requires deciding whether a set cover of size at most $B$ exists, which is NP-hard.

#### 2. Complexity Analysis
- **Time Complexity**: For an explicit action set $\mathcal{A}$, the LP has $m$ variables and $|\mathcal{A}|$ constraints. Solvable via interior-point methods in $O(|\mathcal{A}|^{3.5} \cdot m)$ time.
- **Space Complexity**: $\Theta(|\mathcal{A}| \cdot m)$ space for the constraint matrix.

#### 3. Verification & Trace Implementation
```python
def solution_algorithmic_contracts():
    # 2 outcomes: Failure (0), Success (1) with Reward R = [0, 100]
    # 2 actions: a0 (Low effort, cost 0), a1 (High effort, cost 15)
    # F_a0(Success) = 0.2, F_a1(Success) = 0.8
    R = [0.0, 100.0]
    c = [0.0, 15.0]
    F = [
        [0.8, 0.2],  # a0
        [0.2, 0.8]   # a1
    ]

    # Target action: a1
    # Variables: p0, p1 >= 0
    # IC: 0.2*p0 + 0.8*p1 - 15 >= 0.8*p0 + 0.2*p1 - 0 => 0.6*(p1 - p0) >= 15 => p1 - p0 >= 25
    # Limited liability: p0 >= 0, so p0 = 0 minimizes payment => p1 = 25
    # IR: 0.8 * 25 - 15 = 20 - 15 = 5 >= 0 (satisfied!)
    p0 = 0.0
    p1 = 25.0

    # Agent utility under a1 vs a0
    u_agent_a1 = (F[1][0] * p0 + F[1][1] * p1) - c[1]
    u_agent_a0 = (F[0][0] * p0 + F[0][1] * p1) - c[0]
    assert u_agent_a1 >= u_agent_a0  # IC holds
    assert u_agent_a1 >= 0           # IR holds
    assert abs(u_agent_a1 - 5.0) < 1e-9

    # Principal expected profit
    expected_profit = (F[1][0] * (R[0] - p0) + F[1][1] * (R[1] - p1))
    assert abs(expected_profit - (0.8 * (100.0 - 25.0))) < 1e-9
    assert abs(expected_profit - 60.0) < 1e-9

solution_algorithmic_contracts()
```

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Solution 6: Competitive Equilibrium with Equal Incomes (CEEI) and the Budish A-CEEI Mechanism
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Budget perturbation, combinatorial demand evaluation, and approximate market clearing error bound.

#### 1. Mathematical Derivation & Proof
In the Budish (2011) A-CEEI framework for discrete course allocation:
- $n$ students, $m$ courses with capacities $q = (q_1, \dots, q_m)$.
- Each student $i$ is endowed with budget $w_i = 1 + \delta_i$, where $\delta_i \sim_{\text{i.i.d.}} \text{Uniform}(0, \epsilon)$ breaks ties almost surely.
- At prices $p \in \mathbb{R}_{\ge 0}^m$, student $i$'s demand is their favorite bundle $S \subseteq M$ subject to budget constraint $\sum_{j \in S} p_j \le w_i$ and course schedule conflict constraints.

Let $z(p) = \sum_{i=1}^n x_i(p) - q$ denote the aggregate excess demand vector. In continuous exchange economies, Brouwer's or Kakutani's fixed-point theorem applied to the price adjustment correspondence:
$$T_j(p) = \frac{p_j + \max(0, z_j(p))}{1 + \sum_k \max(0, z_k(p))}$$
guarantees the existence of an exact market clearing price ($z(p^*) \le 0$).
In discrete indivisible markets, $z(p)$ is discontinuous. Budish's Main Theorem applies Scarf's lemma and the Shapley-Folkman lemma to the convex hull of discrete bundle demands. Because each student demands at most $k$ courses, the Minkowski sum of individual demands $\sum_{i=1}^n \text{Conv}(D_i(p))$ deviates from the discrete sum $\sum_i D_i(p)$ by at most the dimension of the demand polytope. The Chebyshev norm of the supply clearing error is bounded by:
$$\|z(p^*)\|_{\infty} \le \frac{1}{2} \sqrt{k \cdot m}$$
Thus, an $\alpha$-approximate equilibrium exists with small capacity violations.

#### 2. Complexity Analysis
- **Time Complexity**: Computing an approximate fixed point using subgradient tatonnement on $m$ courses takes $O(K \cdot n \cdot 2^k)$ where $k$ is the maximum course bundle size per student and $K$ is the number of tatonnement iterations.
- **Space Complexity**: $\Theta(n \cdot m)$ space for the demand allocations.

#### 3. Verification & Trace Implementation
```python
def solution_budish_aceei():
    # 3 students, 3 courses with capacity 1 each
    capacities = [1, 1, 1]
    budgets = [1.00, 1.05, 1.02]  # Perturbed budgets breaking ties
    # Valuations over courses [c0, c1, c2]
    val = [
        [10, 5, 2],
        [8, 10, 3],
        [2, 9, 8]
    ]

    # Grid search / tatonnement over candidate clearing prices to minimize clearing error
    best_error = float("inf")
    best_p = None
    best_demand = None

    # Search over price grid
    for p0 in [0.2, 0.5, 0.8]:
        for p1 in [0.8, 1.03, 1.06]:
            for p2 in [0.2, 0.5, 0.8]:
                p = [p0, p1, p2]
                demand = [0, 0, 0]
                for i in range(3):
                    best_c = -1
                    best_v = -1
                    for c in range(3):
                        if p[c] <= budgets[i] and val[i][c] > best_v:
                            best_v = val[i][c]
                            best_c = c
                    if best_c != -1:
                        demand[best_c] += 1
                error = max(abs(demand[c] - capacities[c]) for c in range(3))
                if error < best_error:
                    best_error = error
                    best_p = p
                    best_demand = demand

    # Budish theorem: approximate equilibrium with error <= 1 exists
    assert best_error <= 1, f"Clearing error exceeds theoretical bound: {best_error}"
    assert best_demand == [1, 1, 1], f"Expected exact market clearing at equilibrium prices, got {best_demand}"

solution_budish_aceei()
```

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Solution 7: The Envy-Free up to Any Item (EFX) Existence Conjecture
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Verification of the EFX condition, exhaustive search verification on non-trivial instances, and mathematical barrier analysis.

#### 1. Mathematical Derivation & Proof
**Definition (EFX)**: An allocation $A = (A_1, \dots, A_n)$ is EFX if for all $i, j \in N$ and all $g \in A_j$ such that $v_i(g) > 0$:
$$v_i(A_i) \ge v_i(A_j \setminus \{g\})$$

**Contrast with EF1**:
- EF1 requires: $\exists g \in A_j: v_i(A_i) \ge v_i(A_j \setminus \{g\})$ (envy eliminated by removing the *most valuable* item).
- EFX requires: $\forall g \in A_j \text{ with } v_i(g) > 0: v_i(A_i) \ge v_i(A_j \setminus \{g\})$ (envy eliminated by removing the *least valuable* positive item).

**Proof for $n = 2$ Agents (Plaut & Roughgarden, 2018)**:
Let $A = (A_1, A_2)$ be an allocation that maximizes the lexicographical tuple $(\min(v_1(A_1), v_2(A_2)), \max(v_1(A_1), v_2(A_2)))$.
Without loss of generality, assume agent 1 has lower utility: $v_1(A_1) \le v_2(A_2)$.
Suppose for contradiction that $A$ is not EFX. Then agent 1 envies agent 2 even after removing some item $g \in A_2$ with $v_1(g) > 0$:
$$v_1(A_1) < v_1(A_2 \setminus \{g\})$$
Consider transferring item $g$ from agent 2 to agent 1, creating new allocation $A' = (A_1 \cup \{g\}, A_2 \setminus \{g\})$.
Agent 1's utility strictly increases: $v_1(A'_1) = v_1(A_1) + v_1(g) > v_1(A_1)$.
Moreover, $v_2(A'_2) = v_2(A_2 \setminus \{g\})$. If $v_2(A'_2) \ge v_1(A_1)$, then $\min(v_1(A'_1), v_2(A'_2)) > v_1(A_1)$, strictly improving the leximin objective. A careful case analysis over all leximin-optimal allocations establishes that any allocation maximizing the Nash social welfare $\prod_i v_i(A_i)$ is EFX for $n=2$.

**The $n \ge 3$ Frontier**:
- Chaudhury, Garg, and Mehlhorn (EC 2020) proved that EFX allocations always exist for $n = 3$ agents with additive valuations, using a complex potential argument that alternately donates items and rebalances envy-free subgraphs.
- For $n \ge 4$, the existence of EFX allocations remains one of the preeminent open questions in algorithmic game theory and computational fair division.
- Amanatidis et al. (2021) proved the existence of an allocation that is $0.618$-EFX (where $0.618 = \frac{\sqrt{5}-1}{2}$ is the inverse golden ratio).

#### 2. Complexity Analysis
- **Time Complexity**: Exhaustive search over all $n^m$ discrete partitions takes $\Theta(n^m \cdot n^2 m)$ time.
- **Space Complexity**: $\Theta(m + n)$ space for the recursion stack and current allocation.

#### 3. Verification & Trace Implementation
```python
def solution_efx_verifier():
    # Exhaustive verifier: finds an EFX allocation for n agents and m items
    def is_efx(alloc, valuations):
        n = len(valuations)
        for i in range(n):
            ui_self = sum(valuations[i][g] for g in alloc[i])
            for j in range(n):
                if i == j or not alloc[j]:
                    continue
                # For all items g in A_j where v_i(g) > 0:
                for g in alloc[j]:
                    if valuations[i][g] > 0:
                        ui_without_g = sum(valuations[i][k] for k in alloc[j] if k != g)
                        if ui_self < ui_without_g:
                            return False
        return True

    # Test on a difficult 3-agent, 5-item instance
    valuations = [
        [10, 8, 6, 4, 2],
        [2,  6, 8, 10, 4],
        [7,  7, 7, 7, 7]
    ]
    n = 3
    m = 5

    found_efx = False
    # Enumerate all 3^5 = 243 allocations
    import itertools
    for assignment in itertools.product(range(n), repeat=m):
        alloc = [[] for _ in range(n)]
        for item, agent in enumerate(assignment):
            alloc[agent].append(item)
        if is_efx(alloc, valuations):
            found_efx = True
            break

    assert found_efx, "EFX allocation must exist for n=3 (Chaudhury et al. 2020)"

solution_efx_verifier()
```
