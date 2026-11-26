# Branch 02: Algorithmic Game Theory & Mechanism Design

**Disciplinary Code**: `03.02`  
**Parent Stage**: Stage 03 (Beyond Theory of Algorithms & The Multiverse)  
**Divergence Origin**: Core TDA Topic `01.05` (Linear Programming & Minimax) and `01.07` (Reductions & NP-Completeness)  
**Companion Implementation**: [`game_theory_algorithms.py`](game_theory_algorithms.py)

---

## 1. Plain-Language Overview & Epistemological Motivation

In classical algorithm design, system inputs are assumed to be passive numbers provided without strategic intent. In **Algorithmic Game Theory (AGT)**, inputs originate from independent, self-interested agents who actively evaluate outcomes and manipulate the algorithm whenever doing so yields higher personal utility.

AGT unites computational complexity and microeconomic theory to answer three foundational questions:
1. **How hard is it to find an equilibrium?** While John Nash (1950) proved that every finite game possesses a mixed-strategy equilibrium, computing one is **PPAD-complete** (Daskalakis, Goldberg, Papadimitriou 2006; Chen, Deng 2006).
2. **How much efficiency is lost when agents act selfishly?** Quantified by Tim Roughgarden and Éva Tardos through the **Price of Anarchy (PoA)** and the **Smoothness Framework**.
3. **How do we engineer rules so selfish behavior yields desirable social outcomes?** The science of **Mechanism Design**, formalizing truthful auctions (VCG, Myerson's optimal auctions) where honest revelation is a dominant strategy.

---

## 2. Mathematical Foundations, Formal Definitions & Landmark Theorems

### 2.1 Strategic Normal-Form Games & Nash Equilibrium
A finite normal-form game $\Gamma = (N, (S_i)_{i \in N}, (u_i)_{i \in N})$ consists of $n$ players, finite pure strategy sets $S_i$, and utility functions $u_i: \prod_{j=1}^n S_j \to \mathbb{R}$.

**Definition 2.1 (Mixed Strategy Nash Equilibrium).** A profile of probability distributions $\sigma^* = (\sigma_1^*, \dots, \sigma_n^*)$ with $\sigma_i^* \in \Delta(S_i)$ is a Nash equilibrium if for all $i \in N$ and all $\sigma_i \in \Delta(S_i)$:
$$u_i(\sigma_i^*, \sigma_{-i}^*) \ge u_i(\sigma_i, \sigma_{-i}^*)$$

**Theorem 2.1 (Von Neumann Minimax Theorem, 1928).** In any 2-player zero-sum game with payoff matrix $A \in \mathbb{R}^{m \times n}$:
$$\max_{p \in \Delta_m} \min_{q \in \Delta_n} p^\top A q = \min_{q \in \Delta_n} \max_{p \in \Delta_m} p^\top A q = v^*$$
The equilibrium strategies $(p^*, q^*)$ and value $v^*$ can be computed in polynomial time via Linear Programming Duality.

### 2.2 Complexity of Equilibria: The PPAD Class
**Theorem 2.2 (DGP 2006, Chen-Deng 2006).** Computing a Nash equilibrium in a 2-player bimatrix game is **PPAD-complete**, even when payoffs are restricted to $\{0, 1\}$.

The class $\mathbf{PPAD}$ captures total search problems whose existence is guaranteed by a parity argument on directed graphs with in/out-degree $\le 1$ ($\text{End-of-the-Line}$).

### 2.3 Congestion Games and Price of Anarchy
In a non-atomic congestion game with edge latencies $\ell_e(x)$, the Wardrop equilibrium flow $f$ minimizes Rosenthal's potential function:
$$\Phi(f) = \sum_{e \in E} \int_0^{f_e} \ell_e(t) \, dt$$

**Theorem 2.3 (Roughgarden & Tardos, 2002).** For any non-atomic congestion game with affine latency functions $\ell_e(x) = a_e x + b_e$, the Price of Anarchy is at most:
$$\text{PoA} = \frac{\text{Cost}(f^{\text{Nash}})}{\text{Cost}(f^{\text{OPT}})} \le \frac{4}{3}$$

### 2.4 Mechanism Design: VCG and Myerson's Theorem
**Theorem 2.4 (Vickrey-Clarke-Groves Mechanism).** Under quasi-linear utilities $u_i(x, p) = v_i(x) - p_i$, the mechanism selecting outcome $x^* = \arg\max_{x} \sum_{i} v_i(x)$ and charging player $i$:
$$p_i = \max_{x} \sum_{j \ne i} v_j(x) - \sum_{j \ne i} v_j(x^*)$$
is Dominant Strategy Incentive Compatible ($\text{DSIC}$) and maximizes social welfare.

**Theorem 2.5 (Myerson's Optimal Auction Theory, 1981).** In single-item auctions with independent private values $v_i \sim F_i$, revenue is maximized by allocating the item to the bidder with the highest non-negative **virtual valuation**:
$$\varphi_i(v_i) = v_i - \frac{1 - F_i(v_i)}{f_i(v_i)}$$

---

## 3. Sub-Branches and Specialized Leaf Topics

1. [`01-strategic-games-and-equilibria/`](01-strategic-games-and-equilibria/)
   - Normal-form and extensive-form games; Minimax theorem for zero-sum games.
   - Mixed-strategy Nash equilibrium; Correlated Equilibrium (CE) via Linear Programming.
   - Multiplicative Weights Update (MWU) / Regret Matching converging to Coarse Correlated Equilibria (CCE).
2. [`02-complexity-of-equilibria/`](02-complexity-of-equilibria/)
   - The complexity class $\mathbf{PPAD}$; canonical $\text{End-of-the-Line}$ problem; Sperner's Lemma.
   - The DGP and Chen-Deng PPAD-completeness proofs; Lemke-Howson polyhedral pivoting.
   - The class $\mathbf{PLS}$ (Polynomial Local Search) and atomic congestion games.
3. [`03-price-of-anarchy-and-congestion/`](03-price-of-anarchy-and-congestion/)
   - Wardrop equilibria, Pigou's network, and Braess's Paradox.
   - Roughgarden's $(\lambda, \mu)$-smoothness framework for atomic and non-atomic games.
   - Rosenthal potential functions and convergence of best-response dynamics.
4. [`04-mechanism-design-and-auctions/`](04-mechanism-design-and-auctions/)
   - Revelation Principle, Dominant Strategy Incentive Compatibility (DSIC).
   - Vickrey-Clarke-Groves (VCG) mechanisms, Clarke pivot rule, budget balance limits.
   - Myerson's optimal auctions, virtual valuations, and ironed virtual valuations for irregular distributions.
   - Prior-independent auctions: Bulow-Klemperer Theorem.

---

## 4. Multi-Level Progressive Curriculum (Levels 0–5)

- **Level 0 (Intuition)**: Prisoner's Dilemma; dominant strategies; why second-price auctions incentivize bidding true values.
- **Level 1 (Basic Computation)**: 2x2 bimatrix game solving; Pigou's example; second-price auction mechanics.
- **Level 2 (Formal Theorems)**: Von Neumann Minimax via LP duality; proving VCG truthfulness; computing Correlated Equilibria via LP.
- **Level 3 (Algorithmic Implementations)**: Support enumeration for Nash equilibria; Lemke-Howson pivoting; simulating Braess's paradox.
- **Level 4 (Doctoral Advanced Topics)**: Sperner reduction to Brouwer fixed points; PPAD-completeness structure; $(\lambda, \mu)$-smoothness extension to no-regret learning learners.
- **Level 5 (Frontier Doctoral Research)**: Deligkas-Fasoulakis-Markakis 0.382-approximate Nash algorithms; multi-item auction revenue complexity and Bayesian hardness.

---

## 5. Level 6 Open Research Challenges

- **Challenge 6.1 (Polynomial-Time Approximate Nash)**: Does there exist a Polynomial-Time Approximation Scheme (PTAS) for computing an $\varepsilon$-approximate Nash equilibrium in 2-player normal-form games? Current best polynomial algorithm achieves $\approx 0.382$.
- **Challenge 6.2 (Multi-Item Optimal Mechanisms)**: Finding simple, approximately optimal revenue-maximizing mechanisms for multiple additive bidders over multiple heterogeneous items.
- **Challenge 6.3 (Price of Anarchy in Learning Dynamics)**: Establishing tight Price of Anarchy bounds for smooth games when agents employ non-stationary gradient-based learning rules in continuous action spaces.

---

## 6. Documented Historical Enterprise Optimization Use Cases

1. **Google AdWords / Meta Sponsored Search (GSP & Reserve Prices)**:
   - *Problem*: Auctioning thousands of sponsored search ad slots per second across billions of queries.
   - *Algorithmic Mechanism*: Generalized Second Price (GSP) auctions with reserve prices set via Myerson's virtual valuation distributions ($>\$200\text{B}$ annual throughput).
2. **FCC Combinatorial Spectrum Auctions**:
   - *Problem*: Allocating national electromagnetic spectrum licenses to telecom providers without exposure hazards.
   - *Algorithmic Mechanism*: Ascending clock combinatorial proxy auctions designed by Milgrom and Wilson ($>\$100\text{B}$ in treasury revenue).
3. **Flashbots / Ethereum MEV-Boost (Proposer-Builder Separation)**:
   - *Problem*: Mitigating network congestion and consensus instability caused by Priority Gas Auctions (PGA) in blockchain mempools.
   - *Algorithmic Mechanism*: Sealed-bid first-price block builder auctions implementing credible commitment and preventing mempool frontrunning.

---

## 6.5 Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from LP Duality (`01.05`), Reductions (`01.07`), and Approximation (`01.08`) whenever inputs (valuations, routing choices, bids) are reported strategically by self-interested players rather than trusted inputs.
2. **What Is Genuinely Algorithmic**: LP minimax duality (`Von Neumann`), $\text{PPAD}$-completeness via Sperner/Brouwer reductions (`Daskalakis–Goldberg–Papadimitriou`, `Chen–Deng`), $(\lambda, \mu)$-smoothness Price-of-Anarchy proofs (`Roughgarden`), VCG Groves characterization, Myerson's virtual-valuation ironed revenue maximization, and no-regret learning convergence to Coarse Correlated Equilibria.
3. **Required Mathematical Foundations**: LP Strong Duality (`01.05`), total-search complexity `TFNP`/`PPAD` (`01.07`), multi-variable calculus and probability distributions (`00.1`), and potential functions for congestion games (`00.1`).
4. **Topics Belonging to a Separate Discipline**: Experimental behavioral economics, human-subjects laboratory game experiments, antitrust jurisprudence, and auction house operational logistics belong to Microeconomics, Psychology, and Law rather than TDA.
5. **Cross-Branch Knowledge Transfer**: Exports $(\lambda,\mu)$-smoothness and Multiplicative Weights / Regret Matching to Online Learning (`02.06`), Reinforcement Learning (`03.13`), and Network Routing (`03.22`), while sharing equilibrium computation with Market Design (`03.01`).
6. **What a Student Should Learn**: Prove Von Neumann Minimax from LP duality, bound selfish routing PoA ($4/3$ for affine latencies), prove DSIC truthfulness of VCG and Myerson's lemma, trace Lemke–Howson pivoting, and verify equilibria in [`game_theory_algorithms.py`](game_theory_algorithms.py).

---

## 7. Verified Scientific Bibliography

1. **Nash, J. (1950)**. *Equilibrium points in n-person games*. **Proceedings of the National Academy of Sciences**, 36(1), 48–49. [DOI: 10.1073/pnas.36.1.48]
2. **Daskalakis, C., Goldberg, P. W., & Papadimitriou, C. H. (2009)**. *The complexity of computing a Nash equilibrium*. **SIAM Journal on Computing**, 39(1), 195–259. [DOI: 10.1137/070699652]
3. **Chen, X., & Deng, X. (2006)**. *Settling the complexity of two-player Nash equilibrium*. **FOCS 2006**, 261–272. [DOI: 10.1109/FOCS.2006.69]
4. **Roughgarden, T., & Tardos, É. (2002)**. *How bad is selfish routing?* **Journal of the ACM**, 49(2), 236–259. [DOI: 10.1145/506147.506153]
5. **Myerson, R. B. (1981)**. *Optimal auction design*. **Mathematics of Operations Research**, 6(1), 58–73. [DOI: 10.1287/moor.6.1.58]
6. **Vickrey, W. (1961)**. *Counterspeculation, auctions, and competitive sealed tenders*. **Journal of Finance**, 16(1), 8–37. [DOI: 10.1111/j.1540-6261.1961.tb02789.x]

---

## 8. Mastery Verification Checklist

- [ ] Can derive Von Neumann's Minimax Theorem from LP Strong Duality and compute minimax strategies for zero-sum matrix games.
- [ ] Can explain the Sperner-to-Nash $\text{PPAD}$-completeness reduction and trace Lemke–Howson pivoting on a $2$-player bimatrix game.
- [ ] Can prove Roughgarden–Tardos's $4/3$ Price of Anarchy bound for affine non-atomic routing via $(\lambda, \mu)$-smoothness and construct Braess's Paradox.
- [ ] Can prove DSIC truthfulness of the VCG mechanism and derive Myerson's virtual-valuation optimal auction and ironed reserve price.
- [ ] Solved all 7 exercises in [`exercises/problems.md`](exercises/problems.md) against [`exercises/solutions.md`](exercises/solutions.md) and verified [`game_theory_algorithms.py`](game_theory_algorithms.py).
