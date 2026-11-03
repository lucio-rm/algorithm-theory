# Elementary Algorithms: Searching, Sorting & Selection (`theory/fundamentals.md`)

**Module**: `00.4` — Stage 00: Prerequisites and Foundations  
**Reference Code**: [`python/sorting_and_searching.py`](../python/sorting_and_searching.py)  
**Exercise Set**: [`exercises/problems.md`](../exercises/problems.md) | [`exercises/solutions.md`](../exercises/solutions.md)

---

## 1. Binary Search on Monotone Predicates

First formalized for stored-program computers by **John Mauchly (1946)** on the EDVAC, binary search is one of the most fundamental algorithmic paradigms in computer science. While elementary textbooks present binary search strictly as finding a number in a sorted array, the true mathematical power of binary search lies in finding the transition boundary of a **monotone predicate** over a discrete or continuous domain.

```mermaid
flowchart LR
    F1["F"] --> F2["F"] --> F3["F"] --> T1["T (Boundary)"] --> T2["T"] --> T3["T"]
```

### 1.1 Mathematical Formulation of Monotone Predicates

Let $[L, R] \subset \mathbb{Z}$ be a discrete search interval. A predicate $P: [L, R] \to \{\text{False}, \text{True}\}$ is **monotonically non-decreasing** if:
$$
\forall x, y \in [L, R], \quad x \le y \implies \bigl(P(x) \implies P(y)\bigr).
$$
This partitions the search interval into two contiguous segments:
$$
\underbrace{\text{False}, \text{False}, \dots, \text{False}}_{x < x^*}, \quad \underbrace{\text{True}, \text{True}, \dots, \text{True}}_{x \ge x^*}.
$$
The objective is to find the **first-true boundary**:
$$
x^* = \min \{x \in [L, R] : P(x) = \text{True}\}.
$$

### 1.2 Invariant Maintenance & Avoiding Off-by-One Pitfalls

To guarantee correctness without infinite loops, maintain the invariant that $x^* \in [L, R \cup \{R+1\}]$:

```python
def binary_search_first_true(L: int, R: int, P: Callable[[int], bool]) -> int:
    left = L
    right = R
    ans = R + 1  # Default if predicate is False everywhere

    while left <= right:
        # Midpoint calculation avoiding integer overflow:
        mid = left + (right - left) // 2
        if P(mid):
            ans = mid  # mid is a candidate; look for smaller valid index
            right = mid - 1
        else:
            left = mid + 1  # mid cannot be the answer; search higher
    return ans
```

- **Loop Termination Invariant**: At each iteration, the interval length $(right - left + 1)$ decreases by at least a factor of 2. The loop runs at most $\lfloor \log_2(R - L + 1) \rfloor + 1$ iterations.
- **Midpoint Overflow Prevention**: In languages with bounded fixed-width integers (C/C++, Java, Rust, Go), `(left + right) // 2` can overflow when $left + right > 2^{31} - 1$. Writing `left + (right - left) // 2` is unconditionally safe.

### 1.3 Peak Finding in Unimodal Arrays

An array $A[0 \dots n-1]$ is **unimodal** if it strictly increases to a peak index $p$, and strictly decreases thereafter.

**Theorem**: A local peak (an index $i$ such that $A[i] \ge A[i-1]$ and $A[i] \ge A[i+1]$) can be found in any array in $O(\log n)$ time.

*Proof (by Divide and Conquer Invariant)*:
- Inspect midpoint $m = \lfloor (L + R) / 2 \rfloor$.
- If $A[m] < A[m + 1]$, the slope is ascending to the right. By the Extreme Value Theorem on discrete sequences, at least one local maximum must exist in $[m + 1, R]$. Set $L = m + 1$.
- If $A[m] \ge A[m + 1]$, either $m$ itself is a peak, or a peak exists to the left in $[L, m]$. Set $R = m$.
- The interval strictly shrinks at each step. At termination $L = R$, which is guaranteed to be a local peak. $\blacksquare$

<details>
<summary><strong>Self-Assessment Checkpoint 1.1: Binary Search on Monotone Real Functions</strong></summary>

**Question**: How does binary search on real numbers $\mathbb{R}$ differ from integers $\mathbb{Z}$? When should one terminate?

**Answer**: On continuous domains $\mathbb{R}$, floating-point rounding prevents checking $left \le right$. Instead, terminate either when $|right - left| < \varepsilon$ (for desired tolerance $\varepsilon$) or run for a fixed number of iterations (e.g., exactly 60 or 100 iterations), which guarantees reducing the search interval by $2^{-100} \approx 10^{-30}$ without any risk of infinite cycling due to machine epsilon precision limits.
</details>

---

## 2. Comparative Sorting Algorithms & The $\Omega(n \log n)$ Barrier

A **comparative sorting algorithm** determines the sorted permutation solely by querying pairwise comparisons $(A[i] \le A[j])$ between elements.

### 2.1 The Information-Theoretic Lower Bound: $\Omega(n \log n)$

Why can no comparison-based sort beat $O(n \log n)$ in the worst case? The decision tree lower bound formalizes Claude Shannon's (1948) information theory into combinatorial sorting, established comprehensively by Donald Knuth (1973).

```mermaid
flowchart TD
    N1["Compare A[1] : A[2]"]
    N1 -->|"<="| N2["Compare A[2] : A[3]"]
    N1 -->|">"| N3["Compare A[1] : A[3]"]
    N2 --> L1["Permutation π1"]
    N2 --> L2["Permutation π2"]
    N3 --> L3["..."]
    N3 --> L4["Permutation π_n!"]
```

**Theorem**: Any comparison-based sorting algorithm requires at least $\lceil \log_2(n!) \rceil = \Omega(n \log n)$ comparisons in the worst case to sort $n$ elements.

*Proof (Decision Tree Model)*:
1. Any comparison-based sorting algorithm can be modeled as a binary **decision tree**:
   - Each internal node represents a comparison $A[i] \le A[j]$.
   - Each branch represents the binary outcome ($\text{True}$ or $\text{False}$).
   - Each leaf represents a unique sorted permutation of the input elements.
2. An array of $n$ distinct elements has exactly $n!$ possible permutations. To correctly sort all inputs, the decision tree must have at least $L \ge n!$ reachable leaves.
3. A binary tree of height $h$ has at most $2^h$ leaves. Therefore:
   $$
   2^h \ge L \ge n! \implies h \ge \log_2(n!).
   $$
4. Applying **Stirling's Approximation** ($\ln(n!) = n \ln n - n + O(\log n)$):
   $$
   \log_2(n!) = \frac{\ln(n!)}{\ln 2} = \frac{n \ln n - n + O(\log n)}{\ln 2} = n \log_2 n - n \log_2 e + O(\log n) = \Omega(n \log n).
   $$
5. Since the worst-case number of comparisons is the height $h$ of the decision tree:
   $$
   T_{\text{worst}}(n) \ge h \ge \lceil \log_2(n!) \rceil = \Omega(n \log n). \quad \blacksquare
   $$

### 2.2 Comparison of Canonical Comparative Sorts

```mermaid
flowchart LR
    subgraph Comparative["Comparative Sorts"]
        IS["Insertion Sort\nO(n + I) adaptive\nStable\nIn-place O(1)"]
        MS["Merge Sort\nGuaranteed O(n log n)\nStable\nAuxiliary space O(n)"]
        QS["Quicksort\nO(n log n) average\nIn-place O(log n)\nUnstable"]
        HS["Heapsort\nGuaranteed O(n log n)\nIn-place O(1)\nUnstable"]
    end
```

#### 1. Insertion Sort
- **Mechanism**: Builds sorted prefix by inserting element into its correct position.
- **Complexity**: $O(n + I)$, where $I = |\{(i, j) : i < j \land A[i] > A[j]\}|$ is the number of **inversions**.
- **Average case**: An average random permutation has $\mathbb{E}[I] = \frac{n(n-1)}{4} = \Theta(n^2)$ inversions, giving $\Theta(n^2)$ average time.
- **Nearly sorted arrays**: When each element is at most $k$ positions away from its sorted spot, $I \le k \cdot n$, giving $O(n \cdot k)$ linear-time performance when $k = O(1)$.

#### 2. Merge Sort (John von Neumann, 1945)
- **Recurrence**: $T(n) = 2T(n/2) + \Theta(n) \implies \Theta(n \log n)$ via Master Theorem Case 2.
- **Stability**: Elements from left subarray take precedence on equality ($L[i] \le R[j]$).
- **Space**: Requires $\Theta(n)$ auxiliary memory for merging buffers.

#### 3. Quicksort (C.A.R. Hoare, 1961)
- **Partitioning**: Hoare (two converging pointers) or Lomuto (expanding boundary).
- **Pivot Selection**: Median-of-three or uniform random pivot prevents $O(n^2)$ degenerate behavior on presorted inputs.
- **Expected Running Time**:
  $$
  \mathbb{E}[T(n)] = 2n \ln n + O(n) \approx 1.39 n \log_2 n.
  $$
- **Space**: $O(\log n)$ call stack space when recursing on the smaller partition first and looping on the larger (tail-call elimination).

#### 4. Heapsort (J.W.J. Williams & Robert W. Floyd, 1964)
- **Phase 1**: Floyd's bottom-up `heapify` transforms array into a Max-Heap in $\Theta(n)$ time.
- **Phase 2**: Extract maximum $n-1$ times, swapping $A[0]$ with $A[\text{end}]$ and sifting down in $O(\log n)$.
- **Worst-case Time**: Guaranteed $2n \log_2 n + O(n) = \Theta(n \log n)$.
- **Space**: Strictly $O(1)$ auxiliary space.

---

## 3. Stability: Definition & Critical Multi-Key Significance

A sorting algorithm is **stable** if elements with equal comparison keys appear in the sorted output in the exact same relative order as in the original input.

**Formal Definition**: Let $A = \langle a_1, a_2, \dots, a_n \rangle$ be the input sequence with key function $\text{key}(a_i)$. An algorithm is stable if:
$$
\forall i < j, \quad \text{key}(a_i) = \text{key}(a_j) \implies \pi(i) < \pi(j),
$$
where $\pi(k)$ denotes the output index of element $a_k$.

### 3.1 Why Stability Matters: Multi-Pass Lexicographical Sorting

Suppose a database of students must be sorted primarily by `Grade` (ascending) and secondarily by `Age` (youngest to oldest).
- If the algorithm is **stable**, one simply sorts first by `Age`, and then sorts by `Grade`.
- The second stable sort will order by `Grade`, but for any two students with identical grades, their relative order from the `Age` sort is preserved!
- If the second sort were unstable (such as Heapsort or Quicksort), the age ordering would be scrambled arbitrarily.

<details>
<summary><strong>Self-Assessment Checkpoint 3.1: Stabilizing Any Unstable Sort</strong></summary>

**Question**: Can an unstable sorting algorithm (e.g. Heapsort) be transformed into a stable sort? What is the cost?

**Answer**: Yes! Augment every element $A[i]$ with its original index: $A'[i] = (A[i], i)$. When comparing two composite pairs $(x, i)$ and $(y, j)$, define $(x, i) < (y, j) \iff x < y \lor (x = y \land i < j)$. Since all original indices are distinct, no two composite keys are equal, making the sort trivially stable. The cost is an additional $\Theta(n)$ auxiliary space to store indices.
</details>

---

## 4. Non-Comparative Sorting Algorithms

By breaking the comparison model and making structural assumptions about the key distribution, algorithms can circumvent the $\Omega(n \log n)$ lower bound and sort in **linear time** $O(n)$.

```mermaid
flowchart TD
    subgraph NonComparative["Linear-Time Non-Comparative Sorts"]
        CS["Counting Sort\nBounded integer keys [0, K-1]\nTime: O(n + K)\nStable"]
        RS["Radix Sort (LSD)\nd-digit strings or integers\nTime: O(d * (n + b))\nStable"]
        BS["Bucket Sort\nUniform continuous in [0, 1)\nExpected Time: O(n)\nWorst Case: O(n^2)"]
    end
```

### 4.1 Counting Sort (Harold H. Seward, 1954)

Assumes input elements have integer keys in range $[0, K-1]$. Pioneered by **Harold H. Seward (1954)** in his MIT master's thesis, Counting Sort computes exact record positions in $O(n + K)$ time without comparisons.

**Algorithm Steps**:
1. Compute histogram of key frequencies: $C[k] = |\{x \in A : \text{key}(x) = k\}|$ in $O(n)$ time.
2. Compute cumulative prefix sums: $C[k] = C[k] + C[k-1]$. Now $C[k]$ indicates the 1-based index in the output where the last element with key $k$ should be placed.
3. Iterate through $A$ **backwards** from $n-1$ down to $0$, placing $A[i]$ at index $C[\text{key}(A[i])] - 1$, and decrementing $C[\text{key}(A[i])]$.

**Complexity**:
- **Time**: $\Theta(n + K)$.
- **Space**: $\Theta(n + K)$ for output array and count table.
- **Stability**: Backwards iteration guarantees that earlier elements appear earlier in output slots.

### 4.2 Radix Sort (Least Significant Digit - LSD)

Rooted in the mechanical tabulating machines of **Herman Hollerith (1887)** and formalized for electronic computation by **Harold H. Seward (1954)**, Radix Sort sorts numbers or strings with $d$ digits/characters in base $b$ by executing $d$ sequential passes of a **stable** sorting routine (typically Counting Sort), progressing from the least significant digit (LSD) to the most significant digit (MSD).

**Theorem (LSD Radix Sort Correctness)**:
After pass $k$ (sorting by digit $k$), the array is correctly sorted with respect to the $k$ least significant digits.

*Proof (by induction on digit $k$)*:
- *Base case ($k=1$)*: After the first pass, elements are sorted by their least significant digit.
- *Inductive step*: Assume array is sorted by digits $1 \dots k-1$. Pass $k$ sorts by digit $k$ using a **stable** sort.
  - If two elements have different digit $k$, the pass puts the smaller one first.
  - If two elements have identical digit $k$, stability preserves their relative order from the previous pass, which by the induction hypothesis was correctly sorted by digits $1 \dots k-1$.
  - Therefore, after pass $k$, the array is sorted by digits $1 \dots k$. $\blacksquare$

- **Complexity**: $O(d \cdot (n + b))$ time, where $d = \lceil \log_b(\max A) \rceil$.
- If $d = O(1)$ and $b = O(n)$, Radix Sort runs in strictly $O(n)$ linear time.

### 4.3 Bucket Sort (E.J. Isaac & R.C. Singleton, 1956)

Described by **E. J. Isaac and R. C. Singleton (1956)**, Bucket Sort assumes input elements $A[0 \dots n-1]$ are independent random variables drawn from a **uniform continuous distribution** over the half-open interval $[0, 1)$.

**Algorithm**:
1. Partition $[0, 1)$ into $n$ equal-sized buckets $B[0 \dots n-1]$, where bucket $i$ covers $[\frac{i}{n}, \frac{i+1}{n})$.
2. Insert each $A[j]$ into bucket $B[\lfloor n \cdot A[j] \rfloor]$.
3. Sort each individual bucket using Insertion Sort.
4. Concatenate buckets in order.

**Mathematical Proof of Expected Linear Time**:
Let $n_i$ be the random variable representing the number of elements falling into bucket $B[i]$.
The running time is $T(n) = \Theta(n) + \sum_{i=0}^{n-1} O(n_i^2)$.
Since each element falls into bucket $B[i]$ with probability $p = 1/n$, $n_i \sim \text{Binomial}(n, 1/n)$.
$$
\mathbb{E}[n_i] = n \cdot \frac{1}{n} = 1, \quad \text{Var}(n_i) = n \cdot \frac{1}{n} \left(1 - \frac{1}{n}\right) = 1 - \frac{1}{n}.
$$
Using the identity $\mathbb{E}[n_i^2] = \text{Var}(n_i) + (\mathbb{E}[n_i])^2$:
$$
\mathbb{E}[n_i^2] = \left(1 - \frac{1}{n}\right) + 1^2 = 2 - \frac{1}{n} < 2.
$$
Taking expectations:
$$
\mathbb{E}[T(n)] = \Theta(n) + \sum_{i=0}^{n-1} O(\mathbb{E}[n_i^2]) = \Theta(n) + n \cdot O(1) = \Theta(n). \quad \blacksquare
$$

---

## 5. Selection Paradigms: Quickselect vs. Streaming Top-$K$

Finding the $k$-th smallest (or top-$k$ largest) elements without sorting the entire array is a core algorithmic primitive.

### 5.1 Quickselect (C.A.R. Hoare, 1961)
- Invented by **C.A.R. Hoare (1961)** alongside Quicksort, Quickselect partitions around a random pivot, recursing **only into the partition containing the target rank $k$**.
- **Recurrence**: $T(n) = T(n/2) + \Theta(n) \implies \Theta(n)$ expected time.
- **Worst-case**: $O(n^2)$ if degenerate pivots are chosen (can be made $O(n)$ guaranteed using the Median-of-Medians algorithm).

### 5.2 Streaming Top-$K$ with Min-Heap
When input arrives as an unbounded data stream of size $n$, offline Quickselect is inapplicable because storing the stream requires $\Theta(n)$ memory.
- Maintain a **min-heap** containing at most $k$ elements.
- For each incoming element $x$:
  - If heap size $< k$: push $x$ ($O(\log k)$).
  - If heap size $== k$: compare $x$ with heap top (the current $k$-th largest element). If $x > \text{top}$, replace top with $x$ ($O(\log k)$).
- **Time**: $O(n \log k)$.
- **Space**: Strictly $O(k)$ memory, independent of stream length $n$.

---

## 6. Comprehensive Summary Table

| Algorithm | Model | Average Time | Worst Time | Space | Stable? | Key Characteristic |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Binary Search** | Predicate | $O(\log n)$ | $O(\log n)$ | $O(1)$ | N/A | Monotone search space bisection |
| **Insertion Sort** | Comparison | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | **Yes** | $O(n + I)$ adaptive to inversions |
| **Merge Sort** | Comparison | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n)$ | **Yes** | Guaranteed $O(n \log n)$ divide-and-conquer |
| **Quicksort** | Comparison | $\Theta(n \log n)$ | $\Theta(n^2)$ | $O(\log n)$ | No | Cache-friendly in-place partitioning |
| **Heapsort** | Comparison | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $O(1)$ | No | Guaranteed in-place via max-heap |
| **Counting Sort** | Non-comp | $\Theta(n + K)$ | $\Theta(n + K)$ | $\Theta(n + K)$ | **Yes** | Cumulative frequency histogram |
| **Radix Sort (LSD)**| Non-comp | $\Theta(d(n + b))$ | $\Theta(d(n + b))$ | $\Theta(n + b)$ | **Yes** | Sequential stable digit sorting |
| **Bucket Sort** | Non-comp | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n)$ | **Yes** | Assumes uniform continuous $[0, 1)$ |
| **Streaming Top-K**| Selection | $O(n \log k)$ | $O(n \log k)$ | $O(k)$ | N/A | $O(k)$ working memory min-heap filter |
