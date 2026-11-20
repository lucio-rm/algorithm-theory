# Sub-Branch 11.1 — Gibbs Measures and Phase Transitions

> **Parent Branch**: [Statistical Physics and Random Structures](../README.md)  
> **Companion Module**: [`statistical_physics_and_random_structures.py`](../statistical_physics_and_random_structures.py) (`FactorGraphBP`, `SurveyPropagationKSAT`, `IsingSpinGlass`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

When you take a random $3$-SAT formula with $n$ variables and $m = \alpha n$ clauses, something dramatic happens as you dial up the clause density $\alpha$: for $\alpha < 3.8$, simple greedy local search finds a satisfying assignment effortlessly; around $\alpha_d \approx 3.86$, the giant connected cloud of solutions **shatters** into exponentially many tiny, disconnected islands separated by vast Hamming barriers; and right around $\alpha_s \approx 4.267$, solutions vanish almost abruptly!

Statistical physics explains this algorithmic landscape by treating CSPs as **spin glasses** at inverse temperature $\beta \to \infty$: the uniform distribution over solutions becomes a **Gibbs measure**, and message-passing algorithms (**Belief Propagation** and **Survey Propagation**) compute marginals across variables—explaining both *where* local algorithms succeed and *why* the **Overlap Gap Property (OGP)** blocks stable algorithms at high density.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\sigma \in \{-1, +1\}^n$ or $\{0, 1\}^n$ | Spin configuration / Boolean assignment over $n$ variables. |
| $H(\sigma)$ | Hamiltonian energy function (e.g., number of violated clauses, or $-\sum_{(i,j)\in E} J_{ij} \sigma_i \sigma_j$). |
| $\beta = 1 / T \ge 0$ | Inverse temperature; $\beta = 0$ is uniform distribution, $\beta \to \infty$ concentrates on ground states. |
| $\mu_\beta(\sigma) = \frac{1}{Z(\beta)} e^{-\beta H(\sigma)}$ | Boltzmann–Gibbs probability measure with partition function $Z(\beta) = \sum_\sigma e^{-\beta H(\sigma)}$. |
| $F = -\frac{1}{\beta} \ln Z(\beta)$ | Helmholtz free energy; $-F / n$ converges to ground-state energy density as $\beta \to \infty$. |
| $\alpha = m / n$ | Constraint-to-variable density parameter in random $k$-SAT or $k$-XORSAT. |
| $\alpha_d, \alpha_c, \alpha_s$ | Dynamical (shattering), condensation, and satisfiability phase-transition thresholds. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Exactness of Belief Propagation on Tree Factor Graphs (Bethe Free Energy)
Consider a bipartite factor graph $G = (V \sqcup A, E)$ with joint distribution $\mu(\sigma) = \frac{1}{Z} \prod_{a \in A} \psi_a(\sigma_{\partial a})$.
Define variable-to-factor messages $m_{i \to a}(\sigma_i)$ and factor-to-variable messages $\hat{m}_{a \to i}(\sigma_i)$:
$$\hat{m}_{a \to i}(\sigma_i) \propto \sum_{\sigma_{\partial a \setminus \{i\}}} \psi_a(\sigma_{\partial a}) \prod_{j \in \partial a \setminus \{i\}} m_{j \to a}(\sigma_j), \qquad m_{i \to a}(\sigma_i) \propto \prod_{b \in \partial i \setminus \{a\}} \hat{m}_{b \to i}(\sigma_i).$$

**Theorem 3.1 (Tree Exactness of Sum-Product BP).** *If the factor graph $G$ is a tree, Belief Propagation converges in at most $\operatorname{diam}(G)$ synchronous rounds to the exact single-variable marginals $b_i(\sigma_i) = \mu(\sigma_i)$ and exact partition function $Z = e^{-F_{\text{Bethe}}}$.*

*Proof (Step-by-Step by Tree Decomposition).*
1. Root the tree $G$ at an arbitrary variable $r$. Removing $r$ splits $G$ into $|\partial r|$ disconnected subtrees $T_{a \to r}$ (one per neighbor factor $a \in \partial r$).
2. By structural induction from leaves inward, $\hat{m}_{a \to r}(\sigma_r)$ sums $\prod_{b \in T_{a \to r}} \psi_b(\sigma_{\partial b})$ over *all* variables strictly inside subtree $T_{a \to r}$ conditioned on $\sigma_r$—because subtrees beneath $\partial a \setminus \{r\}$ are disjoint, the global sum over $\sigma_{T_{a \to r}}$ factors cleanly into a product of subtree sums $\prod_{j \in \partial a \setminus \{r\}} m_{j \to a}(\sigma_j)$!
3. At the root $r$, multiplying the independent subtree partition contributions across all $a \in \partial r$ yields $\sum_{\sigma \setminus \{r\}} \prod_{a \in A} \psi_a(\sigma_{\partial a}) = Z \cdot \mu(\sigma_r)$. Normalizing gives $\mu(\sigma_r)$ identically! $\blacksquare$

### B. First-Moment Upper Bound on Random $k$-SAT Threshold ($\alpha_s$)
**Theorem 3.2.** *For random $k$-SAT with $m = \alpha n$ clauses chosen uniformly and independently, $\lim_{n \to \infty} \Pr[\Phi \text{ is SAT}] = 0$ whenever $\alpha > \alpha_{\text{UB}}(k) = \frac{\ln 2}{-\ln(1 - 2^{-k})} \approx 2^k \ln 2$.*

*Proof.* Let $X$ be the random number of satisfying assignments of $\Phi$. Each fixed assignment $\sigma \in \{0,1\}^n$ satisfies a single random $k$-clause with probability $1 - 2^{-k}$. By clause independence and Linearity of Expectation:
$$\mathbb{E}[X] = 2^n \left(1 - 2^{-k}\right)^{\alpha n} = \exp\!\Big(n \big(\ln 2 + \alpha \ln(1 - 2^{-k})\big)\Big).$$
Whenever $\alpha > \frac{\ln 2}{-\ln(1 - 2^{-k})}$, the exponent is strictly negative ($-\varepsilon n$), so by Markov's inequality $\Pr[\Phi \text{ is SAT}] = \Pr[X \ge 1] \le \mathbb{E}[X] \le e^{-\varepsilon n} \to 0$. (For $k = 3$, this gives $\alpha_s \le \frac{\ln 2}{-\ln(7/8)} \approx 5.191$; Ding, Sly & Sun (*STOC* 2015) proved the exact sharp threshold $\alpha_s(k)$ for large $k$ via the second moment on frozen-cluster surveys!) $\blacksquare$

---

## 4. Worked Numerical Trace

1. **Exact 2-Spin Ising Gibbs Measure ($J = 1, \beta = 1$)**:
   $H(\sigma_1, \sigma_2) = -\sigma_1 \sigma_2$ on $\sigma \in \{-1, +1\}^2$:
   - Aligned states $(+1, +1)$ and $(-1, -1)$: $H = -1 \implies$ weight $e^{1} \approx 2.7183$ each.
   - Anti-aligned states $(+1, -1)$ and $(-1, +1)$: $H = +1 \implies$ weight $e^{-1} \approx 0.3679$ each.
   - Partition function: $Z(1) = 2(e + e^{-1}) \approx 6.1723$; free energy $F = -\ln Z \approx -1.8201$.
   - Ferromagnetic correlation: $\mathbb{E}[\sigma_1 \sigma_2] = \frac{2e - 2e^{-1}}{2e + 2e^{-1}} = \tanh(1) \approx 0.7616$.
2. **Belief Propagation Message Trace on a 3-Variable Tree ($x_1 - x_2 - x_3$)**:
   Factor $\psi(x_i, x_j) = e^{\beta x_i x_j}$ with $\beta = 1$, plus external field $\phi_1(+1) = e^{0.5}, \phi_1(-1) = e^{-0.5}$ on $x_1$:
   - Leaf $x_3 \to f_{23}$ sends uniform $m_{3 \to 23} = (0.5, 0.5)$; factor $f_{23}$ sums $\sum_{x_3} e^{x_2 x_3}(0.5) = \cosh(1) \approx 1.5431$ identically for $x_2 = \pm 1 \implies \hat{m}_{23 \to 2} = (0.5, 0.5)$.
   - Leaf $x_1 \to f_{12}$ sends $m_{1 \to 12}(+1) = \frac{e^{0.5}}{e^{0.5} + e^{-0.5}} \approx 0.7311, \; m_{1 \to 12}(-1) \approx 0.2689$.
   - Factor $f_{12} \to x_2$ computes:
     $\tilde{m}(+1) = e^{1}(0.7311) + e^{-1}(0.2689) = 2.0863$, $\tilde{m}(-1) = e^{-1}(0.7311) + e^{1}(0.2689) = 0.9999$.
   - Normalized marginal at $x_2$: $b_2(+1) = \frac{2.0863}{3.0862} \approx \mathbf{0.6760}$, matching exact summation over all $2^3 = 8$ states!

---

## 5. Complexity Comparison Table

| Random CSP / Spin Model | Regime ($\alpha$ or $\beta$) | Solution Geometry | Algorithmic Behavior |
| :--- | :--- | :--- | :--- |
| **Random $k$-SAT ($\alpha < \alpha_d$)** | Unclustered liquid | Single giant connected component | WalkSAT / BP / Decimation succeed in $O(n)$ |
| **Random $k$-SAT ($\alpha_d < \alpha < \alpha_c$)** | Clustered (1-RSB dynamical) | $e^{n\Sigma}$ small separated clusters | Local search stalls; **Survey Propagation** succeeds |
| **Random $k$-SAT ($\alpha > \alpha_s$)** | Unsatisfiable | $0$ solutions ($\mathbb{E}[X] \to 0$) | CDCL takes $2^{\Omega(n)}$ refutation time |
| **Mean-Field Spin Glass (SK)** | Low temperature ($\beta > 1$) | Ultrametric Parisi RSB + **OGP** | AMP optimizes $(1-\varepsilon)$ (Montanari 2019), Lipschitz hardness if OGP holds (Huang–Sellke 2025) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Loopy BP Non-Convergence on Short Cycles**: On graphs with frustrated triangles or dense cycles at low temperature (large $\beta$), standard Sum-Product BP oscillates instead of converging; damping updates $m^{(t+1)} = \gamma m_{\text{new}} + (1-\gamma) m^{(t)}$ or upgrading to Survey Propagation (adding a $*$ "don't-care" state for frozen vs. unfrozen clusters) is required.
2. **Overlap Gap Property (OGP) Barrier**: Whenever near-optimal solutions exhibit a forbidden overlap interval (no two solutions have Hamming overlap in $(\nu_1, \nu_2)$), *every* low-sensitivity / Lipschitz local or message-passing algorithm is provably trapped!
3. **Python Implementation Walkthrough ([`statistical_physics_and_random_structures.py`](../statistical_physics_and_random_structures.py))**:
   - `FactorGraphBP`: Executes synchronous Sum-Product Belief Propagation on factor graphs.
   - `SurveyPropagationKSAT`: Implements 3-state $(+1, -1, *)$ Survey Propagation with decimation for random $k$-SAT near $\alpha_s$.
   - `IsingSpinGlass`: Computes exact Gibbs distributions, partition functions, and free energy landscapes.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`channel-coding-and-capacity`](../../08-information-theory-and-coding/02-channel-coding-and-capacity/README.md) | [`randomized-algorithms`](../../../../01-core-tda/randomized-algorithms/README.md).
- **Verified References**: Mézard, Parisi & Zecchina (2002, DOI `10.1126/science.1073287`); Huang & Sellke (2025, DOI `10.1002/cpa.22230` — Tight Lipschitz Hardness for Mean-Field Spin Glasses).
- **Mastery Check**:
  - [ ] Prove that Sum-Product BP computes exact marginals on any tree factor graph in $O(\operatorname{diam}(G))$ rounds.
  - [ ] Derive the first-moment upper bound $\alpha_{\text{UB}}(k) = \frac{\ln 2}{-\ln(1 - 2^{-k})}$ for random $k$-SAT.
  - [ ] Trace BP messages on a 3-node Ising chain and verify against direct $2^3$-state Gibbs summation.
  - [ ] Distinguish the dynamical clustering threshold $\alpha_d$, condensation $\alpha_c$, and satisfiability threshold $\alpha_s$, and explain Survey Propagation's $*$ state.
