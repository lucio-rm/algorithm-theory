# Sub-Branch 01.1 — General Equilibrium and Markets

> **Parent Branch**: [Economics and Market Design](../README.md)  
> **Companion Module**: [`market_design.py`](../market_design.py) (`FisherMarket`, `CobbDouglasMarket`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

In a decentralized economy with many buyers and goods, there is no central planner dictating who gets what. Instead, prices act as a shared coordination signal: if demand for a good exceeds supply, its price rises; if supply exceeds demand, its price falls (and any good with leftover supply must cost zero). A **competitive (Walrasian) equilibrium** is a price vector and allocation where every buyer independently maximizes their own happiness within their budget, and every scarce good clears cleanly.

Historically, Arrow and Debreu (1954) proved that such equilibria exist under convexity using Kakutani's fixed-point theorem—an existential proof that gave no efficient algorithm. Modern algorithmic market design resolves this via convex optimization (the Eisenberg–Gale program for Fisher markets), iterative bidding dynamics (Proportional Response), and complexity separations showing when market clearing is in $\mathbf{P}$ versus $\mathbf{PPAD}$-complete.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $N = \{1, \dots, n\},\, M = \{1, \dots, m\}$ | Finite sets of buyers ($n$) and divisible goods ($m$). |
| $p \in \mathbb{R}_{\ge 0}^m$ | Non-negative price vector; often normalized to simplex $\Delta = \{p \ge 0 : \sum_{j=1}^m p_j = 1\}$. |
| $e_i \in \mathbb{R}_{\ge 0}^m,\, w_i > 0$ | Initial endowment vector of agent $i$ (Arrow–Debreu) or fixed monetary budget $w_i$ (Fisher market). |
| $x_i \in \mathbb{R}_{\ge 0}^m$ | Allocation bundle received by buyer $i$; $x_{ij}$ is units of good $j$ assigned to buyer $i$. |
| $u_i : \mathbb{R}_{\ge 0}^m \to \mathbb{R}_{\ge 0}$ | Utility function of buyer $i$; linear utility $u_i(x_i) = \sum_{j=1}^m u_{ij} x_{ij}$ with $u_{ij} \ge 0$. |
| $s_j > 0$ | Total available supply of good $j$ (normalized to $s_j = 1$ in standard Fisher markets). |
| $z(p) = \sum_{i=1}^n (x_i(p) - e_i)$ | Aggregate excess demand vector at prices $p$. |

- **Fisher Market Equilibrium**: Given budgets $w \in \mathbb{R}_{>0}^n$ and supplies $s \in \mathbb{R}_{>0}^m$, find $(p^*, x^*)$ such that:
  1. *Buyer Optimality*: $x_i^* \in \arg\max \{ u_i(x_i) : x_i \ge 0, \; \langle p^*, x_i \rangle \le w_i \}$ for all $i \in N$.
  2. *Market Clearing*: $\sum_{i=1}^n x_{ij}^* \le s_j$ for all $j \in M$, and $p_j^* \left(s_j - \sum_{i=1}^n x_{ij}^*\right) = 0$.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Walras' Law (Arrow–Debreu Identity)
**Theorem 3.1.** *If every agent $i \in N$ satisfies local non-satiation (more of any strictly desired good strictly increases utility), then for every price vector $p \in \mathbb{R}_{>0}^m$ and optimal demands $x_i(p)$, $\langle p, z(p) \rangle = 0$.*

*Proof (Step-by-Step).*
1. Suppose for contradiction that $\langle p, x_i(p) \rangle < \langle p, e_i \rangle$ for some agent $i$. Let $\delta = \langle p, e_i \rangle - \langle p, x_i(p) \rangle > 0$.
2. Consider the open ball $B_\varepsilon(x_i(p))$ with $\varepsilon = \delta / \|p\|_2$. For any $x' \in B_\varepsilon(x_i(p))$, Cauchy–Schwarz gives $\langle p, x' - x_i(p) \rangle \le \|p\|_2 \|x' - x_i(p)\|_2 < \delta$, so $\langle p, x' \rangle < \langle p, e_i \rangle$: every point in $B_\varepsilon$ is budget-feasible.
3. By local non-satiation, there exists $x' \in B_\varepsilon(x_i(p))$ with $u_i(x') > u_i(x_i(p))$, contradicting optimality of $x_i(p)$.
4. Therefore $\langle p, x_i(p) - e_i \rangle = 0$ for every $i \in N$. Summing over $i = 1, \dots, n$ yields $\langle p, z(p) \rangle = 0$. $\blacksquare$

### B. Eisenberg–Gale Convex Program & KKT Market Clearing (1959)
For linear Fisher markets ($s_j = 1$), consider maximizing the budget-weighted Nash Social Welfare:
$$\max_{x \ge 0} \sum_{i=1}^n w_i \ln\!\left(\sum_{j=1}^m u_{ij} x_{ij}\right) \quad \text{s.t.} \quad \sum_{i=1}^n x_{ij} \le 1 \quad \forall j \in M.$$

*Proof that Optimal KKT Multipliers Equal Equilibrium Prices.*
1. The objective $\sum_i w_i \ln(\cdot)$ is concave (composition of non-decreasing concave $\ln$ with linear function) over a compact polyhedron; Slater's condition holds strictly when each buyer has $u_{ij} > 0$ for some good, so KKT conditions are necessary and sufficient for global optimality.
2. Introduce dual multipliers $p_j \ge 0$ for supply constraints and $\mu_{ij} \ge 0$ for non-negativity $x_{ij} \ge 0$:
   $$\mathcal{L}(x, p, \mu) = \sum_{i=1}^n w_i \ln(u_i(x_i)) + \sum_{j=1}^m p_j \!\left(1 - \sum_{i=1}^n x_{ij}\right) + \sum_{i,j} \mu_{ij} x_{ij}.$$
3. Stationarity $\frac{\partial \mathcal{L}}{\partial x_{ij}} = 0$ yields $\frac{w_i u_{ij}}{u_i(x_i)} - p_j + \mu_{ij} = 0$. Since $\mu_{ij} \ge 0$ and $\mu_{ij} x_{ij} = 0$:
   $$\frac{u_{ij}}{p_j} \le \frac{u_i(x_i)}{w_i} \quad \forall j, \qquad \text{with equality whenever } x_{ij} > 0.$$
4. Thus buyer $i$ spends money *only* on goods maximizing their bang-per-buck ratio $\frac{u_{ij}}{p_j}$! Multiplying $\frac{w_i u_{ij}}{u_i(x_i)} = p_j$ by $x_{ij}$ and summing over $j$ gives $\sum_{j=1}^m p_j x_{ij} = w_i \frac{\sum_j u_{ij} x_{ij}}{u_i(x_i)} = w_i$, proving every buyer exhausts their exact budget $w_i$. Complementary slackness $p_j (1 - \sum_i x_{ij}) = 0$ enforces market clearing. $\blacksquare$

---

## 4. Worked Numerical Trace

Consider a 2-buyer, 2-good linear Fisher market with budgets $w = (6, 4)$, unit supplies $s = (1, 1)$, and utility matrix:
$$U = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix} \quad \text{(row 1: Buyer 1, row 2: Buyer 2)}.$$

1. **Exact Equilibrium via Eisenberg–Gale KKT**:
   - Assign $x_1^* = (1, 0)$ and $x_2^* = (0, 1)$, clearing both goods completely.
   - Budget exhaustion forces $p_1^* = w_1 = 6$ and $p_2^* = w_2 = 4$.
   - Bang-per-buck verification:
     - Buyer 1: $\frac{u_{11}}{p_1^*} = \frac{3}{6} = 0.5 > \frac{u_{12}}{p_2^*} = \frac{1}{4} = 0.25$ (strictly prefers good 1).
     - Buyer 2: $\frac{u_{22}}{p_2^*} = \frac{2}{4} = 0.5 > \frac{u_{21}}{p_1^*} = \frac{1}{6} \approx 0.167$ (strictly prefers good 2).
   - Equilibrium Nash Social Welfare objective: $6 \ln 3 + 4 \ln 2 \approx 9.3643$.
2. **Proportional Response Dynamics Trace**:
   - Initialize equal bids $b_1^{(0)} = (3, 3)$, $b_2^{(0)} = (2, 2) \implies p^{(0)} = (5, 5)$.
   - Allocations $x_{ij}^{(0)} = b_{ij}^{(0)} / p_j^{(0)}$: $x_1^{(0)} = (0.6, 0.6)$, $x_2^{(0)} = (0.4, 0.4)$; utilities $v_1^{(0)} = 3(0.6) + 1(0.6) = 2.4$, $v_2^{(0)} = 1(0.4) + 2(0.4) = 1.2$.
   - Proportional bid update $b_{ij}^{(1)} = w_i \frac{u_{ij} x_{ij}^{(0)}}{v_i^{(0)}}$:
     - $b_1^{(1)} = 6 \cdot \left(\frac{1.8}{2.4}, \frac{0.6}{2.4}\right) = (4.5, 1.5)$,
     - $b_2^{(1)} = 4 \cdot \left(\frac{0.4}{1.2}, \frac{0.8}{1.2}\right) = (1.333, 2.667)$.
   - Updated prices: $p^{(1)} = (5.833, 4.167)$, moving directly toward $p^* = (6, 4)$ in a single step!

---

## 5. Complexity Comparison Table

| Market Setting / Utility Class | Algorithm / Method | Complexity / Convergence Rate | Status |
| :--- | :--- | :--- | :--- |
| **Linear Fisher Market** | Devanur–Papadimitriou–Saberi–Vazirani (DPSV) | $O((n+m)^4 \log U_{\max})$ exact combinatorial | $\mathbf{P}$ |
| **Linear Fisher / Cobb–Douglas** | Interior-Point on Eisenberg–Gale | $\tilde{O}((nm)^{3.5} \log(1/\varepsilon))$ | $\mathbf{P}$ |
| **Linear Fisher Market** | Proportional Response Dynamics (Zhang 2011) | $O(1/\varepsilon)$ decentralized iterations | $\mathbf{P}$ (distributed) |
| **Arrow–Debreu Leontief Utilities** | Path-following / Lemke–Howson style | $\mathbf{PPAD}$-complete (Codenotti et al. 2005) | Intractable (worst case) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Zero-Utility / Disconnected Buyers**: If some buyer $i$ has $u_{ij} = 0$ for all $j$, or a subset of goods has zero demand from all buyers, $\ln(u_i(x_i))$ blows up to $-\infty$; markets require every buyer to value at least one good positively and every good to be desired by at least one buyer.
2. **Non-Gross-Substitutes Instability**: Under Leontief or complementary utilities ($u_i(x) = \min(x_{i1}, x_{i2})$), discrete tâtonnement can oscillate perpetually and fail to converge, explaining the $\mathbf{PPAD}$-completeness barrier.
3. **Python Implementation Walkthrough ([`market_design.py`](../market_design.py))**:
   - `FisherMarket`: Implements iterative Proportional Response updates and verifies KKT bang-per-buck ratios and market clearing tolerances.
   - `CobbDouglasMarket`: Solves closed-form CES/Cobb–Douglas market equilibria where spending shares $b_{ij} = w_i \alpha_{ij}$ yield exact analytical equilibrium prices $p_j = \sum_i w_i \alpha_{ij} / s_j$.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`linear-programming`](../../../../01-core-tda/linear-programming/README.md) | [`continuous-optimization-and-manifolds`](../../05-continuous-optimization-and-manifolds/README.md).
- **Verified References**: Arrow & Debreu (1954, *Econometrica*); Eisenberg & Gale (1959, *Ann. Math. Statist.*); Nisan et al. (2007, *Algorithmic Game Theory*, DOI `10.1017/CBO9780511800481`).
- **Mastery Check**:
  - [ ] Prove Walras' Law $\langle p, z(p) \rangle = 0$ from local non-satiation and Cauchy–Schwarz.
  - [ ] Derive the Eisenberg–Gale Lagrangian and show why dual prices $p_j^*$ enforce equalized bang-per-buck.
  - [ ] Compute by hand two iterations of Proportional Response on a $2 \times 2$ linear Fisher market.
  - [ ] Explain why Cobb–Douglas markets clear in closed form while Leontief exchange economies become $\mathbf{PPAD}$-complete.
