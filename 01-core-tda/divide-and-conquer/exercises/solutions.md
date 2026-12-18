# Divide and Conquer — Complete Solutions (`solutions.md`)

**Module**: `01.01` — Divide and Conquer  
**Reference Document**: [`exercises/problems.md`](problems.md)

---

## Level 0 — Foundational Mechanics & Traces (Exactly 1)

### Solution 1: Manual Trace of Inversion Counting and Master Theorem Recurrence Classification

#### Part 1: Inversion Counting Trace for $A = [6, 2, 8, 1, 5, 3, 7, 4]$

1. **Recursion Tree Hierarchy**:
   - Depth 0: Root $[6, 2, 8, 1, 5, 3, 7, 4]$ splits into Left $[6, 2, 8, 1]$ and Right $[5, 3, 7, 4]$.
   - Depth 1 (Left): $[6, 2, 8, 1]$ splits into $[6, 2]$ and $[8, 1]$.
   - Depth 1 (Right): $[5, 3, 7, 4]$ splits into $[5, 3]$ and $[7, 4]$.
   - Depth 2: Subarrays of size 2 split into singleton leaves $[x]$ with 0 inversions.

2. **Merge Steps and Split Inversions**:
   - Merge $[6]$ and $[2]$: $2 < 6 \implies$ add $|L| - 0 = 1$ inversion. Sorted: $[2, 6]$. Inversions = 1.
   - Merge $[8]$ and $[1]$: $1 < 8 \implies$ add $|L| - 0 = 1$ inversion. Sorted: $[1, 8]$. Inversions = 1.
   - Merge $[5]$ and $[3]$: $3 < 5 \implies$ add 1 inversion. Sorted: $[3, 5]$. Inversions = 1.
   - Merge $[7]$ and $[4]$: $4 < 7 \implies$ add 1 inversion. Sorted: $[4, 7]$. Inversions = 1.

   - Merge $[2, 6]$ and $[1, 8]$:
     - $1 < 2 \implies$ take 1, add $|L| - 0 = 2$ inversions.
     - $2 < 8 \implies$ take 2.
     - $6 < 8 \implies$ take 6.
     - take 8.
     Split inversions = 2. Total left = $1 + 1 + 2 = 4$. Sorted: $[1, 2, 6, 8]$.

   - Merge $[3, 5]$ and $[4, 7]$:
     - $3 < 4 \implies$ take 3.
     - $4 < 5 \implies$ take 4, add $|L| - 1 = 1$ inversion.
     - $5 < 7 \implies$ take 5.
     - take 7.
     Split inversions = 1. Total right = $1 + 1 + 1 = 3$. Sorted: $[3, 4, 5, 7]$.

   - Final Merge of $L = [1, 2, 6, 8]$ and $R = [3, 4, 5, 7]$:
     - $1 < 3 \implies$ take 1. ($i=0$)
     - $2 < 3 \implies$ take 2. ($i=1$)
     - $3 < 6 \implies$ take 3, add $|L| - i = 4 - 2 = 2$ inversions.
     - $4 < 6 \implies$ take 4, add $|L| - i = 4 - 2 = 2$ inversions.
     - $5 < 6 \implies$ take 5, add $|L| - i = 4 - 2 = 2$ inversions.
     - $6 < 7 \implies$ take 6. ($i=2$)
     - $7 < 8 \implies$ take 7, add $|L| - i = 4 - 3 = 1$ inversion.
     - take 8.
     Root split inversions: $2 + 2 + 2 + 1 = 7$.

3. **Total Inversion Count**:
   $$\text{Total} = \text{inv}(L) + \text{inv}(R) + \text{inv}_{\text{split}} = 4 + 3 + 7 = \mathbf{14}$$

#### Part 2: Master Theorem Recurrence Classification

1. $T_1(n) = 9 T_1(n/3) + n^2$:
   $a = 9, b = 3 \implies n^{\log_b a} = n^{\log_3 9} = n^2$.
   $f(n) = n^2 = \Theta(n^{\log_b a})$.
   This is **Master Theorem Case 2** ($k = 0$). Bound: $T_1(n) = \Theta(n^2 \log n)$.

2. $T_2(n) = 8 T_2(n/2) + n^2 \log^3 n$:
   $a = 8, b = 2 \implies n^{\log_b a} = n^{\log_2 8} = n^3$.
   Compare $f(n) = n^2 \log^3 n$ against $n^3$: $f(n) = O(n^{3 - \epsilon})$ for $\epsilon = 0.5$ (since $n^2 \log^3 n \le c n^{2.5}$).
   Polynomial gap holds: $f(n)$ is polynomially smaller than $n^{\log_b a}$.
   This is **Master Theorem Case 1**. Bound: $T_2(n) = \Theta(n^3)$.

3. $T_3(n) = 3 T_3(n/4) + n \log n$:
   $a = 3, b = 4 \implies n^{\log_b a} = n^{\log_4 3} \approx n^{0.793}$.
   $f(n) = n \log n = \Omega(n^{\log_4 3 + \epsilon})$ with $\epsilon = 0.2$.
   Regularity condition: $a f(n/b) = 3 (n/4) \log(n/4) \le \frac{3}{4} n \log n = c f(n)$ with $c = 3/4 < 1$.
   This is **Master Theorem Case 3**. Bound: $T_3(n) = \Theta(n \log n)$.

4. $T_4(n) = 2 T_4(n/2) + \frac{n}{\log n}$:
   $a = 2, b = 2 \implies n^{\log_b a} = n^1 = n$.
   Ratio $f(n) / n = \frac{1}{\log n} \to 0$, so $f(n) = o(n)$, but the gap is logarithmic rather than polynomial ($n / \log n \ne O(n^{1 - \epsilon})$).
   The Master Theorem **does not apply**.
   *Exact Solution via Recursion Tree*:
   Tree depth is $\log_2 n$. At depth $j$, there are $2^j$ subproblems of size $n / 2^j$.
   Work at level $j$ is $2^j \cdot \frac{n / 2^j}{\log(n / 2^j)} = \frac{n}{\log n - j}$.
   Total work:
   $$T_4(n) = \sum_{j=0}^{\log_2 n - 1} \frac{n}{\log n - j} = n \sum_{k=1}^{\log_2 n} \frac{1}{k} = n H_{\log n} = \Theta(n \log \log n).$$

---

## Level 1 — Standard Baseline Implementation (Exactly 1)

### Solution 2: Binary Search Invariants and Unimodal Array Peak Finding

1. **Algorithm Description**:
   Initialize $\text{low} = 0, \text{high} = n - 1$.
   While $\text{low} < \text{high}$:
   - Compute $\text{mid} = \text{low} + (\text{high} - \text{low}) // 2$.
   - Compare $A[\text{mid}]$ with $A[\text{mid} + 1]$:
     - If $A[\text{mid}] < A[\text{mid} + 1]$: The array is strictly increasing between $\text{mid}$ and $\text{mid}+1$. The peak cannot be $\le \text{mid}$. Set $\text{low} = \text{mid} + 1$.
     - If $A[\text{mid}] > A[\text{mid} + 1]$: The array is strictly decreasing after $\text{mid}$. The peak cannot be $> \text{mid}$. Set $\text{high} = \text{mid}$.
   Return $\text{low}$.

2. **Invariant Proof**:
   *Loop Invariant*: At the start of each iteration, the peak index $p$ lies in the interval $[\text{low}, \text{high}]$.
   - *Initialization*: Initially $\text{low} = 0, \text{high} = n - 1$, which contains all indices.
   - *Maintenance*:
     - If $A[\text{mid}] < A[\text{mid} + 1]$, by unimodality, the sequence is still ascending, so $p \ge \text{mid} + 1$. Setting $\text{low} = \text{mid} + 1$ preserves $p \in [\text{low}, \text{high}]$.
     - If $A[\text{mid}] > A[\text{mid} + 1]$, the peak has already occurred at or before $\text{mid}$, so $p \le \text{mid}$. Setting $\text{high} = \text{mid}$ preserves $p \in [\text{low}, \text{high}]$.
     - In both cases, $\text{high} - \text{low}$ strictly decreases by at least $\lceil (\text{high} - \text{low}) / 2 \rceil \ge 1$.
   - *Termination*: Loop terminates when $\text{low} == \text{high}$. Since $p \in [\text{low}, \text{low}]$, $\text{low}$ is the unique peak.
   Time complexity: $T(n) = T(n/2) + O(1) \implies \Theta(\log n)$ comparisons.

3. **Python Implementation**:
```python
def find_unimodal_peak(arr: list[int]) -> int:
    low, high = 0, len(arr) - 1
    while low < high:
        mid = low + (high - low) // 2
        if arr[mid] < arr[mid + 1]:
            low = mid + 1
        else:
            high = mid
    return low

if __name__ == "__main__":
    assert find_unimodal_peak([1, 3, 7, 12, 9, 4, 2]) == 3
    assert find_unimodal_peak([10, 5, 2]) == 0
    assert find_unimodal_peak([1, 2, 5, 9]) == 3
```

---

## Level 2 — Structural Variants & Core Problem Solving (Exactly 5)

### Solution 3: Maximum Contiguous Subarray Sum ($O(n \log n)$ vs. Strengthened $O(n)$)

1. **Standard $O(n \log n)$ D&C**:
   Split $A$ into left half $A[0 \dots n/2-1]$ and right half $A[n/2 \dots n-1]$.
   Maximum subarray is either:
   - Entirely in the left half: $T(n/2)$
   - Entirely in the right half: $T(n/2)$
   - Crossing the midpoint: requires finding max suffix of left half and max prefix of right half in $O(n)$ time.
   Recurrence: $T(n) = 2T(n/2) + O(n) = \Theta(n \log n)$.

2. **Strengthened $O(n)$ Divide and Conquer**:
   Strengthen the recursive return value to return a 4-tuple:
   $$(\text{total\_sum}, \text{max\_prefix}, \text{max\_suffix}, \text{max\_subarray})$$
   Base case ($n = 1$): return $(A[i], A[i], A[i], A[i])$.
   Recursive combination of left result $(S_L, P_L, U_L, M_L)$ and right result $(S_R, P_R, U_R, M_R)$:
   $$\begin{aligned}
   S_{\text{new}} &= S_L + S_R \\
   P_{\text{new}} &= \max(P_L, S_L + P_R) \\
   U_{\text{new}} &= \max(U_R, U_L + S_R) \\
   M_{\text{new}} &= \max(M_L, M_R, U_L + P_R)
   \end{aligned}$$
   Combining takes $O(1)$ operations!
   Recurrence: $T(n) = 2T(n/2) + O(1)$. By Master Theorem Case 1 ($a=2, b=2, n^{\log_2 2} = n$), $T(n) = \Theta(n)$.

```python
def verify_strengthened_max_subarray() -> None:
    def dc_max_subarray(arr: list[int], lo: int, hi: int) -> tuple[int, int, int, int]:
        if lo == hi:
            v = arr[lo]
            return (v, v, v, v)
        mid = (lo + hi) // 2
        sL, pL, uL, mL = dc_max_subarray(arr, lo, mid)
        sR, pR, uR, mR = dc_max_subarray(arr, mid + 1, hi)
        return (sL + sR, max(pL, sL + pR), max(uR, uL + sR), max(mL, mR, uL + pR))

    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    _, _, _, best = dc_max_subarray(arr, 0, len(arr) - 1)
    brute = max(sum(arr[i:j]) for i in range(len(arr)) for j in range(i + 1, len(arr) + 1))
    assert best == brute == 6

if __name__ == "__main__":
    verify_strengthened_max_subarray()
```

---

### Solution 4: Relative Inversions Between Two Arbitrary Permutations

1. **Reduction to Standard Inversion Counting**:
   Let permutations of $\{1, \dots, n\}$ be $P$ and $Q$.
   Create inverse index lookup: $pos[x]$ stores the index of value $x$ in $P$. (i.e., $P[pos[x]] = x$).
   Construct transformed array $B$ of size $n$:
   $$B[j] = pos[Q[j]] \quad \text{for } j = 0 \dots n - 1$$
   Compute the number of standard inversions in $B$ using `count_inversions(B)` in $O(n \log n)$ time.

2. **Equivalence Proof**:
   Let $u = Q[j_1]$ and $v = Q[j_2]$ with $j_1 < j_2$ (so $u$ appears before $v$ in $Q$).
   The pair $(u, v)$ is a relative inversion if and only if $u$ appeared *after* $v$ in $P$.
   In array $P$, $u$ appears after $v \iff pos[u] > pos[v]$.
   By definition of $B$: $B[j_1] = pos[u]$ and $B[j_2] = pos[v]$.
   Thus, $(u, v)$ is a relative inversion $\iff j_1 < j_2$ and $B[j_1] > B[j_2]$, which is the exact definition of a standard inversion in $B$.
   The mapping is a bijection, so $\text{Kendall\_Tau}(P, Q) = \text{Inversions}(B)$. Time: $O(n \log n)$.

---

### Solution 5: Fast Exponentiation of Affine Transformations and Graph Walks

1. **Affine Transformation Exponentiation**:
   The transition $x_k = a x_{k-1} + b \pmod M$ is written in matrix form:
   $$\begin{bmatrix} x_k \\ 1 \end{bmatrix} = \begin{bmatrix} a & b \\ 0 & 1 \end{bmatrix} \begin{bmatrix} x_{k-1} \\ 1 \end{bmatrix} \implies \begin{bmatrix} x_k \\ 1 \end{bmatrix} = \begin{bmatrix} a & b \\ 0 & 1 \end{bmatrix}^k \begin{bmatrix} x_0 \\ 1 \end{bmatrix} \pmod M$$
   Using binary exponentiation (divide-and-conquer):
   $$M^k = \begin{cases} I & \text{if } k = 0 \\ (M^{k/2})^2 & \text{if } k \text{ is even} \\ M \cdot M^{k-1} & \text{if } k \text{ is odd} \end{cases}$$
   Each $2 \times 2$ matrix multiplication requires 8 scalar multiplications and 4 additions ($O(1)$).
   Total runtime: $\Theta(\log k)$ operations.

2. **Graph Walks of Length $k$**:
   Let $A$ be the $n \times n$ adjacency matrix of $G$.
   By induction, $(A^k)_{ij}$ equals the number of distinct walks of length $k$ from vertex $i$ to vertex $j$.
   Binary exponentiation of $A$ computes $A^k$ via $\log_2 k$ matrix multiplications.
   Using standard matrix multiplication ($O(n^3)$), total time is $O(n^3 \log k)$. (Or $O(n^{2.807} \log k)$ via Strassen).

---

### Solution 6: Majority Element via Pure Divide and Conquer

1. **Pigeonhole Proof**:
   Suppose element $m$ occurs $> n/2$ times in $A$.
   Split $A$ into $L$ (size $\lfloor n/2 \rfloor$) and $R$ (size $\lceil n/2 \rceil$).
   If $m$ were not a majority element in $L$ ($\text{count}_L(m) \le |L|/2$) AND not a majority element in $R$ ($\text{count}_R(m) \le |R|/2$), then:
   $$\text{count}_A(m) = \text{count}_L(m) + \text{count}_R(m) \le \frac{|L|}{2} + \frac{|R|}{2} = \frac{n}{2}$$
   This contradicts that $\text{count}_A(m) > n/2$. Hence $m$ must be the majority element of at least one half.

2. **Algorithm & Recurrence**:
   - Recursively find candidate majority $m_L$ of $L$ and candidate $m_R$ of $R$.
   - If $m_L == m_R$, return $m_L$.
   - Otherwise, count occurrences of $m_L$ and $m_R$ across all $n$ elements in $O(n)$ time.
   - Return whichever candidate has count $> n/2$, or `None` if neither does.
   Recurrence: $T(n) = 2T(n/2) + 2n$.
   By Master Theorem Case 2 ($a=2, b=2, k=0$): $T(n) = \Theta(n \log n)$.

3. **Extension to $> n/3$ (Boyer-Moore D&C)**:
   By the same logic, an element occurring $> n/3$ times must occur $> 1/3$ times in at least one third of the array. The algorithm returns at most 2 candidates and verifies them in linear time: $T(n) = 3T(n/3) + O(n) = \Theta(n \log n)$.

---

### Solution 7: $k$-th Smallest Element in Two Sorted Arrays in $O(\log k)$ Time

1. **Elimination Criterion**:
   Let $p = \lfloor k/2 \rfloor$. Compare $A[p - 1]$ and $B[p - 1]$.
2. **Correctness Proof**:
   Suppose $A[p - 1] < B[p - 1]$.
   In array $A$, there are $p - 1$ elements strictly preceding $A[p - 1]$.
   In array $B$, at most $p - 1$ elements are smaller than $B[p - 1]$.
   Therefore, the total number of elements in $A \cup B$ that are smaller than or equal to $A[p - 1]$ is at most:
   $$(p - 1) + (p - 1) + 1 = 2p - 1 \le 2(k/2) - 1 = k - 1$$
   Thus, $A[p - 1]$ can have at most $k - 1$ elements less than or equal to it in the merged array.
   Every element in the prefix $A[0 \dots p-1]$ is $\le A[p-1]$, and therefore none of these $p$ elements can ever be the $k$-th smallest element!
   We can safely discard $A[0 \dots p-1]$ and search for the $(k - p)$-th smallest element in the remaining arrays.
3. **Complexity**:
   At each step, $k$ is reduced by $\lfloor k/2 \rfloor$:
   $$T(k) = T(k/2) + O(1) \implies T(k) = O(\log k).$$

```python
def verify_kth_in_two_sorted() -> None:
    def kth(A: list[int], B: list[int], k: int) -> int:
        i, j = 0, 0
        rem = k
        while True:
            if i == len(A):
                return B[j + rem - 1]
            if j == len(B):
                return A[i + rem - 1]
            if rem == 1:
                return min(A[i], B[j])
            step = rem // 2
            ni = min(i + step, len(A)) - 1
            nj = min(j + step, len(B)) - 1
            if A[ni] <= B[nj]:
                rem -= (ni - i + 1)
                i = ni + 1
            else:
                rem -= (nj - j + 1)
                j = nj + 1

    A = [2, 3, 6, 7, 9]
    B = [1, 4, 8, 10]
    merged = sorted(A + B)
    for k in range(1, len(merged) + 1):
        assert kth(A, B, k) == merged[k - 1]

if __name__ == "__main__":
    verify_kth_in_two_sorted()
```

---

## Level 4 — Rigorous Mathematical Proofs & Adversary Arguments (Exactly 5)

### Solution 8: 2D Grid Local Peak Finding in Optimal $O(n)$ Time

1. **Why Alternating Binary Search Fails**:
   Suppose an algorithm finds the max of middle column $c = n/2$, steps to its larger neighbor in row $r$, then binary searches row $r$ to find its max.
   The maximum of row $r$ may be situated in a different column where the vertical gradient pushes away from the previous column's peak.
   Without a global boundary invariant, the search can bounce endlessly between rows and columns without contracting to a peak, or get trapped in cycles of length $> 2$.

2. **Central Cross Algorithm**:
   In an $n \times n$ subgrid with boundary window:
   - Find the global maximum $M(r^*, c^*)$ of the cross: middle row $r = n/2$ and middle column $c = n/2$. This takes $2n = O(n)$ evaluations.
   - Check the 4 orthogonal neighbors of $(r^*, c^*)$.
   - If $(r^*, c^*)$ is $\ge$ all neighbors, return $(r^*, c^*)$ as a local peak.
   - Otherwise, let neighbor $(r', c')$ have strictly greater value. By construction, $(r', c')$ must lie inside one of the four $n/2 \times n/2$ quadrants $Q$.
   - Recurse exclusively on quadrant $Q$.

3. **Inductive Correctness & Complexity**:
   *Invariant*: The quadrant $Q$ contains a cell $(r', c')$ whose value is strictly greater than all cells on the boundary of $Q$ (since $(r^*, c^*)$ was the maximum on the cross forming $Q$'s boundary, and $(r', c') > (r^*, c^*)$).
   Starting from $(r', c')$ and walking greedily along strictly increasing neighbors inside $Q$, the walk cannot exit $Q$ because all boundary cells have values $\le (r^*, c^*) < (r', c')$.
   Since $Q$ is finite and has no cycles on strictly increasing values, the walk must terminate at a local peak of the entire matrix $M$.
   Recurrence: $T(n) = T(n/2) + O(n)$.
   By Master Theorem Case 3 ($a=1, b=2, f(n)=n$): $T(n) = \Theta(n)$.

---

### Solution 9: Skyline Reconstruction & 3D Closest Pair

1. **Skyline Reconstruction $O(n \log n)$**:
   - Divide buildings into two halves of size $n/2$.
   - Recursively compute skylines $S_L$ and $S_R$.
   - Merge $S_L$ and $S_R$ in $O(n)$ time: sweep critical $x$-coordinates left-to-right using two pointers. Track current height $h_L$ from $S_L$ and $h_R$ from $S_R$. The combined height is $\max(h_L, h_R)$. Append $(x, \max(h_L, h_R))$ whenever the combined height changes.
   Recurrence: $T(n) = 2T(n/2) + O(n) = \Theta(n \log n)$.

2. **3D Closest Pair Packing Bound**:
   Let $\delta = \min(\delta_L, \delta_R)$. Consider points within slab $|x - x_{\text{mid}}| \le \delta$.
   For any point $p$ in the slab, any point $q$ within distance $< \delta$ must lie in a bounding box of dimensions $\delta \times 2\delta \times 2\delta$ centered along $y$ and $z$.
   Partition this box into sub-cubes of side length $s = \frac{\delta}{2}$.
   The volume of the box is $4\delta^3$. The volume of each sub-cube is $(\delta/2)^3 = \delta^3 / 8$.
   The number of sub-cubes is $\frac{4\delta^3}{\delta^3 / 8} = 32$.
   The maximum distance between any two points in the same sub-cube of side $\delta/2$ is:
   $$\text{diag} = \sqrt{(\delta/2)^2 + (\delta/2)^2 + (\delta/2)^2} = \delta \frac{\sqrt{3}}{2} \approx 0.866 \delta < \delta$$
   Because all points in the left half are at distance $\ge \delta$ and all points in the right half are at distance $\ge \delta$, by the Pigeonhole Principle, each sub-cube can contain at most $2$ points (at most one left, at most one right).
   Therefore, the bounding box can contain at most $C = 2 \times 32 = 64$ points.
   Sorting slab points by $y$ requires comparing each point with at most a constant $C$ candidates, preserving $O(n \log n)$ overall runtime.

---

### Solution 10: Akra–Bazzi Analysis and BFPRT Group-Size Sensitivity

1. **General Recurrence Derivation**:
   Input of size $n$ is divided into $\lceil n/g \rceil$ groups of size $g$.
   - Median of each group is found in $O(1)$ time ($g$ is constant).
   - Median of medians $x$ is found recursively: $T(\lceil n/g \rceil)$.
   - Elements greater than $x$: at least half the groups ($\frac{1}{2} \lceil n/g \rceil$) have medians $\ge x$. In each such group, at least $\frac{g+1}{2}$ elements are $\ge x$.
   Total elements guaranteed $\ge x$ (and symmetrically $\le x$) is:
   $$\ge \frac{1}{2} \frac{n}{g} \cdot \frac{g + 1}{2} = \frac{g + 1}{4g} n$$
   Thus, the remaining subproblem after partitioning has size at most:
   $$n - \frac{g + 1}{4g} n = \left(1 - \frac{g + 1}{4g}\right) n$$
   (Note: with ceiling corrections this is bounded by $n - \frac{g+1}{2g} n$ depending on floor/ceiling accounting).

2. **Group Size $g = 3$ Analysis via Akra–Bazzi**:
   For $g = 3$: $\frac{3+1}{4(3)} = \frac{4}{12} = \frac{1}{3}$.
   Recurrence: $T(n) \le T(n/3) + T(2n/3) + c n$.
   Akra–Bazzi characteristic equation:
   $$\left(\frac{1}{3}\right)^p + \left(\frac{2}{3}\right)^p = 1$$
   Clearly $p = 1$ satisfies $\frac{1}{3} + \frac{2}{3} = 1$.
   Akra–Bazzi theorem formula for $p = 1$:
   $$T(n) = \Theta\left(n^1 \left(1 + \int_1^n \frac{c u}{u^2} \, du\right)\right) = \Theta(n (1 + c \ln n)) = \mathbf{\Theta(n \log n)}.$$
   Groups of 3 fail to achieve linear time!

3. **Group Size $g \ge 5$ Linear Time Proof**:
   For $g = 5$: $a_1 = 1, b_1 = 1/5$; $a_2 = 1, b_2 = 7/10$.
   Sum of shrinkage factors:
   $$\sum a_i b_i = \frac{1}{5} + \frac{7}{10} = \frac{9}{10} < 1.$$
   Because $\sum a_i b_i^1 = 9/10 < 1$, the characteristic exponent $p$ satisfying $(1/5)^p + (7/10)^p = 1$ must have $p < 1$.
   For $p < 1$, $\int_1^n \frac{u}{u^{p+1}} du = \int_1^n u^{-p} du = O(n^{1 - p})$.
   Hence:
   $$T(n) = \Theta\left(n^p \cdot n^{1 - p}\right) = \mathbf{\Theta(n)}.$$
   For any odd $g \ge 5$, the sum $\frac{1}{g} + \left(1 - \frac{g+1}{4g}\right) = 1 - \frac{g - 3}{4g} < 1$, guaranteeing linear worst-case time. $\blacksquare$

---

### Solution 11: Strassen's Bilinear Invariants and Non-Commutativity Proof

1. **The 7 Strassen Products**:
   $$\begin{aligned}
   M_1 &= (A_{11} + A_{22})(B_{11} + B_{22}) \\
   M_2 &= (A_{21} + A_{22}) B_{11} \\
   M_3 &= A_{11} (B_{12} - B_{22}) \\
   M_4 &= A_{22} (B_{21} - B_{11}) \\
   M_5 &= (A_{11} + A_{12}) B_{22} \\
   M_6 &= (A_{21} - A_{11})(B_{11} + B_{12}) \\
   M_7 &= (A_{12} - A_{22})(B_{21} + B_{22})
   \end{aligned}$$

2. **Non-Commutative Algebraic Expansion**:
   - $C_{12} = M_3 + M_5$:
     $$M_3 = A_{11} B_{12} - A_{11} B_{22}$$
     $$M_5 = A_{11} B_{22} + A_{12} B_{22}$$
     Summing:
     $$M_3 + M_5 = A_{11} B_{12} - A_{11} B_{22} + A_{11} B_{22} + A_{12} B_{22} = A_{11} B_{12} + A_{12} B_{22} = C_{12}.$$
     Every $A$-term remains strictly on the left of every $B$-term! No commutativity $A B = B A$ was assumed.
   - $C_{21} = M_2 + M_4$:
     $$M_2 = A_{21} B_{11} + A_{22} B_{11}$$
     $$M_4 = A_{22} B_{21} - A_{22} B_{11}$$
     Summing:
     $$M_2 + M_4 = A_{21} B_{11} + A_{22} B_{11} + A_{22} B_{21} - A_{22} B_{11} = A_{21} B_{11} + A_{22} B_{21} = C_{21}.$$

3. **6-Multiplication Exponent**:
   If $2 \times 2$ matrix multiplication could be reduced to 6 multiplications:
   $$T(n) = 6 T(n/2) + O(n^2) \implies \omega = \log_2 6 \approx 2.58496 < 2.807.$$

---

### Solution 12: Decision-Tree $\Omega(n \log n)$ Bound for Inversions and $\Omega(n)$ Adversary for 2D Peak Finding

1. **Decision Tree $\Omega(n \log n)$ Bound**:
   Any comparison-based algorithm for sorting or determining zero inversions can be modeled as a binary decision tree where internal nodes are comparisons $A[i] < A[j]$ and leaves represent permutations.
   For an array of $n$ elements, there are $n!$ possible permutations.
   To distinguish among all possible permutations, the decision tree must have at least $n!$ reachable leaves:
   $$L \ge n!$$
   The depth $h$ of a binary tree with $L$ leaves satisfies:
   $$h \ge \log_2 L \ge \log_2(n!) = \sum_{k=1}^n \log_2 k$$
   By Stirling's approximation, $\log_2(n!) = n \log_2 n - n \log_2 e + O(\log n) = \Omega(n \log n)$.
   Hence the worst-case number of comparisons is $\Omega(n \log n)$.

2. **$\Omega(n)$ Adversary Lower Bound for 2D Peak Finding**:
   Consider an $n \times n$ matrix.
   Let an adversary initialize all entries to $0$.
   Suppose an algorithm has probed $k < n$ entries.
   Because $k < n$, by the Pigeonhole Principle, there is at least one entire column $c^*$ and at least one entire row $r^*$ that have not been probed at all!
   The adversary can place a high peak of value $10^9$ at the intersection $(r^*, c^*)$, surrounded by entries of value $10^6$ in column $c^*$ and row $r^*$, without changing the value of any probed entry (all probed entries remain $0$).
   Since the algorithm has not probed column $c^*$ or row $r^*$, it has zero information about the existence or location of $(r^*, c^*)$.
   If the algorithm halts, the adversary reveals the hidden peak.
   Therefore, any correct algorithm must probe at least one entry per column (or row), requiring:
   $$k \ge n \implies \mathbf{\Omega(n) \text{ probes}}.$$
   The central cross algorithm achieves $\Theta(n)$, so it is strictly optimal. $\blacksquare$

---

## Level 5 — Research Frontier Challenge / State-of-the-Art (Exactly 3)

### Solution 13: Fast Polynomial Convolution and Bounded-Universe 3SUM Counting via FFT

1. **Indicator Polynomial**:
   Given set $S \subset [-U, U]$, shift all values by $+U$ so that $s + U \in [0, 2U]$.
   Define polynomial:
   $$P(x) = \sum_{s \in S} x^{s + U}$$
   The degree of $P(x)$ is $2U$.

2. **Squaring via FFT**:
   Compute $P(x)^2 = P(x) \cdot P(x)$:
   - Degree of $P(x)^2$ is $4U$. Choose power of two $N \ge 4U + 1$.
   - Evaluate $P(x)$ at $N$-th roots of unity via FFT in $O(U \log U)$ time.
   - Pointwise square values: $C_k = (P(\omega_N^k))^2$ in $O(U)$ time.
   - Interpolate via Inverse FFT (IFFT) in $O(U \log U)$ time.
   The resulting polynomial is $P(x)^2 = \sum_{k=0}^{4U} c_k x^k$.
   The coefficient $c_k$ equals the number of pairs $(a, b) \in S \times S$ such that:
   $$(a + U) + (b + U) = k \implies a + b = k - 2U.$$

3. **Counting 3SUM Triples**:
   We want $a + b + c = 0 \iff a + b = -c$.
   For each $c \in S$:
   The required sum is $a + b = -c \implies k = 2U - c$.
   The number of pairs $(a, b) \in S \times S$ summing to $-c$ is exactly the coefficient $c_{2U - c}$ of $P(x)^2$!
   Subtract the duplicate cases:
   - If $a = b$: subtract 1 if $(-c)/2 \in S$.
   - If $a = c$ or $b = c$: subtract pairs where $c + b = -c \implies b = -2c$.
   Summing over all $c \in S$ counts all distinct 3SUM triples in $O(U \log U)$ time!
   When $U = O(n^{1.5})$, runtime is $O(n^{1.5} \log n)$, strictly sub-quadratic and shattering the $\Omega(n^2)$ barrier for bounded universes! $\blacksquare$

---

### Solution 14: Harvey–van der Hoeven $O(n \log n)$ Integer Multiplication & Schönhage–Strassen Frontier

1. **Historical Progression of Integer Multiplication**:
   - Primary School algorithm: $O(n^2)$.
   - Karatsuba & Ofman (1962): $O(n^{\log_2 3}) \approx O(n^{1.585})$.
   - Toom & Cook (1966): $O(n^{\log_3 5}) \approx O(n^{1.465})$.
   - Schönhage & Strassen (1971): $O(n \log n \log \log n)$ using FFT over Fermat rings $\mathbb{Z} / (2^{2^k} + 1)\mathbb{Z}$.
   - Fürer (2007): $O(n \log n \cdot 2^{O(\log^* n)})$ using roots of unity in complex approximations.
   - Harvey & van der Hoeven (2021): **$O(n \log n)$** bit complexity, published in *Annals of Mathematics*.

2. **The 1D FFT Obstacle**:
   In 1D FFT, multiplying $N$ coefficients requires primitive $N$-th roots of unity.
   If computed over modular rings $\mathbb{Z}_m$, the modulus $m$ must contain roots of unity of order $N$, forcing the word size of modular arithmetic to grow with $N$.
   This creates a nested recurrence: multiplying modular coefficients requires recursively invoking integer multiplication on chunks of size $\approx \log N$, yielding the iterated factor $\log \log n$.

3. **Multidimensional FFT over $\mathbb{C}$**:
   Harvey and van der Hoeven break this by embedding the integer multiplication into a $d$-dimensional grid (lattice) $(\mathbb{Z} / L\mathbb{Z})^d$ where $d \approx \log n / \log \log n$.
   Along each dimension, the length $L$ is extremely small ($L = O(1)$ or $O(\log \log n)$).
   Roots of unity of small order can be evaluated to high precision over the complex field $\mathbb{C}$ using fixed-point arithmetic without accumulating catastrophic rounding errors.
   The multidimensional DFT decouples the recursive depth, completely eliminating the $2^{O(\log^* n)}$ and $\log \log n$ overheads and achieving the theoretical lower bound $\Theta(n \log n)$. $\blacksquare$

---

### Solution 15: The Asymmetric Matrix Multiplication Frontier ($\omega < 2.371339$)

1. **Lower Bound $\omega \ge 2$**:
   Multiplying two $n \times n$ matrices requires reading $2n^2$ input numbers and writing $n^2$ output numbers. Any algorithm must process at least $3n^2$ entries, establishing an information-theoretic lower bound of $\Omega(n^2)$. Hence $\omega \ge 2$.

2. **Coppersmith–Winograd Laser Method (1990)**:
   Instead of directly multiplying $n \times n$ matrices, consider a small auxiliary bilinear algorithm $\mathcal{T}$ that multiplies tensors of irregular shapes with high efficiency.
   Take a large tensor power $\mathcal{T}^{\otimes k}$.
   By taking high powers, the tensor exhibits concentrated combinatorial structure.
   The *laser method* zeros out (masks) large subsets of variables using Salem-Spencer sets (sets with no 3-term arithmetic progressions) to eliminate interference and extract a large collection of disjoint matrix multiplications.

3. **2024/2025 Frontier**:
   Alman, Duan, Williams, Xu, Xu, and Zhou (SODA 2025) identified that previous applications of the laser method enforced artificial symmetry on the tensor powers.
   By analyzing *asymmetric* tensor degenerations and removing redundant intermediate terms, they bounded the exponent to:
   $$\omega < 2.371339.$$
   Crucially, Strassen's original insight—that matrix multiplication is a bilinear tensor whose rank can be strictly smaller than the product of matrix dimensions—remains the fundamental bedrock of every modern matrix multiplication algorithm. $\blacksquare$
