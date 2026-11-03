# Evolutionary Algorithms, Nature-Inspired Metaheuristics, and Stochastic Search

> **Stage 03 — Adjacent Theoretical Fields (`03-beyond-tda/`)**  
> **Prerequisites**: [Probability & Concentration Inequalities (`00-prerequisites/mathematical-foundations/`)](../../00-prerequisites/mathematical-foundations/README.md), [Randomized Algorithms (`01-core-tda/randomized-algorithms/`)](../../01-core-tda/randomized-algorithms/README.md), [Online Convex Optimization (`03-beyond-tda/other-fields/online-convex-optimization-and-mirror-descent.md`)](../other-fields/online-convex-optimization-and-mirror-descent.md).  
> **Executable Companion**: [`evolutionary_algorithms.py`](evolutionary_algorithms.py).

---

## 1. Classical Optimization Extended to Black-Box, Non-Convex Landscapes

In convex optimization ([`02-advanced-tda/convex-hierarchies-sdp-and-sos/`](../../02-advanced-tda/convex-hierarchies-sdp-and-sos/README.md)), an algorithm exploits analytical gradients $\nabla f(x)$, Hessians $\nabla^2 f(x)$, and convex geometry to converge deterministically to a global minimum. However, in vast domains of applied computer science, engineering, and artificial intelligence, real-world objective functions $f: \Omega \to \mathbb{R}$ lack such structure:
- **Derivative-Free / Black-Box**: Gradients $\nabla f(x)$ are unavailable, non-existent, or computationally intractable to compute.
- **Rugged & Multi-Modal**: The landscape contains exponentially many local minima separated by high energy barriers.
- **Non-Separable & Ill-Conditioned**: Decision variables exhibit strong non-linear interactions and extreme condition numbers.
- **Discrete & Combinatorial**: The search domain is a discrete permutation $\mathcal{S}_n$ (Traveling Salesperson) or Boolean hypercube $\{0, 1\}^L$ (Max-SAT).

**Evolutionary Algorithms (EAs)** and **Nature-Inspired Metaheuristics** formalize stochastic population-based search mechanisms inspired by natural evolution, statistical thermodynamics, and collective swarm behavior.

```mermaid
flowchart TD
    subgraph NaturalEvolution["Population Evolution (Darwinian Selection)"]
        GA["Genetic Algorithms (Holland 1975)<br/>Binary / Permutation Chromosomes<br/>Schema Theorem & Building Blocks"]
        DE["Differential Evolution (Storn & Price 1997)<br/>Continuous Vector Difference Mutation<br/>Self-Referential Direction Search"]
        ES["CMA-ES (Hansen 2001)<br/>Second-Order Covariance Adaptation<br/>Invariance to Monotonic / Orthogonal Maps"]
    end
    subgraph StatisticalPhysics["Thermodynamic Annealing"]
        SA["Simulated Annealing (Kirkpatrick 1983)<br/>Metropolis-Hastings Acceptance<br/>Logarithmic Cooling Schedules & Mixing Times"]
    end
    subgraph SwarmIntelligence["Decentralized Collective Intelligence"]
        ACO["Ant Colony Optimization (Dorigo 1992)<br/>Pheromone Evaporation & Stigmergy"]
        PSO["Particle Swarm Optimization (Kennedy 1995)<br/>Inertia, Cognitive & Social Velocity Accel"]
    end
    GA & DE & ES & SA & ACO & PSO --> Robust["Global Non-Convex Optimization<br/>Black-Box Combinatorial & Continuous Solvers"]
```

---

## 2. Historical Genesis and Theoretical Motivations

Every paradigm in this monograph was conceived under a specific mathematical or practical impasse:

1. **Genetic Algorithms (Holland, 1975)**:
   - *Creator*: John H. Holland (*Adaptation in Natural and Artificial Systems*, University of Michigan, 1975).
   - *Motivation*: Formulating a rigorous mathematical framework for adaptive systems. Holland sought to model how natural organisms balance **exploration** (generating novel genomic structures via crossover and mutation) with **exploitation** (replicating high-fitness structures), proving the **Schema Theorem**.
2. **Simulated Annealing (Kirkpatrick, Gelatt & Vecchi, 1983 / Černý, 1985)**:
   - *Creators*: Scott Kirkpatrick, C. Daniel Gelatt, and Mario P. Vecchi (*Science*, 1983); independently Vladimír Černý (1985).
   - *Motivation*: Escaping deep local minima in combinatorial VLSI chip design and placement. They recognized the deep isomorphism between combinatorial optimization and the physical annealing of solids modeled by the Metropolis–Hastings (1953) Monte Carlo algorithm.
3. **Ant Colony Optimization (Dorigo, 1992)**:
   - *Creator*: Marco Dorigo (PhD Dissertation, Politecnico di Milano, 1992; Dorigo, Maniezzo & Colorni, *IEEE Trans. Systems, Man, and Cybernetics*, 1996).
   - *Motivation*: Routing and graph search through artificial stigmergy (indirect communication through environmental modification), mimicking the pheromone-laying trails of Argentine ants (*Linepithema humile*) finding shortest paths around obstacles.
4. **Particle Swarm Optimization (Kennedy & Eberhart, 1995)**:
   - *Creators*: James Kennedy (social psychologist) and Russell Eberhart (electrical engineer) (*IEEE International Conference on Neural Networks*, 1995).
   - *Motivation*: Modeling the choreography and synchronized motion of bird flocking (Reynolds' boids) and fish schooling, transformed into a continuous optimization heuristic balancing individual cognitive memory and swarm social knowledge.
5. **Differential Evolution (Storn & Price, 1997)**:
   - *Creators*: Rainer Storn and Kenneth Price (*Journal of Global Optimization*, 1997).
   - *Motivation*: Solving the Chebyshev polynomial fitting problem. Existing genetic algorithms and simulated annealers were notoriously slow on continuous multi-dimensional functions. Storn & Price introduced self-referential vector difference mutations, removing the need for manual mutation step-size tuning.
6. **CMA-ES (Hansen & Ostermeier, 1996, 2001)**:
   - *Creators*: Nikolaus Hansen and Andreas Ostermeier (*Evolutionary Computation*, 2001).
   - *Motivation*: Quasi-Newton methods (BFGS) require exact gradients, while standard Evolution Strategies fail on ill-conditioned, non-separable functions. Hansen designed Covariance Matrix Adaptation to learn the inverse Hessian of the landscape completely derivative-free, achieving rotational invariance.

---

## 3. Mathematical Foundations & Formal Formulations

---

### 3.1 Genetic Algorithms (GAs) and Holland's Schema Theorem

Let the search space be the discrete Boolean hypercube $\Omega = \{0, 1\}^L$. A population at generation $t$ consists of $N$ candidate solutions:
$$P(t) = \{ x_1(t), x_2(t), \dots, x_N(t) \}, \quad x_i \in \{0, 1\}^L$$
Each individual has a fitness score $f(x_i) > 0$.

#### Selection Mechanisms & Selection Pressure
1. **Fitness-Proportionate Selection (Roulette Wheel)**:
   $$P(x_i \text{ selected}) = \frac{f(x_i)}{\sum_{j=1}^N f(x_j)} = \frac{f(x_i)}{N \bar{f}(t)}$$
   *Vulnerability*: Susceptible to premature convergence if one super-individual dominates early, or stagnation when fitness differences become negligible.
2. **Tournament Selection**:
   Sample $k$ individuals uniformly at random from $P(t)$ with replacement. The individual with highest fitness wins the tournament.
   - Tournament size $k$ directly tunes the **selection pressure**: $k=2$ provides gentle exploration; $k \ge 7$ produces aggressive exploitation.
3. **Linear Rank Selection (Baker, 1985)**:
   Sort the population by fitness: $x_{(1)} \le x_{(2)} \le \dots \le x_{(N)}$.
   $$P(x_{(i)}) = \frac{1}{N} \left( \eta^- + (\eta^+ - \eta^-) \frac{i - 1}{N - 1} \right), \quad 1 \le \eta^+ \le 2, \quad \eta^- = 2 - \eta^+$$

#### Crossover and Mutation Operators
- **Single-Point Crossover**: Choose split index $k \in \{1, \dots, L-1\}$. Offspring inherit $x_1[1..k] \circ x_2[k+1..L]$. Occurs with probability $p_c \in [0.6, 0.95]$.
- **Uniform Crossover**: Each gene $j \in \{1, \dots, L\}$ is chosen from parent 1 with probability 0.5 and parent 2 with probability 0.5.
- **Bit-Flip Mutation**: Each bit is independently flipped with probability $p_m \approx \frac{1}{L}$.

#### Holland's Schema Theorem (1975)
A **schema** $H \in \{0, 1, *\}^L$ is a template representing a hyperplane subspace of $\{0, 1\}^L$, where $*$ is a wildcard matching either 0 or 1.
- **Order $o(H)$**: The number of fixed positions (0 or 1) in $H$.
- **Defining Length $\delta(H)$**: The distance between the first and last fixed position:
  $$\delta(H) = \max \{ i : H[i] \ne * \} - \min \{ i : H[i] \ne * \}$$
- **Average Schema Fitness**: $f(H, t) = \frac{1}{|P(t) \cap H|} \sum_{x \in P(t) \cap H} f(x)$.

**Theorem 3.1 (Holland's Schema Theorem — Fundamental Theorem of Genetic Algorithms).**  
Let $m(H, t)$ denote the number of individuals in population $P(t)$ matching schema $H$. Under fitness-proportionate selection, 1-point crossover with probability $p_c$, and independent bit-flip mutation with rate $p_m$, the expected number of representatives in generation $t+1$ satisfies:
$$\mathbb{E}[m(H, t+1)] \ge m(H, t) \cdot \frac{f(H, t)}{\bar{f}(t)} \left[ 1 - p_c \frac{\delta(H)}{L - 1} \right] (1 - p_m)^{o(H)}$$

*Proof.*  
1. *Selection*: The expected count of $H$ after roulette selection is $m(H, t) \frac{f(H, t)}{\bar{f}(t)}$.
2. *Crossover Destruction*: A 1-point crossover disrupts schema $H$ only if the crossover cut-point falls between the first and last fixed bits of $H$. There are $\delta(H)$ such positions out of $L-1$ total possible cut-points. Thus:
   $$\Pr[\text{survival of } H \text{ under crossover}] \ge 1 - p_c \frac{\delta(H)}{L - 1}$$
3. *Mutation Destruction*: For $H$ to survive mutation, all $o(H)$ fixed bits must remain unchanged. Since each bit survives with probability $1 - p_m$:
   $$\Pr[\text{survival of } H \text{ under mutation}] = (1 - p_m)^{o(H)}$$
Combining independent survival probabilities yields the bound. $\blacksquare$

> **The Building Block Hypothesis (Goldberg, 1989)**: Genetic algorithms operate by combining short, low-order, above-average fitness schemata ("building blocks") into progressively higher-order optimal structures.

---

### 3.2 Differential Evolution (DE) (Storn & Price, 1997)

Differential Evolution optimizes a continuous objective $f: \mathbb{R}^D \to \mathbb{R}$ using a population of $NP$ vectors $X(t) = \{ x_1(t), \dots, x_{NP}(t) \}$.

#### The Classic DE/rand/1/bin Operator
For each target vector $x_i(t)$ where $i \in \{1, \dots, NP\}$:
1. **Mutation**: Select three mutually distinct random indices $r_1, r_2, r_3 \in \{1, \dots, NP\} \setminus \{i\}$. Construct the **donor vector** $v_i(t)$:
   $$v_i(t) = x_{r_1}(t) + F \cdot \left( x_{r_2}(t) - x_{r_3}(t) \right)$$
   where $F \in (0, 2]$ is the differential amplification factor (typically $F \in [0.5, 0.9]$).
2. **Binomial Crossover**: Generate the **trial vector** $u_i(t) = (u_{i, 1}, \dots, u_{i, D})$:
   $$u_{i, j} = \begin{cases} v_{i, j}(t) & \text{if } \text{rand}_j(0, 1) \le CR \text{ or } j = j_{\text{rand}} \\ x_{i, j}(t) & \text{otherwise} \end{cases}$$
   where $CR \in [0, 1]$ is the crossover probability, and $j_{\text{rand}} \in \{1, \dots, D\}$ ensures that at least one dimension is inherited from the donor vector.
3. **Greedy Selection**:
   $$x_i(t+1) = \begin{cases} u_i(t) & \text{if } f(u_i(t)) \le f(x_i(t)) \\ x_i(t) & \text{otherwise} \end{cases}$$

**Why Differential Mutation Is Self-Adapting**:  
The difference vector $\Delta = x_{r_2} - x_{r_3}$ automatically adapts to the distribution of the population:
- Early in the search, individuals are widely dispersed; $\|\Delta\|$ is large, driving global exploration.
- Late in the search, individuals cluster around promising basins; $\|\Delta\| \to 0$, automatically reducing step sizes for fine-grained local exploitation without any hand-tuned annealing schedule.

---

### 3.3 Covariance Matrix Adaptation Evolution Strategy (CMA-ES) (Hansen, 2001)

CMA-ES is regarded as the gold standard in continuous black-box optimization. It samples candidate solutions from a multivariate Gaussian distribution:
$$x_k^{(t+1)} \sim m^{(t)} + \sigma^{(t)} \mathcal{N}\left( 0, C^{(t)} \right) \quad \text{for } k = 1, \dots, \lambda$$
where $m^{(t)} \in \mathbb{R}^D$ is the distribution mean, $\sigma^{(t)} > 0$ is the global step size, and $C^{(t)} \in \mathbb{R}^{D \times D}$ is the symmetric positive definite covariance matrix (learning the inverse Hessian).

#### Algorithmic Sequence (CMA-ES Generation Loop)
1. **Sampling & Evaluation**: Sample $\lambda$ offspring candidates and evaluate their fitness $f(x_k)$. Sort candidates by fitness: $x_{1:\lambda} \le x_{2:\lambda} \le \dots \le x_{\lambda:\lambda}$.
2. **Mean Update**: Update the distribution mean using the $\mu < \lambda$ best individuals:
   $$m^{(t+1)} = \sum_{i=1}^\mu w_i x_{i:\lambda}, \quad \sum_{i=1}^\mu w_i = 1, \; w_1 \ge w_2 \ge \dots \ge w_\mu > 0$$
3. **Cumulative Step-Size Adaptation (Path Evolution)**:
   Maintain an evolution path $p_\sigma \in \mathbb{R}^D$ tracking the conjugate direction of successive mean steps:
   $$p_\sigma^{(t+1)} = (1 - c_\sigma) p_\sigma^{(t)} + \sqrt{c_\sigma (2 - c_\sigma) \mu_{\text{eff}}} \cdot (C^{(t)})^{-1/2} \frac{m^{(t+1)} - m^{(t)}}{\sigma^{(t)}}$$
   Update step-size $\sigma$:
   $$\sigma^{(t+1)} = \sigma^{(t)} \exp\left( \frac{c_\sigma}{d_\sigma} \left( \frac{\|p_\sigma^{(t+1)}\|}{\mathbb{E}[\|\mathcal{N}(0, I)\|]} - 1 \right) \right)$$
   If $\|p_\sigma\|$ is larger than expected under random directions, steps are reinforcing each other $\implies$ increase $\sigma$. If orthogonal/canceling $\implies$ decrease $\sigma$.
4. **Covariance Matrix Adaptation**:
   Maintain evolution path $p_c \in \mathbb{R}^D$ and update $C$:
   $$p_c^{(t+1)} = (1 - c_c) p_c^{(t)} + h_\sigma \sqrt{c_c (2 - c_c) \mu_{\text{eff}}} \cdot \frac{m^{(t+1)} - m^{(t)}}{\sigma^{(t)}}$$
   $$C^{(t+1)} = (1 - c_1 - c_\mu) C^{(t)} + c_1 p_c^{(t+1)} (p_c^{(t+1)})^\top + c_\mu \sum_{i=1}^\mu w_i y_{i:\lambda} y_{i:\lambda}^\top$$
   where $y_{i:\lambda} = \frac{x_{i:\lambda} - m^{(t)}}{\sigma^{(t)}}$.

**Invariance Principles of CMA-ES**:
- **Invariance under strictly monotonic transformations**: For any strictly increasing $g: \mathbb{R} \to \mathbb{R}$, optimizing $g(f(x))$ yields identical trajectories because selection depends exclusively on the ranks of candidate solutions.
- **Invariance under rigid coordinate transformations**: Let $y = Q x + b$ where $Q$ is an orthogonal rotation matrix ($Q^\top Q = I$). The algorithm executes identical behavior in the rotated space.

---

### 3.4 Simulated Annealing (Kirkpatrick et al., 1983)

Simulated Annealing models optimization as a statistical physical system cooling into its lowest-energy crystal ground state.

Let $(S, E, \mathcal{N})$ be an optimization instance:
- $S$ is the finite configuration state space.
- $E: S \to \mathbb{R}$ is the energy function to minimize.
- $\mathcal{N}(s) \subseteq S$ is the neighborhood structure of state $s$.

#### Metropolis–Hastings Acceptance Criterion
Given current state $s$, sample a candidate neighbor $s' \in \mathcal{N}(s)$ uniformly at random. Let $\Delta E = E(s') - E(s)$.
The acceptance probability at temperature $T > 0$ is:
$$\Pr[\text{accept } s \to s'] = \begin{cases} 1 & \text{if } \Delta E \le 0 \\ \exp\left( -\frac{\Delta E}{T} \right) & \text{if } \Delta E > 0 \end{cases}$$

#### The Stationary Boltzmann Distribution
At fixed temperature $T$, the transition probabilities define a time-homogeneous Markov chain with transition kernel:
$$P_T(s, s') = \begin{cases} \frac{1}{|\mathcal{N}(s)|} \min\left( 1, \exp\left( -\frac{E(s') - E(s)}{T} \right) \right) & \text{if } s' \in \mathcal{N}(s) \\ 0 & \text{if } s' \notin \mathcal{N}(s) \cup \{s\} \end{cases}$$

**Theorem 3.2 (Detailed Balance & Boltzmann Convergence).**  
Assuming a symmetric neighborhood graph ($s' \in \mathcal{N}(s) \iff s \in \mathcal{N}(s')$ and $|\mathcal{N}(s)| = d$ for all $s$), the Markov chain satisfies the **detailed balance condition**:
$$\pi_T(s) P_T(s, s') = \pi_T(s') P_T(s', s)$$
with unique stationary Gibbs/Boltzmann distribution:
$$\pi_T(s) = \frac{\exp\left( -\frac{E(s)}{T} \right)}{Z(T)}, \quad Z(T) = \sum_{x \in S} \exp\left( -\frac{E(x)}{T} \right)$$
As $T \to 0$, the probability distribution concentrates entirely on the set of global minima:
$$\lim_{T \to 0} \pi_T(s) = \begin{cases} \frac{1}{|S^*|} & \text{if } s \in S^* = \arg\min_{x \in S} E(x) \\ 0 & \text{otherwise} \end{cases}$$

#### Hajek's Cooling Schedule Theorem (1988)
A cooling schedule $T(t)$ dictates how temperature decreases with step $t$.

**Definition 3.1 (Escaping Depth of Local Minima).**  
A state $s$ has a cup of depth $d$ if there exists a path from $s$ to a state of strictly lower energy whose maximum intermediate barrier height is $E(s) + d$. Let $d^*$ be the maximum depth of all non-global local minima.

**Theorem 3.3 (Hajek, 1988).**  
Under a logarithmic cooling schedule $T(t) = \frac{\Gamma}{\log(t + 2)}$, the Markov chain converges asymptotically to the global optimum:
$$\lim_{t \to \infty} \Pr[s(t) \in S^*] = 1 \iff \Gamma \ge d^*$$

*Practical Implication*: While logarithmic cooling guarantees asymptotic convergence, it is impractically slow ($T(t) \sim 1/\log t$). Practical implementations use **geometric cooling schedules**:
$$T(t+1) = \alpha \cdot T(t), \quad \alpha \in [0.85, 0.99]$$
which balance high-temperature exploration with low-temperature local descent.

---

### 3.5 Swarm Intelligence: Ant Colony (ACO) & Particle Swarm (PSO)

#### 1. Ant Colony Optimization (Dorigo, 1992)
ACO solves graph-based routing problems (e.g., Traveling Salesperson). An ensemble of $M$ artificial ants constructs paths through a graph $G = (V, E)$ using pheromone trails $\tau_{ij}$ and heuristic visibility $\eta_{ij} = \frac{1}{d_{ij}}$.

- **Probabilistic State Transition (Random Proportional Rule)**:
  When an ant $k$ is at vertex $i$, the probability of moving to unvisited neighbor $j \in \mathcal{N}_i^k$ is:
  $$p_{ij}^k = \frac{[\tau_{ij}]^\alpha \cdot [\eta_{ij}]^\beta}{\sum_{l \in \mathcal{N}_i^k} [\tau_{il}]^\alpha \cdot [\eta_{il}]^\beta}$$
  where $\alpha \ge 0$ controls the influence of pheromone history, and $\beta \ge 1$ controls the greedy heuristic distance weight.
- **Pheromone Evaporation & Deposition**:
  After all ants complete their tours, pheromones evaporate at rate $\rho \in (0, 1]$:
  $$\tau_{ij} \leftarrow (1 - \rho) \tau_{ij} + \sum_{k=1}^M \Delta \tau_{ij}^k$$
  $$\Delta \tau_{ij}^k = \begin{cases} \frac{Q}{L_k} & \text{if ant } k \text{ used edge } (i, j) \\ 0 & \text{otherwise} \end{cases}$$
  where $L_k$ is the total tour length of ant $k$, and $Q$ is a constant.

#### 2. Particle Swarm Optimization (Kennedy & Eberhart, 1995)
In PSO, a swarm of $P$ particles moves through continuous space $\mathbb{R}^D$. Each particle $i$ has position $x_i \in \mathbb{R}^D$, velocity $v_i \in \mathbb{R}^D$, personal historical best $p_i \in \mathbb{R}^D$, and swarm global best $g \in \mathbb{R}^D$.

- **Velocity Update (Clerc & Kennedy Constriction / Inertia Model)**:
  $$v_i^{(t+1)} = w \cdot v_i^{(t)} + c_1 r_1 \odot \left( p_i - x_i^{(t)} \right) + c_2 r_2 \odot \left( g - x_i^{(t)} \right)$$
- **Position Update**:
  $$x_i^{(t+1)} = x_i^{(t)} + v_i^{(t+1)}$$
  where:
  - $w \in [0.4, 0.9]$ is the inertia weight.
  - $c_1, c_2 \approx 2.0$ are cognitive (individual) and social (swarm) acceleration coefficients.
  - $r_1, r_2 \sim \mathcal{U}(0, 1)^D$ are independent random vectors inducing stochastic exploration.

---

## 4. Algorithmic Comparison Matrix

| Algorithm | Domain | Search Mechanism | Key Parameters | Derivative-Free Convergence Guarantee |
| :--- | :--- | :--- | :--- | :--- |
| **Genetic Algorithms (GAs)** | Discrete $\{0, 1\}^L$, Permutations | Population, Crossover, Mutation | Population $N$, $p_c, p_m$, Tournament size $k$ | Holland's Schema Theorem (exponential trial growth for building blocks) |
| **Differential Evolution (DE)** | Continuous $\mathbb{R}^D$ | Self-referential difference vectors $x_{r_1} + F(x_{r_2} - x_{r_3})$ | Population $NP$, Amplification $F \in [0.5, 0.9]$, $CR \in [0.1, 0.9]$ | Self-adapting step sizes; scales linearly with dimension $D$ |
| **CMA-ES** | Continuous $\mathbb{R}^D$ | Multivariate Gaussian sampling $m + \sigma \mathcal{N}(0, C)$ | Offspring $\lambda$, Parents $\mu$, Learning rates $c_c, c_1, c_\mu$ | Invariant to monotonic fitness scaling and orthogonal coordinate rotations |
| **Simulated Annealing (SA)** | Discrete / Continuous | Single-trajectory Markov Chain with Metropolis acceptance | Cooling schedule $T(t)$, Neighborhood $\mathcal{N}$ | Asymptotic convergence to global optimum under logarithmic cooling (Hajek 1988) |
| **Ant Colony (ACO)** | Combinatorial / Graph Routing | Stigmergic pheromone trail deposits and evaporation | Ant count $M$, Evaporation $\rho$, Exponents $\alpha, \beta$ | Reinforcement learning of shortest paths; overcomes local bottlenecks |
| **Particle Swarm (PSO)** | Continuous $\mathbb{R}^D$ | Velocity attraction toward personal best $p_i$ and global best $g$ | Inertia $w$, Acceleration coefficients $c_1, c_2$ | Constriction factor ensures bounded particle trajectories |

---

## 5. Graded Exercises & Complete Proofs (Levels 0–5)

### Exercise 1 (Warmup: Selection Pressures and Loss of Diversity — Level 0)
Explain the mathematical trade-off between selection pressure and population diversity in genetic algorithms. What happens when tournament size $k = 1$ versus $k = N$?

<details>
<summary>Solution</summary>

- **Tournament Size $k = 1$**: Selection picks an individual uniformly at random with probability $1/N$, completely ignoring fitness values. Selection pressure is zero; the algorithm degenerates into pure random drift without fitness-directed exploitation.
- **Tournament Size $k = N$**: In every tournament, all $N$ individuals participate. The single globally best individual in the population wins 100% of tournaments. Selection pressure is maximal; in a single generation, the entire next mating pool consists solely of copies of the current best individual, causing complete loss of genetic diversity in one step.
- **The Trade-Off**: Intermediate tournament sizes (typically $k \in \{2, 3\}$) introduce a logarithmic selection intensity $\approx \sqrt{2 \ln k}$, ensuring individuals with above-average fitness are favored while preserving subordinate candidate solutions that may carry diverse genetic alleles necessary for downstream crossover. $\blacksquare$
</details>

---

### Exercise 2 (Intermediate: Schema Survival Probability — Level 1)
Consider a Boolean chromosome of length $L = 32$. Let schema $H_1$ be defined by fixed bits at positions 3 and 7: $o(H_1) = 2, \delta(H_1) = 4$.
Let schema $H_2$ be defined by fixed bits at positions 2 and 30: $o(H_2) = 2, \delta(H_2) = 28$.
Assuming 1-point crossover probability $p_c = 0.8$ and bit-flip mutation rate $p_m = 1/32 = 0.03125$:
1. Calculate the crossover destruction probabilities for $H_1$ and $H_2$.
2. Compute the exact schema survival probability under independent crossover and mutation for both schemata.

<details>
<summary>Solution</summary>

**Part 1: Crossover Destruction Probability.**
The probability of crossover disrupting a schema $H$ is bounded by $p_{\text{disrupt}} = p_c \frac{\delta(H)}{L - 1}$.
- For $H_1$:
  $$p_{\text{disrupt}}(H_1) = 0.8 \times \frac{4}{31} = \frac{3.2}{31} \approx 0.1032$$
  Survival under crossover: $1 - p_{\text{disrupt}}(H_1) \ge 1 - 0.1032 = 0.8968$.
- For $H_2$:
  $$p_{\text{disrupt}}(H_2) = 0.8 \times \frac{28}{31} = \frac{22.4}{31} \approx 0.7226$$
  Survival under crossover: $1 - p_{\text{disrupt}}(H_2) \ge 1 - 0.7226 = 0.2774$.

**Part 2: Combined Survival Probability.**
Mutation survival for an order-2 schema is:
$$p_{\text{mut\_surv}} = (1 - p_m)^{o(H)} = (1 - 0.03125)^2 = (0.96875)^2 \approx 0.9385$$
Combined lower bound on schema survival:
- For $H_1$ (compact building block):
  $$P_{\text{surv}}(H_1) \ge 0.8968 \times 0.9385 \approx 0.8416 \quad (84.2\%)$$
- For $H_2$ (diffuse schema):
  $$P_{\text{surv}}(H_2) \ge 0.2774 \times 0.9385 \approx 0.2603 \quad (26.0\%)$$
This illustrates why Holland's Schema Theorem predicts that compact building blocks with small defining lengths survive and propagate exponentially faster than diffuse schemata of identical order. $\blacksquare$
</details>

---

### Exercise 3 (Analytical: Detailed Balance of Simulated Annealing — Level 2)
Let $P_T(s, s')$ be the Metropolis transition kernel on a regular neighborhood graph with degree $d$.
Prove that the stationary distribution $\pi_T(s) = \frac{1}{Z(T)} \exp(-E(s)/T)$ satisfies the detailed balance equation:
$$\pi_T(s) P_T(s, s') = \pi_T(s') P_T(s', s) \quad \forall s, s' \in S$$

<details>
<summary>Solution</summary>

If $s' \notin \mathcal{N}(s)$ and $s' \ne s$, then $P_T(s, s') = 0$ and $P_T(s', s) = 0$, trivially satisfying $0 = 0$.
Now assume $s' \in \mathcal{N}(s)$. Since the neighborhood graph is regular and symmetric, $|\mathcal{N}(s)| = |\mathcal{N}(s')| = d$.
Recall the transition probability:
$$P_T(s, s') = \frac{1}{d} \min\left( 1, \exp\left( -\frac{E(s') - E(s)}{T} \right) \right)$$
Without loss of generality, assume $E(s') \ge E(s)$. Let $\Delta E = E(s') - E(s) \ge 0$.
Then:
$$P_T(s, s') = \frac{1}{d} \exp\left( -\frac{\Delta E}{T} \right)$$
For the reverse transition $s' \to s$, we have $E(s) - E(s') = -\Delta E \le 0$. Therefore:
$$P_T(s', s) = \frac{1}{d} \min(1, \exp(\Delta E / T)) = \frac{1}{d} \cdot 1 = \frac{1}{d}$$
Now evaluate both sides of the detailed balance equation:
- Left-hand side:
  $$\pi_T(s) P_T(s, s') = \frac{\exp(-E(s)/T)}{Z(T)} \cdot \frac{1}{d} \exp\left( -\frac{E(s') - E(s)}{T} \right) = \frac{1}{d \cdot Z(T)} \exp\left( -\frac{E(s')}{T} \right)$$
- Right-hand side:
  $$\pi_T(s') P_T(s', s) = \frac{\exp(-E(s')/T)}{Z(T)} \cdot \frac{1}{d} = \frac{1}{d \cdot Z(T)} \exp\left( -\frac{E(s')}{T} \right)$$
Both sides are identical. Since detailed balance holds, $\pi_T$ is guaranteed to be a stationary distribution of the Markov chain. $\blacksquare$
</details>

---

### Exercise 4 (Algorithmic: Differential Evolution Coordinate Diversity — Level 3)
In continuous optimization, premature convergence occurs when population variance collapses along one coordinate.
Prove that in Differential Evolution with mutation $v_i = x_{r_1} + F(x_{r_2} - x_{r_3})$, if the population has non-zero coordinate variance along axis $j$, the expected difference $|v_{i, j} - x_{r_1, j}|$ is strictly positive, and derive the variance of the donor vector $\text{Var}(v_{i, j})$ as a function of population variance $\sigma_j^2$.

<details>
<summary>Solution</summary>

Let $X_j$ be the random variable representing coordinate $j$ of individuals drawn uniformly from the current population $P$, with population mean $\mu_j$ and variance $\sigma_j^2 > 0$.
The three indices $r_1, r_2, r_3$ are chosen uniformly and independently from the population (for large $NP$, sampling without replacement approximates i.i.d. draws).
The donor coordinate is:
$$V_j = X_{r_1, j} + F \left( X_{r_2, j} - X_{r_3, j} \right)$$
Taking expectations:
$$\mathbb{E}[V_j] = \mathbb{E}[X_{r_1, j}] + F \mathbb{E}[X_{r_2, j}] - F \mathbb{E}[X_{r_3, j}] = \mu_j + F \mu_j - F \mu_j = \mu_j$$
Since $X_{r_1}, X_{r_2}, X_{r_3}$ are pairwise uncorrelated:
$$\begin{aligned}
\text{Var}(V_j) &= \text{Var}(X_{r_1, j}) + F^2 \text{Var}(X_{r_2, j}) + (-F)^2 \text{Var}(X_{r_3, j}) \\
&= \sigma_j^2 + F^2 \sigma_j^2 + F^2 \sigma_j^2 \\
&= (1 + 2 F^2) \sigma_j^2
\end{aligned}$$
Because $F > 0$, the expansion factor satisfies $1 + 2 F^2 > 1$.
For instance, if $F = 0.7$, then $1 + 2(0.49) = 1.98$, nearly doubling the sampling variance!
This mathematical property proves that the mutation operator in Differential Evolution actively prevents premature variance collapse, providing exploration along any coordinate where population diversity is non-zero. $\blacksquare$
</details>

---

### Exercise 5 (Hard: Rotational Invariance of CMA-ES — Level 4)
Prove that the Covariance Matrix Adaptation (CMA-ES) algorithm is invariant under rigid orthogonal coordinate rotations. Specifically, let $Q \in \mathbb{R}^{D \times D}$ be an orthogonal matrix ($Q^\top Q = I$). If function $f(x)$ is transformed to $g(y) = f(Q^\top y)$, prove that the sequence of distribution means and covariance matrices satisfy $m_y^{(t)} = Q m_x^{(t)}$ and $C_y^{(t)} = Q C_x^{(t)} Q^\top$.

<details>
<summary>Solution</summary>

We prove the claim by induction on generation $t$.
- **Base case $t = 0$**: Let $m_y^{(0)} = Q m_x^{(0)}$ and $C_y^{(0)} = Q C_x^{(0)} Q^\top = Q I Q^\top = I$.
- **Inductive Step**:
  Offspring in the $x$-space are generated as $x_k = m_x^{(t)} + \sigma^{(t)} z_k$ where $z_k \sim \mathcal{N}(0, C_x^{(t)})$.
  In the rotated $y$-space, offspring are generated as:
  $$y_k = m_y^{(t)} + \sigma^{(t)} \tilde{z}_k, \quad \tilde{z}_k \sim \mathcal{N}(0, C_y^{(t)}) = \mathcal{N}(0, Q C_x^{(t)} Q^\top)$$
  By properties of linear transformations on Gaussian vectors, $\tilde{z}_k \stackrel{d}{=} Q z_k$.
  Therefore:
  $$y_k = Q m_x^{(t)} + \sigma^{(t)} Q z_k = Q (m_x^{(t)} + \sigma^{(t)} z_k) = Q x_k$$
  Now evaluate objective function values:
  $$g(y_k) = f(Q^\top y_k) = f(Q^\top Q x_k) = f(x_k)$$
  Because the function values are identically equal, the rank ordering of candidates in $y$-space is **strictly identical** to the ranking in $x$-space:
  $$y_{i:\lambda} = Q x_{i:\lambda} \quad \forall i \in \{1, \dots, \mu\}$$
  Now update the mean:
  $$m_y^{(t+1)} = \sum_{i=1}^\mu w_i y_{i:\lambda} = \sum_{i=1}^\mu w_i Q x_{i:\lambda} = Q \left( \sum_{i=1}^\mu w_i x_{i:\lambda} \right) = Q m_x^{(t+1)}$$
  Now consider the normalized displacement vectors:
  $$Y_{i:\lambda} = \frac{y_{i:\lambda} - m_y^{(t)}}{\sigma^{(t)}} = \frac{Q x_{i:\lambda} - Q m_x^{(t)}}{\sigma^{(t)}} = Q \left( \frac{x_{i:\lambda} - m_x^{(t)}}{\sigma^{(t)}} \right) = Q X_{i:\lambda}$$
  The outer product update is:
  $$Y_{i:\lambda} Y_{i:\lambda}^\top = (Q X_{i:\lambda})(Q X_{i:\lambda})^\top = Q X_{i:\lambda} X_{i:\lambda}^\top Q^\top$$
  Similarly, the evolution path transforms as $p_{c, y}^{(t+1)} = Q p_{c, x}^{(t+1)}$.
  Substituting into the covariance update:
  $$\begin{aligned}
  C_y^{(t+1)} &= (1 - c_1 - c_\mu) C_y^{(t)} + c_1 p_{c, y} p_{c, y}^\top + c_\mu \sum_{i=1}^\mu w_i Y_{i:\lambda} Y_{i:\lambda}^\top \\
  &= (1 - c_1 - c_\mu) Q C_x^{(t)} Q^\top + c_1 Q p_{c, x} p_{c, x}^\top Q^\top + c_\mu \sum_{i=1}^\mu w_i Q X_{i:\lambda} X_{i:\lambda}^\top Q^\top \\
  &= Q \left( (1 - c_1 - c_\mu) C_x^{(t)} + c_1 p_{c, x} p_{c, x}^\top + c_\mu \sum_{i=1}^\mu w_i X_{i:\lambda} X_{i:\lambda}^\top \right) Q^\top \\
  &= Q C_x^{(t+1)} Q^\top
  \end{aligned}$$
  By induction, the algorithm in the rotated coordinate system behaves identically to the algorithm in the original coordinates rotated by $Q$. $\blacksquare$
</details>

---

### Exercise 6 (Post-PhD Theoretical Depth: Hajek's Cooling Schedule Depth Barrier — Level 5)
State and prove Hajek's theorem on why any polynomial cooling schedule $T(t) = T_0 / (1 + \alpha t)$ fails to guarantee convergence to the global minimum on a finite landscape with a local minimum of depth $d^* > 0$, whereas the logarithmic schedule $T(t) = \Gamma / \log(t + 2)$ with $\Gamma \ge d^*$ succeeds.

<details>
<summary>Solution</summary>

**Part 1: The Borel-Cantelli Lemma Setup.**
Let $s_{\text{loc}}$ be a non-global local minimum surrounded by an energy barrier of depth $d^*$.
To escape the cup of $s_{\text{loc}}$, the Markov chain must make an uphill jump with energy increase $\Delta E \ge d^*$.
At step $t$ with temperature $T(t)$, the probability of making an escaping transition is bounded by:
$$P_{\text{escape}}(t) \le C \exp\left( -\frac{d^*}{T(t)} \right)$$
for some constant $C > 0$.
By the **Borel–Cantelli Lemma (First Part)**:
If the sum of escaping probabilities over all time converges, $\sum_{t=1}^\infty P_{\text{escape}}(t) < \infty$, then the probability of escaping infinitely often is zero. Beyond some finite time $t_0$, the chain will make zero escapes and become permanently trapped in the local minimum!

**Part 2: Failure of Polynomial Cooling Schedules.**
Consider a polynomial cooling schedule $T(t) = \frac{T_0}{t^p}$ for $p > 0$ (including linear cooling $p=1$):
$$\exp\left( -\frac{d^*}{T(t)} \right) = \exp\left( -\frac{d^* t^p}{T_0} \right)$$
Now evaluate the infinite series of escaping probabilities:
$$\sum_{t=1}^\infty P_{\text{escape}}(t) \le C \sum_{t=1}^\infty \exp\left( -\frac{d^* t^p}{T_0} \right)$$
For any $p > 0$, the terms decay exponentially fast in $t^p$. By the integral test:
$$\int_1^\infty \exp\left( -\frac{d^* u^p}{T_0} \right) du < \infty$$
The series converges!
Therefore, by the Borel–Cantelli Lemma, if the system falls into the basin of $s_{\text{loc}}$ at an epoch where temperature has cooled sufficiently, the probability of ever escaping is strictly bounded away from 1. With non-zero probability, the search is permanently trapped in a suboptimal local minimum.

**Part 3: Success of Logarithmic Cooling Schedules.**
Now consider Hajek's logarithmic schedule $T(t) = \frac{\Gamma}{\ln(t + 2)}$:
$$\exp\left( -\frac{d^*}{T(t)} \right) = \exp\left( -\frac{d^* \ln(t + 2)}{\Gamma} \right) = (t + 2)^{-\frac{d^*}{\Gamma}}$$
Now evaluate the sum of escape probabilities:
$$\sum_{t=1}^\infty P_{\text{escape}}(t) \sim \sum_{t=1}^\infty \frac{1}{(t + 2)^{d^* / \Gamma}}$$
This is a standard $p$-series with exponent $p = \frac{d^*}{\Gamma}$.
By the $p$-series convergence theorem:
$$\sum_{t=1}^\infty \frac{1}{t^{d^* / \Gamma}} = \infty \iff \frac{d^*}{\Gamma} \le 1 \iff \Gamma \ge d^*$$
When $\Gamma \ge d^*$, the sum of escape probabilities **diverges**.
By the Second Borel–Cantelli Lemma (adapted for weakly dependent Markov chains), the chain escapes any local minimum with probability 1. As $T \to 0$, the Boltzmann stationary distribution concentrates mass exclusively on global minima, guaranteeing $\lim_{t \to \infty} \Pr[s(t) \in S^*] = 1$. $\blacksquare$
</details>

---

## 6. Mastery Checklist

- [ ] Can you state Holland's Schema Theorem and calculate schema destruction bounds under 1-point crossover and bit-flip mutation?
- [ ] Can you explain why Differential Evolution's vector difference mutation $x_{r_1} + F(x_{r_2} - x_{r_3})$ naturally adapts step sizes without a cooling schedule?
- [ ] Can you explain how CMA-ES achieves rotational invariance ($C_y = Q C_x Q^\top$) and how path evolution $p_\sigma$ tunes the global step size?
- [ ] Can you derive the detailed balance condition proving that Metropolis acceptance yields the Gibbs-Boltzmann stationary distribution $\pi_T(s) \propto \exp(-E(s)/T)$?
- [ ] Can you state Hajek's logarithmic cooling theorem and explain why polynomial cooling schedules fail to guarantee global convergence on landscapes with barrier depth $d^*$?
- [ ] Can you describe the pheromone evaporation mechanism in Ant Colony Optimization and why it prevents the swarm from stagnating on suboptimal cycles?
