# Exercises: Evolutionary and Nature-Inspired Search (Stage 03 — Branch 12)

Welcome to the exercise suite for **Evolutionary and Nature-Inspired Search**. This curriculum spans classical evolutionary algorithms, continuous metaheuristics, swarm intelligence, formal runtime analysis via drift theorems, and crossover population synergy on rugged landscapes.

---

### Exercise 1 (Level 0 - Intuitive Introduction): The (1+1) Evolutionary Algorithm on OneMax
Let $f: \{0, 1\}^n \to \{0, 1, \dots, n\}$ be the OneMax function $f(x) = \sum_{i=1}^n x_i$.
The (1+1) EA maintains a single candidate solution $x \in \{0, 1\}^n$. In each iteration, it creates an offspring $x'$ by flipping each bit of $x$ independently with mutation probability $p = 1/n$. It replaces $x$ with $x'$ if and only if $f(x') \ge f(x)$.
1. Formulate the Method of Artificial Fitness Levels (Wegener 2001).
2. For an individual with $n - i$ ones ($i$ zero bits remaining), prove that the probability of strictly increasing fitness in a single mutation step is at least:
   $$s_i \ge i \cdot \frac{1}{n} \left(1 - \frac{1}{n}\right)^{n-1} \ge \frac{i}{e n}$$
3. Conclude that the expected runtime (number of fitness evaluations) satisfies:
   $$\mathbb{E}[T] \le \sum_{i=1}^n \frac{1}{s_i} \le e n \sum_{i=1}^n \frac{1}{i} = e n H_n = O(n \log n)$$
4. Implement the (1+1) EA and verify that the average number of evaluations across independent runs on $n = 30$ matches the $O(n \log n)$ theoretical expectation.

---

### Exercise 2 (Level 1 - Formal Foundations): Genetic Algorithms for MAX-k-SAT and the Schema Theorem
Let $\Phi$ be a Boolean CNF formula with $m$ clauses over $n$ variables. The objective is to maximize $f(x) = \sum_{j=1}^m \mathbf{1}_{\{C_j \text{ satisfied by } x\}}$.
1. Formulate Holland's Schema Theorem (1975):
   $$\mathbb{E}[m(H, t+1)] \ge m(H, t) \frac{f(H, t)}{\bar{f}(t)} \left[1 - p_c \frac{\delta(H)}{L - 1} - o(H) p_m \right]$$
   where $H \in \{0, 1, *\}^L$ is a schema, $\delta(H)$ is its defining length, $o(H)$ is its order, and $\bar{f}(t)$ is average population fitness.
2. Implement `GeneticAlgorithmMaxSAT` with tournament selection, 1-point crossover, and bit-flip mutation.
3. Verify that the best fitness monotonically improves and achieves a satisfying assignment for a non-trivial 3-SAT formula.

---

### Exercise 3 (Level 2 - Theoretical Analysis): Ant Colony Optimization and Pheromone Convergence
Ant Colony Optimization (ACO) solves combinatorial optimization problems by mimicking ant foraging stigmergy. For the Traveling Salesperson Problem (TSP) on complete graph $K_n$ with edge costs $d_{ij}$:
1. Formulate the ant transition rule from node $i$ to unvisited node $j \in \mathcal{N}_i$:
   $$p_{ij}^k = \frac{[\tau_{ij}]^\alpha [\eta_{ij}]^\beta}{\sum_{l \in \mathcal{N}_i} [\tau_{il}]^\alpha [\eta_{il}]^\beta}$$
   where $\tau_{ij}$ is pheromone intensity, $\eta_{ij} = 1/d_{ij}$ is heuristic visibility, and $\alpha, \beta \ge 0$.
2. Formulate the pheromone evaporation and deposition rule:
   $$\tau_{ij} \leftarrow (1 - \rho)\tau_{ij} + \sum_{k=1}^m \Delta \tau_{ij}^k, \quad \Delta \tau_{ij}^k = \frac{Q}{L_k} \text{ if ant } k \text{ used edge } (i, j)$$
3. Implement `AntColonyOptimizationTSP` and demonstrate convergence towards a minimal tour on a geometric TSP instance.

---

### Exercise 4 (Level 3 - Algorithmic Implementation): Differential Evolution (DE/rand/1/bin)
Differential Evolution (Storn & Price 1997) is a continuous population-based metaheuristic for minimizing $f: \mathbb{R}^D \to \mathbb{R}$.
1. Formulate the mutation operator DE/rand/1: for each target vector $x_i$, sample three distinct random individuals $x_{r1}, x_{r2}, x_{r3} \ne x_i$ and construct mutant vector:
   $$v_i = x_{r1} + F \cdot (x_{r2} - x_{r3})$$
   with differential weight $F \in (0, 2]$.
2. Formulate binomial crossover:
   $$u_{i,j} = \begin{cases} v_{i,j} & \text{if } \mathrm{rand}(0, 1) \le C_r \text{ or } j = j_{\mathrm{rand}} \\ x_{i,j} & \text{otherwise} \end{cases}$$
3. Implement `DifferentialEvolution` and verify convergence to the global optimum ($f(x^*) < 10^{-4}$) on the Sphere function $f(x) = \sum_{j=1}^D x_j^2$.

---

### Exercise 5 (Level 4 - Practical / Applied): Permutation Genetic Algorithms for TSP
In permutation-based optimization, traditional crossover produces invalid tours with duplicate or missing vertices.
1. Formulate Order Crossover (OX): given parents $P_1, P_2$, select two random cut points. Copy the substring between cut points from $P_1$ into offspring $O_1$. Fill the remaining positions with cities in the order they appear in $P_2$ starting after the second cut point, skipping cities already present.
2. Formulate the 2-opt inversion mutation operator.
3. Implement `PermutationGATSP` and verify that every generated offspring maintains a valid tour permutation throughout 100 generations.

---

### Exercise 6 (Level 5 - Research Frontier & Rigorous Proofs): Additive and Multiplicative Drift Theorems
Drift Analysis (He & Yao 2001, Doerr et al. 2012) provides a rigorous mathematical framework to derive hitting times of Markov chains modeling randomized search heuristics.
1. **Additive Drift Theorem**: Let $\{X_t\}_{t \ge 0}$ be a Markov chain over $\mathbb{R}_{\ge 0}$ with $X_0 = s_0$ and stopping time $T = \min\{t \ge 0 : X_t = 0\}$. If there exists constant $\delta > 0$ such that:
   $$\mathbb{E}[X_t - X_{t+1} \mid X_t > 0] \ge \delta$$
   prove that $\mathbb{E}[T \mid X_0] \le \frac{X_0}{\delta}$.
2. **Multiplicative Drift Theorem**: If the drift is proportional to the current distance:
   $$\mathbb{E}[X_t - X_{t+1} \mid X_t] \ge \delta X_t$$
   prove that $\mathbb{E}[T \mid X_0] \le \frac{1 + \ln(X_0 / x_{\min})}{\delta}$.
3. Apply the Multiplicative Drift Theorem to the OneMax problem with $X_t = n - f(x_t)$ and derive the exact upper bound $e n \ln(n) + O(n)$. Verify the empirical drift condition numerically.

---

### Exercise 7 (Level 6 - Frontier Research Challenge): Crossover and Population Synergy on Rugged Jump Landscapes
Consider the $\mathrm{Jump}_{n, k}$ pseudo-Boolean benchmark:
$$\mathrm{Jump}_{n, k}(x) = \begin{cases} k + \mathrm{OneMax}(x) & \text{if } \mathrm{OneMax}(x) \le n - k \text{ or } \mathrm{OneMax}(x) = n \\ n - \mathrm{OneMax}(x) & \text{otherwise} \end{cases}$$
1. Prove that any mutation-based algorithm (such as (1+1) EA) requires $\Theta(n^k)$ evaluations to cross the valley of deceptive fitness of width $k$.
2. Formulate the $(\mu + 1)$ GA with uniform crossover and diversity preservation.
3. Review Jansen & Wegener's landmark discovery and Doerr et al. (2015): prove how two parents with diverse fitness levels can recombine via crossover to produce the optimal string in expected time $O(n \log n + \binom{n}{k} / \dots) = O(n^2 \log n)$ when $k = O(\log n)$, achieving an exponential speedup over pure mutation.
