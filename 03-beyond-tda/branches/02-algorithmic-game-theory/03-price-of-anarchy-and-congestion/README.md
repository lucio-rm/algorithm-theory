# Sub-Branch 02.3 — Price of Anarchy and Congestion Games

> **Parent Branch**: [Algorithmic Game Theory](../README.md)  
> **Companion Module**: [`game_theory_algorithms.py`](../game_theory_algorithms.py) (`CongestionGamePoA`, `RoughgardenSmoothnessVerifier`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

If every commuter picks the fastest route to work independently, does the city reach minimal total travel time? Almost never! Each driver ignores the congestion delay their own car imposes on everyone else sharing the same highway (**negative externality**). Worse yet, **Braess's Paradox** shows that building a brand-new zero-latency shortcut road can actually make *every single driver's commute slower*!

The **Price of Anarchy (PoA)** measures the worst-case ratio between the total social cost at a selfish Nash equilibrium and the central planner's social optimum. Remarkably, Tim Roughgarden's **$(\lambda, \mu)$-Smoothness Framework** proves a clean $4/3$ bound for linear congestion networks that automatically carries over—without changing a single line of the proof—from pure Nash equilibria to mixed Nash, correlated equilibria, and even chaotic **no-regret learning** dynamics!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $G = (V, E),\, \ell_e : \mathbb{R}_{\ge 0} \to \mathbb{R}_{\ge 0}$ | Network with non-decreasing edge latency functions $\ell_e(x)$ (affine: $\ell_e(x) = a_e x + b_e$, $a_e, b_e \ge 0$). |
| $s = (s_1, \dots, s_n)$ | Strategy profile ($s_i \in \mathcal{P}_i$ is player $i$'s chosen path); $x_e(s)$ is total flow on edge $e$. |
| $C_i(s) = \sum_{e \in s_i} \ell_e(x_e(s))$ | Private latency cost experienced by player $i$. |
| $C(s) = \sum_{i=1}^n C_i(s) = \sum_{e \in E} x_e(s) \ell_e(x_e(s))$ | Total social latency cost across all players. |
| $\text{PoA}$ | Worst-case ratio $\sup_{s \in \text{NE}} C(s) / C(s^*)$ where $s^*$ minimizes $C(\cdot)$. |
| $(\lambda, \mu)$-smoothness | Inequality $\sum_{i=1}^n C_i(s_i^*, s_{-i}) \le \lambda C(s^*) + \mu C(s)$ holding for *all* pairs $(s, s^*)$ ($\lambda > 0, \mu < 1$). |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Roughgarden's $(\lambda, \mu)$-Smoothness Extension Theorem (2009 / 2015)
**Theorem 3.1 (Roughgarden, *STOC* 2009 / *J. ACM* 2015).** *If a cost-minimization game is $(\lambda, \mu)$-smooth ($\lambda > 0, \mu < 1$), then **every** Coarse Correlated Equilibrium $\sigma \in \Delta(S)$ (and hence every Pure Nash, Mixed Nash, and Correlated Equilibrium) satisfies:*
$$\mathbb{E}_{s \sim \sigma}[C(s)] \le \frac{\lambda}{1 - \mu} C(s^*).$$

*Proof (Step-by-Step — 4 Lines!).*
1. Let $\sigma \in \Delta(S)$ be any CCE, and fix a socially optimal profile $s^* = (s_1^*, \dots, s_n^*)$. By the definition of a CCE, no player $i$ can reduce their expected cost by unilaterally committing to $s_i^*$:
   $$\mathbb{E}_{s \sim \sigma}[C_i(s)] \le \mathbb{E}_{s \sim \sigma}[C_i(s_i^*, s_{-i})] \quad \forall i \in \{1, \dots, n\}.$$
2. Summing over all $i = 1, \dots, n$ and applying Linearity of Expectation:
   $$\mathbb{E}_{s \sim \sigma}[C(s)] = \sum_{i=1}^n \mathbb{E}_{s \sim \sigma}[C_i(s)] \le \mathbb{E}_{s \sim \sigma}\!\left[\sum_{i=1}^n C_i(s_i^*, s_{-i})\right].$$
3. Applying $(\lambda, \mu)$-smoothness pointwise for every realized profile $s$ in the support of $\sigma$:
   $$\mathbb{E}_{s \sim \sigma}[C(s)] \le \mathbb{E}_{s \sim \sigma}\big[\lambda C(s^*) + \mu C(s)\big] = \lambda C(s^*) + \mu \mathbb{E}_{s \sim \sigma}[C(s)].$$
4. Subtracting $\mu \mathbb{E}_{s \sim \sigma}[C(s)]$ from both sides and dividing by $1 - \mu > 0$ yields $\mathbb{E}_{s \sim \sigma}[C(s)] \le \frac{\lambda}{1 - \mu} C(s^*)$. $\blacksquare$

### B. Exact $\text{PoA} = 4/3$ for Non-Atomic Affine Routing & $5/2$ for Atomic Affine Games
1. **Non-atomic (infinitesimal) affine routing** ($\ell_e(x) = a_e x + b_e$): Using the scalar inequality $y (a x + b) \le \frac{1}{4} x(ax + b) + y(ay + b)$? Wait: let's check! $(y - x/2)^2 \ge 0 \iff y^2 - x y + x^2/4 \ge 0 \iff x y \le y^2 + \frac{1}{4} x^2$!
   Check directly: $y \ell_e(x) = a_e x y + b_e y \le a_e (y^2 + \frac{1}{4} x^2) + b_e y = (a_e y^2 + b_e y) + \frac{1}{4} a_e x^2 \le y \ell_e(y) + \frac{1}{4} x \ell_e(x)$!
   Summing over all edges proves $(1, 1/4)$-smoothness, giving $\text{PoA} \le \frac{1}{1 - 1/4} = \mathbf{4/3}$!
2. **Atomic (discrete integer-car) affine routing**: Here a player shifting onto edge $e$ sees latency $a_e(x_e + 1) + b_e$ instead of $a_e x_e + b_e$, altering the scalar bound to $y(x + 1) \le \frac{5}{3} y^2 + \frac{1}{3} x^2$ for integers $x, y \ge 0$ (check: $3 y^2 + 3 y x + 3 y$? Wait: $\frac{5}{3} y^2 + \frac{1}{3} x^2 - y(x+1) = \frac{1}{3}(5 y^2 - 3 x y - 3 y + x^2) = \frac{1}{3}\big((x - \frac{3}{2}y)^2 + \frac{11}{4} y^2 - 3y\big)$, which is $\ge 0$ for all integers $y \in \mathbb{Z}_{\ge 0}$ since at $y = 1$ we only need $(x - 1.5)^2 \ge 0.25$, always true for integer $x$!). Thus atomic affine congestion games are $(5/3, 1/3)$-smooth, giving $\text{PoA} \le \frac{5/3}{1 - 1/3} = \mathbf{5/2}$ (tight, Christodoulou–Koutsoupias 2005)!

---

## 4. Worked Numerical Trace

Trace **Braess's Paradox** on a 4-vertex Wheatstone network with $1$ unit of non-atomic flow from $s$ to $t$:
- Edge latencies: $\ell(s, u) = x$, $\ell(u, t) = 1$, $\ell(s, v) = 1$, $\ell(v, t) = x$.
1. **Before Shortcut**: Two disjoint paths $P_1 = (s \to u \to t)$ and $P_2 = (s \to v \to t)$.
   - By symmetry, Wardrop equilibrium puts $0.5$ flow on $P_1$ and $0.5$ on $P_2$.
   - Latency on both paths: $0.5 + 1.0 = \mathbf{1.50}$ (which also equals the social optimum!).
2. **After Adding Free Bridge $(u, v)$ with $\ell(u, v) = 0$**:
   - Consider the new zig-zag path $P_3 = (s \to u \to v \to t)$ of latency $x_{su} + 0 + x_{vt}$.
   - Even if $x_{su} = 1$ and $x_{vt} = 1$, $P_3$ has latency $1 + 0 + 1 = 2$, while $P_1$ and $P_2$ have latency $\ge 2$! In fact, whenever $x_{su} < 1$, $P_3$ strictly dominates $P_2$ ($x_{su} + x_{vt} < 1 + x_{vt}$), and whenever $x_{vt} < 1$, $P_3$ strictly dominates $P_1$ ($x_{su} + x_{vt} < x_{su} + 1$).
   - **Unique Equilibrium**: $100\%$ of flow takes $P_3 = s \to u \to v \to t$, giving latency $1 + 0 + 1 = \mathbf{2.00}$ for every commuter!
   - **Price of Anarchy**: Removing/closing $(u, v)$ recovers $1.50$, so $\text{PoA} = \frac{2.00}{1.50} = \frac{4}{3}$, hitting the exact $(1, 1/4)$-smoothness upper bound!

---

## 5. Complexity Comparison Table

| Routing Model / Latency Class | Pure / Wardrop PoA | Smoothness Parameters $(\lambda, \mu)$ | CCE / No-Regret PoA |
| :--- | :--- | :--- | :--- |
| **Non-Atomic Affine ($\ell_e(x) = a_e x + b_e$)** | $4/3$ (Roughgarden–Tardos 2002) | $(1, 1/4)$ | $4/3$ |
| **Non-Atomic Polynomial Degree $d$** | $\Theta(d / \ln d)$ | Optimal $(\lambda, \mu)$ | $\Theta(d / \ln d)$ |
| **Atomic Affine (Integer Players)** | $5/2$ (Christodoulou–Koutsoupias) | $(5/3, 1/3)$ | $5/2$ |
| **Pigovian Marginal Cost Tolls** | **$1$** ($\tau_e = x_e^* \ell_e'(x_e^*)$) | Exact welfare alignment | $1$ |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Ignoring Integer Discretization ($4/3$ vs. $5/2$)**: Applying the non-atomic $4/3$ bound to discrete unsplittable packets/drivers fails! A 4-player atomic affine game (Christodoulou–Koutsoupias 2005) attains exact $\text{PoA} = 5/2 = 2.5 > 1.333$ because discrete players cannot split fractionally.
2. **Naive Capacity Expansion (Braess Trap)**: Adding capacity to bottleneck edges without checking equilibrium shift can worsen network delay; conversely, Pigovian edge tolls $\tau_e = x_e^* \ell_e'(x_e^*)$ restore $\text{PoA} = 1$.
3. **Python Implementation Walkthrough ([`game_theory_algorithms.py`](../game_theory_algorithms.py))**:
   - `CongestionGamePoA` & `RoughgardenSmoothnessVerifier`: Simulates atomic/non-atomic congestion equilibria, Braess networks, and verifies $(\lambda, \mu)$-smoothness bounds directly.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`network-flows`](../../../../01-core-tda/network-flows/README.md) | [`kelly1998rate`](../../../../docs/bibliography.md).
- **Verified References**: Roughgarden (2015, DOI `10.1145/2806883`); Nisan et al. (2007, DOI `10.1017/CBO9780511800481`).
- **Mastery Check**:
  - [ ] Prove Roughgarden's Smoothness Theorem ($\mathbb{E}[C(s)] \le \frac{\lambda}{1-\mu} C(s^*)$) for all CCEs in 4 lines.
  - [ ] Derive $(1, 1/4)$-smoothness for non-atomic affine latencies and $(5/3, 1/3)$-smoothness for atomic affine latencies.
  - [ ] Trace Braess's Paradox on the Wheatstone network and verify $\text{PoA} = 4/3$.
  - [ ] Derive Pigovian marginal-cost tolls $\tau_e = x_e^* \ell_e'(x_e^*)$ forcing Wardrop equilibrium to match the social optimum.
