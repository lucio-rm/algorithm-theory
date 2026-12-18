# Exercises: Mathematical Foundations & Proof Techniques (`problems.md`)

**Module**: `00.1` — Stage 00: Prerequisites and Foundations  
**Companion Solutions**: [`solutions.md`](solutions.md)  
**Difficulty Scale**: Internal 6-tier progression (`Level 0` through `Level 5`). Work in a physical notebook before expanding any `<details>` hint.

---

<a id="problem-1"></a>
### Problem 1: Quantifier Negation and Asymptotic Counterexamples
- **Difficulty**: `Level 0`
- **Learning Objectives**: Apply De Morgan's laws to nested quantifiers and negate the formal definition of Big-$O$.
- **Prerequisites**: Section 2.2 & Section 5 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. Write the exact formal negation (pushing $\neg$ all the way inward so no negation symbol precedes any quantifier) of the statement:
   $$
   S : \quad \forall \varepsilon > 0, \; \exists N \in \mathbb{N}, \; \forall n \ge N : \; \left|\frac{f(n)}{g(n)} - L\right| < \varepsilon.
   $$
2. Using the formal definition of $f(n) \notin O(g(n))$, prove directly from the quantifiers (without using limits) that $f(n) = n^2 \notin O(n \log_2 n)$.

<details>
<summary><strong>Hint 1</strong></summary>
Replace $\forall$ with $\exists$, $\exists$ with $\forall$, and negate the strict inequality $<$ into $\ge$.
</details>
<details>
<summary><strong>Hint 2</strong></summary>
For part 2, given arbitrary $c > 0$ and $n_0 \in \mathbb{N}$, use the fact that $\log_2 n < \sqrt{n}$ for all $n \ge 16$, and choose $n$ explicitly as a function of $c$ and $n_0$.
</details>

---

<a id="problem-2"></a>
### Problem 2: Master Theorem Classification Drill
- **Difficulty**: `Level 1`
- **Learning Objectives**: Apply the three cases of the Master Theorem (and its logarithmic extension) to standard divide-and-conquer recurrences.
- **Prerequisites**: Section 6.3 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Assume $T(1) = \Theta(1)$. For each recurrence below, determine whether the Master Theorem applies, identify the critical exponent $c_{\text{crit}} = \log_b a$ and the case number, and give the tight asymptotic bound $\Theta(\cdot)$:
1. $T_A(n) = 9 T_A(n/3) + n^2$
2. $T_B(n) = 8 T_B(n/2) + n^2 \log^3 n$
3. $T_C(n) = 5 T_C(n/2) + n^3$
4. $T_D(n) = 4 T_D(n/2) + n^2 \log^2 n$

<details>
<summary><strong>Hint 1</strong></summary>
Compute $\log_b a$ for each: $\log_3 9 = 2$, $\log_2 8 = 3$, $\log_2 5 \approx 2.3219$, $\log_2 4 = 2$. Compare $n^{\log_b a}$ against $f(n)$.
</details>

---

<a id="problem-3"></a>
### Problem 3: Contraposition and Graph Degree Parity
- **Difficulty**: `Level 2`
- **Learning Objectives**: Construct direct and contrapositive proofs on discrete structures.
- **Prerequisites**: Section 3.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. Prove by **contraposition** that for every integer $n \in \mathbb{Z}$, if $n^3 + 5$ is odd, then $n$ is even.
2. Prove by **contradiction** (and the Pigeonhole Principle) that in any simple undirected graph $G = (V, E)$ with $|V| = n \ge 2$ vertices, there exist at least two distinct vertices $u \ne v$ that have the exact same degree $\deg(u) = \deg(v)$.

<details>
<summary><strong>Hint 1</strong></summary>
For part 2, what is the set of possible degrees $\{0, 1, \dots, n-1\}$ in a simple graph on $n$ vertices? Can a vertex of degree $0$ and a vertex of degree $n-1$ coexist in the same graph?
</details>

---

<a id="problem-4"></a>
### Problem 4: Beating Strassen's Matrix Multiplication
- **Difficulty**: `Level 2`
- **Learning Objectives**: Use the Master Theorem to determine parameter thresholds when designing divide-and-conquer algorithms (adapted from FIUBA AyED Guide 2.15).
- **Prerequisites**: Section 6.3 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Standard matrix multiplication of two $n \times n$ matrices takes $\Theta(n^3)$ time, while Strassen's divide-and-conquer algorithm takes $\Theta(n^{\log_2 7}) \approx \Theta(n^{2.8074})$ time by solving $7$ subproblems of size $n/2$ with $\Theta(n^2)$ combination overhead.

Suppose a researcher designs a new divide-and-conquer matrix multiplication algorithm that partitions an $n \times n$ matrix multiplication into $A$ recursive subproblems of size $n/4 \times n/4$, with $\Theta(n^2)$ time spent combining the partial results:
$$
T(n) = A \cdot T(n/4) + \Theta(n^2).
$$
What is the **maximum integer value of $A$** such that this new algorithm is asymptotically strictly faster than Strassen's algorithm ($T(n) = o(n^{\log_2 7})$)? Justify your answer rigorously.

<details>
<summary><strong>Hint 1</strong></summary>
Compare the critical exponent $\log_4 A$ with Strassen's exponent $\log_2 7$. Remember that $\log_4 A = \frac{\log_2 A}{\log_2 4} = \frac{1}{2} \log_2 A$.
</details>

---

<a id="problem-5"></a>
### Problem 5: Inductive Strengthening in Substitution Proofs
- **Difficulty**: `Level 2`
- **Learning Objectives**: Diagnose why naive substitution fails when proving tight bounds on recurrences and fix the proof by subtracting lower-order terms.
- **Prerequisites**: Section 6.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Consider the recurrence $T(n) = 4 T(\lfloor n/2 \rfloor) + n$ for $n \ge 2$, with $T(1) = 1$.
1. Show that $T(n) = \Theta(n^2)$ via the Master Theorem.
2. Explain precisely why attempting to prove $T(n) \le c n^2$ directly by strong induction fails at the inductive step for every constant $c > 0$.
3. Prove that $T(n) \le c n^2 - d n$ by strong induction for explicit positive constants $c, d > 0$ that you determine.

<details>
<summary><strong>Hint 1</strong></summary>
Substitute the inductive hypothesis $T(\lfloor n/2 \rfloor) \le c (n/2)^2 - d(n/2)$ into $4T(\lfloor n/2 \rfloor) + n$ and find the condition on $d$ so that $-2dn + n \le -dn$.
</details>

---

<a id="problem-6"></a>
### Problem 6: Loop Invariant for Binary Exponentiation
- **Difficulty**: `Level 2`
- **Learning Objectives**: Formulate and prove a 3-part Loop Invariant (Initialization, Maintenance, Termination) for a logarithmic-time iterative algorithm.
- **Prerequisites**: Section 4.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Consider the following iterative algorithm to compute $x^n$ for a real number $x \in \mathbb{R}$ and a non-negative integer $n \in \mathbb{Z}_{\ge 0}$:

```python
def fast_power(x: float, n: int) -> float:
    result = 1.0
    base = x
    exp = n
    while exp > 0:
        if exp % 2 == 1:
            result = result * base
        base = base * base
        exp = exp // 2
    return result
```

State an exact algebraic equation relating `result`, `base`, `exp`, $x$, and $n$ that holds at the start of every iteration of the `while` loop, and prove total correctness (Initialization, Maintenance, and Termination in $O(\log n)$ multiplications).

<details>
<summary><strong>Hint 1</strong></summary>
Track the quantity $\text{result} \cdot \text{base}^{\text{exp}}$ before and after an iteration, analyzing both the odd case ($\text{exp} = 2k+1$) and the even case ($\text{exp} = 2k$).
</details>

---

<a id="problem-7"></a>
### Problem 7: Structural Induction on Binary Trees and Recurrence Height Bounds
- **Difficulty**: `Level 2`
- **Learning Objectives**: Prove structural identities on arbitrary rooted binary trees via structural induction.
- **Prerequisites**: Section 3.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
In any non-empty rooted binary tree $T$, let $V(T)$ be the set of nodes. For each node $u \in V(T)$, let $\text{depth}(u)$ be the number of edges on the unique path from the root to $u$. Suppose $T$ is a **full binary tree** (every node has $0$ or $2$ children) with $i(T)$ internal nodes and $\ell(T) = i(T) + 1$ leaves.
Define the **Internal Path Length** $I(T) = \sum_{u \text{ internal}} \text{depth}(u)$ and the **External Path Length** $E(T) = \sum_{w \text{ leaf}} \text{depth}(w)$.
Prove by structural induction on $T$ that:
$$
E(T) = I(T) + 2 \cdot i(T).
$$

<details>
<summary><strong>Hint 1</strong></summary>
When joining two full binary subtrees $L$ and $R$ under a new root $r$, how much does the depth of every node in $L$ and $R$ increase?
</details>
<details>
<summary><strong>Hint 2</strong></summary>
Every node in $L$ and $R$ has its depth increased by $1$. Therefore $E(T) = E(L) + \ell(L) + E(R) + \ell(R)$ and $I(T) = I(L) + i(L) + I(R) + i(R)$. Now use Theorem 3.1 ($\ell(L) = i(L) + 1$).
</details>

---

<a id="problem-8"></a>
### Problem 8: Amortized Analysis of a Two-Stack Queue and Multi-Pop Stack
- **Difficulty**: `Level 4`
- **Learning Objectives**: Design potential functions $\Phi(D_i)$ to prove $O(1)$ amortized bounds when individual operations take $\Theta(n)$ worst-case time.
- **Prerequisites**: Section 4.3 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. **Multi-Pop Stack**: A stack supports `push(x)` (actual cost $1$) and `multipop(k)`, which pops $\min(k, s)$ elements from a stack of current size $s$ (actual cost $\min(k, s)$). Define a potential function $\Phi$ and prove that any sequence of $m$ `push` and `multipop` operations starting from an empty stack takes $O(m)$ total time.
2. **Two-Stack Queue**: A FIFO queue is implemented using two LIFO stacks: an input stack $S_{\text{in}}$ and an output stack $S_{\text{out}}$.
   - `enqueue(x)` pushes $x$ onto $S_{\text{in}}$ (actual cost $1$).
   - `dequeue()` pops from $S_{\text{out}}$ if $S_{\text{out}}$ is non-empty (actual cost $1$). If $S_{\text{out}}$ is empty, it pops all $k = |S_{\text{in}}|$ elements from $S_{\text{in}}$ one by one and pushes them onto $S_{\text{out}}$, then pops the top of $S_{\text{out}}$ (actual cost $2k + 1$).
   Define an explicit potential function $\Phi(S_{\text{in}}, S_{\text{out}})$ and prove that both `enqueue` and `dequeue` have $O(1)$ amortized cost.

<details>
<summary><strong>Hint 1</strong></summary>
Which stack holds the "unprocessed" elements that will eventually require $2$ stack operations (one pop from $S_{\text{in}}$, one push onto $S_{\text{out}}$) during a future transfer?
</details>
<details>
<summary><strong>Hint 2</strong></summary>
Set $\Phi(S_{\text{in}}, S_{\text{out}}) = 2 |S_{\text{in}}|$. Verify that $\Phi \ge 0$ and compute $\hat{c} = c + \Delta \Phi$ for both cases of `dequeue()`.
</details>

---

<a id="problem-9"></a>
### Problem 9: Logarithmic Gaps and Change-of-Variables Recurrences
- **Difficulty**: `Level 4`
- **Learning Objectives**: Solve recurrences that fall into the logarithmic gap between Master Theorem cases or have variable-exponent arguments like $T(\sqrt{n})$.
- **Prerequisites**: Section 6.2 & Section 6.4 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Solve the following recurrences up to tight $\Theta(\cdot)$ bounds (assume $T(n) = \Theta(1)$ for $n \le 2$):
1. $T_1(n) = 2 T_1(n/2) + \frac{n}{\log_2 n}$
2. $T_2(n) = 2 T_2(n/2) + \frac{n}{\log_2^2 n}$
3. $T_3(n) = 2 T_3(\sqrt{n}) + \log_2 n$ (as arises in van Emde Boas tree operations).

<details>
<summary><strong>Hint 1</strong></summary>
For (1) and (2), write out the recursion tree sum $\sum_{j=0}^{\log_2 n - 2} 2^j f(n/2^j)$ and substitute $i = \log_2 n - j$. Recall that $\sum_{i=1}^L \frac{1}{i} = \Theta(\log L)$ whereas $\sum_{i=1}^\infty \frac{1}{i^2} = \frac{\pi^2}{6} = \Theta(1)$.
</details>
<details>
<summary><strong>Hint 2</strong></summary>
For (3), substitute $m = \log_2 n$ (so $n = 2^m$ and $\sqrt{n} = 2^{m/2}$) and define $S(m) = T_3(2^m)$.
</details>

---

<a id="problem-10"></a>
### Problem 10: Indicator Random Variables — Hat-Check and Coupon Collector
- **Difficulty**: `Level 4`
- **Learning Objectives**: Use indicator random variables and geometric distributions to analyze classical randomized processes.
- **Prerequisites**: Section 7.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. **Fixed Points of a Random Permutation**: Let $\pi$ be a uniformly random permutation of $\{1, 2, \dots, n\}$. A fixed point is an index $i$ such that $\pi(i) = i$. Let $X$ be the total number of fixed points of $\pi$. Compute both the expected value $\mathbb{E}[X]$ and the variance $\text{Var}(X)$.
2. **Coupon Collector Waiting Time**: Each box of cereal contains one of $n$ distinct coupons chosen uniformly and independently at random. Let $T$ be the total number of boxes purchased until at least one copy of all $n$ coupons has been collected. Prove that $\mathbb{E}[T] = n H_n = n \ln n + \Theta(n)$.

<details>
<summary><strong>Hint 1</strong></summary>
For $\text{Var}(X) = \mathbb{E}[X^2] - (\mathbb{E}[X])^2$, expand $X^2 = \sum_{i=1}^n X_i^2 + \sum_{i \ne j} X_i X_j$ where $X_i = \mathbb{I}\{\pi(i)=i\}$. What is $\Pr[\pi(i)=i \land \pi(j)=j]$ for $i \ne j$?
</details>
<details>
<summary><strong>Hint 2</strong></summary>
For Coupon Collector, decompose $T = \sum_{k=1}^n T_k$, where $T_k$ is the number of boxes bought while holding $k-1$ distinct coupons until the $k$-th distinct coupon is found. What is the distribution of $T_k$?
</details>

---

<a id="problem-11"></a>
### Problem 11: Amortized Dynamic Table Expansion and Contraction without Thrashing
- **Difficulty**: `Level 4`
- **Learning Objectives**: Diagnose pathological thrashing in dynamic arrays and prove $O(1)$ amortized bounds for combined insertion and deletion using a piecewise potential function.
- **Prerequisites**: Section 4.3 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Consider a dynamic array with size $n$ and capacity $C$ (load factor $\alpha = n/C$).
1. **Thrashing Counterexample**: Suppose we double the capacity ($C \gets 2C$) when $n = C$ on an insertion, and halve the capacity ($C \gets C/2$) immediately when $n = C/2$ on a deletion. Construct an explicit sequence of $m$ operations starting from $n=0$ whose total cost is $\Omega(m^2)$.
2. **Hysteresis Fix ($1/4$ Contraction Threshold)**: Now suppose we double when $n = C$ on insertion, and halve ($C \gets C/2$) only when $n = C/4$ on deletion (so immediately after either a doubling or a halving resize, the load factor is $\alpha = 1/2$). Using the piecewise potential function:
   $$
   \Phi(n, C) = \begin{cases} 2n - C & \text{if } \alpha \ge 1/2, \\ \frac{C}{2} - n & \text{if } \alpha < 1/2, \end{cases}
   $$
   prove that $\Phi(n, C) \ge 0$ always holds and that every `insert` and `delete` operation has $O(1)$ amortized cost.

<details>
<summary><strong>Hint 1</strong></summary>
For part 1, perform $C = 2^k$ insertions to reach full capacity, then alternate `insert`, `delete`, `delete`, `insert`, `insert`, `delete` around the boundary $n = C/2$.
</details>
<details>
<summary><strong>Hint 2</strong></summary>
For part 2, verify all transitions: (a) insertion when $\alpha < 1/2$, (b) insertion when $1/2 \le \alpha < 1$, (c) insertion triggering doubling at $n = C$, (d) deletion when $\alpha > 1/2$, (e) deletion when $1/4 < \alpha \le 1/2$, and (f) deletion triggering halving at $n = C/4$.
</details>

---

<a id="problem-12"></a>
### Problem 12: Akra-Bazzi Method and Unbalanced Quicksort Partitions
- **Difficulty**: `Level 4`
- **Learning Objectives**: Apply the Akra-Bazzi theorem and recursion-tree depth bounds to unbalanced divide-and-conquer recurrences.
- **Prerequisites**: Section 6.4 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. Use the Akra-Bazzi theorem to find the tight asymptotic bound $\Theta(\cdot)$ for:
   $$
   T(x) = 3 T(x/3) + 4 T(x/4) + x^2 \log_2 x.
   $$
2. Suppose a deterministic selection-based Quicksort variant always partitions an array of size $n$ into two subarrays of size $\alpha n$ and $(1-\alpha)n$ for a fixed constant $\alpha \in (0, 1/2)$, with $\Theta(n)$ partitioning work:
   $$
   T(n) = T(\alpha n) + T((1-\alpha)n) + c n.
   $$
   Determine the exact minimum leaf depth, the maximum leaf depth, and prove via Akra-Bazzi (or strong induction) that $T(n) = \Theta(n \log n)$ for every constant $\alpha \in (0, 1/2)$. How does the hidden constant in $\Theta(n \log n)$ depend on the binary Shannon entropy $H_2(\alpha) = -\alpha \log_2 \alpha - (1-\alpha)\log_2(1-\alpha)$?

<details>
<summary><strong>Hint 1</strong></summary>
For part 1, find $p$ such that $3(1/3)^p + 4(1/4)^p = 1$, then evaluate $\int_1^x \frac{u^2 \log_2 u}{u^{p+1}} \, du$.
</details>
<details>
<summary><strong>Hint 2</strong></summary>
For part 2, substitute the ansatz $T(n) \approx A n \log_2 n$ into $T(n) = T(\alpha n) + T((1-\alpha)n) + cn$ and solve for the leading coefficient $A$ in terms of $H_2(\alpha)$.
</details>

---

<a id="problem-13"></a>
### Problem 13: Probability Amplification via Multiplicative Chernoff Bounds
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove that repeating a biased Monte Carlo algorithm $O(\log(1/\delta))$ times and taking the majority vote amplifies success probability to $1 - \delta$.
- **Prerequisites**: Section 7.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
A randomized Monte Carlo decision algorithm $\mathcal{A}(x)$ runs in worst-case time $T(n)$ and returns the correct boolean answer $f(x) \in \{0, 1\}$ with probability at least $\frac{1}{2} + \varepsilon$, where $\varepsilon \in (0, 1/2)$ is a fixed constant:
$$
\Pr[\mathcal{A}(x) = f(x)] \ge \frac{1}{2} + \varepsilon.
$$
Suppose we run $\mathcal{A}(x)$ independently $k$ times (for odd $k$) and output the **majority vote** $\hat{y}$ of the $k$ runs.
1. Express the failure event $\{\hat{y} \ne f(x)\}$ in terms of a sum $X = \sum_{i=1}^k X_i$ of independent Bernoulli random variables.
2. Using Hoeffding's or Chernoff's inequality, prove that for any target failure probability $\delta \in (0, 1)$, choosing
   $$
   k = \left\lceil \frac{2 \ln(1/\delta)}{\varepsilon^2} \right\rceil
   $$
   guarantees $\Pr[\hat{y} \ne f(x)] \le \delta$. In particular, how many repetitions suffice to achieve high probability $1 - n^{-c}$?

<details>
<summary><strong>Hint 1</strong></summary>
Let $X_i = \mathbb{I}\{\text{run } i \text{ is correct}\}$. Then $\mu = \mathbb{E}[X] \ge k(1/2 + \varepsilon)$, and the majority vote fails only if $X \le k/2$, which implies $X - \mu \le -\varepsilon k$. Apply Hoeffding's inequality $\Pr[X - \mu \le -t] \le \exp(-2t^2/k)$ with $t = \varepsilon k$.
</details>

---

<a id="problem-14"></a>
### Problem 14: Positive Semidefinite Matrices and the Graph Laplacian Quadratic Form
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove the fundamental spectral identity of the Graph Laplacian $L = D - A$ and characterize the multiplicity of its zero eigenvalue.
- **Prerequisites**: Section 8.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Let $G = (V, E, w)$ be an undirected weighted graph on $V = \{1, \dots, n\}$ with non-negative edge weights $w_{ij} = w_{ji} \ge 0$. Define the weighted degree matrix $D = \text{diag}(d_1, \dots, d_n)$ where $d_i = \sum_{j=1}^n w_{ij}$, the weighted adjacency matrix $A = (w_{ij})$, and the **Graph Laplacian** $L = D - A$.
1. Prove that for every vector $x \in \mathbb{R}^n$:
   $$
   x^\top L x = \sum_{\{i, j\} \in E} w_{ij} (x_i - x_j)^2.
   $$
2. Deduce that $L$ is symmetric and **Positive Semidefinite** ($L \succeq 0$), with smallest eigenvalue $\lambda_1(L) = 0$ and eigenvector $\mathbf{1} = (1, 1, \dots, 1)^\top$.
3. Prove that the multiplicity of $0$ as an eigenvalue of $L$ (i.e., $\dim \ker(L)$) is equal to the number of connected components $c(G)$ of $G$.

<details>
<summary><strong>Hint 1</strong></summary>
Write $x^\top L x = \sum_{i=1}^n d_i x_i^2 - \sum_{i,j} w_{ij} x_i x_j = \frac{1}{2} \sum_{i,j} w_{ij}(x_i^2 - 2x_i x_j + x_j^2)$.
</details>
<details>
<summary><strong>Hint 2</strong></summary>
For part 3, notice that $Lx = 0 \implies x^\top L x = 0 \implies \sum_{\{i,j\}\in E} w_{ij}(x_i - x_j)^2 = 0$. Since $w_{ij} > 0$ on edges, what does this force $x_i$ and $x_j$ to satisfy along every edge of a connected component?
</details>

---

<a id="problem-15"></a>
### Problem 15: Max-Load Balls-into-Bins Concentration Bound
- **Difficulty**: `Level 5`
- **Learning Objectives**: Combine union bounds and multiplicative Chernoff / binomial tail bounds to prove the classic $\Theta\left(\frac{\log n}{\log \log n}\right)$ maximum load of random hashing.
- **Prerequisites**: Section 5.1 & Section 7.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Suppose $n$ balls are thrown independently and uniformly at random into $n$ bins (modeling a hash table of size $n$ with $n$ keys under a truly random hash function). Let $L_i$ be the number of balls landing in bin $i$, and let $M = \max_{1 \le i \le n} L_i$ be the maximum load of any bin.
1. Prove that for any integer $k \ge 1$ and any fixed bin $i$:
   $$
   \Pr[L_i \ge k] \le \binom{n}{k} \left(\frac{1}{n}\right)^k \le \frac{1}{k!} \le \left(\frac{e}{k}\right)^k.
   $$
2. Using the Union Bound over all $n$ bins, prove that for $k = \frac{3 \ln n}{\ln \ln n}$ (with $n$ sufficiently large), $\Pr\left[M \ge \frac{3 \ln n}{\ln \ln n}\right] \le \frac{1}{n}$. Conclude that with high probability $1 - 1/n$, the maximum chain length in a hash table with $\alpha = 1$ is $O\left(\frac{\log n}{\log \log n}\right)$.

<details>
<summary><strong>Hint 1</strong></summary>
In part 1, $\binom{n}{k}$ counts the ways to choose a subset of $k$ balls that all land in bin $i$ (each with probability $1/n^k$). Then use $\binom{n}{k} \le \frac{n^k}{k!}$ and Stirling's lower bound $k! \ge (k/e)^k$.
</details>
<details>
<summary><strong>Hint 2</strong></summary>
In part 2, take the natural logarithm of $n \cdot (e/k)^k$: compute $\ln n - k (\ln k - 1)$ when $k = \frac{3 \ln n}{\ln \ln n}$ and show it is at most $-\ln n$ for large $n$.
</details>
