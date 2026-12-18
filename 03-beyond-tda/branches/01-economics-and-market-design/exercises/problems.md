# Economics and Market Design — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/01-economics-and-market-design`  
**Companion Implementation**: `../market_design.py`  
**Distribution**: Exactly 7 problems across the 7-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 1, `Level 3`: 1, `Level 4`: 1, `Level 5`: 1, `Level 6`: 1).  
**Instructions**: Attempt each problem independently and record your derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Cobb-Douglas Market Equilibrium Analytical Evaluation
- **Difficulty**: `Level 0`
- **Problem Focus**: Verify market clearing prices and budget allocations in closed form for a Cobb-Douglas Fisher market with 2 buyers and 2 goods.
- **Audit Criteria**: Trace prices $p_j = \sum_i w_i \alpha_{ij} / s_j$, check exact budget exhaustion, and confirm zero clearing residual.
- **Statement**:
  Consider a Fisher market with $n = 2$ buyers and $m = 2$ divisible goods.
  The total available supplies are $s_1 = 2.0$ and $s_2 = 5.0$.
  Buyer 1 has budget $w_1 = 10.0$ and Cobb-Douglas preference exponents $\alpha_{11} = 0.6, \alpha_{12} = 0.4$.
  Buyer 2 has budget $w_2 = 20.0$ and Cobb-Douglas preference exponents $\alpha_{21} = 0.3, \alpha_{22} = 0.7$.
  1. Compute the analytical market-clearing equilibrium prices $p_1^*$ and $p_2^*$.
  2. Compute the exact bundle allocations $x_{11}, x_{12}, x_{21}, x_{22}$.
  3. Verify that total good allocations match supplies $\sum_i x_{ij} = s_j$ and both buyers exhaust their budgets.

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Round-Robin Algorithm and EF1 Verification
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the round-robin draft protocol for allocating $m$ indivisible goods among $n$ agents with additive valuations, and prove that the resulting allocation satisfies Envy-Freeness up to One Item (EF1).
- **Audit Criteria**: Discrete draft ordering, agent best-item selection, and pairwise EF1 condition verification $\forall i, j: \exists g \in A_j \text{ s.t. } v_i(A_i) \ge v_i(A_j \setminus \{g\})$.
- **Statement**:
  Let $N = \{0, \dots, n-1\}$ be a set of agents and $M = \{0, \dots, m-1\}$ a set of indivisible goods. Each agent $i$ has an additive valuation function $v_i(S) = \sum_{g \in S} v_{ij}$.
  1. Define the formal Round-Robin drafting protocol where agents take turns picking their most-preferred remaining item in cyclical order $0, 1, \dots, n-1, 0, 1, \dots$
  2. Prove that if all agents pick greedily according to their own valuation, the resulting allocation $A = (A_0, \dots, A_{n-1})$ is EF1.
  3. Write a Python function executing round-robin drafting and verifying EF1 on an adversarial 3-agent, 7-good instance.

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Exercise 3: Eisenberg-Gale Convex Program and KKT Bang-per-Buck Optimality
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the Eisenberg-Gale program for linear Fisher markets, derive its KKT optimality conditions, and establish that equilibrium prices are dual variables.
- **Audit Criteria**: Logarithmic social welfare objective derivation, Lagrangian formulation, complementary slackness, and marginal utility per unit price condition.
- **Statement**:
  In a linear Fisher market, buyer $i$ has budget $w_i > 0$ and utility $u_i(x_i) = \sum_j u_{ij} x_{ij}$. Goods have unit supply $s_j = 1$.
  The Eisenberg-Gale (1959) convex program is:
  $$\max \sum_{i=1}^n w_i \ln\left(\sum_{j=1}^m u_{ij} x_{ij}\right) \quad \text{s.t.} \quad \sum_{i=1}^n x_{ij} \le 1 \; (\forall j), \quad x_{ij} \ge 0 \; (\forall i, j)$$
  1. Derive the Karush-Kuhn-Tucker (KKT) first-order optimality conditions with dual variables $p_j \ge 0$ associated with the supply constraints.
  2. Show that if $x_{ij} > 0$, then $\frac{u_{ij}}{p_j} = \max_k \frac{u_{ik}}{p_k}$ (bang-per-buck optimality).
  3. Prove that each buyer exhausts their budget: $\sum_j p_j x_{ij} = w_i$.

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Exercise 4: Lipton et al. Envy-Cycle Elimination Algorithm
- **Difficulty**: `Level 3`
- **Problem Focus**: Implement the Envy-Cycle Elimination algorithm (Lipton et al., EC 2004) for allocating indivisible goods and prove its termination and EF1 invariant.
- **Audit Criteria**: Directed envy graph construction, cycle detection and bundle rotation, unenvied agent selection, and runtime complexity derivation $O(m \cdot n^3)$.
- **Statement**:
  Given $n$ agents and $m$ indivisible items with general monotone valuations $v_i: 2^M \to \mathbb{R}_{\ge 0}$:
  1. Define the directed envy graph $G_A = (N, E_A)$ for partial allocation $A$, where directed edge $(i, j) \in E_A \iff v_i(A_j) > v_i(A_i)$.
  2. Prove that if $G_A$ contains a directed cycle $C = (c_1, c_2, \dots, c_k, c_1)$, shifting bundles along $C$ strictly increases the vector of utilities in a lexicographical sense, thereby eliminating the cycle without increasing total envy.
  3. Prove that after cycle elimination, the envy graph is a directed acyclic graph (DAG), which must contain a source node with in-degree 0 (an unenvied agent).
  4. Formulate the complete algorithm and prove that the final complete allocation satisfies EF1.

---

## Level 4 — Advanced Hardness & Complexity (1 Problem)

### Exercise 5: Algorithmic Contract Theory: Optimal Principal-Agent Contracts under Moral Hazard
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate the principal-agent contract design problem (Babaioff, Feldman, Nisan, Winter, EC 2006) as a combinatorial optimization problem, proving NP-hardness for combinatorial actions and solving the single-agent linear case.
- **Audit Criteria**: Incentive compatibility (IC) constraints, individual rationality (IR), expected principal revenue maximization, and LP formulation.
- **Statement**:
  A principal hires an agent to perform an effort action $a \in \mathcal{A}$. Action $a$ costs the agent $c(a) \ge 0$ and induces a probability distribution $F_a$ over outcomes $O = \{o_1, \dots, o_m\}$, where outcome $o_j$ yields reward $R_j \ge 0$ to the principal.
  A contract is a payment vector $p = (p_1, \dots, p_m) \ge 0$.
  1. State the Incentive Compatibility (IC) and Individual Rationality (IR) constraints for the agent to select action $a^*$.
  2. Show that finding the revenue-maximizing contract for a single chosen target action $a^*$ reduces to a linear program with $m$ variables and $|\mathcal{A}|$ constraints.
  3. Prove that when actions correspond to subsets of tasks with combinatorial success probabilities, finding the optimal contract is NP-hard.

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Exercise 6: Competitive Equilibrium with Equal Incomes (CEEI) and the Budish A-CEEI Mechanism
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze Budish's (2011) Approximate Competitive Equilibrium from Equal Incomes (A-CEEI) for course allocation and combinatorial assignment.
- **Audit Criteria**: Fixed-point theorem application, artificial currency budgets $w_i \approx 1$, clearing error bounds $\alpha = \sqrt{m k / 2}$, and envy-freeness up to 1 item in expectation.
- **Statement**:
  In course allocation, students have ordinal preferences over bundles of courses with capacity constraints. Strict CEEI may fail to exist due to indivisibilities.
  1. Formally define an $\alpha$-Approximate CEEI: prices $p \ge 0$, budgets $w_i \in [1, 1+\epsilon]$, and allocations $x_i$ such that market clearing error satisfies $\|\sum_i x_i - s\|_{\infty} \le \alpha$.
  2. Prove via Kakutani's / Brouwer's Fixed Point Theorem or Scarf's lemma that an A-CEEI exists for any set of students with additive or submodular preferences with bounded supply violation $\alpha \le \frac{1}{2}\sqrt{k m}$.
  3. Implement a numerical fixed-point price adjustment tatonnement procedure verifying approximate market clearing on a concrete course allocation scenario.

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Exercise 7: The Envy-Free up to Any Item (EFX) Existence Conjecture
- **Difficulty**: `Level 6`
- **Problem Focus**: Investigate the EFX existence conjecture for $n \ge 3$ agents with general additive valuations: open status, known partial bounds, and structural barriers.
- **Audit Criteria**: Formal definition of EFX ($v_i(A_i) \ge v_i(A_j \setminus \{g\})$ for all $g \in A_j$ with $v_i(g) > 0$), distinction between EF1 and EFX, Plaut-Roughgarden (2018) $n=2$ result, Chaudhury et al. (2020) $n=3$ result, and open frontiers for $n \ge 4$.
- **Statement**:
  An allocation $A = (A_1, \dots, A_n)$ of indivisible items $M$ is Envy-Free up to Any Item (EFX) if for all $i, j \in N$ and for all $g \in A_j$ such that $v_i(g) > 0$:
  $$v_i(A_i) \ge v_i(A_j \setminus \{g\})$$
  1. Contrast the quantifier structure of EF1 ($\exists g$) vs EFX ($\forall g$) and explain why the Envy-Cycle Elimination algorithm fails to guarantee EFX.
  2. Prove that EFX always exists for $n = 2$ agents with additive valuations.
  3. Survey the frontier for $n \ge 3$: state the known result of Chaudhury, Garg, and Mehlhorn (EC 2020) for $n = 3$, explain the barrier to generalizing to $n \ge 4$, and evaluate the $0.618$-EFX approximation guarantee of Amanatidis et al. (2021).
  4. Implement an exhaustive brute-force search verifier for EFX in small instances to empirically check EFX existence for small $n, m$.
