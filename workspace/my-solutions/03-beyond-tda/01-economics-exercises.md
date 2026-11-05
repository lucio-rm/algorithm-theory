# Student Exercise Workspace: Economics & Algorithmic Game Theory

**Branch**: Multiverse Branch 01 (`ECON`)  
**Primary Monograph**: [`01-economics-and-algorithmic-game-theory.md`](../../../03-beyond-tda/branches/01-economics-and-algorithmic-game-theory.md)  
**Nexus Point on Sacred Spine**: Stage 01, Topic 04 (Linear Programming & Duality)  
**Status**: In Progress  

---

## Instructions
Work through each of the 6 graded exercises below. Write out your mathematical derivations, invariant proofs, and algorithm pseudo-code. Once finished, compare your solutions against the complete reference derivations in Section 6 of [`01-economics-and-algorithmic-game-theory.md`](../../../03-beyond-tda/branches/01-economics-and-algorithmic-game-theory.md).

---

## Exercise 1 (Level 0 — Warmup: Verification of Pure Nash Equilibria in Congestion Games)
*Topic: Rosenthal Potential Functions & Best-Response Dynamics*

### Problem Statement
Given an atomic congestion game $\Gamma = (N, E, (\mathcal{S}_i)_{i \in N}, (c_e)_{e \in E})$ with affine latency functions $c_e(x) = a_e x + b_e$ ($a_e \ge 0, b_e \ge 0$). Prove that:
1. The Rosenthal potential function $\Phi(s) = \sum_{e \in E} \sum_{k=1}^{x_e(s)} c_e(k)$ satisfies $\Phi(s') - \Phi(s) = u_i(s_i', s_{-i}) - u_i(s_i, s_{-i})$ for any unilateral deviation $s_i \to s_i'$.
2. Every sequence of asynchronous greedy best-response updates terminates at a pure-strategy Nash equilibrium in finite steps.

### My Derivation & Proof Scratchpad
```markdown
[Write your proof of the exact potential property here]
```

### Self-Check Rubric
- [ ] Explicitly split edge sets into $s_i \setminus s_i'$, $s_i' \setminus s_i$, and $s_i \cap s_i'$.
- [ ] Show telescope cancellation of unchanged edges in $\Phi$.
- [ ] Conclude that finite state space $\prod_i |\mathcal{S}_i|$ + strictly decreasing potential $\implies$ acyclicity and finite convergence.

---

## Exercise 2 (Level 1 — Foundational: VCG Clarke Pivot Payments in Combinatorial Auctions)
*Topic: Mechanism Design & Incentive Compatibility*

### Problem Statement
In a combinatorial auction with set of goods $M$ and $n$ bidders, let $v_i(S)$ be bidder $i$'s valuation for package $S \subseteq M$. The social welfare maximizing allocation is $S^* = (S_1^*, \dots, S_n^*) \in \operatorname{argmax}_S \sum_i v_i(S_i)$.
1. Formulate the Clarke pivot payment rule $p_i(v)$ for bidder $i$.
2. Formally prove that truthfulness ($v_i' = v_i$) is a dominant strategy for all bidders.

### My Derivation & Proof Scratchpad
```markdown
[Write your payment formula and dominant-strategy proof here]
```

### Self-Check Rubric
- [ ] Clarke payment formula: $p_i(v) = \max_{S_{-i}} \sum_{j \ne i} v_j(S_j) - \sum_{j \ne i} v_j(S_j^*)$.
- [ ] Bidder utility: $u_i(v) = v_i(S_i^*) + \sum_{j \ne i} v_j(S_j^*) - \max_{S_{-i}} \sum_{j \ne i} v_j(S_j)$.
- [ ] Show that reporting any $v_i' \ne v_i$ cannot increase this sum since $S^*$ maximizes welfare under true $v_i$.

---

## Exercise 3 (Level 2 — Application: Braess's Paradox and Worst-Case Price of Anarchy)
*Topic: Pigou-Type Routing & Roughgarden Variational Inequalities*

### Problem Statement
Consider the classical 4-node network connecting $s$ to $t$ with unit demand $r = 1$:
- Top path: $s \to u \to t$ with $c_{su}(x) = x, c_{ut}(x) = 1$.
- Bottom path: $s \to v \to t$ with $c_{sv}(x) = 1, c_{vt}(x) = x$.
- A zero-latency bypass edge is introduced: $e^* = (u, v)$ with $c_{uv}(x) = 0$.
1. Compute the Nash equilibrium flow and total latency with and without edge $e^*$.
2. Prove that for any network with affine latency functions, the Price of Anarchy is at most $4/3$.

### My Derivation & Proof Scratchpad
```markdown
[Compute equilibrium flows and prove the 4/3 variational bound here]
```

### Self-Check Rubric
- [ ] Initial cost: $C(f) = 3/2$. Post-bypass cost: $C(f') = 2$. Paradox verified ($2 > 1.5$).
- [ ] Use variational inequality: $\sum_e c_e(f_e)(f_e - f_e^*) \le 0$.
- [ ] Apply Cauchy-Schwarz / algebraic inequality $y(z-y) \le z^2/4$ to deduce $\rho \le 4/3$.

---

## Exercise 4 (Level 3 — Analysis: Myerson Optimal Reserve Price for Exponential Valuations)
*Topic: Revenue-Optimal Auction Theory & Ironing*

### Problem Statement
A single seller auctions one item to $n$ independent bidders with valuations $v_i \sim \operatorname{Exp}(\lambda)$ (PDF $f(v) = \lambda e^{-\lambda v}$, CDF $F(v) = 1 - e^{-\lambda v}$).
1. Derive Myerson's virtual valuation function $\psi(v) = v - \frac{1 - F(v)}{f(v)}$.
2. Determine the optimal reserve price $r^*$ and prove that $r^*$ is independent of the number of bidders $n$.

### My Derivation & Proof Scratchpad
```markdown
[Derive virtual valuation and optimal reserve price here]
```

### Self-Check Rubric
- [ ] $\frac{1-F(v)}{f(v)} = \frac{e^{-\lambda v}}{\lambda e^{-\lambda v}} = \frac{1}{\lambda}$.
- [ ] Virtual valuation: $\psi(v) = v - 1/\lambda$.
- [ ] Set $\psi(r^*) = 0 \implies r^* = 1/\lambda$. Invariant with respect to $n$.

---

## Exercise 5 (Level 4 — Synthesis: Exact Reduction from 2-Player Nash to End-of-the-Line)
*Topic: PPAD Completeness & Lemke-Howson Algorithm*

### Problem Statement
Explain how a 2-player bimatrix game $(A, B) \in \mathbb{R}^{m \times n} \times \mathbb{R}^{m \times n}$ is mapped to the standard $\mathbf{PPAD}$-complete problem $\text{End-of-the-Line}$.
1. Define the polyhedral strategy spaces $P = \{x \ge 0 : B^T x \le \mathbf{1}\}$ and $Q = \{y \ge 0 : A y \le \mathbf{1}\}$.
2. Define the labeling of facets and show that every fully-labeled pair $(x, y) \ne (0, 0)$ is a Nash equilibrium.
3. Trace how the Lemke-Howson pivot steps correspond to following a directed line graph from the known source $(0, 0)$.

### My Derivation & Proof Scratchpad
```markdown
[Trace the Lemke-Howson complementary pivoting path and PPAD certificate]
```

### Self-Check Rubric
- [ ] Define label sets $\{1, \dots, m\}$ for pure strategies of player 1 and $\{m+1, \dots, m+n\}$ for player 2.
- [ ] Show that complementary pivoting ensures every intermediate vertex has degree 2, while $(0, 0)$ and equilibria have degree 1.
- [ ] Conclude that parity argument guarantees existence of a second endpoint (the equilibrium).

---

## Exercise 6 (Level 5 — Research Frontier: Approximate Nash via Deligkas-Fasoulakis-Markakis and the 0.3393 Barrier)
*Topic: Frontier Algorithmic Game Theory*

### Problem Statement
The Deligkas-Fasoulakis-Markakis (DFM) breakthrough improved the polynomial-time approximation guarantee for bimatrix games to $\epsilon \approx 0.3393$.
1. Detail why the trivial strategy pair $( (1/m) \mathbf{1}, (1/n) \mathbf{1} )$ only achieves $\epsilon \le 1 - 1/\max(m, n) \approx 1$.
2. Explain the role of the 0.5-approximation barrier (Daskalakis-Mehta-Papadimitriou) and how convex combination with best responses breaks below 0.382.
3. What is the fundamental barrier preventing polynomial-time $(1/2 - \delta)$-approximation under the Exponential Time Hypothesis for PPAD?

### My Derivation & Proof Scratchpad
```markdown
[Analyze the ETH for PPAD and the epsilon-Nash barrier]
```

### Self-Check Rubric
- [ ] Clarify the difference between additive $\epsilon$-Nash vs. relative $\epsilon$-well-supported Nash.
- [ ] Cite Rubinstein (2018) proving that under ETH for PPAD, there is no PTAS for $\epsilon$-Nash.
- [ ] Summarize the state of the art between $0.3393$ and the hardness threshold $\epsilon_0 > 0$.
