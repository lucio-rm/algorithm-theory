# Exercises: Elementary Algorithms & Sorting (`problems.md`)

**Module**: `00.4` — Stage 00: Prerequisites and Foundations  
**Companion Solutions**: [`solutions.md`](solutions.md)  
**Difficulty Scale**: Internal 6-tier progression (`Level 0` through `Level 5`). Work out each problem in a physical notebook before expanding any `<details>` hint.

---

<a id="problem-1"></a>
### Problem 1: The Magic Index Problem
- **Difficulty**: `Level 0`
- **Learning Objectives**: Formulate binary search invariants over monotone integer differences.
- **Prerequisites**: Section 1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
An array $A[0 \dots n-1]$ of integers is called **magic** if there exists an index $i$ ($0 \le i < n$) such that $A[i] = i$.
Assuming $A$ is **strictly increasing** ($A[0] < A[1] < \dots < A[n-1]$):
1. Design an algorithm `find_magic_index(A)` that returns a magic index if one exists, or $-1$ otherwise, in $O(\log n)$ worst-case time.
2. Prove that the function $g(i) = A[i] - i$ is monotonically non-decreasing.
3. If $A$ contains duplicate elements (non-strictly increasing), can $O(\log n)$ time still be guaranteed in the worst case? Justify.

<details>
<summary><strong>Hint 1</strong></summary>
Consider the difference $g(i) = A[i] - i$. If $A[i] > i$, then $g(i) > 0$. Since elements are distinct integers, $A[i+1] \ge A[i] + 1$, so $g(i+1) \ge g(i)$.
</details>

---

<a id="problem-2"></a>
### Problem 2: First Zero in a Monotone Binary Array
- **Difficulty**: `Level 1`
- **Learning Objectives**: Apply binary search on monotone bit strings and formulate recurrence relations.
- **Prerequisites**: Section 1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
An array $A$ of size $n$ consists of a prefix of $1$s followed by a suffix of $0$s (e.g. $[1, 1, 1, 1, 0, 0, 0]$).
1. Implement an algorithm `first_zero_index(A)` that returns the 0-based index of the first $0$ in $A$. If $A$ contains only $1$s, return $-1$. The algorithm must run in $O(\log n)$ worst-case time.
2. State the divide-and-conquer recurrence for the number of array inspections $T(n)$, and formally prove that $T(n) = \Theta(\log n)$ using the Master Theorem.

<details>
<summary><strong>Hint 1</strong></summary>
Define predicate $P(i) = (A[i] == 0)$. This predicate is monotone non-decreasing: False for $i < x^*$, True for $i \ge x^*$.
</details>

---

<a id="problem-3"></a>
### Problem 3: Integer Square Root via Bisection
- **Difficulty**: `Level 2`
- **Learning Objectives**: Search the solution space using binary search on monotone numerical predicates.
- **Prerequisites**: Section 1.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Given a non-negative integer $n \ge 0$, we wish to compute the integer square root $\lfloor \sqrt{n} \rfloor$ (the greatest integer $k$ such that $k^2 \le n$).
1. Design an algorithm `integer_sqrt(n)` running in $O(\log n)$ time without calling any floating-point arithmetic functions (e.g. `math.sqrt`).
2. Clearly specify the search interval $[L, R]$, the predicate evaluated at each step, and the invariant that guarantees exact termination without rounding error.

<details>
<summary><strong>Hint 1</strong></summary>
The search space is $[0, n]$. The predicate $k^2 \le n$ is monotonically non-increasing (True, True, ..., False). Find the last True!
</details>

---

<a id="problem-4"></a>
### Problem 4: Element Out of Place in Almost-Sorted Array
- **Difficulty**: `Level 2`
- **Learning Objectives**: Exploit localized invariants in divide-and-conquer binary search.
- **Prerequisites**: Section 1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
An array of distinct integers of size $n$ is almost sorted: all elements appear in strictly increasing order except for a single element $x$ that was inserted into an arbitrary position (or displaced).
1. Implement an algorithm `find_misplaced_element(A)` that locates and returns the value of the misplaced element in $O(\log n)$ time.
2. Justify why the divide-and-conquer strategy maintains correctness.

<details>
<summary><strong>Hint 1</strong></summary>
Compare $A[mid]$ with $A[0]$ and $A[n-1]$, or check whether the left half $[0 \dots mid]$ or right half $[mid \dots n-1]$ is completely sorted.
</details>

---

<a id="problem-5"></a>
### Problem 5: Linear-Time Sorting of Calendar Dates
- **Difficulty**: `Level 2`
- **Learning Objectives**: Apply Radix Sort / Counting Sort to structured compound keys.
- **Prerequisites**: Section 4.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
You are given an array of $n$ string dates formatted as `YYYYMMDD` (for example, `"20240315"` represents March 15, 2024), where years span between 1900 and 2099.
1. Design an algorithm `sort_dates(dates)` that sorts the array in ascending chronological order in strictly $O(n)$ linear time.
2. Explain why the order of sorting fields (Days, Months, Years) matters, and state the stability requirement of the underlying sub-routine.

<details>
<summary><strong>Hint 1</strong></summary>
Dates have 3 hierarchical components: Day (1-31), Month (1-12), Year (1900-2099). Using LSD Radix Sort, sort first by Day, then by Month, then by Year using a stable sort.
</details>

---

<a id="problem-6"></a>
### Problem 6: Unimodal Array Peak Location
- **Difficulty**: `Level 2`
- **Learning Objectives**: Prove gradient-based divide-and-conquer bisection.
- **Prerequisites**: Section 1.3 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
An array $A[0 \dots n-1]$ ($n \ge 3$) has unimodal shape: it strictly increases up to an unknown peak index $p$ ($0 < p < n-1$), and strictly decreases thereafter.
1. Implement a divide-and-conquer function `find_unimodal_peak(A)` that returns the peak index $p$ in $O(\log n)$ time.
2. Formulate the recurrence relation and prove $T(n) = O(\log n)$ via the Master Theorem.

<details>
<summary><strong>Hint 1</strong></summary>
Inspect $A[mid]$ and $A[mid + 1]$. If $A[mid] < A[mid+1]$, the peak must lie strictly to the right ($mid + 1 \dots right$).
</details>

---

<a id="problem-7"></a>
### Problem 7: Scientific Notation Numbers Sorting
- **Difficulty**: `Level 2`
- **Learning Objectives**: Decompose composite numerical representations and apply Radix Sort.
- **Prerequisites**: Section 4.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
You are given an array of 3-digit integers `abc` representing numbers in scientific notation of the form $a.b \times 10^c$, where $a \in [1, 9]$, $b \in [0, 9]$, and $c \in [0, 9]$.
For example, `123` represents $1.2 \times 10^3 = 1200$.
1. Design a linear-time $O(n)$ algorithm to sort an array of such numbers according to their actual numerical value.
2. Trace the algorithm on the sample input: `[122, 369, 332, 180, 486, 349, 326, 101]`.

<details>
<summary><strong>Hint 1</strong></summary>
Compare two scientific numbers: $a_1.b_1 \times 10^{c_1}$ vs $a_2.b_2 \times 10^{c_2}$. The exponent $c$ dominates when $c_1 \ne c_2$. If $c_1 == c_2$, the mantissa $(10a + b)$ breaks ties.
</details>

---

<a id="problem-8"></a>
### Problem 8: Categorizing Movies by Genre with Few Classes
- **Difficulty**: `Level 4`
- **Learning Objectives**: Apply Counting Sort / Dutch National Flag partitioning when the alphabet size $K \ll n$.
- **Prerequisites**: Section 4.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
We need to sort an array of $n$ movie objects by their genre. The exact set of genres is unknown in advance, but it is guaranteed that the total number of distinct genres $k$ is very small compared to $n$ ($k \le 10$, while $n \ge 10^6$).
1. Design an algorithm that sorts the movies by genre in strictly $O(n)$ linear time.
2. Is your algorithm stable? Why is stability desirable in this context?

<details>
<summary><strong>Hint 1</strong></summary>
Make a first pass over the array to collect all distinct genres and assign each an integer ID $0 \dots k-1$. Then apply Counting Sort.
</details>

---

<a id="problem-9"></a>
### Problem 9: Majority Element via Divide and Conquer
- **Difficulty**: `Level 4`
- **Learning Objectives**: Design a divide-and-conquer recurrence and verify candidates without hash tables.
- **Prerequisites**: Section 2.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
An element in an array $A$ of size $n$ is a **majority element** if it appears strictly more than $\lfloor n / 2 \rfloor$ times.
1. Design a divide-and-conquer algorithm `majority_element_dc(A)` running in $O(n \log n)$ time and $O(1)$ auxiliary space (beyond the $O(\log n)$ recursion stack) that finds the majority element if one exists, or returns `None`.
2. Write the recurrence relation $T(n)$ for your algorithm and solve it.
3. *Bonus*: Explain how the Boyer-Moore Voting Algorithm improves this to $O(n)$ time and $O(1)$ space.

<details>
<summary><strong>Hint 1</strong></summary>
Divide $A$ into halves $A_L$ and $A_R$. If a majority element exists in $A$, it must be a majority element in at least one of the halves $A_L$ or $A_R$.
</details>

---

<a id="problem-10"></a>
### Problem 10: Optimizing Divide-and-Conquer Recurrences
- **Difficulty**: `Level 4`
- **Learning Objectives**: Manipulate Master Theorem parameters to beat benchmark asymptotic complexities.
- **Prerequisites**: Section 6 of Module 00.1 and Section 2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Standard matrix multiplication takes $O(n^3)$. Strassen's algorithm uses Divide and Conquer with recurrence $T(n) = 7 T(n/2) + \Theta(n^2)$, achieving $O(n^{\log_2 7}) \approx O(n^{2.807})$.
A theoretical computer scientist proposes a new algorithm that divides the problem into $A$ subproblems of size $n/4$, with the recombination (combining) step taking $\Theta(n^2)$ time:
$$
T(n) = A \cdot T(n/4) + \Theta(n^2).
$$
What is the maximum integer value of $A$ such that the asymptotic running time of this new algorithm is strictly smaller than Strassen's algorithm? Justify using the Master Theorem.

<details>
<summary><strong>Hint 1</strong></summary>
The critical exponent is $\log_4 A$. For the complexity to be $O(n^{\log_4 A})$ and strictly beat $n^{\log_2 7}$, we need $\log_4 A < \log_2 7$. Note that $\log_4 A = \frac{1}{2} \log_2 A$.
</details>

---

<a id="problem-11"></a>
### Problem 11: Constant-Time Interval Frequency Queries
- **Difficulty**: `Level 4`
- **Learning Objectives**: Combine Counting Sort histograms with prefix sums for $O(1)$ range queries.
- **Prerequisites**: Section 4.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Given an array $A$ of $n$ integers with all values in the bounded range $[0, K]$:
1. Design an algorithm that preprocesses $A$ in $O(n + K)$ time and $O(K)$ extra space, returning a data structure that answers range queries of the form:
   $$
   \text{Query}(a, b) = |\{i \in [0 \dots n-1] : a \le A[i] \le b\}|
   $$
   in strictly $O(1)$ worst-case time for any interval $[a, b]$.
2. Provide the implementation and prove correctness.

<details>
<summary><strong>Hint 1</strong></summary>
The cumulative count array $C$ from Counting Sort satisfies $C[x] = |\{i : A[i] \le x\}|$. How can you express the count in $[a, b]$ using $C$?
</details>

---

<a id="problem-12"></a>
### Problem 12: The Nuts and Bolts Matching Problem
- **Difficulty**: `Level 4`
- **Learning Objectives**: Adapt Quicksort partitioning to bipartite comparison models.
- **Prerequisites**: Section 2.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
You are given a collection of $n$ distinct nuts and $n$ distinct bolts. Each nut matches exactly one unique bolt.
However:
- You cannot compare a nut with another nut.
- You cannot compare a bolt with another bolt.
- You can only compare a nut with a bolt, which tells you whether the nut is smaller than, larger than, or matches the bolt.
Design an algorithm `match_nuts_and_bolts(nuts, bolts)` that pairs every nut with its matching bolt in $O(n \log n)$ expected time.

<details>
<summary><strong>Hint 1</strong></summary>
Pick a random bolt $B$ as a pivot. Partition all nuts into three sets: smaller than $B$, matching $B$, and larger than $B$. Now use the matching nut $N$ as a pivot to partition all bolts!
</details>

---

<a id="problem-13"></a>
### Problem 13: Sorting $n$ Presorted Elements with $f(n)$ Unsorted Appended
- **Difficulty**: `Level 5`
- **Learning Objectives**: Choose adaptive sorting strategies based on perturbation functions.
- **Prerequisites**: Section 2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
An array of size $N = n + f(n)$ consists of $n$ already-sorted elements followed by $f(n)$ arbitrary unsorted elements.
Determine the most asymptotically efficient algorithm to sort the entire array, and state its exact running time for each of the following cases:
1. $f(n) = O(1)$
2. $f(n) = O(\log n)$
3. $f(n) = O(\sqrt{n})$

<details>
<summary><strong>Hint 1</strong></summary>
Compare two strategies:
Strategy A: Sort the $f(n)$ elements using an $O(f(n) \log f(n))$ sort, then merge the two sorted segments in $O(n + f(n))$ time.
Strategy B: Insert each of the $f(n)$ elements into the sorted array one-by-one using binary search and shifting.
</details>

---

<a id="problem-14"></a>
### Problem 14: In-Place Interleaving Array Permutation
- **Difficulty**: `Level 5`
- **Learning Objectives**: Develop in-place divide-and-conquer array block permutations without auxiliary memory.
- **Prerequisites**: Section 2.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
You are given an array of size $2n$ of the form:
$$
A = [C_1, C_2, \dots, C_n, D_1, D_2, \dots, D_n]
$$
where $n = 2^k$ is a power of 2.
Design a Divide-and-Conquer algorithm `interleave_in_place(A)` that transforms $A$ into:
$$
A' = [C_1, D_1, C_2, D_2, \dots, C_n, D_n]
$$
using strictly $O(1)$ auxiliary memory (in-place) in $O(n \log n)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
Divide the left half into $C_{\text{left}}, C_{\text{right}}$ and the right half into $D_{\text{left}}, D_{\text{right}}$, each of size $n/2$. Swap block $C_{\text{right}}$ with block $D_{\text{left}}$ using cyclic block rotation. Then recurse on both halves!
</details>

---

<a id="problem-15"></a>
### Problem 15: Optimal Group Testing & Information Lower Bound
- **Difficulty**: `Level 5`
- **Learning Objectives**: Apply decision tree information theory to combinatorial group testing.
- **Prerequisites**: Section 2.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
During an epidemic, a lab must test $n$ patient blood samples to identify the single infected individual. The lab can pool arbitrary subsets of samples: a pooled test returns $\text{Positive}$ if at least one sample in the pool is infected, and $\text{Negative}$ otherwise.
1. Prove that any group testing strategy requires at least $\lceil \log_2 n \rceil$ tests in the worst case to identify the infected person.
2. Design an optimal testing protocol that identifies the infected sample using exactly $\lceil \log_2 n \rceil$ pooled tests.
3. If each test takes 24 hours to process, can all tests be run **in parallel** (non-adaptively) in a single day? Explain how binary matrix representation enables non-adaptive pooling in $\lceil \log_2 n \rceil$ tests.

<details>
<summary><strong>Hint 1</strong></summary>
There are $n$ possible outcomes (patient $1$, patient $2$, ..., patient $n$). Each binary test provides at most 1 bit of information. For parallel testing, represent patient indices in binary!
</details>
