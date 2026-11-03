# Divide and Conquer — Exercise Set (`problems.md`)

**Module**: `01.01` — Divide and Conquer  
**Scale**: Exact 15-problem pedagogical distribution (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem in your physical notebook before expanding any `<details>` hint or consulting [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (Exactly 1)

### Exercise 1: Manual Trace of Inversion Counting and Master Theorem Recurrence Classification
- **Difficulty**: `Level 0`
- **Learning Objectives**: Execute the recursion tree for Merge-and-Count Inversions and classify recurrences using the Master Theorem cases.
- **Prerequisites**: [`theory/fundamentals.md` §2.2, §3, §8.1](../theory/fundamentals.md)
- **Statement**:
  1. Consider array $A = [6, 2, 8, 1, 5, 3, 7, 4]$. Draw the complete binary recursion tree of `count_inversions(A)`. For every internal node, list the sorted left subarray $L$, sorted right subarray $R$, the split inversions $\text{inv}_{\text{split}}$ contributed at each step, and the total inversions returned.
  2. For each recurrence below, state whether the Master Theorem applies. If so, determine $a, b, \log_b a$, the case, and the tight asymptotic bound $\Theta(\cdot)$. If not, explain why:
     - $T_1(n) = 9 T_1(n/3) + n^2$
     - $T_2(n) = 8 T_2(n/2) + n^2 \log^3 n$
     - $T_3(n) = 3 T_3(n/4) + n \log n$
     - $T_4(n) = 2 T_4(n/2) + \frac{n}{\log n}$

<details>
<summary><strong>Hint 1</strong></summary>
When merging $L = [1, 2, 6, 8]$ and $R = [3, 4, 5, 7]$, whenever $R[j] < L[i]$, add $|L| - i$ split inversions.
For $T_4(n)$, the ratio $f(n) / n^{\log_b a} = 1 / \log n$ is sub-polynomial, so Case 1 does not apply.
</details>

---

## Level 1 — Standard Baseline Implementation (Exactly 1)

### Exercise 2: Binary Search Invariants and Unimodal Array Peak Finding
- **Difficulty**: `Level 1`
- **Learning Objectives**: Implement standard logarithmic prune-and-search with strict loop invariants.
- **Prerequisites**: [`theory/fundamentals.md` §2.1, §8](../theory/fundamentals.md)
- **Statement**:
  An array $A[0 \dots n-1]$ of distinct integers is **unimodal** if there exists an index $p$ such that $A[0] < A[1] < \dots < A[p]$ and $A[p] > A[p+1] > \dots > A[n-1]$.
  1. Formulate a divide-and-conquer algorithm to find the peak index $p$ in $O(\log n)$ comparisons.
  2. Write down the loop/recursion invariant and prove that the search window strictly contracts while guaranteeing $p \in [\text{low}, \text{high}]$.
  3. Provide a pure Python implementation using standard comparison primitives.

<details>
<summary><strong>Hint 1</strong></summary>
Compare $A[mid]$ with $A[mid + 1]$. If $A[mid] < A[mid+1]$, the peak must lie strictly to the right ($mid + 1 \dots high$). Otherwise, it lies at or to the left of $mid$.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (Exactly 5)

### Exercise 3: Maximum Contiguous Subarray Sum ($O(n \log n)$ vs. Strengthened $O(n)$)
- **Difficulty**: `Level 2`
- **Learning Objectives**: Formulate standard D&C and strengthen recursive subproblem return values to achieve linear time without DP.
- **Prerequisites**: [`theory/fundamentals.md` §2.1, §8](../theory/fundamentals.md)
- **Statement**:
  Given an array $A[0 \dots n-1]$ with both positive and negative values:
  1. Design a classic divide-and-conquer algorithm running in $T(n) = 2T(n/2) + O(n) = O(n \log n)$ by finding the maximum crossing subarray.
  2. Strengthen the recursive contract: return a 4-tuple $(\text{total\_sum}, \text{max\_prefix}, \text{max\_suffix}, \text{max\_subarray})$. Show that combining two subproblems now takes $O(1)$ time, yielding $T(n) = 2T(n/2) + O(1) = O(n)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
For the $O(1)$ merge: $\text{max\_sub} = \max(\text{left.max\_sub}, \text{right.max\_sub}, \text{left.max\_suf} + \text{right.max\_pref})$.
</details>

---

### Exercise 4: Relative Inversions Between Two Arbitrary Permutations
- **Difficulty**: `Level 2`
- **Learning Objectives**: Reduce non-standard comparison metrics to standard inversion counting via coordinate transformations.
- **Prerequisites**: [`theory/fundamentals.md` §8.1](../theory/fundamentals.md)
- **Statement**:
  Let $P$ and $Q$ be two arbitrary permutations of $\{1, 2, \dots, n\}$. A pair $(u, v)$ is a *relative inversion* if $u$ appears before $v$ in $P$, but $v$ appears before $u$ in $Q$ (Kendall tau distance).
  1. Show how to compute the relative inversions in $O(n \log n)$ time by re-indexing elements through an inverse permutation map.
  2. Prove that the reduction preserves pairwise ordering equivalence.

<details>
<summary><strong>Hint 1</strong></summary>
Construct array $pos$ where $pos[P[i]] = i$. Create transformed array $B[j] = pos[Q[j]]$. The number of standard inversions in $B$ equals the Kendall tau distance between $P$ and $Q$.
</details>

---

### Exercise 5: Fast Exponentiation of Affine Transformations and Graph Walks
- **Difficulty**: `Level 2`
- **Learning Objectives**: Apply logarithmic divide-and-conquer exponentiation to non-commutative algebraic structures.
- **Prerequisites**: [`theory/fundamentals.md` §8.3](../theory/fundamentals.md)
- **Statement**:
  1. Given an affine recurrence $x_{k} = a x_{k-1} + b \pmod M$, represent the transition as a $2 \times 2$ matrix. Show how to compute $x_k$ in $O(\log k)$ arithmetic operations.
  2. Given adjacency matrix $A$ of graph $G$, explain how binary exponentiation computes the number of walks of length $k$ between all pairs in $O(n^3 \log k)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
$\begin{bmatrix} x_k \\ 1 \end{bmatrix} = \begin{bmatrix} a & b \\ 0 & 1 \end{bmatrix} \begin{bmatrix} x_{k-1} \\ 1 \end{bmatrix}$. Exponentiate the $2 \times 2$ matrix in $O(\log k)$ steps.
</details>

---

### Exercise 6: Majority Element via Pure Divide and Conquer
- **Difficulty**: `Level 2`
- **Learning Objectives**: Design and analyze a divide-and-conquer search without auxiliary hash tables or sorting.
- **Prerequisites**: [`theory/fundamentals.md` §2.1](../theory/fundamentals.md)
- **Statement**:
  An element is a majority element in array $A$ if it occurs strictly more than $n/2$ times.
  1. Prove that if $A$ has a majority element $m$, then $m$ must be the majority element of at least one of the two halves: $A[0 \dots n/2 - 1]$ or $A[n/2 \dots n-1]$.
  2. Formulate a divide-and-conquer algorithm using this property. Write its recurrence and prove that it runs in $O(n \log n)$ time.
  3. Extend the logic to find an element occurring $> n/3$ times.

<details>
<summary><strong>Hint 1</strong></summary>
Recurrence: $T(n) = 2T(n/2) + 2n$ (checking whether the candidate from either half has $> n/2$ occurrences takes linear time). By Master Theorem, $T(n) = O(n \log n)$.
</details>

---

### Exercise 7: $k$-th Smallest Element in Two Sorted Arrays in $O(\log k)$ Time
- **Difficulty**: `Level 2`
- **Learning Objectives**: Formulate prune-and-search over two sorted inputs by comparing median elements.
- **Prerequisites**: [`theory/fundamentals.md` §2.1, §8.4](../theory/fundamentals.md)
- **Statement**:
  Given two sorted arrays $A$ of size $m$ and $B$ of size $n$, find the $k$-th smallest element in their combined union in $O(\log k)$ time.
  1. Describe the elimination criterion: compare $A[\lfloor k/2 \rfloor - 1]$ with $B[\lfloor k/2 \rfloor - 1]$.
  2. Prove that if $A[\lfloor k/2 \rfloor - 1] < B[\lfloor k/2 \rfloor - 1]$, the first $\lfloor k/2 \rfloor$ elements of $A$ cannot contain the $k$-th smallest element and can be safely discarded.
  3. State the recurrence and prove the $O(\log k)$ bound.

<details>
<summary><strong>Hint 1</strong></summary>
At most $k/2 - 1$ elements in $A$ and at most $k/2 - 1$ elements in $B$ are smaller than $A[k/2 - 1]$, so $A[k/2 - 1]$ can have at most $k - 2$ elements before it in the merged array.
</details>

---

## Level 4 — Rigorous Mathematical Proofs & Adversary Arguments (Exactly 5)

### Exercise 8: 2D Grid Local Peak Finding in Optimal $O(n)$ Time
- **Difficulty**: `Level 4`
- **Learning Objectives**: Prove the correctness of the window-frame cross divide-and-conquer algorithm and avoid the column-only binary search pitfall.
- **Prerequisites**: [`theory/fundamentals.md` §10](../theory/fundamentals.md)
- **Statement**:
  In an $n \times n$ matrix $M$, entry $(i, j)$ is a local peak if it is greater than or equal to all its 4 orthogonal neighbors.
  1. Show why alternating binary search between rows and columns naively fails without tracking boundary maxima.
  2. Describe the central cross algorithm: find the global maximum of the middle row and middle column in $O(n)$ time. If it is a local peak, stop; otherwise, step to its larger neighbor and recurse on that $n/2 \times n/2$ quadrant.
  3. Prove by induction that the quadrant contains a local peak of the entire matrix $M$, and solve $T(n) = T(n/2) + O(n) = O(n)$.

<details>
<summary><strong>Hint 1</strong></summary>
Let $(r, c)$ be the maximum on the cross. If $(r, c)$ is not a peak, its neighbor $(r', c')$ in quadrant $Q$ is strictly greater than $(r, c)$, and hence strictly greater than all boundary points of $Q$.
</details>

---

### Exercise 9: Skyline Reconstruction & 3D Closest Pair
- **Difficulty**: `Level 4`
- **Learning Objectives**: Extend divide-and-conquer geometry from 2D to 3D and analyze slab packing bounds.
- **Prerequisites**: [`theory/fundamentals.md` §8.2, §10.1](../theory/fundamentals.md)
- **Statement**:
  1. Formulate an $O(n \log n)$ divide-and-conquer algorithm to compute the Skyline of $n$ buildings represented by $(L_i, H_i, R_i)$ by merging two skylines in linear time.
  2. In the 3D Closest Pair problem, after finding minimum distance $\delta = \min(\delta_L, \delta_R)$, points are considered within a slab of thickness $2\delta$ around the dividing plane $x = x_{\text{mid}}$.
  Prove using a 3D box-packing argument that each point in the slab needs to be compared with at most a constant $C$ points in $y$-sorted order. Determine $C$.

<details>
<summary><strong>Hint 1</strong></summary>
Divide a $\delta \times 2\delta \times 2\delta$ box into cubes of side $\delta / 2$. By the pigeonhole principle, each small cube contains at most 1 point.
</details>

---

### Exercise 10: Akra–Bazzi Analysis and BFPRT Group-Size Sensitivity
- **Difficulty**: `Level 4`
- **Learning Objectives**: Apply the Akra–Bazzi theorem and prove why group size $g=5$ succeeds while $g=3$ fails in linear-time selection.
- **Prerequisites**: [`theory/fundamentals.md` §2.3, §8.4, §10.2](../theory/fundamentals.md)
- **Statement**:
  In the Blum–Floyd–Pratt–Rivest–Tarjan selection algorithm, the input of size $n$ is divided into groups of size $g$:
  1. For general odd group size $g$, prove that the recurrence is $T(n) \le T(\lceil n/g \rceil) + T(n - \frac{g+1}{2g}n) + O(n)$.
  2. Prove that for $g = 3$, $T(n) \le T(n/3) + T(2n/3) + O(n)$, and show using Akra–Bazzi that $T(n) = \Theta(n \log n)$.
  3. Prove that for any odd $g \ge 5$, $1/g + (1 - \frac{g+1}{2g}) < 1$, guaranteeing worst-case $\Theta(n)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
For $g=3$: characteristic equation $(1/3)^p + (2/3)^p = 1 \implies p = 1$. The Akra-Bazzi integral $\int_1^n u^{-2} \cdot u \, du = \ln n$, yielding $\Theta(n \log n)$.
For $g=5$: $1/5 + 7/10 = 9/10 < 1 \implies p < 1$, yielding $\Theta(n)$.
</details>

---

### Exercise 11: Strassen's Bilinear Invariants and Non-Commutativity Proof
- **Difficulty**: `Level 4`
- **Learning Objectives**: Prove why Strassen's 7 multiplications work over arbitrary non-commutative rings.
- **Prerequisites**: [`theory/fundamentals.md` §8.3](../theory/fundamentals.md)
- **Statement**:
  Let $A, B$ be $2 \times 2$ block matrices with elements from an arbitrary non-commutative ring $R$.
  1. Write out the 7 products $M_1, \dots, M_7$ in Strassen's algorithm.
  2. Algebraically expand the reconstruction of $C_{12} = M_3 + M_5$ and $C_{21} = M_2 + M_4$ without assuming $X Y = Y X$.
  3. Prove that if scalar multiplication were commutative and could be reduced to 6 products, the exponent of matrix multiplication would become $\omega < 2.585$.

<details>
<summary><strong>Hint 1</strong></summary>
$M_3 = A_{11}(B_{12} - B_{22})$ and $M_5 = (A_{11} + A_{12}) B_{22}$.
Sum: $A_{11} B_{12} - A_{11} B_{22} + A_{11} B_{22} + A_{12} B_{22} = A_{11} B_{12} + A_{12} B_{22} = C_{12}$.
No terms swapped order!
</details>

---

### Exercise 12: Decision-Tree $\Omega(n \log n)$ Bound for Inversions and $\Omega(n)$ Adversary for 2D Peak Finding
- **Difficulty**: `Level 4`
- **Learning Objectives**: Formulate information-theoretic and adversary lower bounds for divide-and-conquer problems.
- **Prerequisites**: [`theory/fundamentals.md` §10](../theory/fundamentals.md)
- **Statement**:
  1. Prove that any comparison-based algorithm that determines whether an array has zero inversions (i.e. is sorted) requires $\Omega(n \log n)$ comparisons in the worst case using a decision-tree argument.
  2. Prove that any algorithm finding a local peak in an $n \times n$ grid requires $\Omega(n)$ matrix probes in the worst case by designing an active adversary strategy.

<details>
<summary><strong>Hint 1</strong></summary>
For (2), an adversary can conceal a high peak along a hidden diagonal or column unless the algorithm probes at least one element per row or column, requiring $\ge n$ probes.
</details>

---

## Level 5 — Research Frontier Challenge / State-of-the-Art (Exactly 3)

### Exercise 13: Fast Polynomial Convolution and Bounded-Universe 3SUM Counting via FFT
- **Difficulty**: `Level 5`
- **Learning Objectives**: Apply the Fast Fourier Transform to solve bounded 3SUM in sub-quadratic time.
- **Prerequisites**: [`theory/fundamentals.md` §8.5](../theory/fundamentals.md)
- **Statement**:
  In the 3SUM problem, we are given a set $S \subset [-U, U]$ of integers and wish to find if there exist $a, b, c \in S$ such that $a + b + c = 0$.
  1. Define the indicator polynomial $P(x) = \sum_{s \in S} x^{s + U}$.
  2. Explain how to compute the coefficient of $x^k$ in $P(x)^2$ in $O(U \log U)$ time using FFT.
  3. Describe how to count all valid 3SUM triples $(a, b, c)$ in $O(U \log U)$ time, shattering the general $\Omega(n^2)$ 3SUM conjecture when $U = O(n^{1.5})$.

<details>
<summary><strong>Hint 1</strong></summary>
The coefficient of $x^k$ in $P(x)^2$ counts the number of pairs $(a, b)$ such that $(a + U) + (b + U) = k \implies a + b = k - 2U$. Check if $-c = a + b$ by testing if the coefficient is positive for $k = 2U - c$.
</details>

---

### Exercise 14: Harvey–van der Hoeven $O(n \log n)$ Integer Multiplication & Schönhage–Strassen Frontier
- **Difficulty**: `Level 5`
- **Learning Objectives**: Understand the theoretical progression from Karatsuba to the asymptotically optimal integer multiplication algorithm.
- **Prerequisites**: [`theory/fundamentals.md` §8.3, §8.5](../theory/fundamentals.md)
- **Statement**:
  In 1971, Schönhage and Strassen conjectured that multiplying two $n$-bit integers can be performed in $O(n \log n)$ bit operations. In 2021, David Harvey and Joris van der Hoeven proved this conjecture.
  1. Trace the progression of bit-complexity bounds: Karatsuba $O(n^{1.585})$, Toom-3 $O(n^{1.465})$, Schönhage–Strassen $O(n \log n \log \log n)$, and Harvey–van der Hoeven $O(n \log n)$.
  2. Explain the fundamental obstacle in 1D FFT over finite fields: why does coefficient growth force working in Gaussian integer rings or modular rings that introduce recursive $\log \log n$ overhead?
  3. Outline Harvey and van der Hoeven's breakthrough: how multidimensional FFTs over $\mathbb{C}$ decouple error growth and eliminate the iterated logarithm.

<details>
<summary><strong>Hint 1</strong></summary>
In standard FFT, each butterfly step requires roots of unity of high order. By embedding the 1D integer product into a high-dimensional lattice $\mathbb{Z}^{d}$, the length along each dimension becomes small ($O(1)$), allowing exact fixed-point complex arithmetic.
</details>

---

### Exercise 15: The Asymmetric Matrix Multiplication Frontier ($\omega < 2.371339$)
- **Difficulty**: `Level 5`
- **Learning Objectives**: Analyze the theoretical tensor rank barrier for matrix multiplication and the laser method.
- **Prerequisites**: [`theory/fundamentals.md` §8.3](../theory/fundamentals.md)
- **Statement**:
  Let $\omega$ denote the infimum over all exponents such that two $n \times n$ matrices can be multiplied in $O(n^\omega)$ field operations.
  1. Prove that $\omega \ge 2$ is an inescapable lower bound.
  2. Describe the Coppersmith–Winograd laser method (1990) and how it uses the tensor product of small auxiliary bilinear algorithms.
  3. Summarize the 2024/2025 breakthrough by Alman, Duan, Williams, Xu, Xu, and Zhou establishing $\omega < 2.371339$, and explain why Strassen's original recursive divide-and-conquer remains the foundation of all tensor rank reductions.

<details>
<summary><strong>Hint 1</strong></summary>
Multiplying two $n \times n$ matrices reads $2n^2$ inputs and produces $n^2$ outputs, requiring $\Omega(n^2)$ operations. Strassen's reduction showed that bounding the tensor rank of $\langle n, n, n \rangle$ reduces the asymptotic exponent $\omega$.
</details>
