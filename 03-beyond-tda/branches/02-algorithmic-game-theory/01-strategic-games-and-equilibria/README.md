# Sub-Branch 02.1 — Strategic Games and Equilibria

> **Parent Branch**: [Algorithmic Game Theory](../README.md)  
> **Companion Module**: [`game_theory_algorithms.py`](../game_theory_algorithms.py) (`BimatrixGame`, `NoRegretLearningCCE`, `CounterfactualRegretMinimizationKuhn`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

When two or more self-interested agents interact—routing packets, bidding on cloud capacity, or playing poker—no single agent controls the outcome alone. A **Nash Equilibrium** describes a self-enforcing strategic profile where no agent can unilaterally switch strategies and earn a higher payoff.

While finding a Nash equilibrium in general-sum games is computationally intractable ($\mathbf{PPAD}$-complete), two broader equilibrium concepts remain algorithmically fast and practically indispensable:
1. **Zero-Sum Minimax Equilibria (Von Neumann, 1928)**: Completely solved in polynomial time via Linear Programming duality!
2. **Correlated & Coarse Correlated Equilibria (Aumann, 1974; Hart–Mas-Colell, 2000)**: Achieved both directly via polynomial-size LPs and dynamically when independent agents run simple **no-regret learning** (Multiplicative Weights Update)!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $N = \{1, \dots, n\},\, S_i$ | Finite set of players and finite pure strategy set $S_i$ for player $i$; $S = \prod_{i=1}^n S_i$. |
| $u_i : S \to \mathbb{R}$ | Utility (payoff) function of player $i$; in 2-player zero-sum games, $u_1 = A \in \mathbb{R}^{m \times n}$, $u_2 = -A$. |
| $\Delta(S_i)$ | Probability simplex of mixed strategies for player $i$; $\Delta(S)$ is joint distributions over $S$. |
| $v^*$ | Unique minimax value of a 2-player zero-sum game ($\max_{p \in \Delta_m} \min_{q \in \Delta_n} p^T A q$). |
| $\text{CE}, \text{CCE}$ | Correlated Equilibrium and Coarse Correlated Equilibrium sets ($\text{Nash} \subseteq \text{CE} \subseteq \text{CCE}$). |
| $\operatorname{Reg}_i(T)$ | External regret of player $i$ over $T$ rounds: $\max_{s_i^* \in S_i} \sum_{t=1}^T u_i(s_i^*, s_{-i}^{(t)}) - \sum_{t=1}^T u_i(s^{(t)})$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Von Neumann Minimax Theorem via LP Strong Duality (1928 / Dantzig 1951)
**Theorem 3.1 (Minimax Theorem).** *For any finite 2-player zero-sum game with payoff matrix $A \in \mathbb{R}^{m \times n}$, $\max_{p \in \Delta_m} \min_{q \in \Delta_n} p^T A q = \min_{q \in \Delta_n} \max_{p \in \Delta_m} p^T A q$.*

*Proof (Step-by-Step via LP Duality).*
1. Given fixed $p \in \Delta_m$, the column player's worst-case minimization $\min_{q \in \Delta_n} (p^T A) q$ is achieved at a pure column $j \in [n]$: $\min_{j \in [n]} \sum_{i=1}^m p_i A_{ij}$. Thus the row player solves the Primal LP:
   $$\max_{p \ge 0, v \in \mathbb{R}} \; v \quad \text{s.t.} \quad \sum_{i=1}^m p_i A_{ij} - v \ge 0 \;\; (\forall j \in [n], \; \text{dual } q_j \ge 0), \qquad \sum_{i=1}^m p_i = 1 \;\; (\text{dual } w \in \mathbb{R}).$$
2. Taking the Lagrangian dual with multipliers $q \in \mathbb{R}_{\ge 0}^n$ and $w \in \mathbb{R}$ gives the Dual LP:
   $$\min_{q \ge 0, w \in \mathbb{R}} \; w \quad \text{s.t.} \quad \sum_{j=1}^n A_{ij} q_j - w \le 0 \;\; (\forall i \in [m]), \qquad \sum_{j=1}^n q_j = 1.$$
3. Here $w = \max_{i \in [m]} (A q)_i = \max_{p \in \Delta_m} p^T A q$. Both Primal and Dual are strictly feasible ($p = \mathbf{1}/m, v = \min_{i,j} A_{ij} - 1$; $q = \mathbf{1}/n, w = \max_{i,j} A_{ij} + 1$), so by LP Strong Duality their optimal values coincide: $\text{OPT}_{\text{Primal}} = \text{OPT}_{\text{Dual}} = v^*$. $\blacksquare$

### B. No-Regret Dynamics Converge to Coarse Correlated Equilibria (CCE)
**Theorem 3.2 (Hannanness / No-Regret to CCE).** *If every player $i \in [n]$ runs a no-regret algorithm (such as Multiplicative Weights Update) over $T$ rounds guaranteeing $\operatorname{Reg}_i(T) \le \varepsilon T$, then the empirical joint play distribution $\hat{p} = \frac{1}{T}\sum_{t=1}^T \mathbf{1}_{s^{(t)}}$ is an $\varepsilon$-Coarse Correlated Equilibrium.*

*Proof.* For any player $i$ and any fixed deviation $s_i' \in S_i$:
$$\mathbb{E}_{s \sim \hat{p}}[u_i(s_i', s_{-i})] - \mathbb{E}_{s \sim \hat{p}}[u_i(s)] = \frac{1}{T} \sum_{t=1}^T u_i(s_i', s_{-i}^{(t)}) - \frac{1}{T}\sum_{t=1}^T u_i(s^{(t)}) \le \frac{\operatorname{Reg}_i(T)}{T} \le \varepsilon.$$
Setting $\eta = \sqrt{\frac{\ln |S_i|}{T}}$ in MWU achieves $\frac{\operatorname{Reg}_i(T)}{T} = O\big(\sqrt{\frac{\ln |S_i|}{T}}\big) \to 0$! (In 2-player zero-sum games, the marginal average strategies $(\hat{p}_1, \hat{p}_2)$ additionally converge to a $2\varepsilon$-Nash equilibrium by Minimax duality!) $\blacksquare$

---

## 4. Worked Numerical Trace

Compare **Pure Nash**, **Mixed Nash**, and **Correlated Equilibrium** in the 2-player Game of Chicken ($S_1 = S_2 = \{C, D\}$):
$$(C, C) \mapsto (6, 6), \qquad (C, D) \mapsto (2, 7), \qquad (D, C) \mapsto (7, 2), \qquad (D, D) \mapsto (0, 0).$$
1. **Pure Nash Equilibria**: $(D, C)$ with payoffs $(7, 2)$ and $(C, D)$ with payoffs $(2, 7)$ (social welfare $= 9$).
2. **Symmetric Mixed Nash Equilibrium**: Let Col play $C$ w.p. $q$ and $D$ w.p. $1 - q$. Indifference for Row requires:
   $$u_1(C, q) = 6q + 2(1 - q) = 7q + 0(1 - q) = u_1(D, q) \implies 4q + 2 = 7q \implies q^* = \frac{2}{3}.$$
   Expected payoff per player: $7 \cdot \frac{2}{3} = \frac{14}{3} \approx 4.667$ (social welfare $= 9.333$, with $\frac{1}{9}$ probability of $(D, D)$ crash!).
3. **Correlated Equilibrium (Traffic Light Mediator)**: Propose $p(C, C) = \frac{1}{3}$, $p(C, D) = \frac{1}{3}$, $p(D, C) = \frac{1}{3}$, $p(D, D) = 0$.
   - If Row is recommended $C$ (conditional posterior over Col: $\frac{1}{2} C, \frac{1}{2} D$): playing $C$ yields $\frac{1}{2}(6) + \frac{1}{2}(2) = 4.0$, whereas deviating to $D$ yields $\frac{1}{2}(7) + \frac{1}{2}(0) = 3.5 \le 4.0$ (obeys!).
   - If Row is recommended $D$ (conditional posterior over Col: $1 \cdot C$): playing $D$ yields $7.0 \ge 6.0$ (obeys!).
   Expected payoff per player: $\frac{1}{3}(6 + 2 + 7) = \mathbf{5.000}$ (social welfare $= \mathbf{10.0}$, strictly beating every Nash equilibrium while completely avoiding $(D, D)$!).

---

## 5. Complexity Comparison Table

| Equilibrium Concept | Existence | Computation Complexity | Learning Convergence |
| :--- | :--- | :--- | :--- |
| **Pure Nash Equilibrium** | Not guaranteed | $\mathbf{NP}$-complete in general; $\mathbf{PLS}$ in congestion | Best-response cycles may not halt |
| **2-Player Zero-Sum Nash** | Always (Von Neumann) | $\mathbf{P}$ (LP duality) | MWU / CFR averages converge at $O(1/\sqrt{T})$ |
| **Correlated Equilibrium (CE)** | Always (Hart–Schmeidler) | $\mathbf{P}$ (LP in $\lvert S \rvert$ variables; poly in $n$ for succinct games via Papadimitriou–Roughgarden) | Swap-regret minimization ($O(\sqrt{\lvert S_i \rvert\ln\lvert S_i \rvert/T})$) |
| **Coarse Correlated (CCE)** | Always | $\mathbf{P}$ (LP) | External no-regret / MWU ($O(\sqrt{\ln\lvert S_i \rvert/T})$) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Last-Iterate Divergence of MWU in Zero-Sum Games**: While the *time-averaged* MWU strategy profile converges to a minimax equilibrium, the *actual last iterate* $(p^{(T)}, q^{(T)})$ under standard MWU spirals away from the center toward the simplex boundary! Optimistic Gradient / OMWU is required for last-iterate convergence.
2. **Exponential Strategy Spaces ($|S| = \prod_i |S_i|$)**: Writing out the full joint CE LP takes $O(\prod_{i=1}^n |S_i|)$ variables, which is exponential in the number of players $n$; succinct games require the Ellipsoid-against-Hope algorithm (Papadimitriou & Roughgarden, 2008).
3. **Python Implementation Walkthrough ([`game_theory_algorithms.py`](../game_theory_algorithms.py))**:
   - `BimatrixGame`, `NoRegretLearningCCE`, `CounterfactualRegretMinimizationKuhn`: Implements support enumeration, MWU empirical CCE convergence, and CFR on Kuhn Poker.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`linear-programming`](../../../../01-core-tda/linear-programming/README.md) | [`online-and-learning-augmented-algorithms`](../../../../02-advanced-tda/online-and-learning-augmented-algorithms/README.md).
- **Verified References**: Nisan et al. (2007, *Algorithmic Game Theory*, DOI `10.1017/CBO9780511800481`).
- **Mastery Check**:
  - [ ] Derive the Dual LP of a 2-player zero-sum game and prove Von Neumann's Minimax Theorem via Strong Duality.
  - [ ] Prove that if all players achieve $\le \varepsilon$ average external regret, empirical play forms an $\varepsilon$-CCE.
  - [ ] Verify by hand a Correlated Equilibrium in Chicken that achieves strictly higher welfare than any Nash equilibrium.
  - [ ] Distinguish between CE (swap-regret constraints) and CCE (external-regret constraints).
