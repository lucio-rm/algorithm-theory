# Divide and Conquer: Mathematical Foundations and Canonical Algorithms

**Module**: `01.01` — Divide and Conquer  
**File**: `01-core-tda/divide-and-conquer/theory/fundamentals.md`

---

## 1. Motivation

Many computational problems appear at first sight to require comparing every pair of input elements ($\Theta(n^2)$ work) or multiplying every pair of coordinates or matrix entries ($\Theta(n^2)$ or $\Theta(n^3)$ work):

1. **Collaborative Filtering & Rank Aggregation**: Given two rankings of $n$ movies or search results, how dissimilar are they? Counting the number of out-of-order pairs (**inversions**) over $n = 10^6$ items takes $\binom{n}{2} \approx 5 \times 10^{11}$ comparisons by brute force, yet Divide and Conquer reduces this to $O(n \log n) \approx 2 \times 10^7$ operations.
2. **Spatial Collision Detection & Computational Geometry**: Given $n$ aircraft or astronomical objects in $\mathbb{R}^2$, which two are closest? Testing all pairs costs $\Theta(n^2)$, whereas geometric recursion with a strip-packing invariant solves it in $\Theta(n \log n)$.
3. **Large-Integer Cryptography, Signal Processing, and Linear Algebra**: Multiplying $n$-bit integers or degree-$n$ polynomials naively takes $\Theta(n^2)$ operations, and multiplying $n \times n$ matrices takes $\Theta(n^3)$. By exploiting algebraic identities over subproblems, **Karatsuba** ($O(n^{\log_2 3})$), **Cooley–Tukey FFT** ($O(n \log n)$), and **Strassen** ($O(n^{\log_2 7})$) break what were long believed to be unassailable lower bounds.
4. **Order Statistics Without Sorting**: Finding the median of $n$ unsorted elements by sorting costs $\Theta(n \log n)$. Can a deterministic algorithm guarantee worst-case linear time $\Theta(n)$? The **Blum–Floyd–Pratt–Rivest–Tarjan (BFPRT)** median-of-medians algorithm achieves this via an asymmetric divide-and-conquer recurrence.

### 1.1 Historical Genesis and Foundational Breakthroughs

The Divide-and-Conquer paradigm evolved through pivotal breakthroughs driven by concrete theoretical dilemmas and computing limitations:

- **1945 — John von Neumann (Merge Sort)**: In a memorandum preparing programs for the EDVAC, von Neumann introduced Merge Sort. The practical necessity was sorting massive datasets stored sequentially on magnetic tapes, where random access was prohibitive but merging two ordered streams required only sequential scans.
- **1960/1962 — Anatoly Karatsuba (Sub-Quadratic Multiplication)**: At a 1960 Moscow State University seminar led by Andrey Kolmogorov, Kolmogorov conjectured that multiplying two $n$-digit numbers inherently required $\Omega(n^2)$ bit operations. Within a week, 23-year-old student Anatoly Karatsuba discovered the 3-multiplication trick, disproving the conjecture with $T(n) = 3T(n/2) + O(n) = \Theta(n^{\log_2 3}) \approx \Theta(n^{1.585})$. It was published in *Doklady Akademii Nauk SSSR* in 1962.
- **1965 — J. W. Cooley and John Tukey (Fast Fourier Transform)**: While serving on President Kennedy's Science Advisory Committee, Tukey needed an efficient method to analyze seismic signals to detect Soviet underground nuclear tests, while Cooley sought to compute Fourier coefficients for crystallography. Their algorithm reduced the Discrete Fourier Transform from $\Theta(N^2)$ to $\Theta(N \log N)$ operations.
- **1969 — Volker Strassen (Sub-Cubic Matrix Multiplication)**: In his paper *"Gaussian Elimination is Not Optimal"*, Strassen showed that multiplying $2 \times 2$ matrices over an arbitrary ring requires only 7 scalar multiplications instead of 8, achieving $\Theta(n^{\log_2 7}) \approx \Theta(n^{2.807})$.
- **1973 — Blum, Floyd, Pratt, Rivest, and Tarjan (BFPRT Median-of-Medians)**: Hoare's Quickselect (1961) achieved $O(n)$ average time but degraded to $\Theta(n^2)$ in the worst case. In *"Time Bounds for Selection"*, the five authors introduced the 5-element median-of-medians pivot, guaranteeing deterministic worst-case $\Theta(n)$ selection.
- **1976 — Jon Bentley and Michael Shamos (Closest Pair of Points)**: In their seminal STOC 1976 paper, Bentley and Shamos extended divide-and-conquer to multidimensional space, introducing the $y$-sorted strip packing lemma to achieve $O(n \log n)$ 2D closest pair.
- **1980 / 1998 — Recurrence Master Theorems**: Bentley, Haken, and Saxe (1980) unified standard divide-and-conquer recurrences into the Master Theorem, while Mohamad Akra and Louay Bazzi (1998) resolved the open problem of analyzing unbalanced divide-and-conquer recurrences via integral calculus.

---

## 2. Mathematical Foundations: Recurrences, Master Theorem, and Akra–Bazzi

### 2.1 Anatomy of a Divide-and-Conquer Recurrence

A divide-and-conquer algorithm on an input of size $n$ performs three conceptual steps:
1. **Divide**: Partition the problem instance into $a \ge 1$ smaller subproblem instances of sizes $n_1, n_2, \dots, n_a$ (typically $n_i = n/b$ for a constant $b > 1$).
2. **Conquer**: Solve the $a$ subproblems recursively (or directly in $O(1)$ time when $n \le n_0$).
3. **Combine**: Synthesize the solutions of the $a$ subproblems into the global solution using $f(n)$ additional work (including the cost of partitioning).

When all subproblems have equal size $n/b$ (ignoring floors/ceilings, which are formally justified via domain transformations), the running time satisfies the **standard divide-and-conquer recurrence**:

$$T(n) = a\,T\!\left(\frac{n}{b}\right) + f(n), \qquad T(1) = \Theta(1)$$

where $a \ge 1$ is the branching factor (number of recursive calls), $b > 1$ is the subproblem size shrinkage factor, and $f(n) \ge 0$ is the non-recursive divide-and-combine cost.

```mermaid
flowchart TD
    R["Level 0: f(n) work\n1 problem of size n"] --> L1["Level 1: a · f(n/b) work\na problems of size n/b"]
    L1 --> L2["Level 2: a² · f(n/b²) work\na² problems of size n/b²"]
    L2 --> Lk["Level k: a^k · f(n/b^k) work\na^k problems of size n/b^k"]
    Lk --> Leaf["Level log_b(n): Θ(n^{log_b a}) leaves\na^{log_b n} = n^{log_b a} base cases of size 1"]
```

### 2.2 Theorem 2.1 — The Master Theorem (With Complete Proof)

> [!IMPORTANT]
> **Theorem 2.1 (Master Theorem — Bentley, Haken & Saxe, 1980; CLRS Theorem 4.1).**  
> Let $a \ge 1$ and $b > 1$ be constants, let $f(n)$ be an asymptotically non-negative function, and let $T(n)$ be defined on the exact powers $n = b^m$ by
> $$T(n) = a\,T(n/b) + f(n).$$
> Define the **critical exponent** (or **watershed exponent**) $\alpha = \log_b a$. Then $T(n)$ obeys the following tight asymptotic bounds:
>
> 1. **Case 1 (Leaf-Dominated / Sub-Critical Combine)**: If there exists a constant $\epsilon > 0$ such that $f(n) = O\!\left(n^{\log_b a - \epsilon}\right)$, then
>    $$T(n) = \Theta\!\left(n^{\log_b a}\right).$$
> 2. **Case 2 (Balanced / Critical Combine — Generalized Polylogarithmic Form)**: If there exists a constant $k \ge 0$ such that $f(n) = \Theta\!\left(n^{\log_b a} \log^k n\right)$, then
>    $$T(n) = \Theta\!\left(n^{\log_b a} \log^{k+1} n\right).$$
>    *(In particular, for $k = 0$, $f(n) = \Theta(n^{\log_b a}) \implies T(n) = \Theta(n^{\log_b a} \log n)$.)*
> 3. **Case 3 (Root-Dominated / Super-Critical Combine)**: If there exists a constant $\epsilon > 0$ such that $f(n) = \Omega\!\left(n^{\log_b a + \epsilon}\right)$, **and** $f(n)$ satisfies the **regularity condition** that there exist $c < 1$ and $n_0 > 0$ such that
>    $$a\,f\!\left(\frac{n}{b}\right) \le c\,f(n) \qquad \forall n \ge n_0,$$
>    then
>    $$T(n) = \Theta(f(n)).$$

#### Proof of Theorem 2.1

Assume $n = b^L$ so that $L = \log_b n$ is the exact height of the recursion tree. At depth $j \in \{0, 1, \dots, L-1\}$, there are $a^j$ nodes, each of input size $n / b^j$, contributing $a^j f(n / b^j)$ work. At depth $L = \log_b n$, there are $a^L = a^{\log_b n} = \left(b^{\log_b a}\right)^{\log_b n} = n^{\log_b a}$ leaves, each performing $T(1) = \Theta(1)$ work. Summing across all levels yields the exact identity:

$$T(n) = \Theta\!\left(n^{\log_b a}\right) + \sum_{j=0}^{\log_b n - 1} a^j f\!\left(\frac{n}{b^j}\right).$$

Let $S(n) = \sum_{j=0}^{\log_b n - 1} a^j f(n / b^j)$ denote the internal-node summation.

- **Proof of Case 1**: Since $f(n) = O(n^{\log_b a - \epsilon})$ for some $\epsilon > 0$, there exists $C > 0$ such that $f(m) \le C\,m^{\log_b a - \epsilon}$. Substituting $m = n / b^j$:
  $$S(n) \le C \sum_{j=0}^{\log_b n - 1} a^j \left(\frac{n}{b^j}\right)^{\log_b a - \epsilon} = C\,n^{\log_b a - \epsilon} \sum_{j=0}^{\log_b n - 1} \left(\frac{a\,b^\epsilon}{b^{\log_b a}}\right)^j = C\,n^{\log_b a - \epsilon} \sum_{j=0}^{\log_b n - 1} (b^\epsilon)^j.$$
  Because $b > 1$ and $\epsilon > 0$, the common ratio $r = b^\epsilon > 1$ defines a strictly growing geometric series dominated by its last term:
  $$\sum_{j=0}^{\log_b n - 1} (b^\epsilon)^j = \frac{(b^\epsilon)^{\log_b n} - 1}{b^\epsilon - 1} = \frac{n^\epsilon - 1}{b^\epsilon - 1} = O(n^\epsilon).$$
  Multiplying by $C\,n^{\log_b a - \epsilon}$ gives $S(n) = O(n^{\log_b a})$. Together with the $\Theta(n^{\log_b a})$ leaves, $T(n) = \Theta(n^{\log_b a})$.

- **Proof of Case 2**: Suppose $f(m) = \Theta(m^{\log_b a} \log^k m)$ with $k \ge 0$. Then:
  $$S(n) = \Theta\!\left(\sum_{j=0}^{\log_b n - 1} a^j \left(\frac{n}{b^j}\right)^{\log_b a} \log^k\!\left(\frac{n}{b^j}\right)\right) = \Theta\!\left(n^{\log_b a} \sum_{j=0}^{\log_b n - 1} \left(\frac{a}{b^{\log_b a}}\right)^j (\log n - j \log b)^k\right).$$
  Since $a / b^{\log_b a} = a / a = 1$, every level of the tree contributes the same polynomial base $n^{\log_b a}$, and changing summation index to $i = \log_b n - j$ yields $\sum_{i=1}^{\log_b n} (i \log b)^k = \Theta\big((\log n)^{k+1}\big)$. Thus $S(n) = \Theta(n^{\log_b a} \log^{k+1} n)$, which dominates the leaf term $\Theta(n^{\log_b a})$, giving $T(n) = \Theta(n^{\log_b a} \log^{k+1} n)$.

- **Proof of Case 3**: Since the $j = 0$ root term of $S(n)$ is $f(n)$ and all terms are non-negative, $T(n) = \Omega(f(n))$ holds trivially. For the upper bound, iterating the regularity condition $a\,f(n/b) \le c\,f(n)$ $j$ times gives $a^j f(n/b^j) \le c^j f(n)$ for all $n / b^j \ge n_0$. Thus:
  $$S(n) \le f(n) \sum_{j=0}^{\log_b n - 1} c^j + O(n^{\log_b a}) \le \frac{1}{1 - c} f(n) + O(n^{\log_b a}).$$
  Because $f(n) = \Omega(n^{\log_b a + \epsilon})$, $n^{\log_b a} = o(f(n))$, so $T(n) = O(f(n))$ and hence $T(n) = \Theta(f(n))$. $\blacksquare$

> [!WARNING]
> **Gaps Between the Master Cases & Regularity Failure**:
> 1. **Polynomial Gap Failure (Gap between Case 1 and Case 2)**:
>    $T(n) = 2T(n/2) + \frac{n}{\log n}$ falls into the gap: $f(n) = n/\log n$ is asymptotically smaller than $n^{\log_2 2} = n$, but *not* polynomially smaller ($n / \log n \ne O(n^{1-\epsilon})$ for any $\epsilon > 0$). Summing per level yields $T(n) = \sum_{j=0}^{\log_2 n - 1} \frac{n}{\log_2 n - j} = n H_{\log_2 n} = \Theta(n \log \log n)$.
> 2. **Regularity Condition Failure (Case 3 Violation despite Polynomial Superiority)**:
>    Consider $T(n) = T(n/2) + f(n)$ where $f(n) = n(2 - \cos n)$.
>    Here $a = 1, b = 2 \implies n^{\log_b a} = n^0 = 1$. The polynomial superiority condition holds with $\epsilon = 1$, as $f(n) \ge n = \Omega(n^{0+1})$.
>    However, evaluate the shrinkage ratio:
>    $$\frac{a\,f(n/b)}{f(n)} = \frac{\frac{n}{2}(2 - \cos(n/2))}{n(2 - \cos n)} = \frac{2 - \cos(n/2)}{2(2 - \cos n)}.$$
>    For infinitely many large values of $n$ where $\cos n \approx 1$ and $\cos(n/2) \approx -1$, the ratio evaluates to $\frac{2 - (-1)}{2(2 - 1)} = \frac{3}{2} = 1.5 > 1$. Hence, no constant $c < 1$ exists such that $a f(n/2) \le c f(n)$ for all $n \ge n_0$. The combine work oscillates wildly, preventing root-node domination, so the Master Theorem cannot be applied.
> 3. **Non-Multiplicative / Variable Parameter Recurrences**:
>    The Master Theorem also **never applies** when $a$ or $b$ is non-constant (e.g., $T(n) = 2^n T(n/2) + n^n$), when the reduction is additive rather than multiplicative (e.g., $T(n) = 2T(n-1) + 1 = \Theta(2^n)$), or when subproblems have unequal partition sizes.

### 2.3 Theorem 2.2 — The Akra–Bazzi Theorem (Unbalanced Partitions)

When a divide-and-conquer algorithm partitions an input of size $n$ into subproblems of unequal proportional sizes $\alpha_1 n, \alpha_2 n, \dots, \alpha_k n$ (such as the BFPRT selection algorithm with $\alpha_1 = 1/5$ and $\alpha_2 = 7/10$), the Master Theorem does not apply directly. The **Akra–Bazzi Theorem** (1998) generalizes all three cases into a single continuous integral.

> [!IMPORTANT]
> **Theorem 2.2 (Akra & Bazzi, 1998; Leighton, 1996).**  
> Consider the recurrence
> $$T(x) = \sum_{i=1}^k a_i\,T\!\big(\alpha_i x + h_i(x)\big) + f(x) \qquad \text{for } x \ge x_0,$$
> where:
> 1. $a_i > 0$ and $\alpha_i \in (0, 1)$ are constants for all $i \in \{1, \dots, k\}$.
> 2. Perturbations satisfy $|h_i(x)| = O\!\left(\frac{x}{\log^2 x}\right)$ (accounting for floor/ceiling functions and boundary padding).
> 3. The driving function $f(x) \ge 0$ satisfies the **Polynomial Growth Condition**: there exist constants $c_1, c_2 > 0$ such that for all $x \ge 1$ and all $u \in [\alpha_{\min} x, x]$ (where $\alpha_{\min} = \min_i \alpha_i$),
>    $$c_1\,f(x) \le f(u) \le c_2\,f(x).$$
>
> Let $p \in \mathbb{R}$ be the unique real solution to the characteristic equation
> $$\sum_{i=1}^k a_i\,\alpha_i^p = 1.$$
> Then:
> $$T(x) = \Theta\!\left( x^p \left( 1 + \int_1^x \frac{f(u)}{u^{p+1}}\,du \right) \right).$$

#### Existence and Uniqueness of the Characteristic Exponent $p$

Define the characteristic function $\psi(p) = \sum_{i=1}^k a_i\,\alpha_i^p$ for $p \in \mathbb{R}$.
Differentiating with respect to $p$:
$$\psi'(p) = \frac{d}{dp} \left( \sum_{i=1}^k a_i e^{p \ln \alpha_i} \right) = \sum_{i=1}^k a_i (\ln \alpha_i) \alpha_i^p.$$
Since $a_i > 0$ and $\alpha_i \in (0, 1)$, $\ln \alpha_i < 0$ strictly for all $i$. Because $\alpha_i^p > 0$, every term in the sum is strictly negative:
$$\psi'(p) < 0 \qquad \forall p \in \mathbb{R}.$$
Thus $\psi(p)$ is strictly monotonically decreasing. Furthermore:
$$\lim_{p \to -\infty} \psi(p) = +\infty, \qquad \lim_{p \to +\infty} \psi(p) = 0.$$
By the Intermediate Value Theorem and strict monotonicity, there exists **exactly one** real number $p \in \mathbb{R}$ such that $\psi(p) = 1$. $\blacksquare$

**Verification on Standard Master Theorem**: If $a_1 = \dots = a_a = 1$ and $\alpha_i = 1/b$, then $\sum_{i=1}^a (1/b)^p = a b^{-p} = 1 \implies p = \log_b a$, and evaluating $\int_1^n u^{-p-1} f(u)\,du$ immediately recovers Cases 1, 2, and 3!

---

## 3. Intuition Through a Small Example: Counting Inversions

Suppose two users rank $n = 5$ items. User A ranks them $(1, 2, 3, 4, 5)$, while User B ranks them $A = [2, 4, 1, 3, 5]$. An **inversion** is a pair of indices $(i, j)$ with $i < j$ such that $A[i] > A[j]$.

Let us trace $A = [2, 4, 1, 3, 5]$ by hand:
- The inverted pairs are $(2, 1)$, $(4, 1)$, and $(4, 3)$ — a total of **3 inversions**.
- If we split $A$ into left half $L = [2, 4]$ and right half $R = [1, 3, 5]$:
  - Inversions entirely inside $L = [2, 4]$: **0**.
  - Inversions entirely inside $R = [1, 3, 5]$: **0**.
  - **Split inversions** $(x \in L, y \in R \text{ with } x > y)$: When merging sorted $L = [2, 4]$ and sorted $R = [1, 3, 5]$:
    1. Compare $L[0] = 2$ and $R[0] = 1$: since $1 < 2$ and $L$ is sorted, $1$ is smaller than **all remaining elements in $L$** (namely $2$ and $4$). Thus copying $1$ to the output immediately reveals $|L| - 0 = 2$ inversions: $(2, 1)$ and $(4, 1)$!
    2. Compare $L[0] = 2$ and $R[1] = 3$: $2 \le 3$, copy $2$ (no new split inversions).
    3. Compare $L[1] = 4$ and $R[1] = 3$: since $3 < 4$, copying $3$ reveals $|L| - 1 = 1$ inversion: $(4, 3)$!
    4. Copy $4$, then $5$. Total inversions: $0 + 0 + (2 + 1) = 3$.

---

## 4. Naive Approaches across Canonical D&C Domains

| Problem | Naive Approach | Naive Time Complexity |
| :--- | :--- | :--- |
| **Counting Inversions** | Double nested loop checking $A[i] > A[j]$ for all $0 \le i < j < n$ | $\Theta(n^2)$ |
| **2D Closest Pair of Points** | Compute Euclidean distance $\lVert p_i - p_j \rVert_2$ for all $\binom{n}{2}$ pairs | $\Theta(n^2)$ |
| **$n$-Digit Integer Multiplication** | Grade-school column multiplication of $n$ digits by $n$ digits | $\Theta(n^2)$ |
| **$n \times n$ Matrix Multiplication** | Definition $C_{ij} = \sum_{k=1}^n A_{ik} B_{kj}$ (8 block multiplications of size $n/2$) | $\Theta(n^3)$ |
| **$k$-th Order Statistic (Selection)** | Sort the array completely via Merge Sort and return index $k$ | $\Theta(n \log n)$ |
| **Polynomial Multiplication** | Naive convolution $c_k = \sum_{j=0}^k a_j b_{k-j}$ | $\Theta(n^2)$ |

---

## 5. Why Naive Approaches Fail

Naive approaches fail because they perform **redundant pairwise work** without exploiting transitivity, spatial locality, or algebraic linearity:

1. **Failure of Unsorted Pairwise Testing**: In Counting Inversions, checking $A[i] > A[j]$ individually ignores the transitivity of $<$: once we know $R[j] < L[i]$ and $L$ is sorted ($L[i] \le L[i+1] \le \dots$), we learn $|L| - i$ inequalities in $O(1)$ time instead of $\Theta(|L|-i)$ time.
2. **Failure of Naive Divide-and-Conquer Without Subproblem Reduction**: Simply writing a recursive algorithm does **not** automatically improve complexity. For example, partitioning $n \times n$ matrices into four $(n/2) \times (n/2)$ blocks and performing all $8$ block multiplications gives:
   $$T(n) = 8\,T(n/2) + \Theta(n^2) \implies \log_2 8 = 3 \implies T(n) = \Theta(n^3),$$
   which is asymptotically identical to three nested `for` loops! Similarly, in 2D Closest Pair, if we check all pairs crossing the vertical dividing line naively, there are $(n/2) \times (n/2) = \Theta(n^2)$ cross-pairs, yielding $T(n) = 2T(n/2) + \Theta(n^2) = \Theta(n^2)$. To beat the naive bound, we must either **reduce the combine cost $f(n)$** (Closest Pair, Inversions, FFT) or **reduce the branching factor $a$** (Karatsuba, Strassen).

---

## 6. Formal Problem Definitions

1. **Inversion Counting**:
   - **Input**: Sequence $A = (a_1, a_2, \dots, a_n) \in \mathbb{R}^n$.
   - **Output**: $|\{(i, j) \in \{1,\dots,n\}^2 : i < j \text{ and } a_i > a_j\}|$.
2. **Closest Pair of Points in $\mathbb{R}^2$**:
   - **Input**: Set $P = \{p_1, \dots, p_n\} \subset \mathbb{R}^2$ with $n \ge 2$, where $p_i = (x_i, y_i)$.
   - **Output**: Pair $(p^*, q^*) \in P \times P$ ($p^* \ne q^*$) minimizing $d(p, q) = \sqrt{(p_x - q_x)^2 + (p_y - q_y)^2}$.
3. **High-Precision Integer / Polynomial Multiplication**:
   - **Input**: Two $n$-bit non-negative integers $X, Y$ (or polynomials $A(x), B(x) \in \mathbb{C}[x]$ of degree $< n$).
   - **Output**: Product $X \cdot Y$ (or coefficient vector of $C(x) = A(x)B(x)$ of degree $< 2n-1$).
4. **Order Statistic Selection**:
   - **Input**: Array $A$ of $n$ elements from a totally ordered universe and rank $k \in \{0, 1, \dots, n-1\}$.
   - **Output**: The element $x \in A$ that would appear at index $k$ if $A$ were sorted in non-decreasing order.

---

## 7. Algorithmic Models and Structural Invariants

Divide-and-Conquer algorithms operate across three fundamental computational models:
1. **Comparison Model**: Elements are only compared via $\le$. Sorting and Inversion Counting require $\Omega(n \log n)$ comparisons via the $\log_2(n!) = \Theta(n \log n)$ decision-tree lower bound, whereas Selection requires only $\Theta(n)$ comparisons.
2. **Algebraic Ring / Word RAM Model**: Arithmetic operations ($+, -, \times$) on words or field elements. Here bilinear rank reductions (Karatsuba, Strassen) and roots-of-unity transforms (FFT) reduce the number of multiplications at the expense of cheap additions.
3. **Real RAM / Euclidean Metric Model**: Exploits geometric packing arguments in $\mathbb{R}^d$ (such as the $\delta/2$ grid packing in Closest Pair).

---

## 8. Algorithm Construction across the Six Pillars

### 8.1 Pillar 1: Counting Inversions via Merge-and-Count ($O(n \log n)$)

By piggybacking on **Merge Sort**, each recursive call `sort_and_count(A)` returns both the **sorted array** and the **total inversion count** inside `A`:
1. Base case: If $|A| \le 1$, return $(A, 0)$.
2. Divide $A$ at $m = \lfloor n/2 \rfloor$ into $L = A[0..m-1]$ and $R = A[m..n-1]$.
3. Recursively compute $(L_{\text{sorted}}, \text{inv}_L)$ and $(R_{\text{sorted}}, \text{inv}_R)$.
4. Merge $L_{\text{sorted}}$ and $R_{\text{sorted}}$ using pointers $i, j$:
   - Whenever $L_{\text{sorted}}[i] \le R_{\text{sorted}}[j]$, append $L_{\text{sorted}}[i]$ and increment $i$.
   - Whenever $L_{\text{sorted}}[i] > R_{\text{sorted}}[j]$, append $R_{\text{sorted}}[j]$, increment $\text{inv}_{\text{split}}$ by $(|L_{\text{sorted}}| - i)$, and increment $j$.
5. Return $(\text{merged}, \text{inv}_L + \text{inv}_R + \text{inv}_{\text{split}})$.

### 8.2 Pillar 2: Closest Pair of Points in $\mathbb{R}^2$ ($O(n \log n)$)

To avoid re-sorting by $y$-coordinate inside each recursive call (which would cost $O(n \log n)$ combine work and yield $T(n) = 2T(n/2) + \Theta(n \log n) = \Theta(n \log^2 n)$), we **pre-sort** $P$ once at the very beginning into $P_x$ (sorted by $x$) and $P_y$ (sorted by $y$) in $O(n \log n)$ time:

1. **Base Case**: If $|P| \le 3$, evaluate all $\binom{|P|}{2} \le 3$ pairs directly in $O(1)$ time.
2. **Divide**: Split $P_x$ at the median index $m = \lfloor n/2 \rfloor$ with dividing line $x = x_{\text{mid}}$ into $Q_x$ and $R_x$. In a single $O(n)$ scan of $P_y$, partition $P_y$ into $Q_y$ and $R_y$ while preserving $y$-sorted order.
3. **Conquer**: Recursively find the closest pair in $Q$ (distance $\delta_L$) and in $R$ (distance $\delta_R$). Set $\delta = \min(\delta_L, \delta_R)$.
4. **Combine (Strip Filter & 7-Neighbor Scan)**:
   - Filter $P_y$ in $O(n)$ time to form the vertical strip list $S_y = \{p \in P_y : |p_x - x_{\text{mid}}| < \delta\}$, which remains sorted by $y$-coordinate.
   - For each point $S_y[i]$, compare its distance **only against the next 7 points** $S_y[i+1], \dots, S_y[\min(i+7, |S_y|-1)]$, updating $\delta$ and the best pair whenever a smaller distance is found.

```mermaid
flowchart TD
    subgraph StripBox ["Strip Bounding Box of width 2δ and height δ"]
        direction LR
        Left["Left Side of Line x = x_mid\nFour (δ/2 × δ/2) squares\nAt most 1 point per square (d ≥ δ)"]
        Right["Right Side of Line x = x_mid\nFour (δ/2 × δ/2) squares\nAt most 1 point per square (d ≥ δ)"]
    end
```

### 8.3 Pillar 3: Karatsuba ($O(n^{\log_2 3})$) and Strassen ($O(n^{\log_2 7})$)

#### Karatsuba Fast Multiplication (1962)
Given two $n$-digit numbers $X$ and $Y$ in base $B$ (or polynomials of degree $n$), split at $m = \lfloor n/2 \rfloor$:
$$X = X_1 B^m + X_0, \qquad Y = Y_1 B^m + Y_0.$$
The product is:
$$X \cdot Y = \underbrace{X_1 Y_1}_{P_2} B^{2m} + (X_1 Y_0 + X_0 Y_1) B^m + \underbrace{X_0 Y_0}_{P_0}.$$
Instead of computing four half-size products ($X_1 Y_1, X_1 Y_0, X_0 Y_1, X_0 Y_0$), Karatsuba computes **three** products:
$$P_2 = X_1 Y_1, \qquad P_0 = X_0 Y_0, \qquad P_1 = (X_1 + X_0)(Y_1 + Y_0),$$
and recovers the middle coefficient via subtraction in $O(n)$ time:
$$X_1 Y_0 + X_0 Y_1 = P_1 - P_2 - P_0.$$
By the Master Theorem ($a = 3, b = 2, f(n) = \Theta(n)$), since $f(n) = O(n^{\log_2 3 - \epsilon})$, Case 1 yields:
$$T(n) = 3\,T(n/2) + \Theta(n) = \Theta\!\left(n^{\log_2 3}\right) \approx \Theta\!\left(n^{1.58496}\right).$$

#### Strassen's Matrix Multiplication (1969)
Partition $n \times n$ matrices $A, B, C$ into four $(n/2) \times (n/2)$ submatrices:
$$\begin{pmatrix} C_{11} & C_{12} \\ C_{21} & C_{22} \end{pmatrix} = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix} \begin{pmatrix} B_{11} & B_{12} \\ B_{21} & B_{22} \end{pmatrix}.$$
Strassen discovered **7 bilinear products** $M_1, \dots, M_7$ of $(n/2) \times (n/2)$ matrices using $18$ matrix additions/subtractions of cost $\Theta(n^2)$:
$$\begin{aligned}
M_1 &= (A_{11} + A_{22})(B_{11} + B_{22}), & M_5 &= (A_{11} + A_{12})B_{22}, \\
M_2 &= (A_{21} + A_{22})B_{11}, & M_6 &= (A_{21} - A_{11})(B_{11} + B_{12}), \\
M_3 &= A_{11}(B_{12} - B_{22}), & M_7 &= (A_{12} - A_{22})(B_{21} + B_{22}), \\
M_4 &= A_{22}(B_{21} - B_{11}),
\end{aligned}$$
from which the four quadrants of $C$ are reconstructed via linear combinations:
$$C_{11} = M_1 + M_4 - M_5 + M_7, \quad C_{12} = M_3 + M_5, \quad C_{21} = M_2 + M_4, \quad C_{22} = M_1 - M_2 + M_3 + M_6.$$
By Case 1 of the Master Theorem ($a = 7, b = 2, f(n) = \Theta(n^2)$):
$$T(n) = 7\,T(n/2) + \Theta(n^2) = \Theta\!\left(n^{\log_2 7}\right) \approx \Theta\!\left(n^{2.80735}\right).$$

### 8.4 Pillar 4: Deterministic Linear-Time Selection — BFPRT Median-of-Medians ($O(n)$)

In Quickselect, a bad pivot can leave $n-1$ elements on one side, degrading to $\Theta(n^2)$ in the worst case. **Blum, Floyd, Pratt, Rivest, and Tarjan (1973)** guarantee a balanced split deterministically:

1. Divide the $n$ elements into $\lceil n/5 \rceil$ contiguous groups of $5$ elements (plus at most one remainder group of $\le 4$ elements).
2. Sort each group of $\le 5$ elements in $O(1)$ time and extract its median, forming an array $M$ of $\lceil n/5 \rceil$ group medians in $O(n)$ total time.
3. Recursively call `bfprt_select(M, len(M) // 2)` to find the exact median $p^*$ of $M$ (the **median of medians**).
4. Partition $A$ around pivot $p^*$ into $A_{<}, A_{=}, A_{>}$ in $O(n)$ time.
5. Recurse into at most one of $A_{<}$ or $A_{>}$ depending on the target rank $k$.

### 8.5 Pillar 5: Fast Fourier Transform (FFT) for Polynomial Multiplication ($O(n \log n)$)

Given two polynomials $A(x) = \sum_{j=0}^{n-1} a_j x^j$ and $B(x) = \sum_{j=0}^{n-1} b_j x^j$, their product $C(x) = A(x)B(x)$ has degree $\le 2n-2$. While multiplying in the **coefficient representation** costs $\Theta(n^2)$ (convolution), multiplying in the **point-value representation** at $N = 2^{\lceil \log_2(2n-1) \rceil}$ distinct points $x_0, \dots, x_{N-1}$ costs only $\Theta(N)$ pointwise multiplications $C(x_k) = A(x_k)B(x_k)$!

The **Cooley–Tukey FFT (1965)** evaluates a degree-$<N$ polynomial at the **$N$-th roots of unity** $\omega_N^k = e^{2\pi i k / N}$ ($k = 0, \dots, N-1$) in $\Theta(N \log N)$ time by splitting $A(x)$ into even-indexed and odd-indexed coefficients:
$$A(x) = A_{\text{even}}(x^2) + x\,A_{\text{odd}}(x^2).$$
By the **Halving Lemma**, the squares of the $N$-th roots of unity $(\omega_N^k)^2 = \omega_{N/2}^k$ collapse to the $(N/2)$-th roots of unity repeated twice, and $\omega_N^{k + N/2} = -\omega_N^k$. Thus evaluating $A(x)$ at all $N$ roots of unity reduces to **two** evaluations of degree-$N/2$ polynomials at the $(N/2)$-th roots of unity, combined via the **Butterfly Operation**:
$$\begin{aligned}
A(\omega_N^k) &= A_{\text{even}}(\omega_{N/2}^k) + \omega_N^k A_{\text{odd}}(\omega_{N/2}^k), \\
A(\omega_N^{k + N/2}) &= A_{\text{even}}(\omega_{N/2}^k) - \omega_N^k A_{\text{odd}}(\omega_{N/2}^k)
\end{aligned} \qquad \text{for } k = 0, \dots, \frac{N}{2} - 1.$$
This obeys $T(N) = 2T(N/2) + \Theta(N) = \Theta(N \log N)$. By orthogonality of the Vandermonde matrix $V(\omega_N)$, **Inverse FFT (interpolation)** is identical except $\omega_N$ is replaced by $\omega_N^{-1} = e^{-2\pi i / N}$ and the final coefficients are divided by $N$.

---

## 9. Reference Python Implementation

All canonical algorithms are implemented in [`python/divide_and_conquer.py`](../python/divide_and_conquer.py) using only the Python 3 standard library. Below is the core geometric strip combine step of the $O(n \log n)$ 2D Closest Pair algorithm and the BFPRT selection step:

```python
def _closest_pair_rec(
    px: list[tuple[float, float]], py: list[tuple[float, float]]
) -> tuple[float, tuple[tuple[float, float], tuple[float, float]]]:
    n = len(px)
    if n <= 3:
        best_d = float("inf")
        best_pair = (px[0], px[1])
        for i in range(n):
            for j in range(i + 1, n):
                d = math.hypot(px[i][0] - px[j][0], px[i][1] - px[j][1])
                if d < best_d:
                    best_d, best_pair = d, (px[i], px[j])
        return best_d, best_pair

    mid = n // 2
    mid_point = px[mid]
    qx, rx = px[:mid], px[mid:]
    left_set = set(qx)  # Or partition by (p[0] < mid_point[0] or (p[0] == mid_point[0] and ...))
    qy = [p for p in py if p in left_set]
    ry = [p for p in py if p not in left_set]

    dl, pair_l = _closest_pair_rec(qx, qy)
    dr, pair_r = _closest_pair_rec(rx, ry)
    delta, best_pair = (dl, pair_l) if dl <= dr else (dr, pair_r)

    strip = [p for p in py if abs(p[0] - mid_point[0]) < delta]
    for i in range(len(strip)):
        # Geometric packing guarantee: at most 7 subsequent points need to be checked
        for j in range(i + 1, min(i + 8, len(strip))):
            if strip[j][1] - strip[i][1] >= delta:
                break
            d = math.hypot(strip[i][0] - strip[j][0], strip[i][1] - strip[j][1])
            if d < delta:
                delta, best_pair = d, (strip[i], strip[j])
    return delta, best_pair
```

---

## 10. Rigorous Correctness and Structural Proofs

### 10.1 Proof of the 7-Neighbor Strip Lemma in 2D Closest Pair

**Lemma 10.1 (Bentley & Shamos, 1976).** *Let $\delta = \min(\delta_L, \delta_R)$ be the minimum intra-half distance. Suppose $p = S_y[i]$ and $q = S_y[j]$ with $j > i$ are two points in the strip $S_y$ such that $d(p, q) < \delta$. Then $j - i \le 7$.*

**Proof**:
1. Since $S_y$ is sorted by non-decreasing $y$-coordinate and $d(p, q) < \delta$, we have $0 \le q_y - p_y \le d(p, q) < \delta$. Moreover, by definition of $S_y$, both $p$ and $q$ lie within horizontal distance $\delta$ of the dividing line $x = x_{\text{mid}}$.
2. Therefore, every point $r \in \{S_y[i], S_y[i+1], \dots, S_y[j]\}$ must lie inside the axis-aligned bounding rectangle
   $$\mathcal{R} = [x_{\text{mid}} - \delta,\, x_{\text{mid}} + \delta] \times [p_y,\, p_y + \delta]$$
   of width $2\delta$ and height $\delta$.
3. Subdivide $\mathcal{R}$ into **eight squares** of side length $\delta/2$ arranged in a $2 \times 4$ grid ($4$ squares on the left side of $x = x_{\text{mid}}$ and $4$ squares on the right side of $x = x_{\text{mid}}$).
4. Each $(\delta/2) \times (\delta/2)$ square lies entirely within $Q$ (left half) or entirely within $R$ (right half), and its maximum diameter (the diagonal) is:
   $$\sqrt{\left(\frac{\delta}{2}\right)^2 + \left(\frac{\delta}{2}\right)^2} = \frac{\delta}{\sqrt{2}} \approx 0.7071\,\delta < \delta.$$
5. Since any two distinct points in the same half $Q$ or $R$ have mutual distance **at least $\delta$** by definition of $\delta = \min(\delta_L, \delta_R)$, **at most one point can reside in each of the 8 squares** (if a point lies on the dividing line $x = x_{\text{mid}}$, it is assigned uniquely to $Q$ or $R$ by the partition).
6. By the **Pigeonhole Principle**, at most $8$ points of $S_y$ can lie inside $\mathcal{R}$ in total. Since $p = S_y[i]$ is the first of these points, there can be at most $7$ other points $S_y[i+1], \dots, S_y[i+7]$ inside $\mathcal{R}$. Hence $j - i \le 7$. $\blacksquare$

### 10.2 Proof of the BFPRT $7n/10$ Partition Bound and $\Theta(n)$ Time

**Lemma 10.2 (BFPRT Partition Guarantee).** *The median-of-medians pivot $p^*$ satisfies $|A_{<}| \le \frac{7}{10}n + 6$ and $|A_{>}| \le \frac{7}{10}n + 6$.*

**Proof**:
1. Among the $g = \lceil n/5 \rceil$ groups, the median-of-medians $p^*$ is greater than or equal to the medians of at least $\lceil g/2 \rceil$ groups.
2. In each of these $\lceil g/2 \rceil$ groups (except possibly the last incomplete group of size $<5$ and the group containing $p^*$ itself), at least $3$ of its $5$ elements are $\le$ its group median $\le p^*$.
3. Thus, the number of elements in $A$ that are $\le p^*$ is at least:
   $$3 \left( \left\lceil \frac{1}{2} \left\lceil \frac{n}{5} \right\rceil \right\rceil - 2 \right) \ge \frac{3n}{10} - 6.$$
4. Consequently, the number of elements strictly greater than $p^*$ is at most $n - (\frac{3n}{10} - 6) = \frac{7n}{10} + 6$. By an identical symmetric argument, the number of elements strictly smaller than $p^*$ is also at most $\frac{7n}{10} + 6$.
5. Therefore, the worst-case running time satisfies:
   $$T(n) \le T\!\left(\left\lceil \frac{n}{5} \right\rceil\right) + T\!\left(\frac{7n}{10} + 6\right) + c\,n.$$
   Applying the **Akra–Bazzi Theorem** (or induction with $T(n) \le 20cn$ for $n \ge 140$), the fractional sizes sum to $\frac{1}{5} + \frac{7}{10} = \frac{9}{10} < 1$, so the recursion tree work decays geometrically at rate $(9/10)^k$ per level:
   $$T(n) \le c\,n \sum_{k=0}^{\infty} \left(\frac{9}{10}\right)^k = 10\,c\,n = \Theta(n). \quad \blacksquare$$

---

## 11. Complexity Analysis Summary

| Algorithm | Recurrence | Time Complexity | Auxiliary Space | Model / Optimality Note |
| :--- | :--- | :--- | :--- | :--- |
| **Binary Search / 1D Peak** | $T(n) = T(n/2) + \Theta(1)$ | $\Theta(\log n)$ | $\Theta(1)$ iter / $\Theta(\log n)$ rec | Optimal in comparison model |
| **2D Grid Peak Finding** | $T(n) = T(n/2) + \Theta(n)$ | $\Theta(n)$ | $\Theta(\log n)$ | Optimal $\Omega(n)$ decision-tree bound |
| **Merge Sort & Inversions** | $T(n) = 2T(n/2) + \Theta(n)$ | $\Theta(n \log n)$ | $\Theta(n)$ | Optimal $\Omega(n \log n)$ comparison bound |
| **2D Closest Pair** | $T(n) = 2T(n/2) + \Theta(n)$ | $\Theta(n \log n)$ | $\Theta(n)$ | Optimal in algebraic decision tree model |
| **Karatsuba Multiplication** | $T(n) = 3T(n/2) + \Theta(n)$ | $\Theta(n^{\log_2 3}) \approx \Theta(n^{1.585})$ | $\Theta(n)$ | Beaten by Toom-3 $\Theta(n^{\log_3 5})$ and FFT |
| **Cooley–Tukey FFT** | $T(n) = 2T(n/2) + \Theta(n)$ | $\Theta(n \log n)$ | $\Theta(n)$ (or $\Theta(1)$ bit-rev) | Harvey–van der Hoeven (2021) achieves $O(n \log n)$ for integers |
| **Strassen Matrix Mult.** | $T(n) = 7T(n/2) + \Theta(n^2)$ | $\Theta(n^{\log_2 7}) \approx \Theta(n^{2.807})$ | $\Theta(n^2)$ | Current best $\omega < 2.371339$ (Alman et al. SODA 2025) |
| **BFPRT Selection** | $T(n) \le T(n/5) + T(7n/10) + \Theta(n)$ | $\Theta(n)$ worst-case | $\Theta(\log n)$ (in-place) | Deterministic worst-case optimal |

---

## 12. Limitations, Counterexamples, and Classic Traps

1. **The Re-Sorting Trap in Closest Pair**: If a student sorts the strip $S_y$ by $y$-coordinate from scratch inside each recursive call using `strip.sort(key=lambda p: p[1])`, the combine work becomes $\Theta(n \log n)$, pushing the recurrence to Master Theorem Case 2 ($k=1$): $T(n) = 2T(n/2) + \Theta(n \log n) = \Theta(n \log^2 n)$. Maintaining $P_y$ via pre-sorting and linear filtering is mandatory for $\Theta(n \log n)$.
2. **The Duplicate $x$-Coordinate Trap in Closest Pair**: If all $n$ points lie on the vertical line $x = 0$, a naive partition `qx = [p for p in py if p[0] <= mid_x]` puts all $n$ points into `qx` and $0$ into `rx`, causing infinite recursion or $\Theta(n^2)$ behavior! One must split by `(x, y)` tuple or original index so that $|Q_y| = \lfloor n/2 \rfloor$ and $|R_y| = \lceil n/2 \rceil$ strictly.
3. **The 2D Peak Finding Trap (Recursing on Both Dimensions Simultaneously without Boundary Propagation)**: If one finds the maximum of the middle column $(r, m)$, moves to $(r, m+1)$, and then in the next step finds the maximum of the middle row *without* ensuring it is larger than $(r, m+1)$, the algorithm can jump to a smaller value and fail to find a local maximum! Either recurse only on columns ($T(R, C) = T(R, C/2) + O(R) = O(R \log C)$) or propagate the best-seen boundary maximum when alternating rows and columns ($T(n, n) = T(n/2, n/2) + O(n) = \Theta(n)$).
4. **Overlapping Subproblems Disaster**: When subproblems are **not independent** (e.g., $F(n) = F(n-1) + F(n-2)$), top-down Divide and Conquer recomputes identical states exponentially many times ($T(n) = \Theta(\phi^n)$), necessitating **Dynamic Programming** (`01.04`).

---

## 13. Alternative Approaches and Trade-Offs

- **Closest Pair: Divide and Conquer vs. Randomized Hashing (Rabin, 1976)**: While deterministic Divide and Conquer takes $\Theta(n \log n)$, Michael Rabin's seminal 1976 paper showed that a **randomized grid-hashing algorithm** solves 2D Closest Pair in expected **$\Theta(n)$ time** if the floor function and hashing are allowed (covered in `01.09 Randomized Algorithms`).
- **Selection: BFPRT vs. Randomized Quickselect (Hoare, 1961)**: BFPRT guarantees deterministic $\Theta(n)$ worst-case time with a constant factor around $\sim 5$–$10$, whereas Randomized Quickselect runs in expected $\Theta(n)$ time with a tiny constant factor ($\approx 2n$ comparisons on average) but $\Theta(n^2)$ worst case. Practical implementations (Musser's **Introselect**) run Quickselect and switch to BFPRT only if recursion depth exceeds $2 \log_2 n$.
- **FFT over $\mathbb{C}$ vs. Number-Theoretic Transform (NTT)**: Standard FFT uses complex floating-point roots of unity $\omega_n = e^{2\pi i/n}$, which can suffer from IEEE-754 rounding errors for huge integers. **NTT** replaces $\mathbb{C}$ by a prime finite field $\mathbb{F}_p$ where $p = k \cdot 2^m + 1$ (e.g., $p = 998244353$), using an exact modular primitive root of unity $g^{(p-1)/n} \bmod p$ with zero floating-point error.

---

## 14. Connections with Other Paradigms and Stages

- **Backward to [`00-prerequisites/`](../../../00-prerequisites/)**: Generalizes Binary Search and Merge Sort from `00.4` using the recurrence machinery from `00.1`.
- **Forward to [`01.04 Dynamic Programming`](../../dynamic-programming/README.md)**: When D&C subproblems overlap, memoization turns the recursion tree into a DAG. Furthermore, **Hirschberg's Algorithm** combines Divide and Conquer with DP to reconstruct sequence alignments (Edit Distance / LCS) in $\Theta(nm)$ time and $\Theta(\min(n, m))$ space, and **Divide-and-Conquer DP Optimization** accelerates $O(kn^2)$ quadrangle-inequality DPs to $O(kn \log n)$.
- **Forward to [`02.11 Fine-Grained Complexity`](../../../02-advanced-tda/fine-grained-complexity/README.md)**: Sub-cubic matrix multiplication ($n^\omega$) is the central engine behind fast triangle detection, All-Pairs Shortest Paths (APSP) in unweighted graphs (Seidel's algorithm), and Williams' breakthrough $n^3 / 2^{\Omega(\sqrt{\log n})}$ APSP algorithm.

---

## 15. Self-Assessment Checkpoints

<details>
<summary><strong>Checkpoint 1: Why does BFPRT use groups of 5 instead of groups of 3?</strong></summary>

If we divide $n$ elements into $\lceil n/3 \rceil$ groups of $3$, the median-of-medians $p^*$ is greater than or equal to the medians of half the groups ($\approx n/6$ groups), and each such group contributes $2$ elements $\le p^*$. Thus at least $2 \cdot (n/6) = n/3$ elements are $\le p^*$, leaving at most $2n/3$ elements on the larger side. The recurrence becomes:
$$T(n) = T\!\left(\frac{n}{3}\right) + T\!\left(\frac{2n}{3}\right) + \Theta(n).$$
By Akra–Bazzi, $\left(\frac{1}{3}\right)^p + \left(\frac{2}{3}\right)^p = 1 \implies p = 1$, so every level of the recursion tree performs $\Theta(n)$ work across $\Theta(\log n)$ levels, giving $T(n) = \Theta(n \log n)$ — **no better than sorting!** Groups of $5$ give $1/5 + 7/10 = 9/10 < 1$, which makes the geometric series converge to $\Theta(n)$.
</details>

<details>
<summary><strong>Checkpoint 2: Does the Master Theorem apply to $T(n) = 4T(n/2) + n^2 \log n$? What is its tight bound?</strong></summary>

Here $a = 4, b = 2$, so $n^{\log_b a} = n^{\log_2 4} = n^2$. Since $f(n) = n^2 \log^1 n = \Theta(n^{\log_b a} \log^k n)$ with $k = 1$, **Generalized Case 2** of the Master Theorem applies directly, yielding:
$$T(n) = \Theta\!\left(n^2 \log^{1+1} n\right) = \Theta\!\left(n^2 \log^2 n\right).$$
</details>

<details>
<summary><strong>Checkpoint 3: In Strassen's algorithm, why can we not simply commute matrix factors to reduce 8 products to 6?</strong></summary>

Matrix multiplication is **non-commutative** ($A_{12} B_{21} \ne B_{21} A_{12}$). Any identity used to combine block matrices must hold over an arbitrary **non-commutative ring**. Hopcroft and Kerr (1971) and Winograd (1971) proved that **7 scalar/block multiplications is the absolute minimum** required to multiply two $2 \times 2$ matrices without assuming commutativity!
</details>
