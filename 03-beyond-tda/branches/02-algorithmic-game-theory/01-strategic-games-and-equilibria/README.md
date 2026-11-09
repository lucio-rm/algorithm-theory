# Sub-Branch 02.1: Strategic Games and Equilibria

**Parent Branch**: [`../`](../README.md) (Algorithmic Game Theory & Mechanism Design)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Non-cooperative game theory models strategic interactions between rational agents who seek to optimize individual objectives while anticipating other agents' choices. Foundational equilibrium concepts specify states of mutual stability:
- **Pure Nash Equilibrium**: Every player plays a deterministic strategy that is a best response to opponents' choices.
- **Mixed Nash Equilibrium**: Players independently randomize over strategies, with expected payoffs balanced such that no player gains from unilateral deviation.
- **Correlated Equilibrium (CE)**: Strategies may be chosen conditioned on a joint public or private correlation signal (Aumann 1974), computable in polynomial time via linear programming.

---

## 2. Mathematical Formalization

### 2.1 Von Neumann Minimax Theorem
In a 2-player zero-sum game with payoff matrix $A \in \mathbb{R}^{m \times n}$ (row player maximizes, column player minimizes):
$$\max_{p \in \Delta_m} \min_{q \in \Delta_n} p^\top A q = \min_{q \in \Delta_n} \max_{p \in \Delta_m} p^\top A q = v^*$$

**Linear Program for Row Player**:
$$\max v \quad \text{s.t.} \quad \sum_{i=1}^m p_i A_{ij} \ge v \; \forall j \in \{1, \dots, n\}, \quad \sum_{i=1}^m p_i = 1, \; p \ge 0$$
The dual linear program corresponds exactly to the column player's optimization problem. By LP Strong Duality, primal and dual optimal objective values coincide with the game value $v^*$.

### 2.2 Correlated Equilibrium via Linear Programming
A probability distribution $p \in \Delta(S)$ over joint pure strategy profiles $S = \prod_i S_i$ is a Correlated Equilibrium if for every player $i$ and all strategies $s_i, s_i' \in S_i$:
$$\sum_{s_{-i} \in S_{-i}} p(s_i, s_{-i}) [ u_i(s_i, s_{-i}) - u_i(s_i', s_{-i}) ] \ge 0$$
Because the variables are the joint probabilities $p(s)$ and the constraints are linear inequalities, a Correlated Equilibrium can be computed in polynomial time in $|S|$ using any polynomial-time LP algorithm (Ellipsoid or Interior-Point).

---

## 3. Algorithmic Implementations

- **Support Enumeration**: For small bimatrix games, iterate over all support pairs $(I, J) \subseteq S_1 \times S_2$ with $|I| = |J|$; solve the linear system for indifference conditions and verify non-negativity and best-response criteria.
- **Multiplicative Weights Update (MWU)**: In repeated zero-sum or general-sum games, players running no-regret algorithms converge empirically to Coarse Correlated Equilibria (CCE) at rate $O(\sqrt{\log |S| / T})$.

---

## 4. Enterprise Applications

- **Cybersecurity & Network Defense**: Stackelberg security games allocating patrol units (e.g., LAX airport and Coast Guard ARMOR/POTS systems) using zero-sum minimax equilibria.
- **Poker & Imperfect Information Games**: Counterfactual Regret Minimization (CFR) algorithms in Libratus and Pluribus solving massive extensive-form games.
