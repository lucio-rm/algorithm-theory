# Sub-Branch 19.2: Continuous Greedy and Multilinear Relaxations

**Parent Branch**: [`../`](../README.md) (Operations Research and Combinatorial Optimization)  
**Classification**: Central Algorithmic Discipline  
**Difficulty**: Level 4 (Advanced Disciplinary Sub-Branch)

---

## 1. Submodular Maximization under Constraints
Maximizing a monotone submodular function $f$ subject to a cardinality constraint $|S| \le k$ is NP-hard, but the discrete greedy algorithm achieves $(1 - 1/e) \approx 0.632$ approximation (Nemhauser, Wolsey, Fisher 1978).

When constraints become more complex (e.g. general matroid independence constraint $\mathcal{I}$ or knapsack constraints), the discrete greedy algorithm fails, dropping to $1/2$ or worse.

---

## 2. The Multilinear Relaxation & Continuous Greedy
The **multilinear extension** $F: [0, 1]^V \to \mathbb{R}$ is defined as the expected value under independent Bernoulli sampling:
$$F(x) = \mathbb{E}_{S \sim x}[f(S)] = \sum_{S \subseteq V} f(S) \prod_{i \in S} x_i \prod_{j \notin S} (1 - x_j)$$
Although $F$ is neither convex nor concave, its second cross-derivatives satisfy $\frac{\partial^2 F}{\partial x_i \partial x_j} \le 0$ (directionally concave).

### 2.1 The Continuous Greedy Algorithm (Călinescu et al. 2011)
Integrates a continuous differential equation from time $t = 0$ ($x(0) = 0$) to $t = 1$:
$$\frac{dx}{dt} = v(t) = \arg\max_{v \in P} \langle v, \nabla F(x(t)) \rangle$$
Because $P$ is a matroid polytope, maximizing $\langle v, \nabla F(x) \rangle$ is a linear program over a matroid, solved greedily in $O(n \log n)$ time.
At $t = 1$, $F(x(1)) \ge (1 - 1/e) \cdot \text{OPT}$.

### 2.2 Pipage & Swap Rounding
Converts the fractional point $x(1) \in P$ into an integral independent set $S$ without losing any objective value in expectation.

---

## 3. Recommended Readings
- Nemhauser, Wolsey, Fisher (1978) — *An analysis of approximations for maximizing submodular set functions*. Math. Prog.
- Călinescu, Chekuri, Pál, Vondrák (2011) — *Maximizing a Monotone Submodular Function Subject to a Matroid Constraint*. SIAM J. Comput. 40(6).
- Vondrák (2008) — *Optimal approximation for submodular maximization over a matroid*. STOC 2008.
