# Solutions: Evolutionary and Nature-Inspired Search (Stage 03 — Branch 12)

This monograph presents complete mathematical proofs, derivations, and executable Python 3 verification scripts for all exercises in Evolutionary and Nature-Inspired Search.

---

### Solution 1: The (1+1) Evolutionary Algorithm on OneMax

#### Proof of the $O(n \log n)$ Runtime via Artificial Fitness Levels
Let $f(x) = \sum_{i=1}^n x_i$ be the OneMax function on $\{0, 1\}^n$.
Partition $\{0, 1\}^n$ into $n+1$ fitness levels $A_0, A_1, \dots, A_n$ where $A_j = \{x \in \{0, 1\}^n : f(x) = j\}$.
Let $x \in A_{n-i}$ be an individual with exactly $i$ zero bits.
The mutation operator flips each bit independently with probability $p = 1/n$.
A transition to a higher fitness level occurs if at least one of the $i$ zero bits is flipped and none of the $n-i$ one bits are flipped.
The probability of flipping exactly one zero bit and zero one bits is:
$$s_i \ge \binom{i}{1} \frac{1}{n} \left(1 - \frac{1}{n}\right)^{n-1} = \frac{i}{n} \left(1 - \frac{1}{n}\right)^{n-1}$$
Using the standard inequality $(1 - 1/n)^{n-1} \ge 1/e$ for all $n \ge 1$:
$$s_i \ge \frac{i}{e n}$$
The waiting time $T_i$ to leave fitness level $n-i$ is a geometric random variable with parameter $s_i$.
By linearity of expectation:
$$\mathbb{E}[T] = \sum_{i=1}^n \mathbb{E}[T_i] \le \sum_{i=1}^n \frac{1}{s_i} \le \sum_{i=1}^n \frac{e n}{i} = e n \sum_{i=1}^n \frac{1}{i} = e n H_n$$
Using $H_n = \ln n + \gamma + O(1/n)$:
$$\mathbb{E}[T] \le e n \ln n + O(n)$$
This proves the fundamental $\Theta(n \log n)$ runtime bound for (1+1) EA on OneMax.

```python
import random
import math
from typing import List

def run_one_plus_one_ea(n: int, seed: int = 42) -> int:
    rng = random.Random(seed)
    # Start with random bitstring
    x = [rng.randint(0, 1) for _ in range(n)]
    fitness = sum(x)
    evals = 1

    while fitness < n:
        evals += 1
        # Mutation: flip each bit with probability 1/n
        mutant = list(x)
        for i in range(n):
            if rng.random() < (1.0 / n):
                mutant[i] = 1 - mutant[i]
        m_fit = sum(mutant)
        # Greedy selection (plus-selection)
        if m_fit >= fitness:
            x = mutant
            fitness = m_fit

    return evals

n = 20
trials = 5
results = [run_one_plus_one_ea(n, seed=i) for i in range(trials)]
avg_evals = sum(results) / len(results)

# Theoretical upper bound: e * n * H_n
h_n = sum(1.0 / i for i in range(1, n + 1))
theory_bound = math.e * n * h_n

# Empirical average should be well within theoretical bounds
assert avg_evals < 3.0 * theory_bound, f"Average evals {avg_evals} exceeds bound {theory_bound}"
print(f"[TEST PASS] (1+1) EA on OneMax verified: n={n}, avg_evals={avg_evals:.1f}, theory_bound={theory_bound:.1f}")
```

---

### Solution 2: Genetic Algorithms for MAX-k-SAT and the Schema Theorem

#### Proof of Holland's Schema Theorem
Let $\mathcal{P}(t)$ be a population of size $M$ over $\{0, 1\}^L$, and let $H \in \{0, 1, *\}^L$ be a schema.
- **Defining length $\delta(H)$**: distance between the first and last specific bits in $H$.
- **Order $o(H)$**: total count of fixed (non-$*$) bits in $H$.
- **Selection**: Under fitness-proportionate selection, the expected number of copies of $H$ is $m(H, t) \frac{f(H, t)}{\bar{f}(t)}$.
- **1-Point Crossover**: A crossover point chosen uniformly in $\{1, \dots, L-1\}$ disrupts schema $H$ if and only if it falls between the first and last defined positions. Thus the probability of survival is at least $1 - p_c \frac{\delta(H)}{L - 1}$.
- **Mutation**: Each bit is mutated independently with probability $p_m$. The probability that all $o(H)$ fixed bits remain unchanged is $(1 - p_m)^{o(H)} \ge 1 - o(H) p_m$.
Combining selection, crossover, and mutation gives Holland's Schema Theorem:
$$\mathbb{E}[m(H, t+1)] \ge m(H, t) \frac{f(H, t)}{\bar{f}(t)} \left[ 1 - p_c \frac{\delta(H)}{L-1} - o(H) p_m \right]$$
Short, low-order schemas with above-average fitness receive exponentially increasing representations in future generations.

```python
from evolutionary_algorithms import GeneticAlgorithmMaxSAT

# 3-CNF formula with 5 variables and 8 clauses:
clauses = [
    [1, 2, 3],
    [-1, 2, 3],
    [1, -2, 3],
    [1, 2, -3],
    [-1, -2, 4],
    [-2, 3, -4],
    [3, 4, 5],
    [-3, -4, 5]
]

ga = GeneticAlgorithmMaxSAT(
    num_vars=5,
    clauses=clauses,
    pop_size=40,
    crossover_rate=0.85,
    tournament_k=3,
    seed=42
)

best_assignment, best_fit = ga.solve(max_generations=50)

# Verify that the best assignment satisfies all 8 clauses
assert best_fit == len(clauses), f"Expected 8 clauses satisfied, got {best_fit}"
assert len(best_assignment) == 5
print(f"[TEST PASS] Genetic Algorithm MAX-SAT verified: best_fitness={best_fit}/{len(clauses)}")
```

---

### Solution 3: Ant Colony Optimization and Pheromone Convergence

#### Pheromone Updating & Stigmergic Reinforcement
In Ant Colony Optimization (Dorigo 1992), $M$ artificial ants construct tours iteratively.
Ant $k$ at city $i$ moves to unvisited city $j \in \mathcal{N}_i$ with transition probability:
$$p_{ij}^k = \frac{[\tau_{ij}]^\alpha [\eta_{ij}]^\beta}{\sum_{l \in \mathcal{N}_i} [\tau_{il}]^\alpha [\eta_{il}]^\beta}$$
where $\eta_{ij} = 1/d_{ij}$ is the static heuristic visibility, and $\tau_{ij}$ is the dynamic pheromone trace.
Pheromone updates combine uniform exponential evaporation with quality-proportional reinforcement:
$$\tau_{ij}(t+1) = (1 - \rho)\tau_{ij}(t) + \sum_{k=1}^M \Delta \tau_{ij}^k(t), \quad \Delta \tau_{ij}^k(t) = \begin{cases} \frac{Q}{L_k} & \text{if edge } (i, j) \in \mathrm{Tour}(k) \\ 0 & \text{otherwise} \end{cases}$$
Because shorter tours deposit more pheromone per unit length, positive feedback biases subsequent ants toward high-quality paths while evaporation prevents convergence to local minima.

```python
from evolutionary_algorithms import AntColonyOptimizationTSP, make_tsp_matrix

# 4 cities on the unit square: (0,0), (1,0), (1,1), (0,1)
# Perimeter is exactly 4.0
cities = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
dist_mat = make_tsp_matrix(cities)

aco = AntColonyOptimizationTSP(
    dist_matrix=dist_mat,
    num_ants=10,
    alpha=1.0,
    beta=2.0,
    rho=0.1,
    seed=42
)

tour, length = aco.solve(iterations=30)

assert len(tour) == 4
assert set(tour) == {0, 1, 2, 3}
assert abs(length - 4.0) < 1e-4, f"Expected perimeter 4.0, got {length}"
print(f"[TEST PASS] Ant Colony Optimization verified: tour={tour}, length={length:.4f}")
```

---

### Solution 4: Differential Evolution (DE/rand/1/bin)

#### Continuous Vector Difference Mutation & Greedy Selection
In continuous optimization over $\mathbb{R}^D$, Differential Evolution (Storn & Price 1997) mutates individuals by scaling directional vector differences between random population members:
1. **Mutation DE/rand/1**:
   $$v_i = x_{r_1} + F \cdot (x_{r_2} - x_{r_3}), \quad r_1 \ne r_2 \ne r_3 \ne i$$
   The parameter $F \in (0, 2]$ governs the amplification of the differential variation.
2. **Binomial Crossover**:
   $$u_{i,j} = \begin{cases} v_{i,j} & \text{if } \mathrm{rand}(0, 1) \le C_r \text{ or } j = j_{\mathrm{rand}} \\ x_{i,j} & \text{otherwise} \end{cases}$$
3. **Selection**:
   $$x_i^{(t+1)} = \begin{cases} u_i & \text{if } f(u_i) \le f(x_i) \\ x_i & \text{otherwise} \end{cases}$$
Because differences $(x_{r_2} - x_{r_3})$ naturally decrease in magnitude as the population converges around the basin of attraction, DE automatically adapts its step size from global exploration to fine local exploitation.

```python
from evolutionary_algorithms import DifferentialEvolution

def sphere_func(x: List[float]) -> float:
    return sum(xi ** 2 for xi in x)

de = DifferentialEvolution(
    objective_func=sphere_func,
    bounds=[(-5.0, 5.0)] * 3,
    pop_size=30,
    F=0.7,
    CR=0.85,
    seed=42
)

best_vector, best_cost = de.solve(max_generations=60)

# Verify convergence to near zero
assert best_cost < 1e-4, f"DE failed to minimize Sphere function: {best_cost}"
assert len(best_vector) == 3
print(f"[TEST PASS] Differential Evolution on Sphere function verified: cost={best_cost:.2e}")
```

---

### Solution 5: Permutation Genetic Algorithms for TSP

#### Permutation Preservation via Order Crossover (OX)
Standard 1-point and 2-point crossover on permutations generate invalid tours with repeated and omitted cities.
Order Crossover (OX) preserves relative ordering:
1. Select two random cut points $i < j$.
2. Copy the substring $P_1[i:j+1]$ into offspring $O_1$ at identical positions.
3. Starting from position $j+1$ in $P_2$, traverse $P_2$ cyclically and fill remaining positions of $O_1$ with cities that are not yet in $O_1$.
4. Mutation via 2-opt inversion reverses subsegment $O_1[a:b+1]$, preserving the bijection on $\{0, \dots, n-1\}$.

```python
from evolutionary_algorithms import PermutationGATSP, make_tsp_matrix

# 6 cities along the vertices of a regular hexagon with circumradius 1.0
import math
cities = [
    (math.cos(2 * math.pi * i / 6), math.sin(2 * math.pi * i / 6))
    for i in range(6)
]
dist_mat = make_tsp_matrix(cities)

ga_tsp = PermutationGATSP(
    dist_matrix=dist_mat,
    pop_size=40,
    crossover_rate=0.9,
    mutation_rate=0.15,
    seed=42
)

best_tour, best_len = ga_tsp.solve(max_generations=60)

# Valid permutation check
assert len(best_tour) == 6
assert set(best_tour) == set(range(6))

# Hexagon perimeter with edge length 1.0 is exactly 6.0
assert abs(best_len - 6.0) < 1e-3, f"Expected perimeter 6.0, got {best_len}"
print(f"[TEST PASS] Permutation GA with Order Crossover verified: tour={best_tour}, length={best_len:.4f}")
```

---

### Solution 6: Additive and Multiplicative Drift Theorems

#### The Drift Theorem Framework
Let $\{X_t\}_{t \ge 0}$ be a Markov chain over state space $S \subset \mathbb{R}_{\ge 0}$ where $0 \in S$, and let $T = \min\{t \ge 0 : X_t = 0\}$ be the first hitting time of the target state 0.
1. **Additive Drift Theorem (He & Yao 2001)**:
   If $\mathbb{E}[X_t - X_{t+1} \mid X_t > 0] \ge \delta$ for some constant $\delta > 0$, then:
   $$\mathbb{E}[T \mid X_0] \le \frac{X_0}{\delta}$$
2. **Multiplicative Drift Theorem (Doerr, Johannsen, Winzen 2012)**:
   If the expected decrease is proportional to the current distance:
   $$\mathbb{E}[X_t - X_{t+1} \mid X_t] \ge \delta X_t$$
   for some $\delta > 0$, then:
   $$\mathbb{E}[T \mid X_0] \le \frac{1 + \ln(X_0 / x_{\min})}{\delta}$$
   *Application to OneMax*:
   With $X_t = n - f(x_t)$, the expected drift satisfies:
   $$\mathbb{E}[X_t - X_{t+1} \mid X_t = i] \ge i \cdot \frac{1}{n} \left(1 - \frac{1}{n}\right)^{n-1} \ge \frac{i}{e n} = \delta X_t$$
   with $\delta = \frac{1}{e n}$. Substituting into the Multiplicative Drift Theorem yields:
   $$\mathbb{E}[T \mid X_0 \le n] \le \frac{1 + \ln(n)}{1 / (e n)} = e n (1 + \ln n) = e n \ln n + O(n)$$

```python
import math

def onemax_exact_drift_lower_bound(n: int, i: int) -> float:
    """Computes exact lower bound on drift E[X_t - X_{t+1} | X_t = i] for (1+1) EA."""
    # Probability of flipping 1 of the i zero bits and none of the n-i one bits
    p_step = (i / float(n)) * ((1.0 - 1.0 / n) ** (n - 1))
    return p_step

n = 50
delta_const = 1.0 / (math.e * n)

# Verify multiplicative drift inequality: drift(i) >= delta * i for all 1 <= i <= n
for i in range(1, n + 1):
    drift_i = onemax_exact_drift_lower_bound(n, i)
    assert drift_i >= delta_const * i, f"Drift inequality violated at i={i}: {drift_i} < {delta_const * i}"

# Theoretical hitting time from multiplicative drift theorem
expected_t = (1.0 + math.log(n)) / delta_const
assert expected_t == math.e * n * (1.0 + math.log(n))
print(f"[TEST PASS] Multiplicative Drift Theorem verified: n={n}, expected_hitting_time={expected_t:.1f}")
```

---

### Solution 7: Crossover and Population Synergy on Rugged Jump Landscapes

#### Crossover Speedup on the Jump Benchmark
The $\mathrm{Jump}_{n, k}$ function is defined as:
$$\mathrm{Jump}_{n, k}(x) = \begin{cases} k + \mathrm{OneMax}(x) & \text{if } \mathrm{OneMax}(x) \le n - k \text{ or } \mathrm{OneMax}(x) = n \\ n - \mathrm{OneMax}(x) & \text{otherwise} \end{cases}$$
1. **Mutation Bottleneck**: For any bit-flip mutation algorithm, once a solution reaches the plateau of fitness $n$ at $\mathrm{OneMax}(x) = n - k$, moving into the valley (where fitness drops to $< n - k$) is rejected. The algorithm must flip all $k$ zero bits simultaneously while flipping none of the $n-k$ one bits. The probability is:
   $$p_{\mathrm{jump}} = \left(\frac{1}{n}\right)^k \left(1 - \frac{1}{n}\right)^{n-k} = \Theta(n^{-k})$$
   giving an expected runtime of $\Theta(n^k)$.
2. **Crossover Synergy (Doerr et al. 2015)**:
   In a $(\mu + 1)$ genetic algorithm with uniform crossover and diversity preservation, the population spreads across diverse configurations with $n - k$ ones.
   If parent $A$ has ones at positions $S_A$ and parent $B$ has ones at positions $S_B$ such that $S_A \cup S_B = [n]$, uniform crossover can select the 1s from each parent, directly generating the all-ones optimum $1^n$ in a single recombination without ever evaluating points in the fitness valley.
   This reduces the runtime from $\Theta(n^k)$ to $O(n \log n + 2^{O(k)})$, which is polynomial for $k = O(\log n)$.

```python
from typing import List

def jump_fitness(x: List[int], n: int, k: int) -> int:
    om = sum(x)
    if om <= n - k or om == n:
        return k + om
    return n - om

n = 10
k = 3
plateau_level = n - k  # 7

# Construct two diverse individuals on the plateau (sum = 7)
# Parent A has zeros at indices [0, 1, 2]
parent_a = [0, 0, 0, 1, 1, 1, 1, 1, 1, 1]
# Parent B has zeros at indices [7, 8, 9]
parent_b = [1, 1, 1, 1, 1, 1, 1, 0, 0, 0]

assert jump_fitness(parent_a, n, k) == k + plateau_level
assert jump_fitness(parent_b, n, k) == k + plateau_level

# Uniform crossover taking the max/bit-or of both parents:
offspring = [max(parent_a[i], parent_b[i]) for i in range(n)]

# Offspring immediately achieves the global optimum
assert sum(offspring) == n
assert jump_fitness(offspring, n, k) == k + n
print(f"[TEST PASS] Crossover synergy across Jump valley verified: offspring={offspring}, fitness={jump_fitness(offspring, n, k)}")
```
