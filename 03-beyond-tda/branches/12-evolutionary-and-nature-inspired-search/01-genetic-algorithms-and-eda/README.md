# Sub-Branch 12.1 — Genetic Algorithms and Estimation of Distribution Algorithms

> **Parent Branch**: [Evolutionary and Nature-Inspired Search](../README.md)  
> **Companion Module**: [`evolutionary_algorithms.py`](../evolutionary_algorithms.py) (`GeneticAlgorithmMaxSAT`, `PermutationGATSP`, `DifferentialEvolution`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

When optimizing a black-box function $f(x)$ whose gradients do not exist or whose landscape is riddled with jagged local optima, **Genetic Algorithms (GAs)** evolve a population of candidate solutions through selection (favoring fitter solutions), crossover (recombining partial structures from two parents), and mutation (random bit flips).

Yet naive 1-point crossover can tear apart tightly coupled variables unless those variables sit adjacent in the bitstring! **Estimation of Distribution Algorithms (EDAs)** and **CMA-ES** (Covariance Matrix Adaptation Evolution Strategy) fix this flaw: instead of hard-wired crossover operators, they explicitly estimate the probability distribution (or full $d \times d$ Gaussian covariance matrix $C$) of the best-performing elites, automatically discovering correlated search corridors invariant to coordinate rotations!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $H \in \{0, 1, *\}^n$ | Schema (hyperplane template in $\{0, 1\}^n$ where $*$ acts as a wildcard). |
| $o(H),\, \ell(H)$ | **Order** (count of fixed $0/1$ bits) and **defining length** (distance between outermost fixed bits) of $H$. |
| $m(H, t)$ | Number of population individuals matching schema $H$ at generation $t$. |
| $f(H),\, \bar{f}$ | Mean fitness of individuals matching $H$ and mean fitness of the entire population. |
| $p_c, p_m \in [0, 1]$ | Single-point crossover probability and per-bit mutation probability. |
| $m_t \in \mathbb{R}^d,\, \sigma_t > 0,\, C_t \succ 0$ | CMA-ES search mean, global step size, and $d \times d$ covariance matrix for sampling $\mathcal{N}(m_t, \sigma_t^2 C_t)$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Proof of Holland's Schema Theorem (1975)
**Theorem 3.1 (Holland, 1975).** *Under fitness-proportionate selection ($\Pr[\text{select } x_i] = f(x_i) / \sum_j f(x_j)$), single-point crossover with probability $p_c$, and independent per-bit mutation with probability $p_m$, the expected number of instances of schema $H$ in generation $t+1$ satisfies:*
$$\mathbb{E}[m(H, t+1)] \ge m(H, t) \cdot \frac{f(H)}{\bar{f}} \left(1 - p_c \frac{\ell(H)}{n - 1}\right) (1 - p_m)^{o(H)} \ge m(H, t) \cdot \frac{f(H)}{\bar{f}} \left(1 - p_c \frac{\ell(H)}{n - 1} - o(H) p_m\right).$$

*Proof (Step-by-Step).*
1. **Selection**: Each of the $N$ slots in the mating pool selects an individual matching $H$ with probability $\sum_{x \in H} \frac{f(x)}{N \bar{f}} = \frac{m(H, t) f(H)}{N \bar{f}}$. Across $N$ draws, the expected count after selection is $m_{\text{sel}}(H) = m(H, t) \frac{f(H)}{\bar{f}}$.
2. **Crossover Survival**: Single-point crossover picks one of $n - 1$ split points uniformly at random. If crossover occurs (prob $p_c$) at a split point falling *between* the first and last fixed positions of $H$ (prob $\frac{\ell(H)}{n-1}$), schema $H$ is disrupted unless the second parent also supplies matching bits! Thus $H$ survives crossover with probability at least $1 - p_c \frac{\ell(H)}{n - 1}$.
3. **Mutation Survival**: For $H$ to survive mutation, none of its $o(H)$ fixed bits may flip, which holds with probability $(1 - p_m)^{o(H)}$. Using $(1 - a)(1 - b) \ge 1 - a - b$ for $a, b \ge 0$ and Bernoulli's inequality $(1 - p_m)^{o(H)} \ge 1 - o(H) p_m$ yields the bound! $\blacksquare$

### B. Affine Invariance & Natural-Gradient Interpretation of CMA-ES
In continuous black-box optimization $\min_{x \in \mathbb{R}^d} f(x)$, sampling $x_i = m + \sigma y_i$ with $y_i \sim \mathcal{N}(0, C)$ and updating $C$ via rank-$\mu$ ($\sum w_i y_{i:\lambda} y_{i:\lambda}^T$) plus rank-$1$ evolution paths ($p_c p_c^T$) causes CMA-ES to align $C^{-1}$ with the inverse Hessian $(\nabla^2 f)^{-1}$ up to scaling—achieving **exact invariance** under any invertible linear transformation $x \mapsto A x + b$ (identical convergence rate on $f(x) = \sum x_i^2$ and ill-conditioned rotated ellipsoids $f(R x) = \sum 10^{6 i/d} (Rx)_i^2$)! Moreover, Ollivier et al. (2017) proved that Information-Geometric Optimization (IGO / CMA-ES) is literally **Natural Gradient Ascent** on the manifold of multivariate Gaussian parameters $(m, C)$!

---

## 4. Worked Numerical Trace

Check **Holland's Schema Theorem** on $n = 8$ bits with $p_c = 0.8$, $p_m = 0.01$, and two schemata both achieving above-average fitness ratio $\frac{f(H)}{\bar{f}} = 1.5$:
1. **Spread-Out Schema** $H_1 = \texttt{1 * * * * * * 0}$: order $o(H_1) = 2$, defining length $\ell(H_1) = 8 - 1 = 7$.
   - Crossover disruption: $0.8 \cdot \frac{7}{7} = 0.80$ ($80\%$ chance split cuts between bit $1$ and bit $8$!).
   - Exact survival factor: $(1 - 0.80)(1 - 0.01)^2 = 0.20 \times 0.9801 = 0.1960$.
   - Expected next-gen multiplier: $1.5 \times 0.1960 = \mathbf{0.294 < 1}$ — **schema $H_1$ dies out despite $50\%$ higher fitness!**
2. **Compact Building Block** $H_2 = \texttt{1 0 * * * * * *}$: order $o(H_2) = 2$, defining length $\ell(H_2) = 2 - 1 = 1$.
   - Crossover disruption: $0.8 \cdot \frac{1}{7} \approx 0.1143$.
   - Exact survival factor: $(1 - 0.1143)(0.9801) = 0.8681$.
   - Expected next-gen multiplier: $1.5 \times 0.8681 = \mathbf{1.302 > 1}$ — **compact schema $H_2$ amplifies exponentially ($+30\%$ per generation)!**

---

## 5. Complexity Comparison Table

| Search Paradigm | Domain | Per-Generation Cost (Pop. $\lambda$, Dim $d$) | Invariance / Key Strength |
| :--- | :--- | :--- | :--- |
| **Canonical GA (1-pt/uniform)** | Discrete $\{0, 1\}^n$ | $O(\lambda n)$ + evals | Sensitive to bit ordering (unless uniform crossover) |
| **UMDA / PBIL (Factorized EDA)** | Discrete $\{0, 1\}^n$ | $O(\lambda n)$ | Learns marginals $p_j$; fails on XOR linkage |
| **Differential Evolution (DE)** | Continuous $\mathbb{R}^d$ | $O(\lambda d)$ | Scale-invariant difference vectors $x_r + F(x_a - x_b)$ |
| **CMA-ES (Hansen & Ostermeier)** | Continuous $\mathbb{R}^d$ | $O(\lambda d^2 + d^3)$ (or $O(d)$ sep) | **Affine invariant**; solves ill-conditioned valleys ($\kappa \sim 10^8$) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Premature Convergence via Fitness-Proportionate Selection**: If a single early candidate has $10\times$ higher fitness than peers, fitness-proportionate selection fills the entire population with clones in 3 generations, collapsing genetic diversity! Modern GAs use **rank-based** or **tournament selection** (invariant to affine fitness shifts $f \mapsto a f + b$).
2. **Deceptive Epistasis in Univariate EDAs**: Factorized marginals $P(x) = \prod_i p_i(x_i)$ assume coordinate independence and fail completely on XOR/trap functions where optimal bits correlate tightly; capturing dependencies requires linkage trees (LTGA) or full covariance (CMA-ES).
3. **Python Implementation Walkthrough ([`evolutionary_algorithms.py`](../evolutionary_algorithms.py))**:
   - `GeneticAlgorithmMaxSAT`, `PermutationGATSP`, `DifferentialEvolution`: Implements tournament selection, order-crossover (OX) for TSP permutations, and DE/rand/1/bin vector mutations.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`randomized-algorithms`](../../../../01-core-tda/randomized-algorithms/README.md) | [`riemannian-and-information-geometry`](../../05-continuous-optimization-and-manifolds/02-riemannian-and-information-geometry/README.md).
- **Verified References**: Holland (1975, *Adaptation in Natural and Artificial Systems*); Hansen & Ostermeier (2001, *Evol. Comput.* — CMA-ES); Storn & Price (1997, DOI `10.1023/A:1008202821328`).
- **Mastery Check**:
  - [ ] Prove Holland's Schema Theorem and explain why short, low-order schemata ("building blocks") thrive.
  - [ ] Compute survival multipliers for spread vs. compact schemata under crossover and mutation.
  - [ ] Explain why rank/tournament selection prevents premature collapse compared to fitness-proportionate selection.
  - [ ] Explain why CMA-ES achieves affine invariance on ill-conditioned rotated landscapes.
