# Algorithmic Game Theory & Mechanism Design — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/02-algorithmic-game-theory`  
**Companion Implementation**: `../game_theory_algorithms.py`  
**Distribution**: Exactly 7 problems across the 7-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 1, `Level 3`: 1, `Level 4`: 1, `Level 5`: 1, `Level 6`: 1).  
**Instructions**: Attempt each problem independently and record your derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Pure Nash Equilibrium Verification in 2-Player Bimatrix Games
- **Difficulty**: `Level 0`
- **Problem Focus**: Verify pure-strategy Nash equilibria in $2 \times 2$ and $3 \times 3$ bimatrix games by checking row and column best responses.
- **Audit Criteria**: Best-response matrices computation, PNE coordinate identification, and payoff verification.
- **Statement**:
  Let $(A, B)$ be a 2-player bimatrix game where player 1 chooses row $i \in \{0, 1, 2\}$ and player 2 chooses column $j \in \{0, 1, 2\}$.
  Payoff matrices:
  $$A = \begin{pmatrix} 3 & 0 & 1 \\ 2 & 2 & 0 \\ 0 & 1 & 4 \end{pmatrix}, \quad B = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 3 & 1 \\ 1 & 0 & 4 \end{pmatrix}$$
  1. Determine player 1's best response row for each column $j \in \{0, 1, 2\}$.
  2. Determine player 2's best response column for each row $i \in \{0, 1, 2\}$.
  3. Identify all pure-strategy Nash equilibria $(i^*, j^*)$ and state their respective payoffs $(A_{i^*j^*}, B_{i^*j^*})$.

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Vickrey-Clarke-Groves (VCG) Clarke Pivot Payments
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the VCG mechanism with Clarke pivot payments for a combinatorial auction and formally prove dominant-strategy incentive compatibility (DSIC).
- **Audit Criteria**: Social welfare maximization allocation $S^* = \operatorname{argmax}_S \sum_i v_i(S_i)$, Clarke externality formula $p_i = \max_{S_{-i}} \sum_{j \ne i} v_j(S_j) - \sum_{j \ne i} v_j(S_j^*)$, and non-negative utility proof $u_i \ge 0$.
- **Statement**:
  In a combinatorial auction with goods $M = \{g_1, g_2\}$ and $n = 3$ bidders:
  - Bidder 1 bids $v_1(\{g_1\}) = 6, v_1(\{g_2\}) = 2, v_1(\{g_1, g_2\}) = 7$.
  - Bidder 2 bids $v_2(\{g_1\}) = 3, v_2(\{g_2\}) = 8, v_2(\{g_1, g_2\}) = 9$.
  - Bidder 3 bids $v_3(\{g_1\}) = 4, v_3(\{g_2\}) = 4, v_3(\{g_1, g_2\}) = 10$.
  1. Find the social-welfare maximizing allocation $S^* = (S_1^*, S_2^*, S_3^*)$.
  2. Calculate the Clarke pivot payment $p_i$ for each bidder $i \in \{1, 2, 3\}$.
  3. Verify that truthful bidding is a dominant strategy for all bidders.

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Exercise 3: Atomic Congestion Games & Rosenthal Potential Convergence
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate Rosenthal's potential function for an atomic congestion game and prove that asynchronous best-response dynamics converge to a pure-strategy Nash equilibrium in finite steps.
- **Audit Criteria**: Exact potential difference $\Phi(s_i', s_{-i}) - \Phi(s_i, s_{-i}) = c_i(s_i', s_{-i}) - c_i(s_i, s_{-i})$, finite state space monotonicity, and acyclicity of best-response paths.
- **Statement**:
  Let $\Gamma = (N, E, (\mathcal{S}_i)_{i \in N}, (d_e)_{e \in E})$ be an atomic congestion game where each player $i$ selects a path $s_i \subseteq E$. Edge latency is $d_e(k)$ when traversed by $k$ players. Player $i$'s cost is $c_i(s) = \sum_{e \in s_i} d_e(x_e(s))$, where $x_e(s) = |\{i \in N : e \in s_i\}|$.
  1. Define Rosenthal's potential function $\Phi(s) = \sum_{e \in E} \sum_{k=1}^{x_e(s)} d_e(k)$.
  2. Formally prove that for any unilateral deviation by player $i$ from $s_i$ to $s_i'$:
     $$\Phi(s_i', s_{-i}) - \Phi(s_i, s_{-i}) = c_i(s_i', s_{-i}) - c_i(s_i, s_{-i})$$
  3. Deduce that best-response dynamics cannot cycle and must terminate at a pure Nash equilibrium.

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Exercise 4: Mixed Nash Equilibrium via Support Enumeration
- **Difficulty**: `Level 3`
- **Problem Focus**: Implement support enumeration to compute all extreme mixed-strategy Nash equilibria in non-degenerate bimatrix games.
- **Audit Criteria**: Equalizer equations $A_{I, J} q_J = v_1 \mathbf{1}$, non-support dominance verification, and probability simplex validity.
- **Statement**:
  Consider a $2 \times 2$ bimatrix game $(A, B)$ with no pure Nash equilibria:
  $$A = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}, \quad B = \begin{pmatrix} 0 & 3 \\ 1 & 0 \end{pmatrix}$$
  1. Prove that in any mixed Nash equilibrium with support $I \subseteq \{0, 1\}$ and $J \subseteq \{0, 1\}$, Player 2's mixed strategy $q$ must make Player 1 indifferent between all actions in $I$.
  2. Formulate the system of linear equations determining the equilibrium probabilities $(p_0, 1-p_0)$ and $(q_0, 1-q_0)$.
  3. Compute the exact mixed Nash equilibrium strategy pair and the expected payoffs.

---

## Level 4 — Advanced Hardness & Complexity (1 Problem)

### Exercise 5: Roughgarden's Smooth Games Framework and Price of Anarchy Bound
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that every atomic congestion game with affine latency functions $d_e(x) = a_e x + b_e$ ($a_e \ge 0, b_e \ge 0$) is $(5/3, 1/3)$-smooth, and deduce that the Price of Anarchy (PoA) is at most $5/2$.
- **Audit Criteria**: Cauchy-Schwarz inequality $y(z+1) \le \frac{5}{3} y^2 + \frac{1}{3} z^2$, social cost definition $C(s) = \sum_i c_i(s) = \sum_e x_e d_e(x_e)$, and derivation of $\text{PoA} \le \frac{\lambda}{1 - \mu} = \frac{5/3}{1 - 1/3} = 5/2$.
- **Statement**:
  A cost-minimization game is $(\lambda, \mu)$-smooth if for every two strategy profiles $s$ and $s^*$:
  $$\sum_{i \in N} c_i(s_i^*, s_{-i}) \le \lambda C(s^*) + \mu C(s)$$
  1. For any integers $x, y \ge 0$, prove the algebraic inequality $y(x + 1) \le \frac{5}{3} y^2 + \frac{1}{3} x^2$.
  2. Apply this inequality to edge costs $d_e(x) = a_e x + b_e$ to prove that affine congestion games are $(5/3, 1/3)$-smooth.
  3. Prove that for any coarse correlated equilibrium (and thus any pure or mixed Nash equilibrium) $s$, $\mathbb{E}[C(s)] \le \frac{\lambda}{1 - \mu} C(s^*) = \frac{5}{2} C(s^*)$.

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Exercise 6: Myerson's Optimal Single-Item Auction Design
- **Difficulty**: `Level 5`
- **Problem Focus**: Derive Myerson's (1981) optimal auction for independent bidders with regular valuation distributions, including the virtual valuation transformation and revenue equivalence.
- **Audit Criteria**: Virtual valuation $\psi_i(v_i) = v_i - \frac{1 - F_i(v_i)}{f_i(v_i)}$, virtual surplus maximization, and reserve price formula $r_i^* = \psi_i^{-1}(0)$.
- **Statement**:
  A seller has one item to sell to $n$ risk-neutral bidders. Bidder $i$'s valuation $v_i \sim F_i$ independently on $[0, \bar{v}_i]$ with density $f_i(v_i) > 0$.
  1. Use envelope theorem / revenue equivalence to express expected seller revenue as the expected virtual surplus $\mathbb{E}_{v}[\sum_{i=1}^n \psi_i(v_i) x_i(v)]$.
  2. Derive the closed-form virtual valuation $\psi(v)$ for the uniform distribution $U[0, 1]$ and compute the optimal reserve price $r^*$.
  3. Implement Myerson's optimal auction in Python for $n=2$ bidders with asymmetric uniform distributions $v_1 \sim U[0, 1]$ and $v_2 \sim U[0, 2]$, verifying expected revenue via Monte Carlo integration.

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Exercise 7: The Complexity of Approximate Nash Equilibria in Bimatrix Games
- **Difficulty**: `Level 6`
- **Problem Focus**: Investigate the computational boundary of computing $\epsilon$-approximate Nash equilibria in $n \times n$ bimatrix games, from the $0.3393$-approximation algorithm (Tsaknakis & Spirakis 2008) to PPAD-hardness barriers.
- **Audit Criteria**: Definition of additive $\epsilon$-Nash equilibrium ($\forall i, a_i: u_i(a_i, x_{-i}) \le u_i(x_i, x_{-i}) + \epsilon$), Daskalakis-Goldberg-Papadimitriou PPAD-completeness of exact Nash, and formulation of the open challenge: does a PTAS exist or is there an $\epsilon^* > 0$ for which $\epsilon^*$-Nash is PPAD-hard?
- **Statement**:
  In an $n \times n$ bimatrix game $(A, B)$ with payoffs scaled to $[0, 1]$:
  1. Define an additive $\epsilon$-approximate Nash equilibrium $(x^*, y^*)$.
  2. Explain why the linear program or support enumeration method fails to yield a polynomial-time algorithm for general bimatrix games.
  3. Review the landmark gradient descent approach of Tsaknakis and Spirakis (2008) achieving $\epsilon \approx 0.3393$.
  4. Write a Python verifier that checks whether a given mixed strategy pair $(x, y)$ is an $\epsilon$-approximate Nash equilibrium for any prescribed $\epsilon > 0$.
