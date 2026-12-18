# Solutions: Elementary Algorithms & Sorting (`solutions.md`)

**Module**: `00.4` — Stage 00: Prerequisites and Foundations  
**Problem Statements**: [`problems.md`](problems.md)

---

<a id="solution-1"></a>
### Solution 1: The Magic Index Problem

1. **Algorithm**:
   ```python
   def find_magic_index(A: Sequence[int]) -> int:
       left = 0
       right = len(A) - 1

       while left <= right:
           mid = left + (right - left) // 2
           if A[mid] == mid:
               return mid
           elif A[mid] < mid:
               left = mid + 1
           else:
               right = mid - 1

       return -1
   ```

2. **Monotonicity Proof**:
   Define $g(i) = A[i] - i$. Since $A$ is an array of distinct sorted integers:
   $$
   A[i+1] \ge A[i] + 1 \implies A[i+1] - (i + 1) \ge A[i] - i \implies g(i+1) \ge g(i).
   $$
   Thus $g(i)$ is monotonically non-decreasing. Finding $A[i] = i$ is equivalent to finding a root $g(i) = 0$. Since $g$ is monotone, standard binary search guarantees locating the root in $O(\log n)$ time. $\blacksquare$

3. **Non-Distinct Case**:
   If duplicates are permitted, $A[i+1] \ge A[i]$, so $g(i+1)$ can be smaller than $g(i)$ (e.g. $A = [-10, -5, 2, 2, 2, 2, 2]$ where $A[6]=2 < 6$, but $A[2]=2=2$). In the worst case (e.g. all elements except one are $-1$), both halves must be searched, degenerating to $\Theta(n)$ time.

---

<a id="solution-2"></a>
### Solution 2: First Zero in a Monotone Binary Array

1. **Algorithm**:
   ```python
   def first_zero_index(A: Sequence[int]) -> int:
       left = 0
       right = len(A) - 1
       ans = -1

       while left <= right:
           mid = left + (right - left) // 2
           if A[mid] == 0:
               ans = mid
               right = mid - 1  # Look for an earlier 0
           else:
               left = mid + 1

       return ans
   ```

2. **Master Theorem Complexity Proof**:
   At each step, the algorithm inspects the element at `mid` ($\Theta(1)$ work) and recurses on half the array.
   The recurrence relation is:
   $$
   T(n) = T(n/2) + \Theta(1).
   $$
   Here $a = 1, b = 2$, and $f(n) = \Theta(1)$.
   The critical exponent is $c_{\text{crit}} = \log_b a = \log_2 1 = 0$.
   Since $f(n) = \Theta(1) = \Theta(n^0)$, **Case 2** of the Master Theorem applies:
   $$
   T(n) = \Theta(n^{c_{\text{crit}}} \log n) = \Theta(n^0 \log n) = \Theta(\log n). \quad \blacksquare
   $$

---

<a id="solution-3"></a>
### Solution 3: Integer Square Root via Bisection

1. **Algorithm**:
   ```python
   def integer_sqrt(n: int) -> int:
       if n < 0:
           raise ValueError("Square root undefined for negative integers.")
       if n < 2:
           return n

       left = 1
       right = n // 2
       ans = 1

       while left <= right:
           mid = left + (right - left) // 2
           # In fixed-width languages: mid <= n // mid avoids mid * mid overflow
           if mid * mid <= n:
               ans = mid
               left = mid + 1
           else:
               right = mid - 1

       return ans
   ```

2. **Correctness Invariant**:
   - The search interval $[1, \lfloor n/2 \rfloor]$ is valid because for all $n \ge 4$, $(\lfloor n/2 \rfloor)^2 \ge n$.
   - The predicate $P(k) = (k^2 \le n)$ is monotone non-increasing. Whenever $P(mid)$ is True, `ans` stores `mid`, and `left` advances to search for larger candidates.
   - Upon termination, $ans^2 \le n < (ans + 1)^2$, ensuring $ans = \lfloor \sqrt{n} \rfloor$ in $O(\log n)$ time.

---

<a id="solution-4"></a>
### Solution 4: Element Out of Place in Almost-Sorted Array

```python
from typing import Sequence


def find_misplaced_element(A: Sequence[int]) -> int:
    n = len(A)
    if n <= 1:
        return -1

    def search(low: int, high: int) -> int:
        if low >= high:
            return -1

        mid = low + (high - low) // 2

        if mid > 0 and A[mid] < A[mid - 1]:
            return A[mid]
        if mid < n - 1 and A[mid] > A[mid + 1]:
            return A[mid]

        if A[low] > A[mid]:
            return search(low, mid - 1)
        elif A[mid] > A[high]:
            return search(mid + 1, high)

        left_res = search(low, mid - 1)
        if left_res != -1:
            return left_res
        return search(mid + 1, high)

    return search(0, n - 1)
```

- **Complexity**: $O(\log n)$ average / divide-and-conquer time.

---

<a id="solution-5"></a>
### Solution 5: Linear-Time Sorting of Calendar Dates

1. **Algorithm**:
   Apply LSD Radix Sort using stable Counting Sort across the three components in order of increasing significance:
   - **Pass 1**: Sort by Day ($D \in [1, 31]$).
   - **Pass 2**: Sort by Month ($M \in [1, 12]$).
   - **Pass 3**: Sort by Year ($Y \in [1900, 2099]$).

   ```python
   def sort_dates(dates: List[str]) -> List[str]:
       # Step 1: Stable sort by Day (characters 6..7)
       d1 = counting_sort(dates, key=lambda d: int(d[6:8]), min_val=1, max_val=31)
       # Step 2: Stable sort by Month (characters 4..5)
       d2 = counting_sort(d1, key=lambda d: int(d[4:6]), min_val=1, max_val=12)
       # Step 3: Stable sort by Year (characters 0..3)
       d3 = counting_sort(
           d2, key=lambda d: int(d[0:4]), min_val=1900, max_val=2099
       )
       return d3
   ```

2. **Justification of Stability and Field Order**:
   - Least significant fields must be sorted first. When Pass 3 sorts by Year, any two dates with the same Year will retain their relative order from Pass 2 (which was sorted by Month). Likewise, two dates with identical Year and Month retain their Day ordering from Pass 1.
   - If the sorting routine were not stable, sorting by Year would shuffle the months and days arbitrarily.
   - **Complexity**: Each pass is $O(n + K_i)$ where $K_1 = 31, K_2 = 12, K_3 = 200$. Total time: $O(n + 31 + 12 + 200) = O(n)$ strictly linear time. $\blacksquare$

---

<a id="solution-6"></a>
### Solution 6: Unimodal Array Peak Location

1. **Algorithm**:
   ```python
   def find_unimodal_peak(A: Sequence[int]) -> int:
       left = 0
       right = len(A) - 1

       while left < right:
           mid = left + (right - left) // 2
           if A[mid] < A[mid + 1]:
               left = mid + 1
           else:
               right = mid

       return left
   ```

2. **Recurrence and Complexity**:
   At each step, we evaluate 1 comparison and halve the search window:
   $$
   T(n) = T(n/2) + \Theta(1).
   $$
   By Master Theorem Case 2 ($a = 1, b = 2, f(n) = \Theta(1)$), $T(n) = \Theta(\log n)$.

---

<a id="solution-7"></a>
### Solution 7: Scientific Notation Numbers Sorting

1. **Mathematical Ranking**:
   Each number is represented as string or integer `abc` meaning $X = (10a + b) \times 10^{c-1}$.
   Since $a \in [1, 9]$ and $b \in [0, 9]$, the mantissa $M = 10a + b \in [10, 99]$.
   The exponent $c$ dominates:
   - For $c_1 < c_2$, $(10a_1 + b_1) \times 10^{c_1} < (10a_2 + b_2) \times 10^{c_2}$ because $99 \times 10^{c_1} < 10 \times 10^{c_1 + 1} \le 10 \times 10^{c_2}$.
   - For $c_1 = c_2$, the ordering is determined by the mantissa $10a + b$.
   Therefore, sorting by numerical value is equivalent to lexicographical sorting by $(c, 10a + b)$.
2. **Algorithm**:
   Apply LSD Radix Sort:
   - **Pass 1**: Stable sort by mantissa $10a + b \in [10, 99]$.
   - **Pass 2**: Stable sort by exponent $c \in [0, 9]$.
   Time: $O(n + 90) + O(n + 10) = O(n)$ linear time.
3. **Trace on Sample Input**:
   Input: `[122, 369, 332, 180, 486, 349, 326, 101]`
   - Numbers and values:
     - `180` $\to 1.8 \times 10^0 = 1.8$
     - `101` $\to 1.0 \times 10^1 = 10$
     - `122` $\to 1.2 \times 10^2 = 120$
     - `332` $\to 3.3 \times 10^2 = 330$
     - `326` $\to 3.2 \times 10^6 = 3{,}200{,}000$
     - `486` $\to 4.8 \times 10^6 = 4{,}800{,}000$
     - `349` $\to 3.4 \times 10^9 = 3{,}400{,}000{,}000$
     - `369` $\to 3.6 \times 10^9 = 3{,}600{,}000{,}000$
   - Sorted Output: `[180, 101, 122, 332, 326, 486, 349, 369]`.

---

<a id="solution-8"></a>
### Solution 8: Categorizing Movies by Genre with Few Classes

```python
from collections import defaultdict
from typing import Any, List


def sort_movies_by_genre(movies: List[Any], get_genre: Callable[[Any], str]):
    # Pass 1: Identify all unique genres and assign dense integer IDs 0..k-1
    genre_to_id = {}
    for m in movies:
        g = get_genre(m)
        if g not in genre_to_id:
            genre_to_id[g] = len(genre_to_id)

    k = len(genre_to_id)
    # Pass 2: Counting Sort using genre IDs
    return counting_sort(
        movies, key=lambda m: genre_to_id[get_genre(m)], min_val=0, max_val=k - 1
    )
```

- **Complexity**: $O(n + k) = O(n)$ since $k \le 10$.
- **Stability**: Counting Sort is stable, which preserves the original chronological or alphabetical order of movies within each genre.

---

<a id="solution-9"></a>
### Solution 9: Majority Element via Divide and Conquer

```python
from typing import Any, List, Optional


def majority_element_dc(A: Sequence[Any]) -> Optional[Any]:
    def _majority_rec(low: int, high: int) -> Optional[Any]:
        if low == high:
            return A[low]

        mid = low + (high - low) // 2
        left_cand = _majority_rec(low, mid)
        right_cand = _majority_rec(mid + 1, high)

        if left_cand == right_cand:
            return left_cand

        # Count occurrences of both candidates in subarray
        left_count = (
            sum(1 for i in range(low, high + 1) if A[i] == left_cand)
            if left_cand is not None
            else 0
        )
        right_count = (
            sum(1 for i in range(low, high + 1) if A[i] == right_cand)
            if right_cand is not None
            else 0
        )

        half = (high - low + 1) // 2
        if left_count > half:
            return left_cand
        if right_count > half:
            return right_cand
        return None

    return _majority_rec(0, len(A) - 1)
```

- **Recurrence**: $T(n) = 2T(n/2) + \Theta(n)$. By Master Theorem Case 2, $T(n) = \Theta(n \log n)$.
- **Boyer-Moore Voting**: Maintains `candidate` and `count`. In a single $O(n)$ pass, equal votes increment `count`, distinct votes decrement `count`. If `count == 0`, new candidate chosen. Runs in $O(n)$ time and $O(1)$ space.

---

<a id="solution-10"></a>
### Solution 10: Optimizing Divide-and-Conquer Recurrences

We are given the recurrence:
$$
T(n) = A \cdot T(n/4) + \Theta(n^2).
$$
Here $a = A, b = 4$, and $f(n) = \Theta(n^2)$.
The critical exponent is $c_{\text{crit}} = \log_4 A = \frac{\log_2 A}{\log_2 4} = \frac{\log_2 A}{2}$.

Strassen's algorithm runs in $\Theta(n^{\log_2 7}) \approx \Theta(n^{2.8074})$.
For our algorithm to be strictly faster than Strassen's:
1. If $c_{\text{crit}} \le 2$ (i.e. $A \le 16$), the Master Theorem gives $T(n) = \Theta(n^2)$ or $\Theta(n^2 \log n)$, which is strictly smaller than $O(n^{2.8074})$.
2. If $c_{\text{crit}} > 2$ (i.e. $A > 16$), Case 1 of the Master Theorem applies: $T(n) = \Theta(n^{\log_4 A})$.
   We require:
   $$
   \log_4 A < \log_2 7 \iff \frac{\log_2 A}{2} < \log_2 7 \iff \log_2 A < 2 \log_2 7 = \log_2(7^2) = \log_2 49.
   $$
   Taking exponentials base 2:
   $$
   A < 49.
   $$
Since $A$ must be an integer, the maximum possible value is:
$$
A_{\max} = 48.
$$
*(For $A = 48$, $\log_4 48 = \frac{\log_2 48}{2} \approx \frac{5.585}{2} = 2.7925 < 2.8074$).* $\blacksquare$

---

<a id="solution-11"></a>
### Solution 11: Constant-Time Interval Frequency Queries

```python
class RangeFrequencyQuery:

    def __init__(self, A: Sequence[int], K: int):
        self.K = K
        # Step 1: Frequency count
        count = [0] * (K + 1)
        for x in A:
            if 0 <= x <= K:
                count[x] += 1

        # Step 2: Cumulative prefix sums
        self.pref = [0] * (K + 1)
        self.pref[0] = count[0]
        for i in range(1, K + 1):
            self.pref[i] = self.pref[i - 1] + count[i]

    def query(self, a: int, b: int) -> int:
        if a > b or b < 0 or a > self.K:
            return 0
        clamped_a = max(0, a)
        clamped_b = min(self.K, b)

        if clamped_a == 0:
            return self.pref[clamped_b]
        return self.pref[clamped_b] - self.pref[clamped_a - 1]
```

- **Preprocessing Time**: $\Theta(n + K)$, space $\Theta(K)$.
- **Query Time**: Strictly $O(1)$ arithmetic operations.

---

<a id="solution-12"></a>
### Solution 12: The Nuts and Bolts Matching Problem

```python
import random
from typing import List, Tuple


def match_nuts_and_bolts(
    nuts: List[int], bolts: List[int]
) -> List[Tuple[int, int]]:
    def _partition(
        items: List[int], low: int, high: int, pivot_val: int
    ) -> int:
        i = low
        j = low
        while j < high:
            if items[j] < pivot_val:
                items[i], items[j] = items[j], items[i]
                i += 1
                j += 1
            elif items[j] == pivot_val:
                # Move pivot value to the end to participate in final swap
                items[j], items[high] = items[high], items[j]
            else:
                j += 1
        items[i], items[high] = items[high], items[i]
        return i

    def _quicksort_pairs(low: int, high: int) -> None:
        if low < high:
            # Step 1: Pick a random bolt as pivot to partition nuts
            pivot_bolt = bolts[random.randint(low, high)]
            match_nut_idx = _partition(nuts, low, high, pivot_bolt)

            # Step 2: Use the matching nut to partition bolts
            matching_nut_val = nuts[match_nut_idx]
            _partition(bolts, low, high, matching_nut_val)

            _quicksort_pairs(low, match_nut_idx - 1)
            _quicksort_pairs(match_nut_idx + 1, high)

    _quicksort_pairs(0, len(nuts) - 1)
    return list(zip(nuts, bolts))
```

- **Complexity**: Expected $O(n \log n)$ time, analogous to randomized Quicksort.

---

<a id="solution-13"></a>
### Solution 13: Sorting $n$ Presorted Elements with $f(n)$ Unsorted Appended

1. **Case $f(n) = O(1)$**:
   - Use Insertion Sort: Each of the $O(1)$ elements takes $O(n)$ time to insert into the sorted prefix. Total time: $O(1 \times n) = O(n)$ linear time.
2. **Case $f(n) = O(\log n)$**:
   - **Strategy**: Sort the $f(n)$ elements using Merge Sort in $O(f(n) \log f(n)) = O(\log n \log \log n)$ time.
   - Then merge the two sorted arrays (size $n$ and size $f(n)$) in $O(n + f(n)) = O(n)$ time.
   - Total time: $O(n)$.
3. **Case $f(n) = O(\sqrt{n})$**:
   - Same Strategy: Sort the $\sqrt{n}$ elements in $O(\sqrt{n} \log \sqrt{n}) = O(\sqrt{n} \log n)$ time.
   - Merge the two sorted arrays in $O(n + \sqrt{n}) = O(n)$ time.
   - Total time: Strictly $O(n)$ linear time!

---

<a id="solution-14"></a>
### Solution 14: In-Place Interleaving Array Permutation

1. **Algorithm**:
   Given $A = [C_1 \dots C_{n/2}, C_{n/2+1} \dots C_n, D_1 \dots D_{n/2}, D_{n/2+1} \dots D_n]$:
   - Identify the middle two blocks of size $n/2$: block $C_{\text{right}} = A[n/2 \dots n-1]$ and block $D_{\text{left}} = A[n \dots 3n/2 - 1]$.
   - Swap block $C_{\text{right}}$ with block $D_{\text{left}}$ in-place using array rotation (triple reversal: reverse $C_{\text{right}}$, reverse $D_{\text{left}}$, reverse concatenated span).
   - Array becomes: $[C_1 \dots C_{n/2}, D_1 \dots D_{n/2}, C_{n/2+1} \dots C_n, D_{n/2+1} \dots D_n]$.
   - Now recurse on the left half $[C_1 \dots D_{n/2}]$ and the right half $[C_{n/2+1} \dots D_n]$.
2. **Complexity**:
   - Block reversal takes $O(n)$ time.
   - Recurrence: $T(2n) = 2T(n) + O(n) \implies T(N) = \Theta(N \log N)$.
   - Space: $O(1)$ auxiliary space beyond the $O(\log n)$ call stack.

---

<a id="solution-15"></a>
### Solution 15: Optimal Group Testing & Information Lower Bound

1. **Information-Theoretic Proof**:
   There are $n$ distinct mutually exclusive states (person $1$ is infected, person $2$ is infected, ..., person $n$ is infected).
   Each test is binary ($\text{Positive}$ or $\text{Negative}$), yielding at most $\log_2 2 = 1$ bit of Shannon information.
   By the decision tree bound, identifying 1 state among $n$ possibilities requires:
   $$
   H \ge \log_2 n \implies \text{Number of tests } T \ge \lceil \log_2 n \rceil. \quad \blacksquare
   $$
2. **Parallel Non-Adaptive Matrix Testing in 1 Day**:
   - Let $k = \lceil \log_2 n \rceil$.
   - Assign each individual $j \in \{0, 1, \dots, n-1\}$ a unique $k$-bit binary ID $b_{k-1} b_{k-2} \dots b_0$.
   - Create $k$ pools $P_0, P_1, \dots, P_{k-1}$, where pool $P_i$ contains blood samples from all individuals whose $i$-th bit is $1$.
   - Run all $k$ tests simultaneously in parallel on Day 1.
   - Let $r_i \in \{0, 1\}$ be the result of pool $P_i$ (1 if positive, 0 if negative).
   - The binary integer $r_{k-1} r_{k-2} \dots r_0$ identifies the exact index of the infected person!
