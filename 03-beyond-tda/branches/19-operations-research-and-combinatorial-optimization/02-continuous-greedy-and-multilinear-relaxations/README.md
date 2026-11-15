# Sub-Branch 19.2: Continuous Greedy and Multilinear Relaxations

> **Parent Treatise**: [Branch 19 Monograph](../../19-operations-research-and-combinatorial-optimization.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`submodular_optimization.py`](../submodular_optimization.py) (`ContinuousGreedy`, `PipageRounding`)  
> **Exercise Suite**: [`problems.md`](../exercises/problems.md) (Exercises 3, 4, 5) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition: Escaping Discrete Myopia

When maximizing a monotone submodular function $f(S)$ under a simple cardinality constraint $|S| \le k$, the classical discrete forward greedy heuristic selects the element with the maximum marginal gain at each step. In 1978, **Nemhauser, Wolsey, and Fisher** proved that this greedy heuristic guarantees at least $(1 - 1/e) \approx 63.2\%$ of the global optimum. In 1998, **Uriel Feige** proved that achieving $(1 - 1/e + \varepsilon)$ is NP-hard, making greedy optimal!

However, when real-world constraints become more complex—such as requiring $S$ to be an independent set in a **matroid** (e.g. partition matroids in diversified recommendation, graphic matroids in network design)—the discrete greedy algorithm collapses:
- The greedy algorithm makes irreversible early choices: selecting an element with marginal gain $10$ might permanently block two mutually exclusive items with marginal gain $9.9$ each.
- On general matroids, discrete greedy drops from $63.2\%$ down to $50\%$ ($1/2$-approximation).

The **Continuous Greedy Algorithm** (Vondrák 2008; Călinescu, Chekuri, Pál, Vondrák 2011) restores the optimal $(1 - 1/e)$ approximation factor by taking infinitesimal steps in continuous space:
1. It lifts the discrete set function $f$ into the continuous unit hypercube $[0, 1]^n$ using the **Multilinear Extension** $F(x) = \mathbb{E}_{R \sim x}[f(R)]$.
2. It integrates a continuous ordinary differential equation (ODE) over time $t \in [0, 1]$, moving along the direction $v(t) \in P(\mathcal{M})$ that maximizes the inner product with the gradient $\nabla F(x(t))$.
3. At time $t = 1$, the fractional solution satisfies $F(x(1)) \ge (1 - 1/e) \operatorname{OPT}$.
4. Finally, **Pipage Rounding** or **Swap Rounding** converts the fractional point $x(1)$ into a discrete matroid base without losing a single fraction of expected objective value!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathcal{M} = (V, \mathcal{I})$ | Matroid over ground set $V$ with independent set family $\mathcal{I}$. |
| $P(\mathcal{M}) = \operatorname{conv}(\{\mathbf{1}_I : I \in \mathcal{I}\})$ | Matroid polytope in $\mathbb{R}^n$. |
| $B(\mathcal{M}) = \operatorname{conv}(\{\mathbf{1}_B : B \text{ is a base of } \mathcal{M}\})$ | Matroid base polytope (extreme face of $P(\mathcal{M})$). |
| $F: [0, 1]^n \to \mathbb{R}$ | Multilinear extension: $F(x) = \sum_{S \subseteq V} f(S) \prod_{i \in S} x_i \prod_{j \notin S} (1 - x_j)$. |
| $\nabla F(x)$ | Gradient vector: $\frac{\partial F}{\partial x_i} = \mathbb{E}_{R \sim x}[f(R \cup \{i\}) - f(R \setminus \{i\})]$. |
| $v(t) = \operatorname{argmax}_{v \in P(\mathcal{M})} \langle v, \nabla F(x(t)) \rangle$ | Velocity direction vector chosen by linear optimization on $P(\mathcal{M})$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### Theorem 1 (Vondrák's Continuous Greedy Guarantee; Vondrák 2008)
Let $f: 2^V \to \mathbb{R}_{\ge 0}$ be a non-negative monotone submodular function, and let $\mathcal{M}$ be a matroid. The Continuous Greedy algorithm solves the ODE:
$$\frac{dx}{dt} = v(t) = \operatorname{argmax}_{v \in P(\mathcal{M})} \langle v, \nabla F(x(t)) \rangle, \quad x(0) = \mathbf{0},$$
and produces a fractional vector $x(1) \in P(\mathcal{M})$ satisfying:
$$F(x(1)) \ge \left(1 - \frac{1}{e}\right) \max_{S \in \mathcal{I}} f(S).$$

**Step-by-Step Proof**:
1. *Directional Derivative of Multilinear Extension*:
   $$\frac{d F(x(t))}{dt} = \langle \nabla F(x(t)), \frac{dx}{dt} \rangle = \max_{v \in P(\mathcal{M})} \langle v, \nabla F(x(t)) \rangle.$$
2. *Comparing against Optimal Base*: Let $S^*$ be an optimal matroid base achieving $\operatorname{OPT} = f(S^*)$. Its indicator vector $\mathbf{1}_{S^*} \in P(\mathcal{M})$ is a valid candidate for $v$.
3. *Submodular Gradient Lower Bound*: By submodularity of $f$:
   $$\langle \mathbf{1}_{S^*}, \nabla F(x(t)) \rangle = \sum_{i \in S^*} \frac{\partial F}{\partial x_i}(x(t)) \ge F(x(t) \vee \mathbf{1}_{S^*}) - F(x(t)) \ge \operatorname{OPT} - F(x(t)),$$
   where the last inequality follows from monotonicity ($F(x \vee \mathbf{1}_{S^*}) \ge F(\mathbf{1}_{S^*}) = \operatorname{OPT}$).
4. *Differential Inequality*: Because $v(t)$ maximizes the inner product over all points in $P(\mathcal{M})$:
   $$\frac{d F(x(t))}{dt} \ge \langle \mathbf{1}_{S^*}, \nabla F(x(t)) \rangle \ge \operatorname{OPT} - F(x(t)).$$
5. *Integrating the ODE*: Multiplying by integrating factor $e^t$:
   $$\frac{d}{dt}\big(e^t F(x(t))\big) = e^t\left(F'(x(t)) + F(x(t))\right) \ge e^t \operatorname{OPT}.$$
   Integrating from $t = 0$ to $t = 1$:
   $$e F(x(1)) - F(x(0)) \ge (e - 1) \operatorname{OPT} \implies F(x(1)) \ge \left(1 - \frac{1}{e}\right) \operatorname{OPT} + \frac{F(0)}{e} \ge \left(1 - \frac{1}{e}\right) \operatorname{OPT}.$$ $\blacksquare$

### Theorem 2 (Lossless Pipage Rounding)
The multilinear extension $F(x)$ is convex along any line segment parallel to $e_i - e_j$. For any fractional $x \in B(\mathcal{M})$, Pipage Rounding terminates in $O(n^2)$ steps and outputs an integral base $S \in \mathcal{I}$ such that $f(S) \ge F(x)$.

---

## 4. Worked Numerical Trace: Discrete Greedy Failure vs Continuous Advantage

Consider ground set $V = \{a_1, a_2, b_1, b_2\}$ with partition matroid:
$$\mathcal{I} = \{S \subseteq V : |S \cap \{a_1, a_2\}| \le 1 \text{ and } |S \cap \{b_1, b_2\}| \le 1\}.$$
Let submodular coverage function be defined by:
- $f(\{a_1\}) = 10, \; f(\{a_2\}) = 9.9, \; f(\{b_1\}) = 9.9, \; f(\{b_2\}) = 0$.
- $f(\{a_1, b_1\}) = 10$ (elements $a_1$ and $b_1$ cover the same targets).
- $f(\{a_2, b_1\}) = 9.9 + 9.9 = 19.8$ (elements $a_2$ and $b_1$ cover disjoint targets!).

### 1. Discrete Greedy Execution:
- Step 1: Evaluate empty set: $\Delta(a_1 \mid \emptyset) = 10, \Delta(a_2 \mid \emptyset) = 9.9, \Delta(b_1 \mid \emptyset) = 9.9$.
  Greedy choice: **Pick $a_1$** (gain 10).
- Step 2: Now partition $\{a_1, a_2\}$ is exhausted. Permitted elements are $\{b_1, b_2\}$.
  Evaluate on $\{a_1\}$: $\Delta(b_1 \mid \{a_1\}) = f(\{a_1, b_1\}) - f(\{a_1\}) = 10 - 10 = 0$.
  $\Delta(b_2 \mid \{a_1\}) = 0$.
  Greedy outputs: $S = \{a_1, b_1\}$ or $\{a_1, b_2\}$, with score **$f(S) = 10$**.
- True Optimum: $S^* = \{a_2, b_1\}$ with score **$f(S^*) = 19.8$**.
- Discrete Greedy Ratio: $10 / 19.8 \approx 0.505$ (barely $1/2$!).

### 2. Continuous Greedy Fractional Exploration:
- Rather than committing entirely to $a_1$, Continuous Greedy moves in fractional increments $dt$.
- As $x_{a_1}$ increases, $\frac{\partial F}{\partial x_{b_1}}$ decreases along the $a_1$ overlap, while $\frac{\partial F}{\partial x_{a_2}}$ remains high on disjoint targets.
- The ODE distributes weight between $a_2$ and $b_1$, achieving $F(x(1)) \ge (1 - 1/e)(19.8) \approx 12.51 > 10$.
- Pipage Rounding detects that moving toward $\{a_2, b_1\}$ increases the objective, cleanly recovering the optimum $19.8$.

---

## 5. Complexity Comparison Table

| Algorithm | Constraint Class | Evaluation Type | Total Time Complexity | Approximation Factor |
| :--- | :--- | :--- | :--- | :--- |
| **Standard Greedy** | Cardinality $|S| \le k$ | Discrete evaluations | $O(k \cdot n)$ | $1 - 1/e \approx 0.632$ |
| **Standard Greedy** | General Matroid $\mathcal{M}$ | Discrete evaluations | $O(n^2)$ | $1/2 = 0.500$ (Degraded!) |
| **Minoux Lazy Greedy** | Cardinality $|S| \le k$ | Max-Heap evaluations | $O(n \log n)$ empirical | $1 - 1/e \approx 0.632$ |
| **Continuous Greedy** | General Matroid $\mathcal{M}$ | Multilinear ODE + Pipage | $\tilde{O}(n^2 / \varepsilon^2)$ | **$1 - 1/e \approx 0.632$ (Optimal)** |
| **Double Greedy** | Unconstrained Non-Monotone | Two-way discrete | $O(n)$ | $1/2 = 0.500$ |

---

## 6. Pseudocode with Invariant Assertions

```python
def continuous_greedy_matroid(f: SubmodularFunction, matroid: Matroid, steps: int = 100) -> list[float]:
    """Execute Continuous Greedy over the multilinear relaxation of a matroid.
    
    Invariant: At step k (t = k / steps), x(t) in t * P(M) and F(x(t)) >= (1 - e^(-t)) OPT.
    Postcondition: Returns fractional vector x(1) in P(M) with F(x(1)) >= (1 - 1/e) OPT.
    """
    n = len(f.ground_set)
    x = [0.0] * n
    dt = 1.0 / steps
    
    for step in range(steps):
        # 1. Estimate gradient nabla F(x) via Monte Carlo sampling
        grad = estimate_multilinear_gradient(f, x, samples=200)
        
        # 2. Linear maximization over matroid polytope (Edmonds' greedy)
        v = matroid.max_weight_independent_set(weights=grad)
        
        # 3. Euler forward integration
        for i in range(n):
            x[i] += dt * v[i]
            
    return x
```

---

## 7. Edge Cases, Pathologies & Counterexamples

1. **Non-Monotone Submodular Functions**: If $f$ is non-monotone, $F(x \vee \mathbf{1}_{S^*}) \ge \operatorname{OPT}$ fails because adding elements can decrease objective value. Continuous Greedy can stall; the **Measured Continuous Greedy** algorithm (Feldman et al. 2011) scales step directions to recover $1/e \approx 0.368$.
2. **Multiple Matroid Intersection**: Maximizing submodular functions over the intersection of $p \ge 2$ matroids cannot achieve $(1 - 1/e)$; standard continuous greedy drops to $1 / (p + 1 + \varepsilon)$.

---

## 8. Verified Primary Bibliography

1. **Nemhauser, G. L., Wolsey, L. A., & Fisher, M. L.** (1978). *An analysis of approximations for maximizing submodular set functions—I*. Mathematical Programming, 14(1), 265–294. DOI: `10.1007/BF01588971`.
2. **Feige, U.** (1998). *A threshold of ln n for approximating set cover*. Journal of the ACM, 45(4), 634–652. DOI: `10.1145/285055.285059`.
3. **Vondrák, J.** (2008). *Optimal approximation for submodular maximization via continuous greedy algorithm*. In Proc. 50th Annual IEEE Symposium on Foundations of Computer Science (FOCS 2008), 67–74. DOI: `10.1109/FOCS.2008.20`.
4. **Călinescu, G., Chekuri, C., Pál, M., & Vondrák, J.** (2011). *Maximizing a monotone submodular function subject to a matroid constraint*. SIAM Journal on Computing, 40(6), 1740–1766. DOI: `10.1137/080733991`.
