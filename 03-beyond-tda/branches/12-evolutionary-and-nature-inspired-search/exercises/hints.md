# Hints: Evolutionary and Nature-Inspired Search (Stage 03 — Branch 12)

---

### Exercise 1: The (1+1) Evolutionary Algorithm on OneMax
- **Hint 1 (Structural Insight)**: Artificial Fitness Levels partition the search space into $n+1$ subsets $A_0, \dots, A_n$ where $A_i = \{x \in \{0, 1\}^n : f(x) = i\}$.
- **Hint 2 (Mutation Transition)**: When the current individual has $n - i$ ones, flipping exactly one of the $i$ zero bits while keeping all other $n-1$ bits unchanged increases fitness. This happens with probability $\binom{i}{1} \frac{1}{n} (1 - \frac{1}{n})^{n-1} \ge \frac{i}{e n}$.
- **Hint 3 (Harmonic Sum)**: The expected time to leave level $n - i$ is at most $1 / s_i \le \frac{e n}{i}$. Summing over $i = 1$ to $n$ gives $e n \sum_{i=1}^n \frac{1}{i} = e n H_n \le e n (\ln n + 1)$.

---

### Exercise 2: Genetic Algorithms for MAX-k-SAT and the Schema Theorem
- **Hint 1 (Structural Insight)**: A schema $H$ describes a hyperplane in the Boolean hypercube. A 1-point crossover destroys $H$ with probability at most $p_c \frac{\delta(H)}{L-1}$ (the probability that the cut point falls within the defining interval of $H$).
- **Hint 3 (Bit-Flip Mutation)**: A mutation destroys $H$ if any of its $o(H)$ fixed bits is mutated, which occurs with probability $1 - (1 - p_m)^{o(H)} \approx o(H) p_m$ for small $p_m = 1/L$.
- **Hint 3 (Algorithmic Step)**: Use tournament selection with $k=3$ to provide selection pressure. Elitism ensures that the best known assignment is never lost across generations.

---

### Exercise 3: Ant Colony Optimization and Pheromone Convergence
- **Hint 1 (Structural Insight)**: The balance between exploration and exploitation is governed by $\alpha$ (importance of accumulated history $\tau$) and $\beta$ (importance of local greedy visibility $\eta = 1/d$).
- **Hint 2 (Evaporation Parameter)**: The evaporation rate $\rho \in (0, 1)$ prevents premature convergence to suboptimal tours by decaying stale pheromones: $(1 - \rho) \tau_{ij}$.
- **Hint 3 (Deposition)**: Only reinforce edges along tours completed by ants, with deposition amount inversely proportional to total tour length $Q / L_k$.

---

### Exercise 4: Differential Evolution (DE/rand/1/bin)
- **Hint 1 (Structural Insight)**: Mutation scale factor $F \in [0.5, 0.9]$ scales the difference vector $(x_{r2} - x_{r3})$. As the population converges, difference vectors naturally shrink, providing self-adaptive step sizes.
- **Hint 2 (Binomial Crossover)**: Crossover rate $C_r \in [0.7, 0.9]$ controls the probability of copying each coordinate from mutant vector $v_i$. The condition $j = j_{\mathrm{rand}}$ guarantees that at least one coordinate comes from $v_i$.
- **Hint 3 (Selection)**: Use strict greedy selection: $x_i^{(t+1)} = u_i$ if $f(u_i) \le f(x_i)$, otherwise keep $x_i^{(t)}$.

---

### Exercise 5: Permutation Genetic Algorithms for TSP
- **Hint 1 (Structural Insight)**: Order Crossover (OX) preserves the relative order of elements from parent 2 while retaining the absolute positions of the substring from parent 1.
- **Hint 2 (OX Step-by-Step)**: If $P_1 = [1, 2, 3, 4, 5, 6]$ with cut points at indices 2 and 4 (substring $[3, 4, 5]$): place $[*, *, 3, 4, 5, *]$ in $O_1$. Then read $P_2$ starting at index 5 cyclically and insert elements not yet in $O_1$.
- **Hint 3 (Mutation)**: 2-opt inversion picks two random indices $i < j$ and reverses the sub-tour $x[i:j+1]$, preserving permutation validity.

---

### Exercise 6: Additive and Multiplicative Drift Theorems
- **Hint 1 (Structural Insight)**: Drift analysis applies optional stopping to martingales. For Additive Drift, define $Y_t = X_t + \delta t$. The condition $\mathbb{E}[Y_{t+1} - Y_t \mid \mathcal{F}_t] \le 0$ shows $Y_t$ is a supermartingale.
- **Hint 2 (Optional Stopping)**: By the Optional Stopping Theorem, $\mathbb{E}[Y_{T \land t}] \le \mathbb{E}[Y_0] = X_0$. As $t \to \infty$, $\mathbb{E}[X_T] + \delta \mathbb{E}[T] \le X_0 \implies \mathbb{E}[T] \le X_0 / \delta$.
- **Hint 3 (Multiplicative Drift)**: Transform the chain by setting $g(x) = 1 + \ln(x / x_{\min})$. The concavity of the logarithm and Jensen's inequality convert multiplicative drift into additive drift of at least $\delta$.

---

### Exercise 7: Crossover and Population Synergy on Rugged Jump Landscapes
- **Hint 1 (Structural Insight)**: On $\mathrm{Jump}_{n, k}$, the fitness drops drastically in the "gap" region between $n-k$ and $n$. A mutation-only algorithm cannot accept moves into the gap; it must jump from $n-k$ to $n$ in a single mutation of $k$ specific bits, which has probability $(1/n)^k (1 - 1/n)^{n-k} = \Theta(n^{-k})$.
- **Hint 2 (Role of Crossover)**: If the population maintains diverse individuals on the plateau at level $n-k$ (e.g., individual $A$ has 0s at positions $\{1, \dots, k/2\}$ and individual $B$ has 0s at positions $\{k/2+1, \dots, k\}$), uniform crossover can recombine the 1s from both parents without ever evaluating intermediate configurations in the valley.
- **Hint 3 (Speedup Analysis)**: With population size $\mu = \Theta(n)$, the time to sample the plateau is $O(n \log n)$ and the time to cross over is $O(n)$, reducing exponential runtime $\Theta(n^k)$ to polynomial $O(n \log n)$ for logarithmic $k$.
