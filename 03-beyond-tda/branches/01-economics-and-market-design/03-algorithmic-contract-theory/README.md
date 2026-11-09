# Sub-Branch 01.3: Algorithmic Contract Theory

**Parent Branch**: [`../`](../README.md) (Economics and Market Design)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

In classical mechanism design, agents hold private *types* (valuations) but actions are fully observed and enforced. In **Contract Theory**, the central asymmetry is **moral hazard**: an agent takes unobservable costly actions after entering into an agreement with a principal. The principal only observes the final noisy outcome (e.g. project success, sales revenue, server uptime), which is probabilistically influenced by the agent's chosen effort.

The principal's objective is to design a compensation scheme $t: \Omega \to \mathbb{R}_{\ge 0}$ (a contract mapping observed outcomes to monetary payments) that maximizes the principal's expected net profit while aligning the agent's incentive to select a high-effort action.

---

## 2. Mathematical Formalization

### 2.1 The Principal-Agent Hidden Action Model
Let:
- $A = \{a_1, \dots, a_k\}$ be the set of possible actions available to the agent.
- $c: A \to \mathbb{R}_{\ge 0}$ be the agent's private cost of exerting action $a \in A$.
- $\Omega = \{o_1, \dots, o_m\}$ be the set of observable outcomes, with associated rewards $r(o) \ge 0$ to the principal.
- $F(a) \in \Delta(\Omega)$ be the probability distribution over outcomes when action $a$ is taken: $F_j(a) = \Pr[o_j \mid a]$.

A contract is a payment schedule $t = (t_1, \dots, t_m) \in \mathbb{R}_{\ge 0}^m$, where $t_j$ is paid to the agent if outcome $o_j$ is realized.

**Agent's Problem (Incentive Compatibility & Individual Rationality)**:
The agent evaluates expected utility:
$$u(a, t) = \sum_{j=1}^m F_j(a) t_j - c(a)$$
The agent chooses action $a^* \in A$ maximizing $u(a, t)$, subject to Individual Rationality ($\text{IR}$): $u(a^*, t) \ge 0$.

**Principal's Problem**:
The principal receives expected payoff:
$$\Pi(a, t) = \sum_{j=1}^m F_j(a) (r_j - t_j)$$
The principal solves:
$$\max_{t \ge 0, a^* \in A} \Pi(a^*, t) \quad \text{s.t.} \quad a^* \in \arg\max_{a \in A} u(a, t) \quad \text{and} \quad u(a^*, t) \ge 0$$

### 2.2 Linear vs. Optimal Contracts
While the mathematically optimal contract for a specific distribution can be solved via linear programming for each candidate action $a^*$, real-world principals overwhelmingly use **linear contracts**: $t_j = \alpha \cdot r_j$ for some commission rate $\alpha \in [0, 1]$.

**Theorem (Dütting, Roughgarden, Talgam-Cohen, EC 2019).** In single-agent environments with general action spaces, the best linear contract achieves at least a $1/e \approx 0.368$ fraction of the revenue of the optimal, possibly highly complex, non-linear contract. Under additional natural conditions (such as cost-monotone hazard rates), linear contracts achieve at least a $1/2$ approximation.

---

## 3. Computational Algorithms & Complexity

- **Single-Agent Contract LP**: For each candidate action $a_k \in A$, checking whether $a_k$ can be incentivized and computing the cheapest contract is an LP with $m$ variables and $k$ constraints. Overall complexity: $O(k \cdot \text{LP}(m, k))$.
- **Combinatorial Contracts**: When the agent chooses subsets of actions (e.g. effort across multiple tasks), the action space size is $2^k$. Computing the optimal contract is **NP-hard** in general, requiring approximation algorithms based on submodular and XOS valuation functions (Dütting et al. 2021).

---

## 4. Enterprise Applications

- **Uber / Gig-Economy Surge Contracts**: Structuring dynamic driver bonuses and commission rates to induce drivers to position themselves in high-demand zones despite spatial travel costs.
- **Supply-Chain Procurement & Revenue-Sharing**: Designing incentive-compatible royalty agreements between manufacturers and retailers to prevent double marginalization.
- **Outsourced Cloud & AI Inference Verification**: Paying distributed worker nodes based on probabilistic spot-checks and verifiable proof outputs.
