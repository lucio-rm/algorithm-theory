# Divide and Conquer — Complete Solutions (`solutions.md`)

**Module**: `01.01` — Divide and Conquer  
**Companion Problem Set**: [`problems.md`](problems.md)

---

## Level 0 — Foundational Mechanics & Traces

### Solution 1: Manual Trace of Merge-and-Count Inversions

#### 1. Recursion Tree and Node-by-Node Split Inversion Trace
Given $A = [6, 2, 8, 1, 5, 3, 7, 4]$:

- **Depth 3 (Leaves of size 1)**:
  Each leaf $[6], [2], [8], [1], [5], [3], [7], [4]$ returns $0$ inversions.
- **Depth 2 (Subarrays of size 2)**:
  - Merge $L=[6]$ and $R=[2]$: $2 < 6 \implies$ copy $2$, add $|L|-0 = 1$ split inversion $(6, 2)$. Output: $([2, 6], 1)$.
  - Merge $L=[8]$ and $R=[1]$: $1 < 8 \implies$ copy $1$, add $|L|-0 = 1$ split inversion $(8, 1)$. Output: $([1, 8], 1)$.
  - Merge $L=[5]$ and $R=[3]$: $3 < 5 \implies$ copy $3$, add $|L|-0 = 1$ split inversion $(5, 3)$. Output: $([3, 5], 1)$.
  - Merge $L=[7]$ and $R=[4]$: $4 < 7 \implies$ copy $4$, add $|L|-0 = 1$ split inversion $(7, 4)$. Output: $([4, 7], 1)$.
- **Depth 1 (Subarrays of size 4)**:
  - **Left child**: Merge $L=[2, 6]$ ($\text{inv}_L=1$) and $R=[1, 8]$ ($\text{inv}_R=1$):
    - Compare $L[0]=2$ vs $R[0]=1$: $1 < 2 \implies$ copy $1$, add $2 - 0 = 2$ split inversions: $(2,1), (6,1)$.
    - Compare $L[0]=2$ vs $R[1]=8$: copy $2$.
    - Compare $L[1]=6$ vs $R[1]=8$: copy $6$, then $8$.
    - Total for left half: $\text{inv}_L + \text{inv}_R + \text{inv}_{\text{split}} = 1 + 1 + 2 = 4$, sorted $[1, 2, 6, 8]$.
  - **Right child**: Merge $L=[3, 5]$ ($\text{inv}_L=1$) and $R=[4, 7]$ ($\text{inv}_R=1$):
    - Compare $L[0]=3$ vs $R[0]=4$: copy $3$ ($i=1$).
    - Compare $L[1]=5$ vs $R[0]=4$: $4 < 5 \implies$ copy $4$, add $2 - 1 = 1$ split inversion: $(5,4)$.
    - Copy $5$, then $7$.
    - Total for right half: $1 + 1 + 1 = 3$, sorted $[3, 4, 5, 7]$.
- **Depth 0 (Root of size 8)**:
  - Merge $L=[1, 2, 6, 8]$ ($\text{inv}_L=4$) and $R=[3, 4, 5, 7]$ ($\text{inv}_R=3$):
    - $L[0]=1 \le R[0]=3 \implies$ copy $1$ ($i=1$).
    - $L[1]=2 \le R[0]=3 \implies$ copy $2$ ($i=2$).
    - $L[2]=6 > R[0]=3 \implies$ copy $3$, add $4 - 2 = 2$ split inversions: $(6,3), (8,3)$.
    - $L[2]=6 > R[1]=4 \implies$ copy $4$, add $4 - 2 = 2$ split inversions: $(6,4), (8,4)$.
    - $L[2]=6 > R[2]=5 \implies$ copy $5$, add $4 - 2 = 2$ split inversions: $(6,5), (8,5)$.
    - $L[2]=6 \le R[3]=7 \implies$ copy $6$ ($i=3$).
    - $L[3]=8 > R[3]=7 \implies$ copy $7$, add $4 - 3 = 1$ split inversion: $(8,7)$.
    - Copy $8$.
    - Root split inversions: $2 + 2 + 2 + 1 = 7$.
  - **Grand Total**: $4 + 3 + 7 = \mathbf{14}$ inversions.

#### 2. Verification by Direct Enumeration
Inversions in $[6, 2, 8, 1, 5, 3, 7, 4]$:
- Starting with $6$: $(6,2), (6,1), (6,5), (6,3), (6,4)$ (5)
- Starting with $2$: $(2,1)$ (1)
- Starting with $8$: $(8,1), (8,5), (8,3), (8,7), (8,4)$ (5)
- Starting with $1$: none (0)
- Starting with $5$: $(5,3), (5,4)$ (2)
- Starting with $3$: none (0)
- Starting with $7$: $(7,4)$ (1)
Sum: $5 + 1 + 5 + 0 + 2 + 0 + 1 = 14$. Exact match! $\blacksquare$

---

### Solution 2: Master Theorem Classification and Non-Master Traps

1. **$T_1(n) = 9\,T_1(n/3) + n^2$**:
   - $a = 9, b = 3 \implies n^{\log_3 9} = n^2$. Since $f(n) = n^2 = \Theta(n^{\log_3 9} \log^0 n)$, **Master Theorem Case 2 ($k=0$)** applies:
     $$T_1(n) = \Theta(n^2 \log n).$$
2. **$T_2(n) = 8\,T_2(n/2) + n^2 \log^3 n$**:
   - $a = 8, b = 2 \implies n^{\log_2 8} = n^3$. Since $f(n) = n^2 \log^3 n = O(n^{3 - \epsilon})$ for any $\epsilon \in (0, 1)$ (e.g., $\epsilon = 0.5$), **Master Theorem Case 1** applies:
     $$T_2(n) = \Theta(n^3).$$
3. **$T_3(n) = 3\,T_3(n/4) + n \log n$**:
   - $a = 3, b = 4 \implies n^{\log_4 3} \approx n^{0.7925}$. Since $f(n) = n \log n = \Omega(n^{\log_4 3 + \epsilon})$ for $\epsilon = 0.2$, and the regularity condition holds ($3 (n/4) \log(n/4) \le \frac{3}{4} n \log n = c\,f(n)$ with $c = 3/4 < 1$), **Master Theorem Case 3** applies:
     $$T_3(n) = \Theta(n \log n).$$
4. **$T_4(n) = 2\,T_4(n/2) + n \log^2 n$**:
   - $a = 2, b = 2 \implies n^{\log_2 2} = n^1$. Since $f(n) = n \log^2 n = \Theta(n^{\log_2 2} \log^k n)$ with $k = 2$, **Generalized Master Theorem Case 2 ($k=2$)** applies:
     $$T_4(n) = \Theta(n \log^3 n).$$
5. **$T_5(n) = 2\,T_5(n/2) + \frac{n}{\log n}$**:
   - **Master Theorem does NOT apply**: $n^{\log_2 2} = n$, and $f(n) = n/\log n$ is asymptotically smaller than $n$, but **not polynomially smaller** ($\frac{n/\log n}{n} = \frac{1}{\log n} \ne O(n^{-\epsilon})$ for any $\epsilon > 0$).
   - **Recursion Tree Derivation**: At depth $j \in \{0, \dots, \log_2 n - 1\}$, there are $2^j$ subproblems of size $n/2^j$, contributing:
     $$2^j \frac{n / 2^j}{\log_2(n / 2^j)} = \frac{n}{\log_2 n - j}.$$
     Summing from $j = 0$ to $\log_2 n - 1$ (and substituting $i = \log_2 n - j$) yields the Harmonic series $H_{\log_2 n}$:
     $$T_5(n) = \Theta(n) + n \sum_{i=1}^{\log_2 n} \frac{1}{i} = \Theta(n \log \log n).$$
6. **$T_6(n) = 2\,T_6(n/2) + n(2 - \cos n)$**:
   - Note that Since $\cos n \in [-1, 1]$, we have $n \le f(n) \le 3n$, so $f(n) = \Theta(n) = \Theta(n^{\log_2 2})$. Therefore **Master Theorem Case 2 ($k=0$)** *does* apply (since Case 2 only requires $c_1 n^{\log_b a} \le f(n) \le c_2 n^{\log_b a}$, not regularity!), giving $T_6(n) = \Theta(n \log n)$. *(By contrast, if the recurrence were $T(n) = \frac{1}{2} T(n/2) + n(2 - \cos n)$, where $n^{\log_2(1/2)} = n^{-1}$, it would fall in the polynomial range of Case 3 but fail the regularity condition $a f(n/b) \le c f(n)$ whenever $\cos n \approx 1$ and $\cos(n/2) \approx -1$.)*
7. **$T_7(n) = T_7(n - 1) + n$**:
   - **Master Theorem does NOT apply**: The reduction $n \to n - 1$ is additive (decrease-by-one), not multiplicative ($n/b$). Unrolling the recurrence gives the arithmetic series $\sum_{k=1}^n k = \frac{n(n+1)}{2} = \Theta(n^2)$. $\blacksquare$

---

## Level 1 — Mathematical Modeling & Logarithmic Prune-and-Search

### Solution 3: First Failing Regression Test and Integer Square Root

#### Part 1: First Failing Regression Test (`[1, 1, ..., 0, 0]`)
- **Algorithm & Invariant**: Let `first_zero(A, lo, hi)` search the subarray $A[\text{lo}..\text{hi}]$. Let $m = \lfloor(\text{lo} + \text{hi})/2\rfloor$:
  - If $A[m] == 1$, by monotonicity every element $A[\text{lo}..m]$ is $1$, so the first $0$ (if any) must reside in $A[m+1..\text{hi}]$.
  - If $A[m] == 0$, by monotonicity every element $A[m+1..\text{hi}]$ is also $0$, so $m$ is a candidate and the first $0$ must reside in $A[\text{lo}..m]$.
- **Complexity**: Each call performs $O(1)$ work and makes $a = 1$ recursive call of size $n/b = n/2$. By Master Theorem Case 2 ($a = 1, b = 2 \implies n^{\log_2 1} = n^0 = 1$, $f(n) = \Theta(1)$):
  $$T(n) = T(n/2) + \Theta(1) = \Theta(\log n).$$

#### Part 2: Integer Square Root $\lfloor \sqrt{n} \rfloor$
- **Algorithm**: The function $g(x) = x^2$ is strictly increasing on $[0, n]$. Thus $\lfloor \sqrt{n} \rfloor = \max\{x \in \{0, \dots, n\} : x^2 \le n\}$. Binary search over $[0, \lfloor n/2 \rfloor + 1]$ finds this threshold in $\Theta(\log n)$ steps.
- **Bit-Length Nuance**: In terms of the numeric value $n$, the number of steps is $\Theta(\log n)$. Since the binary representation of $n$ has $B = \lfloor \log_2 n \rfloor + 1$ bits, $\Theta(\log n) = \Theta(B)$ iterations, which is **linear (polynomial)** in the input bit-length $B$!

```python
def find_first_zero_rec(arr: list[int], lo: int = 0, hi: int | None = None) -> int:
    if hi is None:
        hi = len(arr) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if arr[mid] == 0:
        left_res = find_first_zero_rec(arr, lo, mid - 1)
        return left_res if left_res != -1 else mid
    return find_first_zero_rec(arr, mid + 1, hi)
```

---

### Solution 4: Unique Duplicate in a Shifted Sorted Array and Minimum Excluded Value (`MEX`)

#### Part 1: Unique Duplicate in $O(\log n)$
- **Mathematical Invariant**: Since $A$ is sorted in ascending order and contains contiguous integers starting at $A[0]$ with exactly one duplicate at some index $p \in \{1, \dots, n-1\}$:
  - For all $i < p$: $A[i] = A[0] + i$.
  - For all $i \ge p$: $A[i] = A[0] + i - 1$.
- **Divide and Conquer Step**: At $m = \lfloor(\text{lo}+\text{hi})/2\rfloor$, test whether $A[m] == A[0] + m$:
  - If true, the duplicate lies strictly to the right ($p > m$), so recurse on $[m+1..\text{hi}]$.
  - If false ($A[m] == A[0] + m - 1$), check if $A[m] == A[m-1]$; if so, return $A[m]$, otherwise recurse on $[\text{lo}..m-1]$.
- **Complexity**: $T(n) = T(n/2) + \Theta(1) = \Theta(\log n)$ by Master Theorem Case 2.

#### Part 2: Minimum Excluded Non-Negative Integer (`MEX`) in $O(\log n)$
- **Mathematical Invariant**: Since $A$ contains distinct non-negative integers in strictly increasing order ($0 \le A[0] < A[1] < \dots < A[n-1]$), we always have $A[i] \ge i$ for every index $i$:
  - $A[i] == i \iff$ every integer $0, 1, \dots, i$ is present in $A[0..i]$, so $\text{MEX}(A) > i$.
  - $A[i] > i \iff$ at least one integer in $\{0, 1, \dots, i\}$ is missing from $A[0..i]$, so $\text{MEX}(A) \le i$.
  Furthermore, the first index $i^*$ where $A[i^*] > i^*$ equals $\text{MEX}(A)$ itself (or $n$ if $A[i] = i$ for all $i$).
- **Complexity**: $T(n) = T(n/2) + \Theta(1) = \Theta(\log n)$.

```python
def find_unique_duplicate(arr: list[int]) -> int:
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if mid > 0 and arr[mid] == arr[mid - 1]:
            return arr[mid]
        if arr[mid] == arr[0] + mid:
            lo = mid + 1
        else:
            hi = mid - 1
    raise ValueError("No duplicate found.")


def minimum_excluded(arr: list[int]) -> int:
    lo, hi = 0, len(arr) - 1
    ans = len(arr)
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] > mid:
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ans
```

---

### Solution 5: Unimodal Array Peak Finding and Discrete Bolzano Root Finding

#### Part 1: Unimodal Array Peak in $O(\log n)$
- **Correctness Proof**: In a unimodal array $A$ with unique peak index $p$, the discrete derivative $\Delta(i) = A[i+1] - A[i]$ is strictly positive for $i < p$ and strictly negative for $i \ge p$. At $m = \lfloor(\text{lo}+\text{hi})/2\rfloor$:
  - If $A[m] < A[m+1]$, then $m < p$, so the peak lies in $[m+1..\text{hi}]$.
  - If $A[m] > A[m+1]$, then $m \ge p$, so the peak lies in $[\text{lo}..m]$.
  This halves the search interval in $O(1)$ time, yielding $T(n) = T(n/2) + \Theta(1) = \Theta(\log n)$ by Master Theorem Case 2.

#### Part 2: Discrete Bolzano Bisection in $O(\log(b - a))$
- **Correctness Proof**: Maintain the loop invariant that $f(\text{lo}) \cdot f(\text{hi}) \le 0$ on $[\text{lo}, \text{hi}]$. At $m = \lfloor(\text{lo}+\text{hi})/2\rfloor$:
  - If $f(m) == 0$, return $m$.
  - If $f(\text{lo}) \cdot f(m) < 0$, set $\text{hi} = m$; otherwise $f(m) \cdot f(\text{hi}) < 0$, so set $\text{lo} = m$.
  Since the interval length $L = b - a$ halves at each step, after at most $\lceil \log_2(b - a) \rceil$ oracle queries the interval shrinks to length $1$ (or hits $f(m)=0$).

```python
def bolzano_discrete_root(f: Callable[[int], int], a: int, b: int) -> int:
    if f(a) == 0:
        return a
    if f(b) == 0:
        return b
    lo, hi = a, b
    while lo <= hi:
        mid = (lo + hi) // 2
        val = f(mid)
        if val == 0:
            return mid
        if (f(lo) < 0 < val) or (f(lo) > 0 > val):
            hi = mid - 1
        else:
            lo = mid + 1
    return lo
```

---

## Level 2 — Algorithm Construction & Elementary Proofs

### Solution 6: Maximum Contiguous Subarray Sum ($O(n \log n)$ D&C vs. $O(n)$ Strengthened D&C)

#### 1. Classical $O(n \log n)$ Divide-and-Conquer
Any contiguous subarray $A[i..j] \subseteq A[l..r]$ satisfies one of three mutually exclusive cases around $m = \lfloor(l+r)/2\rfloor$:
1. $l \le i \le j \le m$ (entirely in left half),
2. $m+1 \le i \le j \le r$ (entirely in right half),
3. $l \le i \le m < j \le r$ (crosses the midpoint).

Since a crossing subarray decomposes into $A[i..m]$ (a suffix of the left half) and $A[m+1..j]$ (a prefix of the right half), and addition is monotone, the maximum crossing sum is the sum of the maximum suffix of $A[l..m]$ and the maximum prefix of $A[m+1..r]$, found in $\Theta(r - l + 1) = \Theta(n)$ time. Thus $T(n) = 2T(n/2) + \Theta(n) = \Theta(n \log n)$ by Master Theorem Case 2.

#### 2. Strengthened $O(n)$ Divide-and-Conquer
Instead of scanning from $m$ outward in $\Theta(n)$ time, each recursive call on $I = A[l..r]$ returns the 4-tuple:
- $S(I)$: total sum of $I$,
- $P(I)$: maximum prefix sum of $I$,
- $Q(I)$: maximum suffix sum of $I$,
- $M(I)$: maximum contiguous subarray sum of $I$.

Given the 4-tuples of $L = A[l..m]$ and $R = A[m+1..r]$, we combine them in **$O(1)$ time**:
$$\begin{aligned}
S(I) &= S(L) + S(R), \\
P(I) &= \max\big(P(L),\; S(L) + P(R)\big), \\
Q(I) &= \max\big(Q(R),\; Q(L) + S(R)\big), \\
M(I) &= \max\big(M(L),\; M(R),\; Q(L) + P(R)\big).
\end{aligned}$$
- **Master Theorem Analysis**: Now $a = 2, b = 2$, and $f(n) = \Theta(1) = O(n^{\log_2 2 - 1})$. By **Case 1 of the Master Theorem**, $T(n) = 2T(n/2) + \Theta(1) = \Theta(n^{\log_2 2}) = \Theta(n)$!

```python
def max_subarray_dc_linear(arr: list[int]) -> int:
    def _rec(lo: int, hi: int) -> tuple[int, int, int, int]:
        if lo == hi:
            v = arr[lo]
            return v, v, v, v
        mid = (lo + hi) // 2
        s_l, p_l, q_l, m_l = _rec(lo, mid)
        s_r, p_r, q_r, m_r = _rec(mid + 1, hi)
        s = s_l + s_r
        p = max(p_l, s_l + p_r)
        q = max(q_r, q_l + s_r)
        m = max(m_l, m_r, q_l + p_r)
        return s, p, q, m

    if not arr:
        return 0
    return _rec(0, len(arr) - 1)[3]
```

---

### Solution 7: Relative Inversions Between Two Permutations

#### Mathematical Derivation and Correctness
Let $\sigma_A: \{x_1, \dots, x_n\} \to \{0, 1, \dots, n-1\}$ be the bijection mapping each element $x = A[i]$ to its index $i$ in $A$. Define the transformed array $C[0..n-1]$ by:
$$C[j] = \sigma_A(B[j]) \qquad \text{for } j = 0, \dots, n-1.$$
Then for any pair of indices $0 \le j_1 < j_2 < n$ in $B$, the elements $u = B[j_1]$ and $v = B[j_2]$ appear in the order $(u, v)$ in $B$. They appear in the opposite order $(v, u)$ in $A$ if and only if $\sigma_A(u) > \sigma_A(v)$, i.e., $C[j_1] > C[j_2]$. Thus, relative inversions between $A$ and $B$ are in exact $1$-to-$1$ correspondence with standard inversions of $C$.

#### Complexity Analysis
- Constructing $\sigma_A$ (via a hash map, or via binary search in $A$ if $A$ is already sorted in $O(n \log n)$ time) and building $C$ takes $O(n)$ (or $O(n \log n)$) time.
- Running `count_inversions(C)` satisfies $T(n) = 2T(n/2) + \Theta(n) = \Theta(n \log n)$ time and $\Theta(n)$ space.
- Reference implementation: `count_relative_inversions` in [`python/divide_and_conquer.py`](../python/divide_and_conquer.py). $\blacksquare$

---

### Solution 8: Fast Exponentiation of Affine Transformations and $k$-Step Graph Walks

#### Part 1: $n$-Fold Composition of Affine Functions $f^{(n)}(c)$
Let $\mathcal{A} = \{(a, b) \in \mathbb{R}^2\}$ represent affine functions $f_{a,b}(x) = ax + b$. Composition $(a_1, b_1) \circ (a_2, b_2) = (a_1 a_2, a_1 b_2 + b_1)$ is associative (it is isomorphic to multiplication of upper-triangular $2 \times 2$ matrices $\begin{pmatrix} a & b \\ 0 & 1 \end{pmatrix}$) with identity $(1, 0)$. Therefore:
$$(a, b)^{(n)} = \begin{cases}
(1, 0) & \text{if } n = 0, \\
\big((a, b)^{(\lfloor n/2 \rfloor)}\big) \circ \big((a, b)^{(\lfloor n/2 \rfloor)}\big) & \text{if } n \text{ is even}, \\
(a, b) \circ (a, b)^{(n-1)} & \text{if } n \text{ is odd}.
\end{cases}$$
Computing $h = (a, b)^{(\lfloor n/2 \rfloor)}$ **once** and composing $h \circ h$ in $O(1)$ arithmetic operations gives $T(n) = T(\lfloor n/2 \rfloor) + \Theta(1) = \Theta(\log n)$.

#### Part 2: $k$-Step Walks in a Graph via Matrix Exponentiation
By induction on $k$, the $(i, j)$ entry of $A^k$ equals $\sum_{v_1, \dots, v_{k-1}} A_{i, v_1} A_{v_1, v_2} \cdots A_{v_{k-1}, j}$, which counts the exact number of directed walks of length $k$ from $i$ to $j$. Summing all $n^2$ entries of $A^k$ gives the total number of $k$-step walks.

- **Complexity & Why the Master Theorem Does Not Directly Apply to $n$**:
  In `_mat_pow(A, k)`, the matrix dimension $n$ **does not shrink** in recursive calls—only the exponent $k$ halves ($k \to \lfloor k/2 \rfloor$). Therefore, the Master Theorem cannot be applied with respect to $n$. However, if we fix $n$ and treat $M(n) = \Theta(n^{\log_2 7})$ as the cost of one call to `multiply_matrices`, the recurrence with respect to $k$ is:
  $$T(n, k) = T(n, \lfloor k/2 \rfloor) + \Theta(n^{\log_2 7}).$$
  Applying Case 2 of the Master Theorem with respect to $k$ ($a = 1, b = 2 \implies k^{\log_2 1} = 1$, combine cost $1 \cdot M(n)$), or unrolling the $\lfloor \log_2 k \rfloor$ levels directly, yields:
  $$T(n, k) = \Theta\!\left(n^{\log_2 7} \log k\right) + \Theta(n^2) = \Theta\!\left(n^{\log_2 7} \log k\right).$$

```python
def affine_power_eval(a: float, b: float, c: float, n: int) -> float:
    def _compose(f1: tuple[float, float], f2: tuple[float, float]) -> tuple[float, float]:
        return f1[0] * f2[0], f1[0] * f2[1] + f1[1]

    def _pow(base: tuple[float, float], exp: int) -> tuple[float, float]:
        if exp == 0:
            return 1.0, 0.0
        half = _pow(base, exp // 2)
        sq = _compose(half, half)
        return _compose(base, sq) if exp % 2 == 1 else sq

    an, bn = _pow((a, b), n)
    return an * c + bn
```

---

### Solution 9: Counterfeit Crown Jewel on a Two-Pan Balance Scale

#### 1. Three-Way Divide and Conquer Design
Given a sub-collection of $m$ jewels at indices $[l..r]$:
- If $m == 1$, return $l$.
- Let $s = \lfloor m / 3 \rfloor \ge 1$ (or $s = 1$ when $m = 2$). Partition $[l..r]$ into three disjoint groups:
  - $G_1 = [l \dots l + s - 1]$ (size $s$),
  - $G_2 = [l + s \dots l + 2s - 1]$ (size $s$),
  - $G_3 = [l + 2s \dots r]$ (size $m - 2s \in \{s, s+1, s+2\}$).
- Call `res = balance(G_1, G_2)` once:
  - If `res > 0`, the heavy jewel is in $G_1$; recurse on $G_1$.
  - If `res < 0`, the heavy jewel is in $G_2$; recurse on $G_2$.
  - If `res == 0`, both $G_1$ and $G_2$ contain only imitations, so the heavy jewel must be in $G_3$; recurse on $G_3$.

#### 2. Complexity Analysis
- **Number of Weighings $W(n)$**: $W(n) = W(\lceil n/3 \rceil) + 1 \implies W(n) = \lceil \log_3 n \rceil = \Theta(\log n)$ oracle calls (strictly optimal by the ternary decision tree lower bound $3^W \ge n$).
- **Total Time Complexity $T(n)$**:
  - If the oracle accepts index ranges $(l_1, r_1)$ in $O(1)$ time, $T(n) = T(n/3) + \Theta(1) = \Theta(\log n)$.
  - If slicing copies elements to pass into `balance(G_1, G_2)` in $\Theta(n)$ time, then by **Master Theorem Case 3** ($a = 1, b = 3 \implies n^{\log_3 1} = 1$, $f(n) = \Theta(n)$ with regularity $1 \cdot (n/3) \le \frac{1}{3} n$), $T(n) = T(n/3) + \Theta(n) = \Theta(n)$. $\blacksquare$

---

## Level 3 — Non-Trivial Design & Tight Analysis

### Solution 10: Local Minimum in a Complete Binary Tree in $O(\log n)$ Probes

#### 1. Proof of Existence
Every finite graph $G=(V,E)$ with distinct vertex weights has at least one local minimum: namely, the vertex $v^* = \arg\min_{v \in V} x_v$ achieving the global minimum weight has $x_{v^*} < x_u$ for all $u \in V \setminus \{v^*\}$, and in particular for all its neighbors.

#### 2. Algorithm and Boundary Invariant Proof
Start at `curr = root`. At each step, compare $x_{\text{curr}}$ with the values of its existing children (`left` and `right`):
- If $x_{\text{curr}}$ is smaller than all existing children, return `curr`.
- Otherwise, let `next_node` be the child of `curr` with the smallest value ($x_{\text{next\_node}} < x_{\text{curr}}$), and recurse on `next_node`.

**Proof of the Boundary Invariant**:
We prove by induction on depth $d$ of `curr` that whenever the algorithm visits `curr` (with parent $p$, if $d > 0$), **either `curr` is the root ($d=0$) or $x_{\text{curr}} < x_p$**.
- *Base Case ($d=0$)*: `curr` is the root and has no parent.
- *Inductive Step*: When moving from `curr` to `next_node`, we explicitly chose `next_node` because $x_{\text{next\_node}} < x_{\text{curr}}$. Since `curr` is the parent of `next_node`, the invariant $x_{\text{next\_node}} < x_{\text{parent}(\text{next\_node})}$ holds at depth $d+1$!
- *Termination*: When the algorithm stops at `curr` because $x_{\text{curr}} < x_{\text{left}}$ and $x_{\text{curr}} < x_{\text{right}}$ (or `curr` is a leaf), the invariant simultaneously guarantees $x_{\text{curr}} < x_{\text{parent}}$. Thus `curr` is strictly smaller than **all** of its neighbors in $T$!

#### 3. Complexity Analysis
A complete binary tree with $n$ nodes has height $\lfloor \log_2 n \rfloor$. At each depth, the algorithm probes at most $2$ children in $O(1)$ time and descends one level:
$$T(n) = T(n/2) + \Theta(1) = \Theta(\log n). \quad \blacksquare$$

---

### Solution 11: Majority Element ($> n/2$ and $> 2n/3$) via Pure Divide and Conquer

#### Part 1: $O(n \log n)$ Divide-and-Conquer
- **Lemma**: If $x$ appears $> n/2$ times in $A[0..n-1]$, then $x$ must appear $> \lfloor n/2 \rfloor / 2$ times in $A_L = A[0..\lfloor n/2 \rfloor - 1]$ **or** $> \lceil n/2 \rceil / 2$ times in $A_R = A[\lfloor n/2 \rfloor..n-1]$ (by contradiction: if $c_L \le |A_L|/2$ and $c_R \le |A_R|/2$, then $c_L + c_R \le n/2$).
- **Algorithm**: Recursively obtain the majority candidate $m_L$ of $A_L$ and $m_R$ of $A_R$. Count the occurrences of $m_L$ and $m_R$ across $A$ in $2n = \Theta(n)$ equality tests.
- **Complexity**: $T(n) = 2T(n/2) + \Theta(n) = \Theta(n \log n)$ by Master Theorem Case 2.

#### Part 2: $O(n)$ Pairwise-Elimination Divide-and-Conquer
- **Algorithm**:
  1. Base cases: If $n = 0$, return `None`; if $n = 1$, return $A[0]$.
  2. Pair elements $(A[0], A[1]), (A[2], A[3]), \dots, (A[2m-2], A[2m-1])$ where $m = \lfloor n/2 \rfloor$. For each pair, if $A[2i] == A[2i+1]$, append $A[2i]$ to a new array $A'$; if $A[2i] \ne A[2i+1]$, discard both.
  3. Recursively find the candidate $c = \text{candidate}(A')$.
  4. If $c$ is `None` and $n$ is odd, set $c = A[n-1]$. (At the top level, count occurrences of $c$ in $A$ in $O(n)$ time to verify $> n/2$).
- **Proof of Invariant**: Suppose $x$ is the majority element of $A$ (occurring $> n/2$ times).
  - If $n$ is even (or $n$ is odd and $A[n-1] \ne x$), then $x$ occurs strictly more than half the time among the $2m$ paired elements. Every discarded heterogeneous pair $(u, v)$ removes at most one $x$ and at least one non-$x$, so $x$ remains the strict majority among all surviving identical pairs $(w, w)$, and therefore $x$ is the strict majority of $A'$.
  - If $n$ is odd and $A[n-1] == x$, then either $x$ is already the strict majority of the first $n-1$ elements (and hence returned by $\text{candidate}(A')$), or $x$ tied in the first $n-1$ elements so $\text{candidate}(A')$ may return `None`, in which case step 4 tests $A[n-1] = x$!
- **Complexity**: $|A'| \le \lfloor n/2 \rfloor$ and only **one** recursive call is made with $\Theta(n)$ pairing work! By Master Theorem Case 3 ($a = 1, b = 2, f(n) = \Theta(n)$):
  $$T(n) = T(\lfloor n/2 \rfloor) + \Theta(n) = \Theta(n).$$

#### Part 3: $> 2n/3$ Super-Majority in $O(n)$
The exact same algorithm works! Since any element appearing $> 2n/3$ times also appears $> n/2$ times, the $> n/2$ candidate finder returns the unique candidate in $\Theta(n)$ time, and the final verification pass simply checks `count > (2 * n) // 3` in $\Theta(n)$ time.

```python
def majority_element_dc_linear(arr: list[int]) -> bool:
    def _find_candidate(items: list[int]) -> int | None:
        n = len(items)
        if n == 0:
            return None
        if n == 1:
            return items[0]
        reduced = [items[i] for i in range(0, n - 1, 2) if items[i] == items[i + 1]]
        cand = _find_candidate(reduced)
        if cand is not None and items.count(cand) > n // 2:
            return cand
        if n % 2 == 1 and items.count(items[-1]) > n // 2:
            return items[-1]
        return None

    return _find_candidate(arr) is not None
```

---

### Solution 12: Pooled Group Testing (PCR Screening) under Sparse Positivity

#### 1. Algorithm Design
1. First test the entire population `pcr(P)`. If `False`, return `[]`.
2. In the recursive helper `find_positives(group)` (which is called **only when `group` is already known to contain at least one positive**):
   - If `len(group) == 1`, return `group`.
   - Split `group` into `left` and `right` halves.
   - Test `left_pos = pcr(left)`:
     - If `left_pos` is `False`, then because `group` contains $\ge 1$ positive and `left` has $0$, **`right` is guaranteed to be positive without testing `right`!** Return `find_positives(right)`.
     - If `left_pos` is `True`, recursively search `left`, and also test `pcr(right)` to see whether `right` must be searched as well.

#### 2. Complexity Analysis for $k = 1$ and General $k$
- **Case $k = 1$**: At each level of the recursion tree, if `left` tests negative (1 test), we recurse on `right` with $0$ additional tests; if `left` tests positive (1 test), `right` tests negative (1 test), giving at most $2$ tests per level across $\lceil \log_2 n \rceil$ levels: $1 + 2\lceil \log_2 n \rceil = \Theta(\log n)$ tests.
- **General $1 \le k \le n$**:
  Consider the binary recursion tree of height $\lceil \log_2 n \rceil$. An internal node is expanded **if and only if** its subarray contains at least one of the $k$ positive individuals:
  - For levels $j = 0, 1, \dots, \lfloor \log_2 k \rfloor$, there are at most $2^j$ nodes in total, costing at most $\sum_{j=0}^{\lfloor \log_2 k \rfloor} 2 \cdot 2^j \le 4k = O(k)$ tests.
  - For each of the remaining $\lceil \log_2 n \rceil - \lfloor \log_2 k \rfloor = \lceil \log_2(n/k) \rceil$ levels, at most $k$ nodes can contain a positive individual, so at most $2k$ tests are performed per level.
  - Summing both regimes yields:
    $$\text{Total Tests} \le O(k) + 2k \log_2\!\left(\frac{n}{k}\right) = O\!\left(k \log\frac{n}{k} + k\right). \quad \blacksquare$$

---

### Solution 13: $k$-th Smallest Element in Two Sorted Arrays in $O(\log k)$ Time

#### Algorithm and Correctness Proof
Let `kth_sorted(A, offset_a, m, B, offset_b, n, k)` find the $k$-th smallest element ($1 \le k \le m+n$):
1. Ensure $m \le n$ by swapping $A$ and $B$ if $m > n$.
2. Base cases:
   - If $m == 0$, return $B[\text{offset\_b} + k - 1]$.
   - If $k == 1$, return $\min(A[\text{offset\_a}], B[\text{offset\_b}])$.
3. Let $i = \min(m, \lfloor k/2 \rfloor)$ and $j = k - i$. Compare $x = A[\text{offset\_a} + i - 1]$ and $y = B[\text{offset\_b} + j - 1]$:
   - **Case $x \le y$**: Since $A$ and $B$ are sorted, any element in $A[\text{offset\_a} \dots \text{offset\_a} + i - 1]$ can be greater than at most $(i - 1)$ elements of $A$ and at most $(j - 1)$ elements of $B$. That is at most $(i - 1) + (j - 1) = k - 2$ elements in total, so none of the first $i$ elements of $A$ (except possibly $x$ if $i+j=k$ and $x=y$, which is still safe to discard if we reduce $k \leftarrow k - i$ because $y$ remains) can be the $k$-th smallest element! Conversely, no element in $B$ after index $j-1$ can lie among the $k$ smallest if we keep $B$, so we discard the first $i$ elements of $A$ and set $k \leftarrow k - i$.
   - **Case $x > y$**: By symmetry, discard the first $j$ elements of $B$ and set $k \leftarrow k - j$.

#### Complexity
At each step, $k$ decreases to $k - \lfloor k/2 \rfloor = \lceil k/2 \rceil$ (or $m$ becomes $0$ in 1 step), so $T(k) = T(\lceil k/2 \rceil) + \Theta(1) = \Theta(\log(\min(m, n, k)))$ time and $\Theta(1)$ auxiliary space.

```python
def kth_in_two_sorted(a: list[int], b: list[int], k: int) -> int:
    oa, m = 0, len(a)
    ob, n = 0, len(b)
    while True:
        if m > n:
            a, b, oa, ob, m, n = b, a, ob, oa, n, m
        if m == 0:
            return b[ob + k - 1]
        if k == 1:
            return min(a[oa], b[ob])
        i = min(m, k // 2)
        j = k - i
        if a[oa + i - 1] <= b[ob + j - 1]:
            oa += i
            m -= i
            k -= i
        else:
            ob += j
            n -= j
            k -= j
```

---

## Level 4 — Advanced Techniques, Reductions & Synthesis

### Solution 14: 2D Grid Local Maximum in Optimal $O(n)$ Time

#### 1. Why Column-Halving Only Gives $\Theta(n \log n)$
If we only halve the number of columns ($C \to C/2$) while scanning all $n$ rows at every step, the recurrence is:
$$T_{\text{col}}(n, C) = T_{\text{col}}(n, C/2) + \Theta(n) \implies T_{\text{col}}(n, n) = \sum_{j=0}^{\log_2 n} \Theta(n) = \Theta(n \log n).$$
Here the parameter $n$ (number of rows) is invariant across recursive calls!

#### 2. Counterexample to Naive Quadrant / Alternating Halving Without Boundary Memory
Suppose we inspect the central cross (middle row $r_m$ and middle column $c_m$), find its maximum $x$ at $(r_m, c^*)$, see a larger neighbor $y > x$ at $(r_m - 1, c^*)$ in the top-right quadrant, and recurse into the top-right quadrant **forgetting $x$**. Inside the top-right quadrant, we inspect its new middle column, whose maximum $z$ might be **strictly smaller than $x$** ($z < x < y$)! Walking uphill from $z$ can then walk right back onto the old boundary at a value $< x$, where its neighbor outside the quadrant is larger—so the point returned is **not** a local maximum of the full matrix $M$!

#### 3. Optimal $\Theta(n)$ Window-Frame & Cross Algorithm
Maintain a subgrid window $W = [r_0..r_1] \times [c_0..c_1]$ of size $m \times m$ together with the coordinates `best_pos` of the maximum value on the **outer boundary frame** of $W$, establishing the invariant:
> **Frame Invariant**: $\max_{(r,c) \in W} M[r][c] \ge M[\text{best\_pos}] > \text{all neighbors of } W \text{ outside } W$.

At each step of size $m \times m$:
1. Scan the central cross (row $r_{\text{mid}} = (r_0+r_1)//2$ and column $c_{\text{mid}} = (c_0+c_1)//2$) and the outer frame of $W$ in $\Theta(m)$ time. Let $p^* = (r^*, c^*)$ be the cell with the maximum value among `best_pos`, the frame, and the central cross.
2. If $p^*$ is greater than all 4 of its orthogonal neighbors in $M$, return $p^*$!
3. Otherwise, let $q = (r', c')$ be the largest neighbor of $p^*$. Because $p^*$ was the maximum of the entire frame and central cross, $q$ **must lie strictly inside one of the four sub-quadrants** $Q \subset W$ of size $(m/2) \times (m/2)$, and $p^*$ lies on the boundary frame of $Q$!
4. Recurse on that single quadrant $Q$ with `best_pos = p*`.

- **Master Theorem Proof of $\Theta(n)$**:
  Now **both** dimensions of the window halve ($m \to m/2$) at every step, and the cross + frame scan inspects at most $6m = \Theta(m)$ cells:
  $$T(m) = 1 \cdot T(m/2) + \Theta(m).$$
  By **Master Theorem Case 3** ($a = 1, b = 2 \implies m^{\log_2 1} = 1$, $f(m) = \Theta(m)$ with $1 \cdot (m/2) \le \frac{1}{2}m$):
  $$T(n) = \Theta(n). \quad \blacksquare$$

```python
def find_peak_2d_linear(grid: list[list[int]]) -> tuple[int, int]:
    n = len(grid)

    def _neighbors(r: int, c: int) -> list[tuple[int, int]]:
        res = []
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n:
                res.append((nr, nc))
        return res

    def _rec(r0: int, r1: int, c0: int, c1: int, best: tuple[int, int]) -> tuple[int, int]:
        if r1 - r0 <= 2 and c1 - c0 <= 2:
            for r in range(r0, r1 + 1):
                for c in range(c0, c1 + 1):
                    if grid[r][c] > grid[best[0]][best[1]]:
                        best = (r, c)
            while True:
                br, bc = best
                nb = max(_neighbors(br, bc), key=lambda p: grid[p[0]][p[1]], default=best)
                if grid[nb[0]][nb[1]] > grid[br][bc]:
                    best = nb
                else:
                    return best

        rm = (r0 + r1) // 2
        cm = (c0 + c1) // 2
        candidates = [best]
        for r in range(r0, r1 + 1):
            candidates.extend([(r, c0), (r, cm), (r, c1)])
        for c in range(c0, c1 + 1):
            candidates.extend([(r0, c), (rm, c), (r1, c)])

        p_star = max(candidates, key=lambda p: grid[p[0]][p[1]])
        pr, pc = p_star
        best_nb = max(_neighbors(pr, pc), key=lambda p: grid[p[0]][p[1]])
        if grid[best_nb[0]][best_nb[1]] <= grid[pr][pc]:
            return p_star

        nr, nc = best_nb
        new_r0, new_r1 = (r0, rm) if nr < rm else (rm, r1)
        new_c0, new_c1 = (c0, cm) if nc < cm else (cm, c1)
        return _rec(new_r0, new_r1, new_c0, new_c1, p_star)

    return _rec(0, n - 1, 0, n - 1, (0, 0))
```

---

### Solution 15: Skyline Contour Reconstruction and Higher-Dimensional Closest Pair

#### Part 1: Skyline Contour in $O(n \log n)$
- **Base Case ($n=1$)**: A single building $(L, R, H)$ produces the 2-keypoint skyline $[(L, H), (R, 0)]$.
- **Merge Step ($O(m_1 + m_2)$)**: Maintain the current active heights $h_1$ of skyline 1 and $h_2$ of skyline 2 (both initially $0$). Advance whichever pointer has the smaller $x$-coordinate (or both if equal), update $h_1$ or $h_2$, and set $h_{\text{cur}} = \max(h_1, h_2)$. Append $(x, h_{\text{cur}})$ to the merged skyline if and only if $h_{\text{cur}}$ differs from the last appended height.
- **Complexity**: Since a skyline of $n$ buildings has at most $2n$ keypoints, merging takes $\Theta(n)$ time, so $T(n) = 2T(n/2) + \Theta(n) = \Theta(n \log n)$ by Master Theorem Case 2.

#### Part 2: Closest Pair in $\mathbb{R}^3$ via Slab Packing
When dividing $n$ points in $\mathbb{R}^3$ by the median plane $x = x_{\text{mid}}$ with recursive minimum distance $\delta = \min(\delta_L, \delta_R)$, any cross-pair $(p, q)$ with $d(p, q) < \delta$ must lie inside the slab $|x - x_{\text{mid}}| < \delta$, and within $|y_p - y_q| < \delta$ and $|z_p - z_q| < \delta$.
Partition the bounding box $[x_{\text{mid}}-\delta, x_{\text{mid}}+\delta] \times [y_p-\delta, y_p+\delta] \times [z_p, z_p+\delta]$ of dimensions $2\delta \times 2\delta \times \delta$ into **$4 \times 4 \times 2 = 32$ cubes of side length $\delta/2$**.
The maximum distance between two points in the same $(\delta/2) \times (\delta/2) \times (\delta/2)$ cube is its space diagonal:
$$\sqrt{\left(\frac{\delta}{2}\right)^2 + \left(\frac{\delta}{2}\right)^2 + \left(\frac{\delta}{2}\right)^2} = \frac{\sqrt{3}}{2}\delta \approx 0.8660\,\delta < \delta.$$
Since each cube lies wholly on one side of $x = x_{\text{mid}}$, at most $1$ point can reside in each cube, so at most $31$ neighbors need to be checked! $\blacksquare$

---

### Solution 16: Akra–Bazzi Analysis and BFPRT Group-Size Sensitivity

#### Part 1: Akra–Bazzi Evaluations
- **(a) $T(n) = T(n/3) + T(2n/3) + n \log n$**:
  Solve $(1/3)^p + (2/3)^p = 1 \implies p = 1$. Then:
  $$T(n) = \Theta\!\left(n^1 \left(1 + \int_1^n \frac{u \log u}{u^2}\,du\right)\right) = \Theta\!\left(n \int_1^n \frac{\log u}{u}\,du\right) = \Theta(n \log^2 n).$$
- **(b) $T(n) = 2\,T(n/4) + 3\,T(n/6) + n \log n$**:
  Solve $2(1/4)^p + 3(1/6)^p = 1$. Testing $p = 1$: $2/4 + 3/6 = 1/2 + 1/2 = 1 \implies p = 1$. By the same integral as (a), $T(n) = \Theta(n \log^2 n)$.
- **(c) $T(n) = T(n/5) + T(7n/10) + n$**:
  Here $(1/5)^1 + (7/10)^1 = 9/10 < 1$, so the unique root $p$ satisfies $p < 1$ ($p \approx 0.83978$). Then:
  $$T(n) = \Theta\!\left(n^p \left(1 + \int_1^n u^{1 - p - 1}\,du\right)\right) = \Theta\!\left(n^p \cdot \frac{n^{1-p}}{1-p}\right) = \Theta(n).$$

#### Part 2: BFPRT Group Size $g = 2r + 1$
For odd $g \ge 3$, each group has $g$ elements; half the groups ($\frac{n}{2g}$) have medians $\le p^*$, and each contributes $\frac{g+1}{2}$ elements $\le p^*$, discarding at least $\alpha(g) = \frac{g+1}{4g}$ of the array and leaving at most $\beta(g) = 1 - \frac{g+1}{4g} = \frac{3g-1}{4g}$ elements:
$$T_g(n) \le T_g\!\left(\frac{n}{g}\right) + T_g\!\left(\frac{3g-1}{4g}n\right) + c_g n.$$
The sum of subproblem fractions is:
$$S(g) = \frac{1}{g} + \frac{3g - 1}{4g} = \frac{3g + 3}{4g}.$$
- For $g = 3$: $S(3) = \frac{12}{12} = 1 \implies p = 1 \implies T_3(n) = \Theta(n \log n)$ (super-linear!).
- For $g = 5$: $S(5) = \frac{18}{20} = \frac{9}{10} < 1 \implies T_5(n) = \Theta(n)$ with geometric multiplier $\frac{1}{1 - 9/10} = 10$.
- For $g = 7$: $S(7) = \frac{24}{28} = \frac{6}{7} < 1 \implies T_7(n) = \Theta(n)$ with smaller geometric multiplier $\frac{1}{1 - 6/7} = 7$ (as $g \to \infty$, $S(g) \to 3/4$, multiplier $\to 4$, though sorting groups of size $g$ costs more per element). $\blacksquare$

---

## Level 5 — Research-Style Reasoning & Lower Bounds

### Solution 17: Fast Polynomial Convolution and Exact Sumset / 3SUM Counting via FFT

#### 1. Generating Polynomial Formulation
Define the frequency polynomials of $A$ and $B$ of degree $\le M$:
$$P_A(x) = \sum_{u=0}^M \alpha_u x^u, \qquad P_B(x) = \sum_{v=0}^M \beta_v x^v,$$
where $\alpha_u = |\{i : A[i] = u\}|$ and $\beta_v = |\{j : B[j] = v\}|$. Their product $P_C(x) = P_A(x) P_B(x) = \sum_{s=0}^{2M} \gamma_s x^s$ has coefficients:
$$\gamma_s = \sum_{u + v = s} \alpha_u \beta_v = \big|\{(i, j) \in \{1,\dots,n\}^2 : A[i] + B[j] = s\}\big|.$$
Computing $P_C(x)$ via `multiply_polynomials_fft` takes $\Theta(n + M \log M)$ time!

#### 2. Distinct-Index Pairs in $A \times A$ and Bounded-Universe 3SUM
- To count unordered pairs $\{i, j\}$ with $i \ne j$ and $A[i] + A[j] = s$, observe that $\big(P_A(x)\big)^2 = \sum_{i, j} x^{A[i] + A[j]}$ includes the diagonal terms $i = j$ where $A[i] + A[i] = 2A[i]$, and counts each off-diagonal pair $\{i, j\}$ twice. Defining the diagonal polynomial $D_A(x) = \sum_{i=1}^n x^{2A[i]}$, the exact count of distinct-index pairs summing to $s$ is the coefficient of $x^s$ in:
  $$P_{\text{distinct}}(x) = \frac{\big(P_A(x)\big)^2 - D_A(x)}{2}.$$
- To test 3SUM ($\exists (a, b, c) \in A \times B \times C$ with $a + b = c$), compute $\gamma = P_A \cdot P_B$ in $O(M \log M)$ time and check in $O(n)$ time whether $\gamma_c > 0$ for any $c \in C$. When $M = o(n^2 / \log n)$, $O(n + M \log M)$ strictly beats the $O(n^2)$ 3SUM barrier!

```python
from divide_and_conquer import multiply_polynomials_fft


def count_distinct_pair_sums_fft(arr: list[int]) -> dict[int, int]:
    if not arr:
        return {}
    max_val = max(arr)
    freq = [0] * (max_val + 1)
    for x in arr:
        freq[x] += 1
    sq = multiply_polynomials_fft(freq, freq)
    for x in arr:
        sq[2 * x] -= 1
    return {s: count // 2 for s, count in enumerate(sq) if count > 0}
```

---

### Solution 18: Decision-Tree Lower Bound $\Omega(n \log n)$ for Inversion Counting and $\Omega(n)$ Adversary Bound for 2D Peak Finding

#### Part 1: $\Omega(n \log n)$ Comparison Lower Bound for Inversion Counting
**Theorem**: *Any comparison-based decision tree $\mathcal{T}$ that determines whether the number of inversions of $A[0..n-1]$ is $0$ must have height at least $\log_2(n!) = \Theta(n \log n)$.*

**Proof**:
1. Restrict the input space to all $n!$ permutations of $\{1, 2, \dots, n\}$. Exactly one permutation (the identity permutation $\text{id}$) has $0$ inversions; every other permutation has $\ge 1$ inversion.
2. Suppose an input permutation $\pi$ reaches a leaf $\ell$ of $\mathcal{T}$ that outputs "`0 inversions`". The set of comparisons along the root-to-$\ell$ path defines a partial order $\prec_\ell$ on the indices $\{0, \dots, n-1\}$.
3. If $\prec_\ell$ is **not** a total chain $A[\pi^{-1}(1)] < A[\pi^{-1}(2)] < \dots < A[\pi^{-1}(n)]$, then by Szpilrajn's Extension Theorem there exist at least two distinct linear extensions $\pi_1 \ne \pi_2$ consistent with all comparisons at $\ell$. At least one of $\pi_1, \pi_2$ has $\ge 1$ inversion, yet reaches leaf $\ell$ and is falsely declared to have $0$ inversions!
4. More generally, if $\mathcal{T}$ outputs the exact inversion count (or even its parity!), consider the graph on $n!$ permutations where adjacent transpositions flip the inversion count by $\pm 1$. Every leaf of a correct sorting/order-certifying decision tree can contain at most one permutation, requiring $\ge n!$ leaves and height $\ge \log_2(n!) = n \log_2 n - n \log_2 e + \Theta(\log n) = \Omega(n \log n)$. $\blacksquare$

#### Part 2: $\Omega(n)$ Adversary Lower Bound for 2D Grid Peak Finding
**Theorem**: *Any deterministic algorithm that finds a 2D local maximum in an $n \times n$ grid must query at least $n$ cells in the worst case.*

**Proof**:
1. Suppose for contradiction that an algorithm $\mathcal{A}$ makes at most $n - 1$ cell queries before halting and declaring some cell $p^* = (r^*, c^*)$ to be a 2D local maximum.
2. Simulate $\mathcal{A}$ against an adversary that answers the $k$-th query with the integer $k$ (for $k = 1, 2, \dots, q \le n-1$).
3. Since at most $n - 1$ cells have been queried out of $n$ columns, by the **Pigeonhole Principle** there exists at least one column $c_{\text{empty}}$ containing **zero queried cells**.
4. Even if $p^*$ was queried (having value $\le n - 1$), $p^*$ has at least one unqueried neighbor along the path from $p^*$ to column $c_{\text{empty}}$ (unless $p^*$ is surrounded by queried cells, in which case the component of queried cells containing $p^*$ has size $\le n-1$ and still has at least one unqueried boundary neighbor $u$ adjacent to the maximum queried cell in that component).
5. The adversary now assigns values $n, n+1, n+2, \dots$ along a path starting at an unqueried neighbor of $p^*$ and fill the rest of the unqueried grid consistently with distinct integers $< 0$. Then $p^*$ has a neighbor strictly larger than $M[p^*]$, contradicting that $p^*$ is a local maximum! Thus $\Omega(n)$ queries are required, proving that our $\Theta(n)$ algorithm in Solution 14 is asymptotically optimal. $\blacksquare$

---

## Verification References
- **Bentley, J. L., Haken, D., & Saxe, J. B. (1980)**. A general method for solving divide-and-conquer recurrences. *ACM SIGACT News*, 12(3), 36–44.
- **Akra, M., & Bazzi, L. (1998)**. On the solution of linear recurrence equations. *Computational Optimization and Applications*, 10(2), 195–210.
- **Kleinberg, J., & Tardos, É. (2005)**. *Algorithm Design*, Chapter 5 (Divide and Conquer). Pearson.
- **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022)**. *Introduction to Algorithms* (4th ed.), Chapter 4 & Chapter 30. MIT Press.
