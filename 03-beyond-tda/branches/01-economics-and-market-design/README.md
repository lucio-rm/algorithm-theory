# Branch 01: Economics and Market Design

**Disciplinary Code**: `03.01`  
**Parent Stage**: Stage 03 (Beyond Theory of Algorithms & The Multiverse)  
**Divergence Origin**: Core TDA Topic `01.05` (Linear Programming & Duality) and `01.06` (Network Flows)  
**Companion Implementation**: [`market_design.py`](market_design.py)

---

## 1. Plain-Language Overview & Epistemological Motivation

Classical algorithm design operates under an implicit centralized paradigm: an authoritative algorithm receives inputs, executes deterministic or randomized transformations, and outputs a globally optimal solution. In **Economics and Market Design**, this paradigm is replaced by decentralized multi-agent interaction. Resources are scarce, valuations are private, and participants act as autonomous economic agents seeking to maximize individual utility under budgetary and price constraints.

Market design bridges continuous convex optimization, discrete combinatorics, and microeconomic equilibrium theory. It formalizes:
1. **General Equilibrium & Walrasian Clearing**: How decentralized prices equate supply and demand without central planning.
2. **Fisher Markets & Eisenberg-Gale Optimization**: How competitive equilibrium allocations can be computed as the unique global optimum of a strictly concave potential program.
3. **Fair Division**: How divisible and indivisible items can be partitioned among agents to eliminate or minimize envy (Envy-Freeness up to One Item, EF1, and Envy-Freeness up to Any Item, EFX).
4. **Algorithmic Contract Theory**: How a principal can design optimal compensation schemes (contracts) to incentivize an agent to exert unobservable costly effort (moral hazard).

---

## 2. Mathematical Foundations, Formal Definitions & Landmark Theorems

### 2.1 Arrow-Debreu General Equilibrium Model
Let $N = \{1, \dots, n\}$ be a set of economic agents and $M = \{1, \dots, m\}$ a set of goods. Each agent $i$ has an initial endowment vector $e_i \in \mathbb{R}_{\ge 0}^m$ and a continuous, strictly quasi-concave, locally non-satiated utility function $u_i: \mathbb{R}_{\ge 0}^m \to \mathbb{R}$.

**Definition 2.1 (Walrasian / Competitive Equilibrium).** A price vector $p^* \in \mathbb{R}_{\ge 0}^m \setminus \{0\}$ and an allocation $x^* = (x_1^*, \dots, x_n^*) \in (\mathbb{R}_{\ge 0}^m)^n$ constitute a Walrasian equilibrium if:
1. **Utility Maximization under Budget**: For every agent $i$,
   $$x_i^* \in \arg\max \left\{ u_i(x_i) : x_i \in \mathbb{R}_{\ge 0}^m, \; \langle p^*, x_i \rangle \le \langle p^*, e_i \rangle \right\}$$
2. **Market Clearing**: For every good $j \in M$,
   $$\sum_{i=1}^n x_{ij}^* \le \sum_{i=1}^n e_{ij}, \quad \text{with equality if } p_j^* > 0$$

**Theorem 2.1 (First Fundamental Theorem of Welfare Economics).** If preferences are locally non-satiated and $(p^*, x^*)$ is a Walrasian equilibrium, then $x^*$ is Pareto optimal.

*Proof Sketch.* Suppose $x^*$ is not Pareto optimal. Then there exists a feasible allocation $y$ such that $u_i(y_i) \ge u_i(x_i^*)$ for all $i$ with strict inequality for at least one agent $k$. By utility maximization and local non-satiation, $\langle p^*, y_i \rangle \ge \langle p^*, e_i \rangle$ for all $i$, and $\langle p^*, y_k \rangle > \langle p^*, e_k \rangle$. Summing over all agents yields $\sum_i \langle p^*, y_i \rangle > \sum_i \langle p^*, e_i \rangle$, violating feasibility $\sum_i y_i \le \sum_i e_i$. $\blacksquare$

### 2.2 Fisher Markets and the Eisenberg-Gale Convex Program
In a Fisher market, each buyer $i$ arrives with a fixed fiat money budget $w_i > 0$. Goods $j \in M$ have fixed inelastic supplies $s_j > 0$. When buyers have linear utilities $u_i(x_i) = \sum_{j=1}^m u_{ij} x_{ij}$, market equilibrium allocations coincide with the Karush-Kuhn-Tucker ($\text{KKT}$) conditions of the **Eisenberg-Gale (1959)** program:

$$\max_{x \ge 0} \sum_{i=1}^n w_i \ln\left( \sum_{j=1}^m u_{ij} x_{ij} \right) \quad \text{s.t.} \quad \sum_{i=1}^n x_{ij} \le s_j \quad \forall j \in M$$

**Theorem 2.2 (Eisenberg-Gale Characterization).** The optimal solution $x^*$ to the Eisenberg-Gale convex program, together with the dual variables $p_j^*$ associated with the supply constraints, uniquely determines a competitive market equilibrium. Moreover:
1. Every buyer exhausts their budget: $\sum_{j=1}^m p_j^* x_{ij}^* = w_i$.
2. Buyers purchase only goods maximizing bang-per-buck: if $x_{ij}^* > 0$, then $\frac{u_{ij}}{p_j^*} = \max_{k} \frac{u_{ik}}{p_k^*}$.

### 2.3 Discrete Fair Division: Envy-Cycle Elimination
When items are discrete and indivisible, exact envy-free allocations may not exist (e.g. 2 agents and 1 item). We relax this to **Envy-Freeness up to One Item (EF1)**.

**Definition 2.2 (EF1 Allocation).** An allocation $A = (A_1, \dots, A_n)$ is EF1 if for every pair of agents $i, j$:
$$u_i(A_i) \ge u_i(A_j) \quad \text{or} \quad \exists g \in A_j \text{ such that } u_i(A_i) \ge u_i(A_j \setminus \{g\})$$

**Theorem 2.3 (Lipton, Markakis, Mossel & Saberi, 2004).** An EF1 allocation always exists for any number of agents with monotonic valuations, and can be computed in polynomial time via the **Envy-Cycle Elimination Algorithm**.

---

## 3. Sub-Branches and Specialized Leaf Topics

1. [`01-general-equilibrium-and-markets/`](01-general-equilibrium-and-markets/)
   - Arrow-Debreu General Equilibrium Model, Walras' Law, Excess Demand functions.
   - Fisher Markets: Linear, Cobb-Douglas, Leontief, and Constant Elasticity of Substitution (CES) utility functions.
   - Eisenberg-Gale Convex Program: KKT optimality conditions and clearing prices.
   - Scarf's Lemma, core allocations, Competitive Equilibrium with Equal Incomes (CEEI).
2. [`02-fair-division-and-social-choice/`](02-fair-division-and-social-choice/)
   - Indivisible goods: EF1 via Envy-Cycle Elimination and Round-Robin.
   - EFX allocations: The Chaudhury-Garg-Mehlhorn polynomial algorithm for 3 agents.
   - Continuous fair division: Cake-cutting protocols (Dubins-Spanier, Brams-Taylor).
   - Social Choice Theory: Arrow's Impossibility Theorem, Gibbard-Satterthwaite Theorem, Condorcet voting methods.
3. [`03-algorithmic-contract-theory/`](03-algorithmic-contract-theory/)
   - Principal-Agent hidden action model (moral hazard).
   - Linear vs. optimal non-linear contracts; robust contracts under worst-case agent types.
   - Delegated computation contracts and combinatorial contracts with multiple agents (Dütting, Roughgarden, Talgam-Cohen).

---

## 4. Multi-Level Progressive Curriculum (Levels 0–5)

- **Level 0 (Foundational Intuition)**: Why trading produces mutual gains; the invisible hand as distributed optimization; cake-cutting cut-and-choose protocol.
- **Level 1 (Basic Operational Models)**: Formalizing Fisher markets; computing Cobb-Douglas equilibrium prices analytically; implementing 2-agent fair division.
- **Level 2 (Rigorous Equilibrium & Convex Formulation)**: Eisenberg-Gale convex programming; deriving KKT dual multipliers as clearing prices; proving Walras' Law.
- **Level 3 (Algorithmic Implementations & Proofs)**: Lipton et al. Envy-Cycle Elimination algorithm; topological sort on envy graphs; proportional response price dynamics.
- **Level 4 (Doctoral Advanced Topics)**: PPAD-completeness of computing Walrasian equilibria in Leontief exchange economies (Codenotti et al.); integrality gaps for CEEI in discrete item assignment.
- **Level 5 (Frontier Doctoral Research)**: Algorithmic contract theory with combinatorial actions; approximation guarantees for robust linear contracts; EFX existence proofs for 3 agents (Chaudhury, Garg & Mehlhorn 2020).

---

## 5. Level 6 Open Research Challenges

- **Challenge 6.1 (The EFX Existence Conjecture)**: Does an Envy-Free up to Any Item (EFX) allocation always exist for $n \ge 4$ agents with general additive valuations? Currently proven only for $n \le 3$.
- **Challenge 6.2 (Strongly Polynomial Walrasian Equilibria)**: Can market clearing prices and allocations in Fisher markets with indivisible goods and gross substitutes be computed in strongly polynomial time, or is there an inherent arithmetic barrier?
- **Challenge 6.3 (Optimal Multi-Agent Combinatorial Contracts)**: What is the exact computational complexity of computing an optimal contract in multi-agent combinatorial principal-agent models with submodular production functions?

---

## 6. Documented Historical Enterprise Optimization Use Cases

1. **Uber / Lyft (Spatial Market Clearing & Dynamic Pricing)**:
   - *Problem*: Balancing driver supply and passenger demand across dynamic geographic spatial cells.
   - *Algorithmic Mechanism*: Continuous market clearing algorithms computing localized surge multipliers that equate aggregate passenger willingness-to-pay with driver opportunity cost.
2. **Uniswap / Curve Finance (Automated Market Makers as Fisher Markets)**:
   - *Problem*: Providing continuous, decentralized, non-custodial liquidity on public blockchains without centralized order books.
   - *Algorithmic Mechanism*: Constant Function Market Makers (CFMMs, $x \cdot y = k$ and StableSwap invariants) implementing deterministic on-chain Arrow-Debreu Fisher markets clearing in $O(1)$ operations.
3. **Airbnb (Smart Pricing Engine)**:
   - *Problem*: Setting daily room prices for millions of heterogeneous properties with seasonal demand shifts.
   - *Algorithmic Mechanism*: Competitive equilibrium demand elasticity models estimating shadow prices from local booking equilibrium dynamics.

---

## 6.5 Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Core TDA assumes a single benevolent planner optimizing a fixed objective. At the Linear Programming (`01.05`) and Network Flow (`01.06`) junction, decentralization across budget-constrained agents turns shadow prices into Walrasian equilibria and discrete allocations into fair-division and contract-design problems.
2. **What Is Genuinely Algorithmic**: Exact polynomial-time convex formulations (Eisenberg–Gale KKT multipliers), combinatorial envy-cycle elimination for EF1 (`Lipton–Markakis–Mossel–Saberi`), Chaudhury–Garg–Mehlhorn 3-agent EFX constructive algorithms, Scarf's lemma pivoting, and complexity separations (`PPAD`-completeness of Leontief exchange, hardness of combinatorial contracts).
3. **Required Mathematical Foundations**: Convex optimization and KKT duality (`00.1`, `01.05`), bipartite matching and augmenting paths (`00.3`, `01.06`), Kakutani/Brouwer fixed-point theorems, and basic probability/expectation for moral-hazard principal-agent models (`00.1`, `01.09`).
4. **Topics Belonging to a Separate Discipline**: Macroeconomic fiscal/monetary policy, empirical econometrics and causal inference on household surveys, behavioral psychology of bounded rationality, and institutional antitrust/regulatory law lie outside Theory of Algorithms.
5. **Cross-Branch Knowledge Transfer**: Exports convex-dual pricing and multiplicative-weights market dynamics to Algorithmic Game Theory (`03.02`), online budget pacing (`02.06`), and Operations Research (`03.19`), while importing primal-dual optimization and matching theory from `01.05`/`01.06`.
6. **What a Student Should Learn**: Derive Walrasian clearing prices from Eisenberg–Gale KKT duals, prove Pareto optimality (First Welfare Theorem), trace and prove termination of Envy-Cycle Elimination for EF1, formulate principal-agent LP contracts, and implement all three sub-branches in [`market_design.py`](market_design.py).

---

## 7. Verified Scientific Bibliography

1. **Arrow, K. J., & Debreu, G. (1954)**. *Existence of an equilibrium for a competitive economy*. **Econometrica**, 22(3), 265–290. [DOI: 10.2307/1907353]
2. **Eisenberg, E., & Gale, D. (1959)**. *Consensus of subjective probabilities: The pari-mutuel method*. **Annals of Mathematical Statistics**, 30(1), 165–168. [DOI: 10.1214/aoms/1177706363]
3. **Lipton, R. J., Markakis, E., Mossel, E., & Saberi, A. (2004)**. *On approximately fair allocations of indivisible goods*. **ACM Conference on Electronic Commerce (EC 2004)**, 125–131. [DOI: 10.1145/988772.988792]
4. **Codenotti, B., Saberi, A., Varadarajan, K., & Ye, Y. (2005)**. *Leontief economies encode polynomial head-or-tails*. **SODA 2005**, 645–649.
5. **Chaudhury, B. R., Garg, J., & Mehlhorn, K. (2020)**. *EFX exists for three agents*. **ACM EC 2020**, 1–19. [DOI: 10.1145/3391403.3399516]
6. **Dütting, P., Roughgarden, T., & Talgam-Cohen, I. (2019)**. *Simple versus optimal contracts*. **ACM EC 2019**, 369–387. [DOI: 10.1145/3328526.3329589]

---

## 8. Mastery Verification Checklist

- [ ] Can formulate the Arrow–Debreu competitive equilibrium and prove the First Fundamental Theorem of Welfare Economics via local non-satiation.
- [ ] Can derive clearing prices and bang-per-buck optimality directly from the KKT conditions of the Eisenberg–Gale Fisher-market convex program.
- [ ] Can execute Lipton–Markakis–Mossel–Saberi Envy-Cycle Elimination and prove cycle removal preserves EF1 invariants and terminates in polynomial time.
- [ ] Can compute optimal linear vs. non-linear contracts in a principal-agent moral-hazard instance via LP duality.
- [ ] Solved all 7 exercises in [`exercises/problems.md`](exercises/problems.md) against [`exercises/solutions.md`](exercises/solutions.md) and verified [`market_design.py`](market_design.py).
