# Sub-Branch 01.1: General Equilibrium and Markets

**Parent Branch**: [`../`](../README.md) (Economics and Market Design)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

In general equilibrium theory, market prices emerge endogenously from the interaction of independent agents seeking to maximize utility subject to budgetary constraints. Unlike partial equilibrium analysis, which examines isolated markets holding external factors fixed, general equilibrium models the mutual feedback across all interrelated goods in the economy simultaneously.

The central computational problem is: given agent utility functions $u_i$ and initial endowments $e_i$ (or budgets $w_i$), compute a price vector $p^*$ and allocations $x^*$ such that:
1. Every consumer chooses their optimal bundle within their budget.
2. Total demand does not exceed total supply for every good (market clears).
3. Goods with excess supply have zero price (free goods).

---

## 2. Mathematical Formalization

### 2.1 The Arrow-Debreu Excess Demand Function
For a price vector $p \in \Delta = \{p \in \mathbb{R}_{\ge 0}^m : \sum_j p_j = 1\}$, the demand correspondence of agent $i$ is:
$$x_i(p) = \arg\max \left\{ u_i(x_i) : x_i \ge 0, \; \langle p, x_i \rangle \le \langle p, e_i \rangle \right\}$$
The aggregate excess demand function is:
$$z(p) = \sum_{i=1}^n (x_i(p) - e_i)$$

**Theorem (Walras' Law).** For any price vector $p$, the total value of excess demand is zero:
$$\langle p, z(p) \rangle = \sum_{j=1}^m p_j z_j(p) = 0$$

*Proof.* For each agent $i$, local non-satiation implies the budget constraint holds with equality: $\langle p, x_i(p) \rangle = \langle p, e_i \rangle$. Subtracting $\langle p, e_i \rangle$ yields $\langle p, x_i(p) - e_i \rangle = 0$. Summing over all $i = 1, \dots, n$ gives $\langle p, z(p) \rangle = 0$. $\blacksquare$

### 2.2 Eisenberg-Gale KKT Formulation
In a Fisher market with budgets $w_i > 0$, unit supplies $s_j = 1$, and linear utilities $u_i(x_i) = \sum_j u_{ij} x_{ij}$, the Eisenberg-Gale convex program is:
$$\max_{x \ge 0} \sum_{i=1}^n w_i \ln\left( \sum_{j=1}^m u_{ij} x_{ij} \right) \quad \text{s.t.} \quad \sum_{i=1}^n x_{ij} \le 1 \quad \forall j \in M$$

Introducing Lagrange multipliers $p_j \ge 0$ for the supply constraints, the Lagrangian is:
$$\mathcal{L}(x, p) = \sum_{i=1}^n w_i \ln\left( \sum_{j=1}^m u_{ij} x_{ij} \right) + \sum_{j=1}^m p_j \left( 1 - \sum_{i=1}^n x_{ij} \right)$$
Differentiating with respect to $x_{ij}$:
$$\frac{\partial \mathcal{L}}{\partial x_{ij}} = \frac{w_i u_{ij}}{\sum_k u_{ik} x_{ik}} - p_j \le 0$$
with complementary slackness $x_{ij} \left( \frac{w_i u_{ij}}{u_i(x_i)} - p_j \right) = 0$.
Thus, whenever $x_{ij} > 0$:
$$\frac{u_{ij}}{p_j} = \frac{u_i(x_i)}{w_i} = \max_k \frac{u_{ik}}{p_k}$$
This proves that the dual multipliers $p_j$ are precisely the competitive market clearing prices!

---

## 3. Computational Algorithms & Complexity

1. **Proportional Response Dynamics (Wu-Zhang 2007)**:
   - Buyers adjust their spending $b_{ij} = p_j x_{ij}$ proportionally to the bang-per-buck ratio $u_{ij} / p_j$.
   - Prices update via $p_j = \sum_i b_{ij} / s_j$.
   - Converges to the unique market equilibrium in polynomial iterations for linear Fisher markets.
2. **Ellipsoid and Interior-Point Solvers**:
   - Because the Eisenberg-Gale objective is strictly concave and the feasible region is a polytope, interior-point methods compute an $\varepsilon$-approximate equilibrium in $\tilde{O}(m^{3.5} \log(1/\varepsilon))$ arithmetic operations.
3. **Hardness in General Exchange Economies**:
   - For Leontief utility functions ($u_i(x) = \min_j \{x_{ij} / a_{ij}\}$), computing a Walrasian equilibrium is **PPAD-complete** (Codenotti et al. 2005).

---

## 4. Enterprise Applications

- **Spatial Surge Pricing (Uber)**: Resolving spatial supply-demand imbalances via tatonnement price adjustments across hexagonal spatial cells (H3 grid).
- **Constant Function Market Makers (Uniswap / Balancer)**: Geometric mean and multi-token invariant formulas acting as automated, continuous Fisher market clearing engines on Ethereum.
