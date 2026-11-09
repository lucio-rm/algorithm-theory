# Sub-Branch 12.1: Genetic Algorithms and Estimation of Distribution Algorithms

**Parent Branch**: [`../`](../README.md) (Evolutionary and Nature-Inspired Search)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Genetic Algorithms (GAs) model biological evolution using populations of candidate solutions that reproduce, recombine genetic material, and undergo stochastic mutations. Estimation of Distribution Algorithms (EDAs) replace heuristic crossover with explicit statistical estimation, learning a probability distribution over the search space and sampling the next generation from the fitted distribution.

---

## 2. Mathematical Formalization

### 2.1 Holland's Schema Theorem (1975)
A schema $H \in \{0, 1, *\}^n$ represents a hyperplane in $\{0, 1\}^n$.
- Defining length $\ell(H)$: distance between the first and last specific bit positions.
- Order $o(H)$: number of non-$*$ bits.
Under fitness-proportionate selection, 1-point crossover with probability $p_c$, and bit mutation with probability $p_m$:
$$\mathbb{E}[m(H, t+1)] \ge m(H, t) \cdot \frac{f(H)}{\bar{f}} \left( 1 - p_c \frac{\ell(H)}{n-1} - o(H) p_m \right)$$
Short, low-order, above-average schemata ("building blocks") receive exponentially increasing sample allocations in subsequent generations.

### 2.2 CMA-ES Algorithmic Steps
1. Sample population: $x_i = m + \sigma y_i$, where $y_i \sim \mathcal{N}(0, C)$.
2. Evaluate fitness and sort candidates: $f(x_{1:\lambda}) \le \dots \le f(x_{\lambda:\lambda})$.
3. Update mean: $m \leftarrow \sum_{i=1}^\mu w_i x_{i:\lambda}$.
4. Update evolution paths:
   $$p_\sigma \leftarrow (1 - c_\sigma) p_\sigma + \sqrt{c_\sigma(2 - c_\sigma)\mu_{\text{eff}}} \, C^{-1/2} \frac{m - m_{\text{old}}}{\sigma}$$
5. Adapt covariance matrix $C$ using rank-1 and rank-$\mu$ updates, ensuring invariance to affine rotations and scaling.

---

## 3. Enterprise Applications

- **Automated Neural Architecture Search (NAS)**: Evolutionary exploration of neural network topology and hyperparameter configurations.
- **Aerodynamic Hull & Wing Shape Optimization**: Optimizing supersonic aircraft wing contours directly against computational fluid dynamics (CFD) solvers.
