# Divide and Conquer — Exercise Set (`problems.md`)

**Module**: `01.01` — Divide and Conquer  
**Scale**: Internal 6-tier pedagogical scale (`Level 0` through `Level 5`).  
**Instructions**: Attempt each problem in your physical notebook before expanding any `<details>` hint or consulting [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces

### Exercise 1: Manual Trace of Merge-and-Count Inversions
- **Difficulty**: `Level 0`
- **Learning Objectives**: Trace the recursive tree of `count_inversions`, distinguish left, right, and split inversions, and verify the $O(1)$ pointer jump invariant $|L| - i$.
- **Prerequisites**: [`theory/fundamentals.md` §3 & §8.1](../theory/fundamentals.md)
- **Statement**:
  Consider the array $A = [6, 2, 8, 1, 5, 3, 7, 4]$ of length $n = 8$.
  1. Draw the complete binary recursion tree produced by `count_inversions(A)`.
  2. For every internal node of the recursion tree, list the sorted left subarray $L$, the sorted right subarray $R$, the exact value added to $\text{inv}_{\text{split}}$ each time an element from $R$ is appended to the merged output, and the cumulative inversion count returned by that node.
  3. Verify that the sum of all split inversions across all nodes equals the total number of pairs $(i, j)$ with $i < j$ and $A[i] > A[j]$.

<details>
<summary><strong>Hint 1</strong></summary>
At the leaves (size 1), the inversion count is 0. At depth 2 (subarrays of size 2), merge $[6]$ and $[2]$, $[8]$ and $[1]$, $[5]$ and $[3]$, $[7]$ and $[4]$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
When merging $L = [1, 2, 6, 8]$ and $R = [3, 4, 5, 7]$ at the root, whenever $R[j] < L[i]$, increment $\text{inv}_{\text{split}}$ by $4 - i$.
</details>

---

### Exercise 2: Master Theorem Classification and Non-Master Traps
- **Difficulty**: `Level 0`
- **Learning Objectives**: Apply the three cases of the Master Theorem (including the generalized $\log^k n$ Case 2), check the regularity condition in Case 3, and identify recurrences where the Master Theorem is inapplicable.
- **Prerequisites**: [`theory/fundamentals.md` §2.2](../theory/fundamentals.md)
- **Statement**:
  For each recurrence below (assuming $T(1) = \Theta(1)$), state whether the Master Theorem applies. If it applies, identify $a, b, \log_b a$, the exact case, and the tight asymptotic bound $\Theta(\cdot)$. If it does **not** apply, explain why and derive the tight bound $\Theta(\cdot)$ via a recursion tree or substitution:
  1. $T_1(n) = 9\,T_1(n/3) + n^2$
  2. $T_2(n) = 8\,T_2(n/2) + n^2 \log^3 n$
  3. $T_3(n) = 3\,T_3(n/4) + n \log n$
  4. $T_4(n) = 2\,T_4(n/2) + n \log^2 n$
  5. $T_5(n) = 2\,T_5(n/2) + \frac{n}{\log n}$
  6. $T_6(n) = 2\,T_6(n/2) + n(2 - \cos n)$
  7. $T_7(n) = T_7(n - 1) + n$

<details>
<summary><strong>Hint 1</strong></summary>
Compare $f(n)$ against $n^{\log_b a}$. Remember that in Cases 1 and 3 the separation must be a polynomial factor $n^{\pm \epsilon}$ for some $\epsilon > 0$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
For $T_5(n)$, $n/\log n$ is smaller than $n^1$, but not polynomially smaller; sum the work per level to get a harmonic series. For $T_6(n)$, check the regularity condition $2 f(n/2) \le c f(n)$.
</details>

---

## Level 1 — Mathematical Modeling & Logarithmic Prune-and-Search

### Exercise 3: First Failing Regression Test and Integer Square Root
- **Difficulty**: `Level 1`
- **Learning Objectives**: Formulate monotone binary predicates as $T(n) = T(n/2) + O(1)$ divide-and-conquer recurrences and justify their complexity via Case 2 of the Master Theorem.
- **Prerequisites**: [`theory/fundamentals.md` §2.2](../theory/fundamentals.md)
- **Statement**:
  1. **(Continuous Integration Regression Finder — FIUBA Guide Ex. 2)** An automated test history array $A[0..n-1]$ records `1` if the codebase passed its test suite at commit $i$ and `0` if it failed. Once a commit breaks the build, all subsequent commits fail, so $A$ has the monotone structure $[1, 1, \dots, 1, 0, 0, \dots, 0]$. Design and implement an $O(\log n)$ divide-and-conquer algorithm returning the index of the first `0` (or `-1` if no `0` exists), and prove its complexity using the Master Theorem.
  2. **(Integer Square Root — FIUBA Guide Ex. 3)** Given a non-negative integer $n$, design an $O(\log n)$ divide-and-conquer algorithm to compute $\lfloor \sqrt{n} \rfloor$ using only integer additions, divisions by 2, and multiplications (without `math.sqrt` or floating-point arithmetic). State carefully whether $O(\log n)$ is polynomial or exponential in the bit-length $b = \lfloor \log_2 n \rfloor + 1$ of the input.

<details>
<summary><strong>Hint 1</strong></summary>
In part (1), if $A[\text{mid}] == 0$, can the first zero lie strictly to the right of $\text{mid}$? In part (2), compare $\text{mid}^2$ against $n$ over the interval $[0, n]$.
</details>

---

### Exercise 4: Unique Duplicate in a Shifted Sorted Array and Minimum Excluded Value (`MEX`)
- **Difficulty**: `Level 1`
- **Learning Objectives**: Exploit the invariant $A[i] - i$ in strictly increasing integer arrays to locate structural anomalies in $O(\log n)$ time.
- **Prerequisites**: Exercise 3
- **Statement**:
  1. **(Unique Duplicate — FIUBA Guide Ex. 1)** You are given a sorted array $A[0..n-1]$ of $n \ge 2$ consecutive integers except that **exactly one integer appears twice** (and all other $n-2$ integers are distinct and contiguous, e.g., $A = [4, 5, 6, 6, 7, 8]$). Design an $O(\log n)$ divide-and-conquer algorithm that returns the duplicated value.
  2. **(Minimum Excluded Non-Negative Integer `MEX` — FIUBA Parcial 1 RC1 2025 Ex. 1)** Given a sorted array $A[0..n-1]$ of **distinct non-negative integers** ($0 \le A[0] < A[1] < \dots < A[n-1]$), design an $O(\log n)$ algorithm that finds the smallest non-negative integer $x \ge 0$ that is **not** present in $A$ (e.g., `[0, 1, 5] -> 2`, `[1, 3, 5] -> 0`, `[0, 1, 2, 3] -> 4`).

<details>
<summary><strong>Hint 1</strong></summary>
In part (1), before the duplicate occurs at index $p$, every index $i < p$ satisfies $A[i] = A[0] + i$. From the duplicate onward ($i \ge p$), $A[i] = A[0] + i - 1$. In part (2), compare $A[\text{mid}]$ against $\text{mid}$ itself!
</details>

---

### Exercise 5: Unimodal Array Peak Finding and Discrete Bolzano Root Finding
- **Difficulty**: `Level 1`
- **Learning Objectives**: Use discrete first differences $\Delta A[m] = A[m+1] - A[m]$ and sign changes $f(a)\cdot f(m) \le 0$ to prune half the domain in $O(1)$ time.
- **Prerequisites**: [`theory/fundamentals.md` §11](../theory/fundamentals.md)
- **Statement**:
  1. **(Unimodal Peak — FIUBA Guide Ex. 4)** An array $A[0..n-1]$ ($n \ge 3$) is *unimodal (peak-shaped)* if there exists an index $0 < p < n-1$ such that $A[0] < A[1] < \dots < A[p]$ and $A[p] > A[p+1] > \dots > A[n-1]$. Design an $O(\log n)$ algorithm to find $p$ and justify its complexity via the Master Theorem.
  2. **(Discrete Bolzano Root — FIUBA Guide Ex. 14)** Let $f: \{a, a+1, \dots, b\} \to \mathbb{Z}$ be an oracle function on a discrete integer interval $[a, b]$ satisfying $|f(x+1) - f(x)| \le 1$ (or discrete continuity where a root $f(r)=0$ is guaranteed to exist) and $f(a) \cdot f(b) < 0$. Design an $O(\log(b - a))$ algorithm to find an integer $r \in [a, b]$ such that $f(r) = 0$ (or a sign-change pair $(r, r+1)$ with $f(r)f(r+1) \le 0$ for arbitrary real continuous functions).

<details>
<summary><strong>Hint 1</strong></summary>
In part (1), evaluate $A[\text{mid}]$ and $A[\text{mid}+1]$. If $A[\text{mid}] < A[\text{mid}+1]$, we are on the strictly ascending slope, so $p \ge \text{mid}+1$.
</details>

---

## Level 2 — Algorithm Construction & Elementary Proofs

### Exercise 6: Maximum Contiguous Subarray Sum ($O(n \log n)$ D&C vs. $O(n)$ Strengthened D&C)
- **Difficulty**: `Level 2`
- **Learning Objectives**: Design a divide-and-conquer algorithm for optimization over contiguous intervals, analyze how strengthening the recursive return tuple reduces $f(n)$ from $\Theta(n)$ to $\Theta(1)$, and compare with Kadane's DP algorithm.
- **Prerequisites**: [`theory/fundamentals.md` §2.2](../theory/fundamentals.md)
- **Statement**:
  Given an array $A[0..n-1]$ of $n$ integers (which may be positive, negative, or zero), we want to find a contiguous subarray $A[i..j]$ maximizing $\sum_{k=i}^j A[k]$ (FIUBA Guide Solved Ex. 0).
  1. Design the classical $O(n \log n)$ divide-and-conquer algorithm that splits $A$ at $m = \lfloor n/2 \rfloor$, solves both halves recursively, and computes the maximum subarray crossing the midpoint in $\Theta(n)$ time. Prove its correctness and derive $T(n) = \Theta(n \log n)$ via the Master Theorem.
  2. Now strengthen the recursive contract so each call on $A[l..r]$ returns a 4-tuple $(\text{total}, \text{max\_prefix}, \text{max\_suffix}, \text{max\_subarray})$ in $O(1)$ combine work. Write the recurrence for this strengthened D&C algorithm and prove using the Master Theorem that it runs in $\Theta(n)$ time!

<details>
<summary><strong>Hint 1</strong></summary>
Any contiguous subarray crossing the midpoint $m$ is the concatenation of a suffix of $A[l..m]$ ending at $m$ and a prefix of $A[m+1..r]$ starting at $m+1$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
In part (2), notice that $\text{max\_prefix}(l, r) = \max(\text{max\_prefix}_L,\; \text{total}_L + \text{max\_prefix}_R)$, which takes $O(1)$ operations to combine! With $a = 2, b = 2, f(n) = \Theta(1)$, Case 1 of the Master Theorem yields $\Theta(n)$.
</details>

---

### Exercise 7: Relative Inversions Between Two Permutations
- **Difficulty**: `Level 2`
- **Learning Objectives**: Reduce relative ranking dissimilarity to standard inversion counting via $O(n)$ coordinate relabeling.
- **Prerequisites**: [`theory/fundamentals.md` §8.1](../theory/fundamentals.md)
- **Statement**:
  *(FIUBA Guide Ex. 8)* You are given two arrays $A$ and $B$ of length $n$ containing the exact same set of $n$ distinct elements. Array $A$ is sorted according to a reference ranking (or is arbitrary), while $B$ is a second permutation. Two elements $(x, y)$ form a *relative inversion* between $A$ and $B$ if $x$ appears before $y$ in $A$, yet $y$ appears before $x$ in $B$. Design an $O(n \log n)$ divide-and-conquer algorithm to compute the exact number of relative inversions between $A$ and $B$, prove its correctness, and analyze its time and space complexity.

<details>
<summary><strong>Hint 1</strong></summary>
Build an index map `pos_in_A[x] = i` (or use binary search if $A$ is sorted in natural order and hashing is disallowed) to replace each element $B[j]$ with its rank in $A$.
</details>

---

### Exercise 8: Fast Exponentiation of Affine Transformations and $k$-Step Graph Walks
- **Difficulty**: `Level 2`
- **Learning Objectives**: Apply binary exponentiation by squaring over non-commutative monoids (affine transformations and adjacency matrices) and recognize when the Master Theorem applies vs. when input size vs. numeric value must be separated.
- **Prerequisites**: [`theory/fundamentals.md` §2.2 & §8.3](../theory/fundamentals.md)
- **Statement**:
  1. **($n$-Fold Affine Composition — FIUBA Guide Ex. 17)** Let $f(x) = ax + b$. Given constants $a, b, c \in \mathbb{R}$ and a positive integer $n \ge 1$, design an $O(\log n)$-operation divide-and-conquer algorithm to compute $f^{(n)}(c) = \underbrace{f(f(\dots f(c)\dots))}_{n \text{ times}}$.
  2. **($k$-Step Graph Walks — FIUBA Parcial 1 PC1 2026 Ex. 1)** Given the $n \times n$ binary adjacency matrix $A$ of a graph $G=(V,E)$ and an integer $k \ge 1$, design an algorithm to compute the total number of walks of length $k$ in $G$ assuming an $O(n^{\log_2 7})$ Strassen matrix multiplication primitive `multiply(X, Y)`. Derive the exact time complexity as a function of **both $n$ and $k$**, and explain carefully whether the Master Theorem can be applied directly to the two-variable function $T(n, k)$.

<details>
<summary><strong>Hint 1</strong></summary>
In part (1), the composition of $f_1(x) = a_1 x + b_1$ and $f_2(x) = a_2 x + b_2$ is $f_1(f_2(x)) = (a_1 a_2)x + (a_1 b_2 + b_1)$, which forms an associative monoid.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
In part (2), during binary exponentiation of $A^k$, the matrix dimension $n$ stays **constant** across recursive calls while $k$ halves ($k \to k/2$). Set $M(n) = \Theta(n^{\log_2 7})$ as the unit cost of one matrix multiplication and analyze the recurrence in $k$.
</details>

---

### Exercise 9: Counterfeit Crown Jewel on a Two-Pan Balance Scale
- **Difficulty**: `Level 2`
- **Learning Objectives**: Compare $2$-way vs. $3$-way divide-and-conquer branching when a single comparison oracle provides ternary information ($<, =, >$).
- **Prerequisites**: [`theory/fundamentals.md` §2.2](../theory/fundamentals.md)
- **Statement**:
  *(FIUBA Guide Ex. 15)* A chest contains $n$ gemstones, of which $n-1$ are identical imitations of equal weight and $1$ is the genuine crown jewel, which is strictly heavier. You have an old-fashioned two-pan balance scale modeled by an $O(1)$-time oracle `balance(group_1, group_2)` returning `1` if `group_1` is heavier, `-1` if `group_2` is heavier, and `0` if both pans have equal weight.
  1. Design a divide-and-conquer algorithm that minimizes the exact number of weighings (not just Big-O, but the base of the logarithm as well) by dividing the gemstones into **three** groups rather than two.
  2. Write the recurrence for both the number of oracle calls $W(n)$ and the array-slicing work $T(n)$ (depending on whether slices copy elements or pass index ranges $(l, r)$), and prove the tight bounds.

<details>
<summary><strong>Hint 1</strong></summary>
Split the range $[l..r]$ of length $m = r - l + 1$ into three groups of sizes $\lfloor m/3 \rfloor$, $\lfloor m/3 \rfloor$, and $m - 2\lfloor m/3 \rfloor$. One weighing of the first two equal-sized groups immediately identifies which of the three groups contains the heavy jewel!
</details>

---

## Level 3 — Non-Trivial Design & Tight Analysis

### Exercise 10: Local Minimum in a Complete Binary Tree in $O(\log n)$ Probes
- **Difficulty**: `Level 3`
- **Learning Objectives**: Prove existence and correctness of greedy descent on a tree via potential/boundary-monotone invariants.
- **Prerequisites**: [`theory/fundamentals.md` §11](../theory/fundamentals.md)
- **Statement**:
  *(FIUBA Parcial 1 PC1 2025 Ex. 1 & Kleinberg–Tardos Ch. 5 Ex. 2)* Let $T$ be a complete binary tree with $n$ vertices, where each vertex $v$ stores a **distinct** real number $x_v$. A vertex $v$ is a **local minimum** if $x_v$ is strictly smaller than $x_u$ for every neighbor $u$ of $v$ in $T$ (i.e., its parent if $v$ is not the root, and its left and right children if $v$ is not a leaf).
  1. Prove that every tree with distinct vertex weights possesses at least one local minimum.
  2. Design a divide-and-conquer algorithm that inspects at most $O(\log n)$ vertices and returns a local minimum of $T$.
  3. Prove the correctness invariant that guarantees the sub-tree entered at each step is guaranteed to contain a local minimum of the *entire* tree $T$ (including the parent boundary edge!).

<details>
<summary><strong>Hint 1</strong></summary>
Maintain the invariant that when visiting node $u$ with parent $p$, we already have $x_u < x_p$. Compare $x_u$ with its children $x_{\text{left}}$ and $x_{\text{right}}$. If $x_u$ is smaller than both, $u$ is a local minimum! Otherwise, move to a child with a smaller value.
</details>

---

### Exercise 11: Majority Element ($> n/2$ and $> 2n/3$) via Pure Divide and Conquer
- **Difficulty**: `Level 3`
- **Learning Objectives**: Design $O(n \log n)$ and $O(n)$ divide-and-conquer algorithms over an **equality-only oracle** (where `<` and hashing are unavailable), and prove the pairwise cancellation invariant.
- **Prerequisites**: [`theory/fundamentals.md` §2.2](../theory/fundamentals.md)
- **Statement**:
  *(FIUBA Guide Ex. 9, 10, 11 & Kleinberg–Tardos Ch. 5 Ex. 3)* Given an array $A$ of $n$ elements where elements can only be tested for equality `x == y` in $O(1)$ time (no total order `<` and no hash function exists):
  1. Design an $O(n \log n)$ divide-and-conquer algorithm to decide whether $A$ contains a **majority element** (appearing strictly more than $\lfloor n/2 \rfloor$ times).
  2. Design an **$O(n)$** divide-and-conquer algorithm for the same $> n/2$ majority problem by pairing up adjacent elements $(A[2i], A[2i+1])$ and recursing on an array of size $\le \lceil n/2 \rceil$. Prove the invariant: *if $x$ is the majority of $A$, then $x$ is also the majority of the reduced array $A'$ (handling odd $n$ carefully)*.
  3. Adapt the algorithm to decide in $O(n)$ time whether $A$ contains a **super-majority element** appearing strictly more than $\lfloor 2n/3 \rfloor$ times.

<details>
<summary><strong>Hint 1</strong></summary>
In part (1), if $x$ appears $> n/2$ times in $A$, it must appear $> (n/2)/2 = n/4$ times in at least one half! Thus at most 2 candidates (the left majority and right majority) need to be counted in $O(n)$ combine time.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
In part (2), pair up $(A[0], A[1]), (A[2], A[3]), \dots$. If a pair has two equal elements $(v, v)$, keep one copy of $v$ in $A'$; if they differ $(u, v)$, discard both! If $n$ is odd, inspect the leftover element $A[n-1]$ at the end. What is the recurrence for $T(n)$?
</details>

---

### Exercise 12: Pooled Group Testing (PCR Screening) under Sparse Positivity
- **Difficulty**: `Level 3`
- **Learning Objectives**: Analyze output-sensitive divide-and-conquer recurrences parameterized by both input size $n$ and number of positive items $k$.
- **Prerequisites**: [`theory/fundamentals.md` §2.2](../theory/fundamentals.md)
- **Statement**:
  *(FIUBA Guide Ex. 12/13)* We have $n$ biological samples, of which an unknown subset of $k \ge 1$ samples ($k \ll n$) are positive. A pooled test oracle `pcr(group)` returns `True` if at least one sample in `group` is positive and `False` otherwise.
  1. Design a divide-and-conquer algorithm that identifies **all $k$ positive individuals**.
  2. Prove that when $k = 1$, your algorithm performs at most $1 + 2\lceil \log_2 n \rceil = \Theta(\log n)$ `pcr` tests (and show how to reduce this to $1 + \lceil \log_2 n \rceil$ tests).
  3. Prove that for general $1 \le k \le n$, the total number of `pcr` tests performed is at most $O\!\left(k \log(n/k) + k\right)$.

<details>
<summary><strong>Hint 1</strong></summary>
In the recursion tree of height $\log_2 n$, at any level $j$ with $2^j$ nodes, at most $k$ nodes can contain a positive individual and expand further! Split the tree at level $j^* = \lfloor \log_2 k \rfloor$.
</details>

---

### Exercise 13: $k$-th Smallest Element in Two Sorted Arrays in $O(\log k)$ Time
- **Difficulty**: `Level 3`
- **Learning Objectives**: Prune half of the candidate prefix of size $k$ across two sorted arrays simultaneously in $O(1)$ comparisons per step.
- **Prerequisites**: [`theory/fundamentals.md` §8.4](../theory/fundamentals.md)
- **Statement**:
  Given two sorted arrays $A[0..m-1]$ and $B[0..n-1]$ and a 1-based rank $k \in \{1, \dots, m+n\}$, design a divide-and-conquer algorithm running in $O(\log(\min(m, n, k)))$ time and $O(1)$ auxiliary space that returns the $k$-th smallest element of the multiset $A \cup B$. Prove the correctness of the pruning step.

<details>
<summary><strong>Hint 1</strong></summary>
Choose $i = \min(m, \lfloor k/2 \rfloor)$ elements from the front of $A$ and $j = k - i$ elements from the front of $B$. Compare $A[i-1]$ and $B[j-1]$. If $A[i-1] \le B[j-1]$, can any of $A[0..i-1]$ be strictly greater than the $k$-th smallest element?
</details>

---

## Level 4 — Advanced Techniques, Reductions & Synthesis

### Exercise 14: 2D Grid Local Maximum in Optimal $O(n)$ Time
- **Difficulty**: `Level 4`
- **Learning Objectives**: Contrast the $O(n \log n)$ column-halving algorithm with the subtle $O(n)$ window-halving algorithm, and expose the boundary-escape bug in naive quadrant recursion.
- **Prerequisites**: [`theory/fundamentals.md` §11 & §12](../theory/fundamentals.md)
- **Statement**:
  *(FIUBA Guide Ex. 16)* Let $M$ be an $n \times n$ matrix of distinct numbers. An entry $(r, c)$ is a **2D local maximum** if $M[r][c]$ is strictly greater than all of its existing orthogonal neighbors $(r\pm 1, c)$ and $(r, c\pm 1)$.
  1. Show that finding the maximum of the middle column $c = \lfloor n/2 \rfloor$ and recursing on the half containing a larger horizontal neighbor yields the recurrence $T(n, n) = T(n, n/2) + \Theta(n) = \Theta(n \log n)$ — **not** $O(n)$!
  2. Show by an explicit counterexample why simply finding the maximum of the middle column and middle row (a "cross") and recursing into a quadrant without remembering the best boundary value seen so far can fail to find a local maximum.
  3. Design a rigorous **$O(n)$-time** divide-and-conquer algorithm by maintaining a bounding frame/cross invariant, write its exact recurrence $T(n) = T(n/2) + \Theta(n)$, and prove via the Master Theorem that $T(n) = \Theta(n)$.

<details>
<summary><strong>Hint 1</strong></summary>
In part (3), at each step of size $m \times m$, inspect the boundary frame and the central cross of the $m \times m$ subgrid ($O(m)$ cells total). Let $p^*$ be the maximum among all inspected cells (including the previous boundary maximum passed into the call). If $p^*$ is on the central cross and has a larger neighbor inside one of the four $(m/2) \times (m/2)$ quadrants, recurse into that single quadrant while passing the new boundary maximum!
</details>

---

### Exercise 15: Skyline Contour Reconstruction and Higher-Dimensional Closest Pair
- **Difficulty**: `Level 4`
- **Learning Objectives**: Generalize Merge Sort and Closest Pair strip-packing to interval contours and $\mathbb{R}^d$ Euclidean geometry.
- **Prerequisites**: [`theory/fundamentals.md` §8.2 & §10.1](../theory/fundamentals.md)
- **Statement**:
  1. **(The Skyline Problem)** Given $n$ rectangular buildings $B_i = (L_i, R_i, H_i)$ resting on the line $y = 0$, design an $O(n \log n)$ divide-and-conquer algorithm that outputs the upper contour (skyline) as a sequence of key points $(x_1, h_1), (x_2, h_2), \dots, (x_k, 0)$ where $k \le 2n$. Prove that two skylines of size $m_1$ and $m_2$ can be merged in $O(m_1 + m_2)$ time.
  2. **(Closest Pair in $\mathbb{R}^3$)** Extend the Bentley–Shamos 2D Closest Pair algorithm to $n$ points in $\mathbb{R}^3$ in $O(n \log^2 n)$ (or $O(n \log n)$) time by bounding the number of points inside a $2\delta \times 2\delta \times \delta$ slab using $(\delta/2) \times (\delta/2) \times (\delta/2)$ cubes. What is the maximum number of cubes, and why is their diagonal $\frac{\sqrt{3}}{2}\delta < \delta$?

<details>
<summary><strong>Hint 1</strong></summary>
In part (2), a cube of side $\delta/2$ in $\mathbb{R}^3$ has diagonal $\sqrt{3 \cdot (\delta/2)^2} = \frac{\sqrt{3}}{2}\delta \approx 0.866\,\delta < \delta$, so each cube still contains at most one point from the same half!
</details>

---

### Exercise 16: Akra–Bazzi Analysis and BFPRT Group-Size Sensitivity ($g = 3, 5, 7, 9$)
- **Difficulty**: `Level 4`
- **Learning Objectives**: Solve unbalanced divide-and-conquer recurrences via the Akra–Bazzi integral and optimize the group size $g$ in deterministic linear-time selection.
- **Prerequisites**: [`theory/fundamentals.md` §2.3 & §10.2](../theory/fundamentals.md)
- **Statement**:
  1. Using the **Akra–Bazzi Theorem**, derive the tight asymptotic bound $\Theta(\cdot)$ for:
     - (a) $T(n) = T(n/3) + T(2n/3) + n \log n$
     - (b) $T(n) = 2\,T(n/4) + 3\,T(n/6) + n \log n$
     - (c) $T(n) = T(n/5) + T(7n/10) + n$
  2. In the BFPRT median-of-medians algorithm, suppose we partition $n$ elements into groups of odd size $g \in \{3, 5, 7, 9\}$. Derive as a function of $g$: (i) the fraction $\alpha(g)$ of elements guaranteed to be discarded at each step, (ii) the worst-case recurrence $T_g(n)$, and (iii) the asymptotic complexity for $g = 3$ vs. $g \ge 5$, and compare the constant factor in the number of comparisons for $g = 5$ vs. $g = 7$.

<details>
<summary><strong>Hint 1</strong></summary>
For general odd $g = 2r + 1$, at least $(r+1)/(2g) = \frac{g+1}{4g}$ of the elements lie on each side of the median of medians, so the larger side has fraction $1 - \frac{g+1}{4g} = \frac{3g-1}{4g}$. Check when $\frac{1}{g} + \frac{3g-1}{4g} < 1$.
</details>

---

## Level 5 — Research-Style Reasoning & Lower Bounds

### Exercise 17: Fast Polynomial Convolution and Exact Sumset / 3SUM Counting via FFT
- **Difficulty**: `Level 5`
- **Learning Objectives**: Reduce combinatorial sumset counting to polynomial multiplication via generating functions and solve it in $O(M \log M)$ time using Cooley–Tukey FFT instead of $O(n^2)$.
- **Prerequisites**: [`theory/fundamentals.md` §8.5](../theory/fundamentals.md)
- **Statement**:
  Given two multisets of integers $A, B \subseteq \{0, 1, \dots, M\}$ of cardinality $|A| = |B| = n$ and a target array of queries $Q \subseteq \{0, 1, \dots, 2M\}$:
  1. Show how to compute for **all** $s \in \{0, 1, \dots, 2M\}$ simultaneously the exact number of pairs $(a, b) \in A \times B$ such that $a + b = s$ in $O(n + M \log M)$ time using the Fast Fourier Transform.
  2. Adapt your algorithm to count the number of pairs $(a, b) \in A \times A$ with $a \ne b$ (distinct indices) summing to $s$, and to solve the **3SUM in bounded universe** problem ($\exists (a, b, c) \in A \times B \times C$ with $a + b = c$) in $O(n + M \log M)$ time.
  3. Implement this FFT-based sumset solver in Python and compare its asymptotic regime ($M \ll n^2$ vs. $M \gg n^2$) against standard $O(n^2)$ 3SUM.

<details>
<summary><strong>Hint 1</strong></summary>
Construct the frequency generating polynomial $P_A(x) = \sum_{a \in A} x^a = \sum_{v=0}^M \text{count}_A(v)\,x^v$. What is the coefficient of $x^s$ in $P_A(x) \cdot P_B(x)$? For distinct indices in $A \times A$, subtract $\sum_{a \in A} x^{2a}$ and divide by 2!
</details>

---

### Exercise 18: Decision-Tree Lower Bound $\Omega(n \log n)$ for Inversion Counting and $\Omega(n)$ Adversary Bound for 2D Peak Finding
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove unconditional information-theoretic and adversary lower bounds establishing that our Divide-and-Conquer algorithms are asymptotically optimal.
- **Prerequisites**: [`theory/fundamentals.md` §7 & §11](../theory/fundamentals.md)
- **Statement**:
  1. **(Algebraic Decision Tree Lower Bound for Counting Inversions)** Prove that in the comparison decision-tree model, any deterministic algorithm that correctly decides whether the number of inversions of $A[0..n-1]$ is $0$ (or outputs the exact inversion count) must perform $\Omega(n \log n)$ comparisons in the worst case.
  2. **(Adversary Lower Bound $\Omega(n)$ for 2D Grid Peak Finding)** Prove that any deterministic algorithm that finds a 2D local maximum in an $n \times n$ grid $M$ must inspect $\Omega(n)$ entries in the worst case. *(Hint: If an algorithm inspects fewer than $n-1$ cells, show that there exists an uninspected row or column separator across which an adversary can route an increasing path into an uninspected component.)*

<details>
<summary><strong>Hint 1</strong></summary>
In part (1), an array of $n$ distinct elements has $0$ inversions if and only if it is sorted in strictly increasing order! Any algorithm that certifies $0$ inversions on a permutation $\pi$ must verify $A[\pi(1)] < A[\pi(2)] < \dots < A[\pi(n)]$, uniquely identifying $\pi$ among all $n!$ permutations.
</details>
