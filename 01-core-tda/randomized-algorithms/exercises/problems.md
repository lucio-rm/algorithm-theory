# Randomized Algorithms — Exercise Set (`problems.md`)

**Module**: `01.09` — Randomized Algorithms  
**Scale**: Internal 6-tier pedagogical scale (`Level 0` through `Level 5`, no Level 6).  
**Instructions**: Solve each problem in your physical notebook before revealing the progressive `<details>` hints or consulting [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces

### Exercise 1: Step-by-Step Trace of Karger's Contraction on $K_4$
- **Difficulty**: `Level 0`
- **Learning Objectives**: Trace graph contraction, track multi-edges and self-loop removals, and compute exact contraction probabilities.
- **Statement**:
  Consider the complete graph $K_4$ on vertices $\{1, 2, 3, 4\}$ with 6 edges:
  $$E = \{ (1,2), (1,3), (1,4), (2,3), (2,4), (3,4) \}$$
  1. What is the size of the global minimum cut in $K_4$? How many distinct minimum cuts exist in $K_4$?
  2. Suppose edge $(1, 2)$ is selected for the first contraction. Draw the resulting 3-vertex multigraph, listing all surviving edges and degrees.
  3. Compute the conditional probability that the next contraction identifies a specific minimum cut, say $(\{1, 2, 3\}, \{4\})$.
  4. Verify that the total probability of finding $(\{1, 2, 3\}, \{4\})$ matches the theoretical bound $\ge \frac{2}{4 \times 3} = \frac{1}{6}$.

<details>
<summary><strong>Hint 1</strong></summary>
In $K_4$, isolating any single vertex cuts 3 edges. Can a cut isolate two vertices?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
When contracting $(1, 2)$, multi-edges between the merged super-vertex $\{1, 2\}$ and other vertices are retained, but edge $(1, 2)$ becomes a self-loop and is removed.
</details>

---

### Exercise 2: Freivalds' Matrix Verification Step-by-Step Trace
- **Difficulty**: `Level 0`
- **Learning Objectives**: Execute the associative matrix-vector verification $A(Br) - Cr$ and observe error detection.
- **Statement**:
  Let $A = \begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}$, $B = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$, and $C = \begin{pmatrix} 4 & 1 \\ 7 & 4 \end{pmatrix}$.
  1. Compute the true product $A \cdot B$ by hand. Is $A \cdot B = C$? If not, what is $D = A B - C$?
  2. For each of the four possible test vectors $r \in \{0, 1\}^2$:
     - $r = (0, 0)^T$
     - $r = (1, 0)^T$
     - $r = (0, 1)^T$
     - $r = (1, 1)^T$
     Evaluate $D \cdot r$.
  3. What fraction of the non-zero test vectors successfully detect the error? Compare with Freivalds' theoretical bound $\mathbb{P}(\text{error}) \le 1/2$.

<details>
<summary><strong>Hint 1</strong></summary>
Compute $(AB)_{1,1} = 2(1) + 1(2) = 4$, $(AB)_{1,2} = 2(0) + 1(1) = 1$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If $D r = \mathbf{0}$, the test fails to detect the error. For which non-zero vectors is $D r = \mathbf{0}$?
</details>

---

## Level 1 — Elementary Modeling & Linearity of Expectation

### Exercise 3: The Coupon Collector's Problem
- **Difficulty**: `Level 1`
- **Learning Objectives**: Apply Linearity of Expectation and geometric distributions to bound the coupon collector process.
- **Statement**:
  A cereal box contains one of $n$ distinct coupons chosen uniformly at random. Let $X$ be the number of cereal boxes purchased until at least one of each of the $n$ distinct coupons is collected.
  1. Express $X$ as a sum of geometric random variables: $X = \sum_{i=1}^n X_i$.
  2. Prove that $\mathbb{E}[X] = n H_n = n \sum_{i=1}^n \frac{1}{i} = n \ln n + \Theta(n)$.
  3. Prove that the variance satisfies $\text{Var}(X) \le \frac{\pi^2}{6} n^2$.
  4. Use Chebyshev's inequality to bound the probability that $X \ge 2 n \ln n$.

<details>
<summary><strong>Hint 1</strong></summary>
Let $X_i$ be the number of boxes bought to get the $i$-th new coupon after having already collected $i - 1$ distinct coupons. What is the success probability $p_i$?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
For a geometric random variable with parameter $p$, $\mathbb{E}[X] = 1/p$ and $\text{Var}(X) = (1 - p)/p^2$.
</details>

---

### Exercise 4: The Secretary Problem (Optimal Stopping)
- **Difficulty**: `Level 1`
- **Learning Objectives**: Optimize an online randomized selection policy using calculus and probability.
- **Statement**:
  An employer interviews $n$ candidates in a random order. After each interview, the employer must immediately accept or reject the candidate. Rejected candidates cannot be recalled.
  Policy: Reject the first $k$ candidates, and thereafter hire the first candidate who is strictly better than all of the first $k$ candidates.
  1. For a fixed $k$, compute the probability $P(k)$ of hiring the best overall candidate.
  2. Approximate $P(k)$ for large $n$ as a continuous function $f(x)$ where $x = k/n$.
  3. Maximize $f(x)$ to find the optimal fraction $x^* = 1/e$ and optimal success probability $1/e \approx 0.368$.

<details>
<summary><strong>Hint 1</strong></summary>
The best candidate is hired if the best candidate appears at position $j > k$, and the best among the first $j - 1$ candidates appeared in the first $k$ positions.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
The sum is $\frac{k}{n} \sum_{j=k+1}^n \frac{1}{j - 1} \approx x \int_x^1 \frac{1}{t} dt = -x \ln x$.
</details>

---

## Level 2 — Tail Bounds & Hash Families

### Exercise 5: Quicksort Comparisons via Indicator Variables
- **Difficulty**: `Level 2`
- **Learning Objectives**: Derive the exact expected comparison count of Randomized Quicksort using indicator random variables without solving recurrences.
- **Statement**:
  Let $A = (z_1, z_2, \dots, z_n)$ be the elements to be sorted in increasing order ($z_1 < z_2 < \dots < z_n$).
  Let $X_{ij}$ be the indicator random variable that $z_i$ and $z_j$ are compared during the execution of Randomized Quicksort (for $i < j$).
  1. Prove that $z_i$ and $z_j$ are compared if and only if the first pivot chosen from the set $Z_{ij} = \{z_i, z_{i+1}, \dots, z_j\}$ is either $z_i$ or $z_j$.
  2. Deduce that $\mathbb{P}(X_{ij} = 1) = \frac{2}{j - i + 1}$.
  3. Evaluate $\mathbb{E}[C] = \sum_{i=1}^{n-1} \sum_{j=i+1}^n \mathbb{E}[X_{ij}]$ to prove that the expected number of comparisons is $2n \ln n + \Theta(n)$.

<details>
<summary><strong>Hint 1</strong></summary>
If an intermediate element $z_k$ ($i < k < j$) is chosen as pivot before $z_i$ or $z_j$, what happens to $z_i$ and $z_j$?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Substitute $k = j - i + 1$. The inner sum becomes $\sum_{k=2}^{n - i + 1} \frac{2}{k}$.
</details>

---

### Exercise 6: Collision Analysis in 2-Universal Hash Families
- **Difficulty**: `Level 2`
- **Learning Objectives**: Prove the collision and load balancing bounds for Carter-Wegman universal hashing.
- **Statement**:
  Let $\mathcal{H}$ be a 2-universal hash family mapping universe $\mathcal{U}$ to table $[m]$.
  Suppose $n$ distinct keys $S \subseteq \mathcal{U}$ are inserted into a hash table of size $m$ using chaining.
  1. Let $C$ be the total number of collisions: $C = \sum_{\{x, y\} \subseteq S} I(h(x) = h(y))$. Prove that $\mathbb{E}[C] \le \frac{\binom{n}{2}}{m}$.
  2. If $m = n^2$, prove that $\mathbb{P}(\text{no collisions}) \ge \frac{1}{2}$ (Markov's inequality), establishing the first phase of FKS Perfect Hashing.
  3. For an arbitrary key $x \in S$, let $L_x$ be the chain length of bucket $h(x)$. Prove that $\mathbb{E}[L_x] \le 1 + \frac{n - 1}{m}$.

<details>
<summary><strong>Hint 1</strong></summary>
By definition of 2-universality, $\mathbb{P}(h(x) = h(y)) \le 1/m$ for any $x \neq y$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If $m = n^2$, $\mathbb{E}[C] \le \frac{n(n-1)}{2n^2} < \frac{1}{2}$. Apply $\mathbb{P}(C \ge 1) \le \mathbb{E}[C]$.
</details>

---

### Exercise 7: Randomized Rounding for Fractional Vertex Cover
- **Difficulty**: `Level 2`
- **Learning Objectives**: Analyze randomized rounding of fractional LP solutions and bound feasibility violations.
- **Statement**:
  Consider the LP relaxation of Minimum Vertex Cover:
  $$\min \sum_{v \in V} w_v x_v \quad \text{s.t.} \quad x_u + x_v \ge 1 \quad \forall (u, v) \in E, \quad 0 \le x_v \le 1$$
  Let $x^*$ be the optimal fractional solution. Consider the randomized rounding strategy:
  Set $Y_v = 1$ with probability $\min(1, 2 x^*_v)$.
  1. Prove that the expected weight satisfies $\mathbb{E}[\sum_v w_v Y_v] \le 2 \cdot \text{OPT}_{\text{LP}} \le 2 \cdot \text{OPT}$.
  2. Prove that for every edge $e = (u, v) \in E$, $\mathbb{P}(e \text{ is covered}) = 1$ (zero probability of infeasibility!).
  3. Conclude that this deterministic rounding rule always yields a valid 2-approximation.

<details>
<summary><strong>Hint 1</strong></summary>
Since $x^*_u + x^*_v \ge 1$, at least one of $x^*_u, x^*_v$ must be $\ge 1/2$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If $x^*_u \ge 1/2$, what is $\min(1, 2 x^*_u)$?
</details>

---

## Level 3 — Advanced Contraction & Primality

### Exercise 8: Karger-Stein Fast Recursive Contraction
- **Difficulty**: `Level 3`
- **Learning Objectives**: Solve the recursive success probability recurrence and analyze runtime of the Karger-Stein algorithm.
- **Statement**:
  In the Karger-Stein algorithm, an $n$-vertex multigraph is contracted to $t = \lceil n / \sqrt{2} \rceil + 1$ vertices, and two independent recursive calls are made.
  1. Show that the probability that a specific min-cut $C^*$ survives contraction from $n$ to $t$ vertices is at least $\frac{t(t-1)}{n(n-1)} \approx \frac{1}{2}$.
  2. Let $P(n)$ be the probability that Karger-Stein discovers $C^*$ on an $n$-vertex graph. Write the recurrence relation for $P(n)$.
  3. Prove by induction that $P(n) = \Omega\left(\frac{1}{\log n}\right)$.
  4. Write the running time recurrence $T(n) = 2 T(n / \sqrt{2}) + O(n^2)$ and apply the Master Theorem to find $T(n)$.

<details>
<summary><strong>Hint 1</strong></summary>
Survival probability from $n$ to $t$ is $\prod_{r=t+1}^n \frac{r-2}{r} = \frac{t(t-1)}{n(n-1)}$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
The algorithm fails only if both independent recursive branches fail: $1 - P(n) \le \left(1 - \frac{1}{2} P(n/\sqrt{2})\right)^2$.
</details>

---

### Exercise 9: Miller-Rabin and Non-Trivial Square Roots of Unity
- **Difficulty**: `Level 3`
- **Learning Objectives**: Prove the algebraic foundation of the Miller-Rabin test: composite numbers reveal non-trivial square roots of 1.
- **Statement**:
  1. State Fermat's Little Theorem.
  2. Prove that if $p$ is prime, the only solutions to $x^2 \equiv 1 \pmod p$ in the field $\mathbb{Z}_p$ are $x \equiv 1$ and $x \equiv -1 \pmod p$.
  3. Show that if $n = 35$, $x = 6$ satisfies $x^2 \equiv 36 \equiv 1 \pmod{35}$, yet $6 \not\equiv \pm 1 \pmod{35}$.
  4. Explain how this non-trivial square root enables computing a non-trivial factor of $n$ using $\gcd(x - 1, n)$ and $\gcd(x + 1, n)$.

<details>
<summary><strong>Hint 1</strong></summary>
$x^2 \equiv 1 \pmod p \iff x^2 - 1 \equiv 0 \iff (x - 1)(x + 1) \equiv 0 \pmod p$. If $p$ is prime, what does Euclid's Lemma imply?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Evaluate $\gcd(6 - 1, 35) = \gcd(5, 35)$ and $\gcd(6 + 1, 35) = \gcd(7, 35)$.
</details>

---

### Exercise 10: Derandomizing Max-3SAT via Conditional Expectations
- **Difficulty**: `Level 3`
- **Learning Objectives**: Implement the deterministic method of conditional expectations for 3-SAT.
- **Statement**:
  Consider a 3-CNF formula $\Phi = C_1 \land C_2 \land \dots \land C_m$ with $m$ clauses over variables $x_1, \dots, x_n$.
  1. Show that for any variable $x_i$ and partial assignment $(x_1 = v_1, \dots, x_{i-1} = v_{i-1})$, the conditional expectation $\mathbb{E}[\text{satisfied clauses} \mid x_1=v_1, \dots, x_i = v_i]$ can be computed in $O(m)$ time.
  2. Prove that $\max_{b \in \{0, 1\}} \mathbb{E}[\text{satisfied} \mid \dots, x_i = b] \ge \mathbb{E}[\text{satisfied} \mid \dots]$.
  3. Write down the complete deterministic polynomial-time algorithm guaranteeing at least $\frac{7}{8} m$ satisfied clauses in $O(n m)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
For each clause $C_j$, evaluate its satisfaction probability given the fixed variables: if already satisfied, probability is 1; if $k$ free literals remain and none satisfied yet, probability is $1 - (1/2)^k$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
By Linearity of Expectation, the total conditional expectation is the sum of satisfaction probabilities of all $m$ clauses.
</details>

---

## Level 4 — The Probabilistic Method & Local Lemma

### Exercise 11: Erdős' Lower Bound on Ramsey Numbers $R(k, k)$
- **Difficulty**: `Level 4`
- **Learning Objectives**: Master the classic 1947 Erdős probabilistic method argument establishing exponential lower bounds on Ramsey numbers.
- **Statement**:
  The Ramsey number $R(k, k)$ is the minimum integer $n$ such that every 2-coloring of the edges of $K_n$ contains a monochromatic $K_k$ (a clique of size $k$ of color Red or color Blue).
  1. Consider a random 2-coloring of $E(K_n)$ where each edge is colored Red independently with probability $1/2$.
  2. For a fixed subset $S$ of $k$ vertices, what is the probability that $S$ forms a monochromatic $K_k$?
  3. Let $X$ be the number of monochromatic $K_k$ subgraphs in the random coloring. Express $\mathbb{E}[X]$ in terms of $n$ and $k$.
  4. Prove that if $\binom{n}{k} 2^{1 - \binom{k}{2}} < 1$, then $R(k, k) > n$.
  5. Deduce that $R(k, k) \ge \frac{1}{e \sqrt{2}} k 2^{k/2}$.

<details>
<summary><strong>Hint 1</strong></summary>
There are $\binom{k}{2}$ edges in $K_k$. The probability that all edges are Red is $(1/2)^{\binom{k}{2}}$, and all Blue is $(1/2)^{\binom{k}{2}}$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If $\mathbb{E}[X] < 1$, because $X$ takes non-negative integer values, $\mathbb{P}(X = 0) > 0$.
</details>

---

### Exercise 12: Symmetric Lovász Local Lemma for $k$-CNF SAT
- **Difficulty**: `Level 4`
- **Learning Objectives**: Apply the Lovász Local Lemma to prove satisfiability of sparse $k$-CNF formulas.
- **Statement**:
  Let $\Phi$ be a $k$-CNF formula where each clause has $k$ distinct literals, and each variable appears in at most $L$ clauses.
  1. In a uniform random assignment, what is the probability $p$ that a clause $C_j$ is violated?
  2. What is the maximum number of other clauses $d$ with which clause $C_j$ shares a variable (the dependency degree in the dependency graph)?
  3. Apply the Symmetric Lovász Local Lemma ($e p (d + 1) \le 1$) to find the maximum value of $L$ (in terms of $k$) guaranteeing that $\Phi$ is strictly satisfiable.

<details>
<summary><strong>Hint 1</strong></summary>
$p = 2^{-k}$. Clause $C_j$ contains $k$ variables. Each of those variables appears in at most $L - 1$ other clauses.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Dependency degree $d \le k(L - 1)$. Plug $d$ and $p$ into $e \cdot 2^{-k} (k(L - 1) + 1) \le 1$.
</details>

---

### Exercise 13: Moser-Tardos Resampling Analysis via Witness Trees
- **Difficulty**: `Level 4`
- **Learning Objectives**: Understand the algorithmic proof of the Lovász Local Lemma via Moser's witness tree argument.
- **Statement**:
  1. Describe the execution of the Moser-Tardos algorithm on a $k$-CNF formula.
  2. Define a **witness tree** $\tau$ associated with a resampling step of clause $C$.
  3. Explain why the probability of a specific witness tree $\tau$ appearing during the execution is at most $p^{|\tau|}$ where $p = 2^{-k}$.
  4. Conclude why the expected number of resampling steps is finite when $e p (d + 1) \le 1$.

<details>
<summary><strong>Hint 1</strong></summary>
A witness tree records the recursive chain of violated clauses that triggered the current resampling.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
All nodes in an independent set of the witness tree correspond to independent random variable draws.
</details>

---

## Level 5 — Structural Probabilistic Complexity & Derandomization

### Exercise 14: Adleman's Theorem: $\mathbf{BPP} \subseteq \mathbf{P/poly}$
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove Adleman's landmark theorem that randomized polynomial time can be simulated by polynomial-size non-uniform circuits.
- **Statement**:
  1. Let $L \in \mathbf{BPP}$. Show that by running $O(n)$ independent repetitions and taking the majority vote, the error probability on any input $x \in \{0, 1\}^n$ can be reduced to $\le 2^{-(n + 1)}$.
  2. Fix input length $n$. There are $2^n$ possible inputs of length $n$. Let $r \in \{0, 1\}^{m(n)}$ be a random string.
     Let $\mathcal{E}_x$ be the bad event that random string $r$ causes the algorithm to produce the wrong answer on input $x$.
     Compute $\mathbb{P}_r\left(\bigcup_{x \in \{0, 1\}^n} \mathcal{E}_x\right)$ using the Union Bound.
  3. Prove that there exists a *single, deterministic string* $r^* \in \{0, 1\}^{m(n)}$ that is correct for **all** $2^n$ inputs of length $n$.
  4. Conclude that $L \in \mathbf{P/poly}$.

<details>
<summary><strong>Hint 1</strong></summary>
$\mathbb{P}_r\left(\bigcup_{x} \mathcal{E}_x\right) \le \sum_{x \in \{0, 1\}^n} \mathbb{P}(\mathcal{E}_x) \le 2^n \cdot 2^{-(n+1)} = \frac{1}{2}$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If the probability of bad strings is $\le 1/2$, the probability of good strings is $\ge 1/2 > 0$. Hence a good string $r^*$ must exist.
</details>

---

### Exercise 15: Error Reduction and Majority Voting in BPP via Chernoff Bounds
- **Difficulty**: `Level 5`
- **Learning Objectives**: Derive the quantitative Chernoff bound for two-sided error amplification in $\mathbf{BPP}$.
- **Statement**:
  Let $A(x, r)$ be a randomized algorithm for language $L$ with two-sided error probability $\le 1/3$:
  $$\mathbb{P}(A(x, r) = L(x)) \ge \frac{2}{3}$$
  Consider the majority voting algorithm $A_k(x)$ that draws $k$ independent random strings $r_1, \dots, r_k$, runs $A(x, r_i)$ for each, and outputs the majority answer.
  1. Let $X_i = 1$ if the $i$-th trial is correct, and $0$ otherwise. What is $p = \mathbb{P}(X_i = 1)$?
  2. The majority vote is incorrect if and only if $\sum_{i=1}^k X_i \le k/2$.
  3. Apply the multiplicative Chernoff bound to prove that:
     $$\mathbb{P}(A_k(x) \neq L(x)) \le \exp\left( -\frac{k}{18} \right)$$
  4. Determine the number of trials $k$ needed to reduce the error probability below $2^{-100}$.

<details>
<summary><strong>Hint 1</strong></summary>
$\mathbb{E}[\sum X_i] = \mu = \frac{2}{3} k$. We want $\mathbb{P}(\sum X_i \le (1 - \delta)\mu)$ where $(1 - \delta)\frac{2}{3} k = \frac{k}{2}$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
$1 - \delta = 3/4 \implies \delta = 1/4$. Chernoff bound: $\exp(-\mu \delta^2 / 2) = \exp(-\frac{2k}{3} \cdot \frac{1}{16} \cdot \frac{1}{2}) = \exp(-k/48)$ (or tighter with two-sided form).
</details>

---

### Exercise 16: The Sipser–Gács–Lautemann Theorem
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove that $\mathbf{BPP}$ is contained within the second level of the Polynomial Hierarchy: $\mathbf{BPP} \subseteq \Sigma_2^P \cap \Pi_2^P$.
- **Statement**:
  1. Explain why this theorem proves that if $\mathbf{P} = \mathbf{NP}$, then $\mathbf{BPP} = \mathbf{P}$.
  2. For a language $L \in \mathbf{BPP}$, let $S_x \subseteq \{0, 1\}^m$ be the set of accepting random strings for input $x$.
     - If $x \in L$: $|S_x| \ge (1 - 2^{-n}) 2^m$.
     - If $x \notin L$: $|S_x| \le 2^{-n} 2^m$.
  3. Consider shifting $S_x$ by vectors $t_1, \dots, t_k \in \{0, 1\}^m$ via bitwise XOR: $S_x \oplus t_i = \{ s \oplus t_i : s \in S_x \}$.
     Show that if $k = \lceil m / n \rceil + 1$:
     - If $x \in L$, there exist shifts $t_1, \dots, t_k$ such that $\bigcup_{i=1}^k (S_x \oplus t_i) = \{0, 1\}^m$.
     - If $x \notin L$, for *any* shifts $t_1, \dots, t_k$, $\bigcup_{i=1}^k (S_x \oplus t_i) \neq \{0, 1\}^m$.
  4. Express this condition as a $\Sigma_2^P$ formula: $\exists t_1, \dots, t_k \, \forall r \in \{0, 1\}^m \bigvee_{i=1}^k (r \oplus t_i \in S_x)$, concluding that $\mathbf{BPP} \subseteq \Sigma_2^P$.

<details>
<summary><strong>Hint 1</strong></summary>
If $|S_x| \le 2^{-n} 2^m$, the union of $k$ shifted copies has size at most $k \cdot 2^{-n} 2^m < 2^m$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If $|S_x| \ge (1 - 2^{-n}) 2^m$, pick $t_1, \dots, t_k$ uniformly at random and use the probabilistic method to show they cover the entire space with positive probability.
</details>
