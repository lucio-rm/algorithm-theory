# Sub-Branch 12.2 — Swarm Intelligence and Ant Colony Optimization

> **Parent Branch**: [Evolutionary and Nature-Inspired Search](../README.md)  
> **Companion Module**: [`evolutionary_algorithms.py`](../evolutionary_algorithms.py) (`AntColonyOptimizationTSP`, `ParticleSwarmOptimization`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Real Argentine ants find the shortest path between their nest and a sugar source without any leader, map, or global radio! As they walk, ants deposit volatile chemical **pheromone** trails; shorter paths let ants finish round-trips faster, accumulating higher pheromone density before evaporation wipes older trails, which recruits even more ants onto the optimal route (**stigmergy**).

**Swarm Intelligence** turns this emergent feedback into two general-purpose metaheuristics:
1. **Ant Colony Optimization (ACO, Dorigo 1992/1996)** constructs randomized graph paths (TSP, routing) biased by pheromone memory $\tau_{ij}^\alpha$ and greedy visibility $\eta_{ij}^\beta$.
2. **Particle Swarm Optimization (PSO, Kennedy & Eberhart 1995)** steers continuous particles through $\mathbb{R}^d$ via damped spring attraction toward personal best ($p_i^{\text{best}}$) and swarm best ($g^{\text{best}}$) attractors.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\tau_{ij}(t) > 0$ | Pheromone intensity on edge $(i, j)$ at iteration $t$ (bounded in $[\tau_{\min}, \tau_{\max}]$ in MMAS). |
| $\eta_{ij} = 1 / d_{ij}$ | Local heuristic visibility (inverse edge length/cost). |
| $\alpha, \beta \ge 0$ | Exponents weighting pheromone memory vs. greedy visibility in transition rule. |
| $\rho \in (0, 1]$ | Pheromone evaporation rate per iteration ($\tau_{ij} \leftarrow (1 - \rho)\tau_{ij} + \sum_k \Delta \tau_{ij}^k$). |
| $x_i^{(t)}, v_i^{(t)} \in \mathbb{R}^d$ | Position and velocity of particle $i$ in PSO; $p_i^{\text{best}}$ and $g^{\text{best}}$ are personal/global bests. |
| $\chi, w, c_1, c_2$ | Clerc constriction factor $\chi$, inertia weight $w$, and cognitive/social acceleration weights. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Pheromone Stagnation Control & Gutjahr Convergence Theorem (ACO, 2000)
Without evaporation ($\rho = 0$) or lower bounds ($\tau_{\min} > 0$), positive feedback locks ACO permanently onto the *first* locally decent tour discovered. In **Max–Min Ant System (MMAS)** (Stützle & Hoos, 2000), only the iteration-best (or global-best) ant deposits $\Delta \tau = Q / L_{\text{best}}$, and all trails are clamped to $[\tau_{\min}, \tau_{\max}]$:
- Because $\tau_{ij}(t) \ge \tau_{\min} > 0$ for every edge $(i, j)$, every feasible tour $T^*$ retains strictly positive sampling probability $p(T^*) \ge p_{\min} > 0$ at every step $t$ (even better, if $\tau_{\min}$ decays slowly as $O(1/\ln t)$ or stays positive, Borel–Cantelli ensures the optimal tour $T^*$ is visited infinitely often with probability $1$!).
- Moreover, under evaporation $(1 - \rho)$ without fresh reinforcement, trails decay exponentially to $\tau_{\max} (1-\rho)^t \to \tau_{\min}$, clearing obsolete suboptimal paths dynamically!

### B. PSO Stability & Clerc–Kennedy Constriction Criterion (2002)
Consider the deterministic 1D skeleton of PSO without randomness ($r_1 = r_2 = 1/2$, fixed attractor $p^* = \frac{c_1 p_i + c_2 g}{c_1 + c_2}$, $\phi = \frac{c_1 + c_2}{2}$):
$$v_{t+1} = w v_t + \phi(p^* - x_t), \qquad x_{t+1} = x_t + v_{t+1}.$$

**Theorem 3.1 (Clerc & Kennedy, *IEEE Trans. Evol. Comput.* 2002).** *Setting $e_t = x_t - p^*$, the 2D linear dynamical system $\begin{pmatrix} e_{t+1} \\ v_{t+1} \end{pmatrix} = M \begin{pmatrix} e_t \\ v_t \end{pmatrix}$ with $M = \begin{pmatrix} 1 - \phi & w \\ -\phi & w \end{pmatrix}$ is asymptotically stable ($\lim_{t \to \infty} e_t = 0$, spectral radius $\rho(M) < 1$) **if and only if** $|w| < 1$ and $0 < \phi < 2(1 + w)$.*

*Proof (Step-by-Step via Characteristic Polynomial & Jury/Schur Criterion).*
1. Compute the trace and determinant of $M$: $\operatorname{Tr}(M) = 1 + w - \phi$, $\det(M) = w(1 - \phi) + w\phi = w$.
2. The eigenvalues $\lambda_1, \lambda_2$ solve $\lambda^2 - (1 + w - \phi)\lambda + w = 0$.
3. By the Schur–Cohn stability test for quadratic $\lambda^2 + a_1 \lambda + a_0 = 0$, both roots satisfy $|\lambda_i| < 1$ iff $|a_0| < 1$ and $|a_1| < 1 + a_0$:
   - $|a_0| = |w| < 1$,
   - $|1 + w - \phi| < 1 + w \iff -(1 + w) < 1 + w - \phi < 1 + w \iff 0 < \phi < 2(1 + w)$!
4. Under **Clerc's Constriction** ($v_{t+1} = \chi [v_t + c_1 r_1(p_i - x_t) + c_2 r_2(g - x_t)]$, equivalent to $w = \chi, \; \phi = \chi \tilde{\phi}$ with $\tilde{\phi} = c_1 + c_2 > 4$ and $\chi = \frac{2}{|2 - \tilde{\phi} - \sqrt{\tilde{\phi}^2 - 4\tilde{\phi}}|}$): for canonical $c_1 = c_2 = 2.05$ ($\tilde{\phi} = 4.1$), $\chi \approx 0.7298$, placing $\rho(M) = \chi < 1$ cleanly inside the unit disk without velocity explosion! $\blacksquare$

---

## 4. Worked Numerical Trace

1. **ACO Edge Selection & Pheromone Update Trace**:
   An ant at city $i$ faces two unvisited cities $A$ ($d_{iA} = 2 \implies \eta_{iA} = 0.5$) and $B$ ($d_{iB} = 5 \implies \eta_{iB} = 0.2$), with pheromones $\tau_{iA} = 1.0$, $\tau_{iB} = 2.0$, and exponents $\alpha = 1, \beta = 2$:
   - Unnormalized weights: $w_A = (1.0)^1 (0.5)^2 = 0.25$; $w_B = (2.0)^1 (0.2)^2 = 0.08$.
   - Transition probabilities: $p_{iA} = \frac{0.25}{0.25 + 0.08} \approx \mathbf{75.8\%}$, $p_{iB} = \frac{0.08}{0.33} \approx \mathbf{24.2\%}$.
   - Suppose the best tour uses edge $(i, A)$ with total tour length $L = 10$ ($Q = 1$) and evaporation $\rho = 0.2$:
     - $\tau_{iA}^{\text{new}} = (1 - 0.2)(1.0) + \frac{1}{10} = 0.80 + 0.10 = \mathbf{0.90}$,
     - $\tau_{iB}^{\text{new}} = (1 - 0.2)(2.0) + 0 = \mathbf{1.60}$ (unreinforced edge decays!).
2. **PSO Instability Check via Theorem 3.1**:
   - Standard stable Clerc setting ($w = 0.7298, c_1 = c_2 = 1.496 \implies \phi_{\max} = 2.992$): $0 < 2.992 < 2(1 + 0.7298) = 3.4596$ $\implies$ eigenvalues satisfy $|\lambda| < 1$ (convergent!).
   - Unstable naive setting ($w = 1.0, \phi = 2.5$): $|w| = 1$ violates $|w| < 1$, causing swarm particles to oscillate and explode exponentially!

---

## 5. Complexity Comparison Table

| Swarm Algorithm | Search Space | Step Cost ($m$ agents, $n$ vars) | Convergence / Theoretical Guarantee |
| :--- | :--- | :--- | :--- |
| **Ant System / ACS** | Graph tours / combinatorial | $O(m n^2)$ per iteration | Asymptotic hit w.p. $1$ if $\tau_{\min} > 0$ |
| **MMAS (Stützle–Hoos)** | Graph / QAP / Scheduling | $O(m n^2)$ + 2-opt local search | Clamped $[\tau_{\min}, \tau_{\max}]$ prevents stagnation |
| **Constricted PSO** | Continuous $\mathbb{R}^d$ | $O(m d)$ per iteration | Guaranteed contraction when $\lVert w \rVert<1, \phi < 2(1+w)$ |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Zero-Evaporation Lock-In ($\rho = 0$)**: Without evaporation, early suboptimal edges retain high $\tau_{ij}$ forever, trapping the colony in local minima. Conversely, $\rho \to 1$ erases all swarm memory and reduces ACO to blind randomized greedy search.
2. **Velocity Explosion in Unconstricted PSO**: Setting $w \ge 1$ or $c_1 + c_2 > 4$ without Clerc constriction drives particle velocities $v_i^{(t)}$ to $\pm\infty$, launching particles outside the feasible domain.
3. **Python Implementation Walkthrough ([`evolutionary_algorithms.py`](../evolutionary_algorithms.py))**:
   - `AntColonyOptimizationTSP` & `ParticleSwarmOptimization`: Implements full pheromone matrix evaporation/deposition and velocity-clamped/constricted swarm dynamics.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`genetic-algorithms-and-eda`](../01-genetic-algorithms-and-eda/README.md) | [`theory-of-randomized-search-heuristics`](../03-theory-of-randomized-search-heuristics/README.md).
- **Verified References**: Dorigo, Maniezzo & Colorni (1996, *IEEE Trans. Syst. Man Cybern.*); Clerc & Kennedy (2002, *IEEE Trans. Evol. Comput.*).
- **Mastery Check**:
  - [ ] Prove the PSO stability region $|w| < 1$ and $0 < \phi < 2(1 + w)$ via Schur–Cohn eigenvalue bounds.
  - [ ] Explain how MMAS bounds $[\tau_{\min}, \tau_{\max}]$ guarantee non-zero probability of hitting the global optimum.
  - [ ] Compute ACO transition probabilities and evaporation updates by hand on a weighted graph step.
  - [ ] Contrast ACO's discrete stigmergic construction with PSO's continuous velocity-position attractors.
