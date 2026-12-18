# Randomized Algorithms — Complete Solutions (`solutions.md`)

**Module**: `01.09` — Randomized Algorithms  
**Companion Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Level 0 (1), Level 1 (1), Level 2 (5), Level 4 (5), Level 5 (3). Total = 15 exercises.

---

## Level 0 — Foundational Mechanics & Traces

### Solution 1: Step-by-Step Trace of Karger's Contraction on $K_4$

#### 1. Minimum Cut Structure of $K_4$
In $K_4 = (V, E)$ with $|V| = 4$ and $|E| = 6$:
- A cut partitions $V$ into $(S, V \setminus S)$.
- If $|S| = 1$ (say $S = \{v\}$), the cut separates $v$ from the other 3 vertices. Since $v$ is connected to all 3 other vertices, the cut size is 3. There are $\binom{4}{1} = 4$ such cuts.
- If $|S| = 2$ (say $S = \{u, v\}$), each of the 2 vertices in $S$ has 2 edges going to $V \setminus S$, giving $2 \times 2 = 4$ cut edges.
- Therefore, the global minimum cut size is $\mathbf{3}$, and there are exactly $\mathbf{4}$ distinct minimum cuts (isolating vertex 1, 2, 3, or 4).

#### 2. First Contraction of Edge $(1, 2)$
When edge $(1, 2)$ is contracted:
- Vertices 1 and 2 are merged into super-vertex $\{1, 2\}$.
- Edge $(1, 2)$ becomes a self-loop and is deleted.
- Surviving edges:
  - $(1, 3)$ and $(2, 3)$ become a multi-edge of multiplicity 2 between $\{1, 2\}$ and $3$.
  - $(1, 4)$ and $(2, 4)$ become a multi-edge of multiplicity 2 between $\{1, 2\}$ and $4$.
  - $(3, 4)$ remains an edge of multiplicity 1 between $3$ and $4$.
Total surviving edges: $2 + 2 + 1 = 5$ edges.
Degrees in the 3-vertex multigraph:
- $\deg(\{1, 2\}) = 2 + 2 = 4$.
- $\deg(3) = 2 + 1 = 3$.
- $\deg(4) = 2 + 1 = 3$.

#### 3. Conditional Probability of Second Contraction
The 5 remaining edges are:
- Two edges between $\{1, 2\}$ and $3$.
- Two edges between $\{1, 2\}$ and $4$.
- One edge between $3$ and $4$.

To identify the minimum cut $(\{1, 2, 3\}, \{4\})$, we must contract the super-vertex $\{1, 2\}$ with vertex $3$.
There are exactly 2 edges between $\{1, 2\}$ and $3$ out of 5 total edges.
Thus:
$$\mathbb{P}(\text{contract } (\{1, 2\}, 3) \mid \text{first edge was } (1, 2)) = \frac{2}{5}$$

#### 4. Total Probability Verification
The probability that $(1, 2)$ was selected on the first step is $\frac{1}{6}$ (1 edge out of 6).
Total probability that this specific sequence occurs:
$$\mathbb{P}((1, 2) \text{ then } (\{1, 2\}, 3)) = \frac{1}{6} \times \frac{2}{5} = \frac{2}{30} = \frac{1}{15}$$
Alternatively, we could have first contracted $(1, 3)$ (prob $1/6$) and then contracted $\{1, 3\}$ with $2$ (prob $2/5$): probability $1/15$.
Or first contracted $(2, 3)$ (prob $1/6$) and then $\{2, 3\}$ with $1$ (prob $2/5$): probability $1/15$.
Summing all 3 mutually exclusive edge-contraction orders that preserve cut $(\{1, 2, 3\}, \{4\})$:
$$\mathbb{P}(\text{finding cut } \{4\}) = 3 \times \frac{1}{15} = \frac{3}{15} = \frac{1}{5}$$
Indeed, $\frac{1}{5} \ge \frac{2}{4 \times 3} = \frac{1}{6}$. The theoretical lower bound holds! $\blacksquare$

```python
def verify_karger_k4_exact_prob() -> None:
    # Exact probability over all 6*5 = 30 first-two-contraction sequences on K4
    edges = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
    target_cut = (frozenset({1, 2, 3}), frozenset({4}))
    hits = 0
    total = 0
    for e1 in edges:
        # Merge endpoints of e1
        u1, v1 = e1
        uf1 = {x: ({u1, v1} if x in (u1, v1) else {x}) for x in (1, 2, 3, 4)}
        rem = [(frozenset(uf1[a]), frozenset(uf1[b])) for a, b in edges if uf1[a] != uf1[b]]
        assert len(rem) == 5
        for e2 in rem:
            total += 1
            s_a, s_b = e2
            merged = s_a | s_b
            rest = frozenset({1, 2, 3, 4}) - merged
            if (merged, rest) == target_cut or (rest, merged) == target_cut:
                hits += 1
    assert total == 30
    assert hits / total == 1.0 / 5.0
    assert hits / total >= 2.0 / (4 * 3) - 1e-12

if __name__ == "__main__":
    verify_karger_k4_exact_prob()
```

---

## Level 1 — Standard Baseline Implementation & Verification

### Solution 2: Freivalds' Matrix Verification Step-by-Step Trace

#### 1. True Product Calculation
Given $A = \begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}$ and $B = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$:
$$(A B)_{1,1} = 2(1) + 1(2) = 4, \quad (A B)_{1,2} = 2(0) + 1(1) = 1$$
$$(A B)_{2,1} = 1(1) + 3(2) = 7, \quad (A B)_{2,2} = 1(0) + 3(1) = 3$$
Thus:
$$A B = \begin{pmatrix} 4 & 1 \\ 7 & 3 \end{pmatrix}$$
Given $C = \begin{pmatrix} 4 & 1 \\ 7 & 4 \end{pmatrix}$, notice $(A B)_{2,2} = 3 \neq 4 = C_{2,2}$.
Thus $A B \neq C$, and:
$$D = A B - C = \begin{pmatrix} 4 - 4 & 1 - 1 \\ 7 - 7 & 3 - 4 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & -1 \end{pmatrix}$$

#### 2. Evaluating $D \cdot r$ on All Vectors $r \in \{0, 1\}^2$
- For $r = (0, 0)^T$:
  $$D r = \begin{pmatrix} 0 \\ 0 \end{pmatrix} = \mathbf{0} \quad (\text{Trivial zero})$$
- For $r = (1, 0)^T$:
  $$D r = \begin{pmatrix} 0(1) + 0(0) \\ 0(1) + (-1)(0) \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix} = \mathbf{0} \quad (\text{False accept!})$$
- For $r = (0, 1)^T$:
  $$D r = \begin{pmatrix} 0(0) + 0(1) \\ 0(0) + (-1)(1) \end{pmatrix} = \begin{pmatrix} 0 \\ -1 \end{pmatrix} \neq \mathbf{0} \quad (\mathbf{Error\ detected!})$$
- For $r = (1, 1)^T$:
  $$D r = \begin{pmatrix} 0(1) + 0(1) \\ 0(1) + (-1)(1) \end{pmatrix} = \begin{pmatrix} 0 \\ -1 \end{pmatrix} \neq \mathbf{0} \quad (\mathbf{Error\ detected!})$$

#### 3. Error Probability Comparison
Among the 4 uniform random vectors:
- $r = (0, 0)^T$ and $r = (1, 0)^T$ yield $D r = \mathbf{0}$ (2 vectors).
- $r = (0, 1)^T$ and $r = (1, 1)^T$ yield $D r \neq \mathbf{0}$ (2 vectors).
Therefore, the error probability is:
$$\mathbb{P}(D r = \mathbf{0}) = \frac{2}{4} = \frac{1}{2}$$
This matches Freivalds' upper bound $\le 1/2$ with exact equality! $\blacksquare$

```python
import itertools

def verify_freivalds_exact() -> None:
    A = [[2, 1], [1, 3]]
    B = [[1, 0], [2, 1]]
    C = [[4, 1], [7, 4]]

    def matvec(M: list[list[int]], v: list[int]) -> list[int]:
        return [M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1]]

    false_accepts = 0
    for r0, r1 in itertools.product([0, 1], repeat=2):
        r = [r0, r1]
        abr = matvec(A, matvec(B, r))
        cr = matvec(C, r)
        if abr == cr:
            false_accepts += 1
    assert false_accepts == 2
    assert false_accepts / 4 == 0.5

if __name__ == "__main__":
    verify_freivalds_exact()
```

---

## Level 2 — Structural Variants & Core Problem Solving

### Solution 3: The Coupon Collector's Problem via Geometric Distributions

#### 1. Representation as Sum of Geometric Variables
Let $X$ be the total number of boxes bought.
Divide the process into $n$ stages: stage $i$ begins immediately after $i - 1$ distinct coupons have been collected and ends when the $i$-th distinct coupon is drawn.
Let $X_i$ be the number of boxes bought during stage $i$.
Then:
$$X = \sum_{i=1}^n X_i$$
At stage $i$, there are $i - 1$ distinct coupons collected and $n - (i - 1)$ coupons not yet seen.
The probability of obtaining a new coupon on any single draw is:
$$p_i = \frac{n - i + 1}{n}$$
Each draw is independent, so $X_i$ is a geometric random variable with parameter $p_i$.

#### 2. Expectation Derivation
The expectation of a geometric random variable with parameter $p$ is $1/p$.
By Linearity of Expectation:
$$\mathbb{E}[X] = \sum_{i=1}^n \mathbb{E}[X_i] = \sum_{i=1}^n \frac{1}{p_i} = \sum_{i=1}^n \frac{n}{n - i + 1} = n \sum_{j=1}^n \frac{1}{j} = n H_n$$
Using $H_n = \ln n + \gamma + O(1/n)$ (where $\gamma \approx 0.5772$ is the Euler-Mascheroni constant):
$$\mathbb{E}[X] = n \ln n + \gamma n + O(1)$$

#### 3. Variance Bound
Because the draws in distinct stages are independent, the random variables $X_1, \dots, X_n$ are independent:
$$\text{Var}(X) = \sum_{i=1}^n \text{Var}(X_i) = \sum_{i=1}^n \frac{1 - p_i}{p_i^2} < \sum_{i=1}^n \frac{1}{p_i^2} = \sum_{j=1}^n \frac{n^2}{j^2} = n^2 \sum_{j=1}^n \frac{1}{j^2}$$
Using the Basel problem identity $\sum_{j=1}^\infty \frac{1}{j^2} = \frac{\pi^2}{6}$:
$$\text{Var}(X) < \frac{\pi^2}{6} n^2 \approx 1.645 n^2$$

#### 4. Chebyshev's Inequality
Let $\mu = \mathbb{E}[X] \approx n \ln n$, and let $k = \frac{n \ln n}{\sigma}$.
Using $\sigma \le \frac{\pi}{\sqrt{6}} n$:
$$\mathbb{P}(X \ge 2 n \ln n) \le \mathbb{P}(|X - \mu| \ge n \ln n) \le \frac{\text{Var}(X)}{(n \ln n)^2} \le \frac{\pi^2 n^2 / 6}{n^2 (\ln n)^2} = \frac{\pi^2}{6 (\ln n)^2}$$
As $n \to \infty$, this probability vanishes as $\Theta(1 / \ln^2 n)$. $\blacksquare$

---

### Solution 4: The Secretary Problem (Optimal Stopping at $1/e$)

#### 1. Exact Probability Formula $P(k)$
Let $n$ candidates arrive in a uniformly random permutation.
The best overall candidate (rank 1) is equally likely to arrive at any position $j \in \{1, 2, \dots, n\}$ with probability $1/n$.
- If $j \le k$, the candidate is automatically rejected by the policy.
- If $j > k$, the candidate is hired if and only if the best candidate among the first $j - 1$ positions appeared within the first $k$ positions.
Conditioned on candidate 1 being at position $j > k$, the best candidate among the first $j - 1$ positions is in the first $k$ positions with probability $\frac{k}{j - 1}$.
By the Law of Total Probability:
$$P(k) = \sum_{j=k+1}^n \frac{1}{n} \cdot \frac{k}{j - 1} = \frac{k}{n} \sum_{j=k+1}^n \frac{1}{j - 1}$$

#### 2. Continuous Approximation
Let $x = k/n \in (0, 1)$, and let $t = j/n$. Then $\Delta t = 1/n$.
As $n \to \infty$:
$$P(k) = x \sum_{j=k+1}^n \frac{1/n}{(j - 1)/n} \approx x \int_x^1 \frac{1}{t} \, dt = x [ \ln 1 - \ln x ] = -x \ln x$$

#### 3. Optimization
Let $f(x) = -x \ln x$ for $x \in (0, 1)$.
$$f'(x) = -\ln x - 1$$
Set $f'(x) = 0 \iff \ln x = -1 \iff x^* = \frac{1}{e} \approx 0.3679$.
Second derivative check: $f''(x) = -1/x < 0$ (strictly concave).
Evaluating the maximum probability:
$$f(1/e) = -\frac{1}{e} \ln(1/e) = \frac{1}{e} \approx 0.3679$$
The optimal policy rejects the first $n/e \approx 36.8\%$ of candidates, and hires the best candidate with probability at least $1/e \approx 36.8\%$. $\blacksquare$

```python
import math, itertools

def verify_secretary_optimal_stopping() -> None:
    # Exact formula vs brute-force permutation average for n=7
    n = 7
    def exact_prob(k: int) -> float:
        return (k / n) * sum(1.0 / (j - 1) for j in range(k + 1, n + 1))

    best_k = max(range(1, n), key=exact_prob)
    # Brute-force simulation over all 7! = 5040 permutations for best_k
    wins = 0
    perms = list(itertools.permutations(range(1, n + 1)))
    for p in perms:
        thresh = max(p[:best_k])
        hired = None
        for cand in p[best_k:]:
            if cand > thresh:
                hired = cand
                break
        if hired == n:
            wins += 1
    assert abs(wins / len(perms) - exact_prob(best_k)) < 1e-12
    assert exact_prob(best_k) > 1.0 / math.e

    # Asymptotic check at n=1000
    n_big = 1000
    k_big = round(n_big / math.e)
    p_big = (k_big / n_big) * sum(1.0 / (j - 1) for j in range(k_big + 1, n_big + 1))
    assert abs(p_big - 1.0 / math.e) < 1e-3

if __name__ == "__main__":
    verify_secretary_optimal_stopping()
```

---

### Solution 5: Randomized Quicksort Comparisons via Indicator Variables

#### 1. Characterization of Comparisons
Let the sorted elements be $z_1 < z_2 < \dots < z_n$.
Consider the set $Z_{ij} = \{ z_i, z_{i+1}, \dots, z_j \}$.
- In the Quicksort recursion tree, as long as no element from $Z_{ij}$ is selected as a pivot, all elements of $Z_{ij}$ remain together in the same recursive subproblem.
- If the first element chosen as pivot from $Z_{ij}$ is an internal element $z_k$ with $i < k < j$:
  $z_k$ partitions the subproblem into elements $< z_k$ (which contains $z_i$) and elements $> z_k$ (which contains $z_j$).
  $z_i$ and $z_j$ are separated into distinct recursive branches, and are *never compared*.
- If the first element chosen as pivot from $Z_{ij}$ is $z_i$ (or $z_j$):
  that element is compared against every other element in its current subproblem, including $z_j$ (or $z_i$).
Thus, $z_i$ and $z_j$ are compared if and only if the first pivot chosen from $Z_{ij}$ is $z_i$ or $z_j$.

#### 2. Probability Evaluation
Because pivot choices are chosen uniformly at random, every element of $Z_{ij}$ is equally likely to be the first pivot chosen from $Z_{ij}$.
There are $|Z_{ij}| = j - i + 1$ elements in $Z_{ij}$.
The favorable outcomes are $z_i$ and $z_j$ (2 outcomes).
$$\mathbb{P}(X_{ij} = 1) = \frac{2}{j - i + 1}$$

#### 3. Summing Total Expected Comparisons
Total comparisons $C = \sum_{i=1}^{n-1} \sum_{j=i+1}^n X_{ij}$.
By Linearity of Expectation:
$$\mathbb{E}[C] = \sum_{i=1}^{n-1} \sum_{j=i+1}^n \frac{2}{j - i + 1}$$
Substitute $k = j - i + 1$. For a fixed $i$, as $j$ goes from $i + 1$ to $n$, $k$ goes from $2$ to $n - i + 1$:
$$\mathbb{E}[C] = \sum_{i=1}^{n-1} \sum_{k=2}^{n - i + 1} \frac{2}{k} = \sum_{k=2}^n (n - k + 1) \frac{2}{k} = 2(n + 1) \sum_{k=2}^n \frac{1}{k} - 2(n - 1)$$
Since $\sum_{k=2}^n \frac{1}{k} = H_n - 1 = \ln n + \gamma - 1 + O(1/n)$:
$$\mathbb{E}[C] = 2n \ln n + \Theta(n) \approx 1.386 n \log_2 n$$
$\blacksquare$

```python
def verify_quicksort_expected_comparisons() -> None:
    # Exact DP for expected comparisons of uniformly random pivot Quicksort
    for n in [10, 50, 100]:
        E = [0.0] * (n + 1)
        for sz in range(2, n + 1):
            E[sz] = (sz - 1) + (2.0 / sz) * sum(E[k] for k in range(sz))
        indicator_sum = sum(2.0 / (j - i + 1) for i in range(n) for j in range(i + 1, n))
        assert abs(E[n] - indicator_sum) < 1e-9

if __name__ == "__main__":
    verify_quicksort_expected_comparisons()
```

---

### Solution 6: Collision Analysis in 2-Universal Hash Families (Carter-Wegman)

#### 1. Expected Number of Collisions
For any pair of distinct keys $x, y \in S$, let $I_{xy} = 1$ if $h(x) = h(y)$, and $0$ otherwise.
By 2-universality:
$$\mathbb{E}[I_{xy}] = \mathbb{P}(h(x) = h(y)) \le \frac{1}{m}$$
The total number of collisions is $C = \sum_{\{x, y\} \subseteq S} I_{xy}$.
There are $\binom{n}{2} = \frac{n(n-1)}{2}$ unordered pairs.
By Linearity of Expectation:
$$\mathbb{E}[C] = \sum_{\{x, y\} \subseteq S} \mathbb{E}[I_{xy}] \le \binom{n}{2} \frac{1}{m} = \frac{n(n - 1)}{2m}$$

#### 2. Perfect Hashing (Zero Collisions) for $m = n^2$
Set $m = n^2$.
Then:
$$\mathbb{E}[C] \le \frac{n(n - 1)}{2n^2} = \frac{1}{2} - \frac{1}{2n} < \frac{1}{2}$$
By Markov's Inequality:
$$\mathbb{P}(C \ge 1) \le \frac{\mathbb{E}[C]}{1} < \frac{1}{2}$$
Therefore, the probability of zero collisions is:
$$\mathbb{P}(C = 0) = 1 - \mathbb{P}(C \ge 1) > 1 - \frac{1}{2} = \frac{1}{2}$$
A hash function chosen at random from $\mathcal{H}$ yields a collision-free hash table in at most 2 expected trials.

#### 3. Expected Chain Length
For any fixed key $x \in S$:
$$L_x = 1 + \sum_{y \in S, y \neq x} I_{xy}$$
By Linearity of Expectation:
$$\mathbb{E}[L_x] = 1 + \sum_{y \in S, y \neq x} \mathbb{E}[I_{xy}] \le 1 + \sum_{y \in S, y \neq x} \frac{1}{m} = 1 + \frac{n - 1}{m}$$
When $m \ge n$, the expected search time is $O(1)$. $\blacksquare$

---

### Solution 7: Randomized Rounding for Fractional Vertex Cover

#### 1. Expected Weight Bound
Let $x^*$ be the optimal solution to the LP relaxation.
For each vertex $v \in V$, $Y_v = 1$ with probability $p_v = \min(1, 2 x^*_v)$.
Notice that $p_v \le 2 x^*_v$ for all $v$.
By Linearity of Expectation:
$$\mathbb{E}\left[ \sum_{v \in V} w_v Y_v \right] = \sum_{v \in V} w_v \mathbb{E}[Y_v] = \sum_{v \in V} w_v p_v \le \sum_{v \in V} w_v (2 x^*_v) = 2 \sum_{v \in V} w_v x^*_v = 2 \cdot \text{OPT}_{\text{LP}} \le 2 \cdot \text{OPT}$$

#### 2. Zero Probability of Infeasibility
Consider an arbitrary edge $e = (u, v) \in E$.
By LP feasibility:
$$x^*_u + x^*_v \ge 1$$
It is impossible for both $x^*_u < 1/2$ and $x^*_v < 1/2$.
Therefore, at least one endpoint (say $u$) must satisfy $x^*_u \ge 1/2$.
Then:
$$p_u = \min(1, 2 x^*_u) = \min(1, 2 \times \frac{1}{2}) = 1$$
Since $p_u = 1$, vertex $u$ is selected with probability 1 ($Y_u = 1$ deterministically).
Therefore, edge $e$ is covered with probability 1.

#### 3. Deterministic Approximation
Because every edge is covered with probability 1, the randomized procedure always outputs a valid vertex cover deterministically, with weight at most $2 \cdot \text{OPT}_{\text{LP}} \le 2 \cdot \text{OPT}$. $\blacksquare$

---

## Level 4 — Rigorous Mathematical Proofs, Hardness & Invariants

### Solution 8: Karger-Stein Fast Recursive Contraction Analysis

#### 1. Single Contraction Phase Survival Probability
In Karger's contraction, the probability that a min-cut $C^*$ survives contraction from $n$ down to $t$ vertices is:
$$\prod_{r=t+1}^n \left(1 - \frac{2}{r}\right) = \prod_{r=t+1}^n \frac{r - 2}{r} = \frac{t(t - 1)}{n(n - 1)}$$
Substituting $t = \lceil n / \sqrt{2} \rceil + 1$:
$$\frac{t(t - 1)}{n(n - 1)} \ge \frac{(n/\sqrt{2})^2}{n^2} = \frac{1}{2}$$

#### 2. Success Probability Recurrence
Let $P(n)$ be the probability that Karger-Stein finds $C^*$ on an $n$-vertex graph.
The algorithm contracts to $t$ vertices and recurses on two independent branches.
$C^*$ is found if it survives the contraction to $t$ vertices, and is successfully found in at least one of the two branches.
Let $p = 1/2$ be the survival probability.
The probability of failing both branches is at most $\left(1 - P(t)\right)^2$.
Thus:
$$P(n) \ge 1 - \left(1 - \frac{1}{2} P(n / \sqrt{2})\right)^2 = P(n / \sqrt{2}) - \frac{1}{4} P(n / \sqrt{2})^2$$

#### 3. Proof that $P(n) = \Omega(1 / \log n)$
Let $k$ denote the recursion depth, where $n_k = n / (\sqrt{2})^k$. Then $k \le 2 \log_2 n$.
Define $q_k = P(n_k)$. The recurrence is $q_{k+1} \ge q_k - \frac{1}{4} q_k^2$.
Let $x_k = 4 / q_k$.
Then:
$$x_{k+1} \approx x_k + 1 \implies x_k = \Theta(k)$$
Therefore:
$$q_k = \Theta\left(\frac{1}{k}\right) = \Theta\left(\frac{1}{\log n}\right)$$
Thus $P(n) = \Omega(1 / \log n)$.

#### 4. Running Time via Master Theorem
$$T(n) = 2 T(n / \sqrt{2}) + O(n^2)$$
Here $a = 2, b = \sqrt{2}$.
$\log_b a = \log_{\sqrt{2}} 2 = 2$.
The driving function is $f(n) = \Theta(n^2) = \Theta(n^{\log_b a})$.
This is Master Theorem Case 2:
$$T(n) = \Theta(n^2 \log n)$$
$\blacksquare$

---

### Solution 9: Miller-Rabin and Non-Trivial Square Roots of Unity Modulo Composite

#### 1. Fermat's Little Theorem
If $p$ is a prime number and $\gcd(a, p) = 1$, then:
$$a^{p - 1} \equiv 1 \pmod p$$

#### 2. Only Square Roots of 1 Modulo Prime
Let $p$ be prime. Suppose $x^2 \equiv 1 \pmod p$.
Then:
$$x^2 - 1 \equiv 0 \pmod p \iff (x - 1)(x + 1) \equiv 0 \pmod p$$
This means $p$ divides $(x - 1)(x + 1)$.
By **Euclid's Lemma**, if a prime divides a product of two integers, it must divide at least one of the factors:
$$p \mid (x - 1) \implies x \equiv 1 \pmod p \quad \text{or} \quad p \mid (x + 1) \implies x \equiv -1 \pmod p$$
Thus $\pm 1$ are the only solutions.

#### 3. Counterexample for Composite $n = 35$
Let $n = 35 = 5 \times 7$.
Consider $x = 6$:
$$x^2 = 36 \equiv 1 \pmod{35}$$
Yet $6 \not\equiv 1 \pmod{35}$ and $6 \not\equiv -1 \pmod{35}$.
Hence $6$ is a non-trivial square root of 1 modulo 35.

#### 4. Factoring via Non-Trivial Square Roots
Because $x^2 \equiv 1 \pmod n$, $n$ divides $(x - 1)(x + 1)$.
However, because $x \not\equiv \pm 1 \pmod n$, $n$ divides neither $(x - 1)$ nor $(x + 1)$ individually.
Therefore, $\gcd(x - 1, n)$ and $\gcd(x + 1, n)$ must be non-trivial factors of $n$!
For $n = 35$ and $x = 6$:
$$\gcd(6 - 1, 35) = \gcd(5, 35) = 5$$
$$\gcd(6 + 1, 35) = \gcd(7, 35) = 7$$
Both prime factors of 35 are revealed in $O(\log n)$ steps via Euclid's GCD! $\blacksquare$

```python
import math

def verify_nontrivial_sqrt_factoring() -> None:
    n = 35
    x = 6
    assert (x * x) % n == 1
    assert x % n not in (1, n - 1)
    p = math.gcd(x - 1, n)
    q = math.gcd(x + 1, n)
    assert {p, q} == {5, 7}
    assert p * q == n
    # Prime modulus p=17 has only +/-1 as square roots of 1
    roots_17 = [r for r in range(17) if (r * r) % 17 == 1]
    assert roots_17 == [1, 16]

if __name__ == "__main__":
    verify_nontrivial_sqrt_factoring()
```

---

### Solution 10: Derandomizing Max-3SAT via the Method of Conditional Expectations

#### 1. Computing Conditional Expectation in $O(m)$
Let $x_1, \dots, x_i$ be assigned values $v_1, \dots, v_i$, and let $x_{i+1}, \dots, x_n$ remain unassigned (uniform random bits $\in \{0, 1\}$).
For each clause $C_j$:
- If $C_j$ contains any literal already evaluated to True under $(v_1, \dots, v_i)$, then $\mathbb{P}(C_j \text{ satisfied}) = 1$.
- If $C_j$ contains only literals evaluated to False under $(v_1, \dots, v_i)$, and all 3 variables are assigned, $\mathbb{P}(C_j \text{ satisfied}) = 0$.
- If no literal in $C_j$ is satisfied yet, and $k \in \{1, 2, 3\}$ unassigned literals remain:
  $$\mathbb{P}(C_j \text{ satisfied}) = 1 - \left(\frac{1}{2}\right)^k$$
By Linearity of Expectation:
$$\mathbb{E}[\text{satisfied} \mid v_1, \dots, v_i] = \sum_{j=1}^m \mathbb{P}(C_j \text{ satisfied} \mid v_1, \dots, v_i)$$
This sums $m$ terms and is computed in $O(m)$ time.

#### 2. Maximization Invariant
By the Law of Total Expectation:
$$\mathbb{E}[\text{satisfied} \mid v_1, \dots, v_{i-1}] = \frac{1}{2} \mathbb{E}[\dots \mid x_i = 0] + \frac{1}{2} \mathbb{E}[\dots \mid x_i = 1]$$
Since the average of two numbers is at most their maximum:
$$\max_{b \in \{0, 1\}} \mathbb{E}[\text{satisfied} \mid v_1, \dots, v_{i-1}, x_i = b] \ge \mathbb{E}[\text{satisfied} \mid v_1, \dots, v_{i-1}]$$

#### 3. Deterministic Algorithm
1. Start with $\mathbb{E}_0 = \frac{7}{8} m$.
2. For $i = 1$ to $n$:
   - Compute $E_0 = \mathbb{E}[\dots \mid x_i = 0]$ and $E_1 = \mathbb{E}[\dots \mid x_i = 1]$.
   - If $E_1 \ge E_0$, fix $x_i = 1$; else fix $x_i = 0$.
3. When all $n$ variables are fixed, no randomness remains:
   $$\text{Actual Satisfied} = \mathbb{E}[\text{satisfied} \mid v_1, \dots, v_n] \ge \mathbb{E}_0 = \frac{7}{8} m$$
Total time: $n$ steps $\times O(m) = O(n m)$. $\blacksquare$

```python
def verify_conditional_expectations_max3sat() -> None:
    # 5 variables, 10 distinct 3-literal clauses
    n = 5
    clauses = [
        ((0, True), (1, True), (2, True)),
        ((0, False), (1, False), (2, True)),
        ((0, True), (3, False), (4, True)),
        ((1, True), (3, True), (4, False)),
        ((2, False), (3, False), (4, False)),
        ((0, False), (2, True), (4, True)),
        ((1, False), (2, False), (3, True)),
        ((0, True), (1, False), (4, False)),
        ((1, True), (2, True), (3, False)),
        ((0, False), (3, True), (4, True)),
    ]
    def cond_exp(assigned: dict[int, bool]) -> float:
        total = 0.0
        for cl in clauses:
            if any(var in assigned and assigned[var] == pos for var, pos in cl):
                total += 1.0
            else:
                unassigned = sum(1 for var, _ in cl if var not in assigned)
                if unassigned > 0:
                    total += 1.0 - (0.5 ** unassigned)
        return total

    assign: dict[int, bool] = {}
    prev_e = cond_exp(assign)
    assert abs(prev_e - 0.875 * len(clauses)) < 1e-12
    for i in range(n):
        e0 = cond_exp({**assign, i: False})
        e1 = cond_exp({**assign, i: True})
        assert max(e0, e1) >= prev_e - 1e-12
        assign[i] = True if e1 >= e0 else False
        prev_e = max(e0, e1)
    satisfied = sum(1 for cl in clauses if any(assign[v] == pos for v, pos in cl))
    assert satisfied >= 0.875 * len(clauses)

if __name__ == "__main__":
    verify_conditional_expectations_max3sat()
```

---

### Solution 11: Erdős' Lower Bound on Ramsey Numbers $R(k, k)$ via the Probabilistic Method

#### 1. Random 2-Coloring Model
Color each of the $\binom{n}{2}$ edges of $K_n$ independently with Red (prob 1/2) or Blue (prob 1/2).

#### 2. Monochromatic Probability for a Fixed Set $S$
Let $S \subset V$ with $|S| = k$.
There are $\binom{k}{2}$ edges with both endpoints in $S$.
The probability that all $\binom{k}{2}$ edges are Red is $(1/2)^{\binom{k}{2}}$.
The probability that all $\binom{k}{2}$ edges are Blue is $(1/2)^{\binom{k}{2}}$.
Since these two events are mutually exclusive:
$$\mathbb{P}(S \text{ is monochromatic}) = 2 \cdot \left(\frac{1}{2}\right)^{\binom{k}{2}} = 2^{1 - \binom{k}{2}}$$

#### 3. Expectation of Monochromatic $k$-Cliques
Let $X$ be the number of monochromatic cliques of size $k$.
There are $\binom{n}{k}$ subsets of size $k$.
By Linearity of Expectation:
$$\mathbb{E}[X] = \sum_{S \subset V, |S|=k} \mathbb{P}(S \text{ is monochromatic}) = \binom{n}{k} 2^{1 - \binom{k}{2}}$$

#### 4. The Probabilistic Existence Argument
$X$ is a non-negative integer-valued random variable.
If $\mathbb{E}[X] < 1$:
$$\mathbb{E}[X] = \sum_{x=0}^\infty x \cdot \mathbb{P}(X = x) \ge 1 \cdot \mathbb{P}(X \ge 1)$$
Thus $\mathbb{P}(X \ge 1) < 1$, which implies:
$$\mathbb{P}(X = 0) = 1 - \mathbb{P}(X \ge 1) > 0$$
Hence, there exists at least one 2-coloring of $K_n$ containing *zero* monochromatic $K_k$.
By definition of the Ramsey number, this proves $R(k, k) > n$.

#### 5. Asymptotic Lower Bound
Using $\binom{n}{k} < \frac{n^k}{k!}$ and Stirling's approximation $k! \ge (k/e)^k \sqrt{2\pi k}$:
$$n < \frac{k}{e \sqrt{2}} 2^{k/2} \implies R(k, k) \ge \frac{1}{e \sqrt{2}} k 2^{k/2}$$
$\blacksquare$

---

### Solution 12: Symmetric Lovász Local Lemma for $k$-CNF SAT

#### 1. Bad Event Probability $p$
A clause $C_j$ is violated if all $k$ of its literals evaluate to False.
In a uniform random assignment, each literal is False independently with probability $1/2$.
$$p = \mathbb{P}(C_j \text{ is violated}) = \left(\frac{1}{2}\right)^k = 2^{-k}$$

#### 2. Dependency Graph Degree $d$
Clause $C_j$ contains $k$ variables.
Each variable appears in at most $L$ clauses, which means it appears in at most $L - 1$ *other* clauses.
The set of clauses sharing a variable with $C_j$ has size at most:
$$d \le k(L - 1)$$

#### 3. Applying the Symmetric LLL Condition
The Symmetric Lovász Local Lemma guarantees satisfiability if:
$$e \cdot p \cdot (d + 1) \le 1$$
Substituting $p = 2^{-k}$ and $d \le k(L - 1)$:
$$e \cdot 2^{-k} (k(L - 1) + 1) \le 1 \iff k(L - 1) + 1 \le \frac{2^k}{e}$$
$$k(L - 1) \le \frac{2^k}{e} - 1 \implies L \le \frac{2^k}{e \cdot k} + 1 - \frac{1}{k}$$
Thus any $k$-CNF formula where each variable appears in at most $L \le \frac{2^k}{e \cdot k}$ clauses is guaranteed to be satisfiable. $\blacksquare$

---

## Level 5 — Research Frontier Challenge / State-of-the-Art / Open Barriers

### Solution 13: Moser-Tardos Resampling Analysis via Witness Trees

#### 1. Execution Trace
Moser-Tardos starts with a random assignment $\sigma \in \{0, 1\}^n$.
While there exists a violated clause $C$, it resamples all variables of $C$ with fresh independent coin flips.

#### 2. Definition of Witness Trees
A **witness tree** $\tau = (V_\tau, E_\tau)$ is a rooted, ordered tree whose vertices are labeled by clauses.
If clause $C$ is resampled at time $t$, its witness tree is constructed backwards:
- The root is labeled $C$.
- For each previously resampled clause $C'$ that shares a variable with a node in the tree, $C'$ is added as a child of the deepest node that shares a variable with $C'$.

#### 3. Bounding the Probability of a Witness Tree
Let $\tau$ be a fixed witness tree of size $s$.
Vertices at the same depth in $\tau$ are independent (they share no variables).
A specific witness tree occurs only if each clause in the tree was violated at its corresponding step.
Since the random bits used across different levels of the witness tree are independent:
$$\mathbb{P}(\tau \text{ appears}) \le \prod_{v \in V_\tau} \mathbb{P}(C_v \text{ violated}) = p^{|\tau|} = (2^{-k})^s$$

#### 4. Expected Steps Bound
Using Galton-Watson branching process bounds, the number of distinct witness trees of size $s$ rooted at $C$ is at most $(e(d + 1))^s$.
The expected number of witness trees rooted at $C$ is bounded by:
$$\sum_{s=1}^\infty (e(d + 1))^s p^s = \sum_{s=1}^\infty (e p (d + 1))^s$$
When $e p (d + 1) < 1$, this geometric series converges to $O(1)$.
Summing across all $m$ clauses, the expected number of resampling steps is $O(m)$. $\blacksquare$

```python
import random

def verify_moser_tardos_k_sat() -> None:
    # Construct a 4-SAT instance in Symmetric LLL regime: e * p * (d + 1) <= 1 (p=1/16 -> d <= 4)
    rng = random.Random(42)
    n_vars = 24
    k = 4
    # Disjoint + lightly overlapping 4-clauses (each var in <= 2 clauses -> d <= 4)
    clauses = []
    for i in range(0, n_vars, 2):
        lits = [((i + offset) % n_vars, rng.choice([True, False])) for offset in range(k)]
        clauses.append(lits)
    # Check Symmetric LLL precondition: e * 2^-k * (d + 1) <= 1
    import math
    for idx, cl in enumerate(clauses):
        vset = {v for v, _ in cl}
        deg = sum(1 for j, cl2 in enumerate(clauses) if j != idx and vset & {v for v, _ in cl2})
        assert math.e * (2 ** (-k)) * (deg + 1) <= 1.0

    # Run Moser-Tardos resampling
    assign = [rng.choice([False, True]) for _ in range(n_vars)]
    resamples = 0
    while True:
        violated = [cl for cl in clauses if not any(assign[v] == pos for v, pos in cl)]
        if not violated:
            break
        for v, _ in violated[0]:
            assign[v] = rng.choice([False, True])
        resamples += 1
        assert resamples < 1000
    assert all(any(assign[v] == pos for v, pos in cl) for cl in clauses)

if __name__ == "__main__":
    verify_moser_tardos_k_sat()
```

---

### Solution 14: Adleman's Theorem: $\mathbf{BPP} \subseteq \mathbf{P/poly}$

#### 1. Error Amplification
Let $L \in \mathbf{BPP}$. There exists a randomized poly-time algorithm $A(x, r)$ using $m(n) = \text{poly}(n)$ random bits such that $\mathbb{P}_r(A(x, r) \neq L(x)) \le 1/3$.
Run $A$ for $k = 18(n + 2)$ independent trials and take the majority vote.
By Chernoff bounds:
$$\mathbb{P}_r(A_k(x, r) \neq L(x)) \le \exp\left( -\frac{k}{18} \right) = \exp(-(n + 2)) < 2^{-(n + 1)}$$

#### 2. Union Bound Across All $2^n$ Inputs
Let $n$ be fixed. The total number of inputs of length $n$ is $2^n$.
Let $\mathcal{E}_x$ be the event that random string $r$ causes $A_k$ to fail on input $x$:
$$\mathbb{P}_r(\mathcal{E}_x) \le 2^{-(n + 1)}$$
The event that $r$ fails on *at least one* input $x \in \{0, 1\}^n$ has probability:
$$\mathbb{P}_r\left( \bigcup_{x \in \{0, 1\}^n} \mathcal{E}_x \right) \le \sum_{x \in \{0, 1\}^n} \mathbb{P}_r(\mathcal{E}_x) \le 2^n \cdot 2^{-(n + 1)} = \frac{1}{2}$$

#### 3. Existence of a Universal Advice String
The probability that $r$ is correct on **every** input $x \in \{0, 1\}^n$ is:
$$\mathbb{P}_r(r \text{ is correct on all } x) = 1 - \mathbb{P}_r\left( \bigcup_x \mathcal{E}_x \right) \ge 1 - \frac{1}{2} = \frac{1}{2} > 0$$
Since this probability is strictly positive, there exists at least one fixed string $r^*_n \in \{0, 1\}^{m(n)}$ that yields the correct answer for *every single input of length $n$*.

#### 4. Conclusion
For each input length $n$, hardwire $r^*_n$ as a polynomial-length advice string (or build a circuit of size $\text{poly}(n)$ with $r^*_n$ fixed). The deterministic algorithm $M(x) = A(x, r^*_{|x|})$ runs in polynomial time and always outputs $L(x)$.
Therefore, $L \in \mathbf{P/poly}$. $\blacksquare$

---

### Solution 15: The Sipser–Gács–Lautemann Theorem: $\mathbf{BPP} \subseteq \Sigma_2^P \cap \Pi_2^P$

#### 1. Implication if P = NP
If $\mathbf{P} = \mathbf{NP}$, then the Polynomial Hierarchy collapses to $\mathbf{P}$: $\mathbf{PH} = \mathbf{P}$.
Since $\mathbf{BPP} \subseteq \Sigma_2^P \cap \Pi_2^P \subseteq \mathbf{PH}$, this would immediately imply $\mathbf{BPP} = \mathbf{P}$.

#### 2. Acceptance Sets
Let $L \in \mathbf{BPP}$. By error amplification, we can ensure error $\le 2^{-n}$:
- If $x \in L$: $|S_x| \ge (1 - 2^{-n}) 2^m$.
- If $x \notin L$: $|S_x| \le 2^{-n} 2^m$.

#### 3. Shifting Lemma via Probabilistic Method
Let $k = \lceil m / n \rceil + 1 = O(m/n)$.
- **Case 1: $x \notin L$**:
  For *any* choices of $t_1, \dots, t_k$:
  $$\left| \bigcup_{i=1}^k (S_x \oplus t_i) \right| \le \sum_{i=1}^k |S_x \oplus t_i| = k |S_x| \le k 2^{-n} 2^m$$
  Since $k 2^{-n} < 1$, the union has size strictly less than $2^m$.
  Thus $\bigcup_{i=1}^k (S_x \oplus t_i) \neq \{0, 1\}^m$.
- **Case 2: $x \in L$**:
  Pick $t_1, \dots, t_k \in \{0, 1\}^m$ independently and uniformly at random.
  For a fixed string $r \in \{0, 1\}^m$:
  $r \notin S_x \oplus t_i \iff r \oplus t_i \notin S_x$.
  Because $t_i$ is uniform, $r \oplus t_i$ is uniform in $\{0, 1\}^m$.
  $$\mathbb{P}(r \notin S_x \oplus t_i) = 1 - \frac{|S_x|}{2^m} \le 2^{-n}$$
  Since $t_1, \dots, t_k$ are chosen independently:
  $$\mathbb{P}\left( r \notin \bigcup_{i=1}^k (S_x \oplus t_i) \right) \le (2^{-n})^k = 2^{-n k}$$
  By Union Bound over all $2^m$ strings $r$:
  $$\mathbb{P}\left( \bigcup_{i=1}^k (S_x \oplus t_i) \neq \{0, 1\}^m \right) \le 2^m \cdot 2^{-n k} = 2^{m - n k}$$
  Since $k > m/n$, $m - n k < 0$, so this probability is strictly $< 1$.
  Therefore, there exist vectors $t_1, \dots, t_k$ that completely cover $\{0, 1\}^m$.

#### 4. Expressing as $\Sigma_2^P$ Formula
$$x \in L \iff \exists t_1, \dots, t_k \in \{0, 1\}^m \, \forall r \in \{0, 1\}^m : \bigvee_{i=1}^k (r \oplus t_i \in S_x)$$
Evaluating whether $r \oplus t_i \in S_x$ corresponds to running the deterministic verifier of $A$ on input $x$ and random string $r \oplus t_i$, which takes polynomial time.
Because the formula has form $\exists \forall \text{poly}$, $L \in \Sigma_2^P$.
By symmetry of $\mathbf{BPP} = \mathbf{co\text{-}BPP}$, $L \in \Pi_2^P$.
Thus $\mathbf{BPP} \subseteq \Sigma_2^P \cap \Pi_2^P$. $\blacksquare$
