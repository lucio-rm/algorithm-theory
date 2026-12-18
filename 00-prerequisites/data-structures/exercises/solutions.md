# Solutions: Core Data Structures (`solutions.md`)

**Module**: `00.2` — Stage 00: Prerequisites and Foundations  
**Problem Statements**: [`problems.md`](problems.md)

---

<a id="solution-1"></a>
### Solution 1: Balanced Delimiters and `multitop(n)` Stack Primitive

1. **`DynamicStack.multitop(self, n: int) -> list[T]`**:
   Because `multitop` is a **primitive** of `DynamicStack`, it accesses `self._data` and `self._size` directly without popping or allocating auxiliary stacks:
```python
from typing import Any, TypeVar

T = TypeVar("T")


def multitop(self: Any, n: int) -> list[T]:
    count = min(max(0, n), self._size)
    return [self._data[self._size - 1 - i] for i in range(count)]  # type: ignore[misc]
```
   - **Complexity**: Inspects and copies $\min(n, \text{size})$ elements in $\Theta(\min(n, \text{size}))$ worst-case time and $O(1)$ extra working space beyond the returned slice.

2. **`is_balanced(text: str) -> bool`**:
```python
from data_structures import DynamicStack


def is_balanced(text: str) -> bool:
    matching = {")": "(", "]": "[", "}": "{"}
    openers = set(matching.values())
    stack = DynamicStack[str]()
    for ch in text:
        if ch in openers:
            stack.push(ch)
        elif ch in matching:
            if stack.is_empty() or stack.pop() != matching[ch]:
                return False
    return stack.is_empty()
```
   - **Traces**:
     - `"[{([])}]"`: Pushes `[`, `{`, `(`, `[`; then `]` matches `[`, `)` matches `(`, `}` matches `{`, `]` matches `[`. Stack ends empty $\implies$ `True`.
     - `"[(])"`: Pushes `[`, `(`; then `]` sees top `(` $\ne$ `[` $\implies$ `False`.
     - `"(()"`: Pushes `(`, `(`; `)` pops `(`; loop ends with `(` still on stack (`not stack.is_empty()`) $\implies$ `False`.
   - **Complexity**: Each character is pushed at most once and popped at most once in $O(1)$ amortized time, giving $\Theta(|text|)$ time and $O(|text|)$ worst-case space. $\blacksquare$

---

<a id="solution-2"></a>
### Solution 2: Separate Chaining vs. Open Addressing Collision & Tombstone Trace

1. **Final State After Insertions**:
   Note that the second `"Mango"` updates the existing `"Mango"` key rather than inserting a duplicate.
   - **(a) Separate Chaining (Open Hashing)**:
     - Bucket `0`: `["Ambulance", "Apricot"]`
     - Bucket `1`: `["Badger"]`
     - Bucket `6`: `["Goat", "Giraffe"]`
     - Bucket `12`: `["Mango" (updated)]`
     - Bucket `25`: `["Zebra", "Zucchini"]`
     - All other buckets `2..5, 7..11, 13..24`: `[]`.
   - **(b) Open Addressing (Linear Probing, $m = 26$)**:
     - `"Ambulance" (0)` $\to$ Slot `0`
     - `"Goat" (6)` $\to$ Slot `6`
     - `"Mango" (12)` $\to$ Slot `12`
     - `"Apricot" (0)`: Slot `0` occupied $\to$ lands at Slot `1`
     - `"Giraffe" (6)`: Slot `6` occupied $\to$ lands at Slot `7`
     - `"Zebra" (25)` $\to$ Slot `25`
     - `"Zucchini" (25)`: Slot `25` occupied $\to$ wraps to Slot `0` (occupied) $\to$ Slot `1` (occupied) $\to$ lands at Slot `2`
     - `"Mango" (12)`: Finds `"Mango"` at Slot `12` and updates its value in place.
     - `"Badger" (1)`: Slot `1` occupied (`Apricot`) $\to$ Slot `2` occupied (`Zucchini`) $\to$ lands at Slot `3`.
     - **Final Occupied Slots**: `0: Ambulance`, `1: Apricot`, `2: Zucchini`, `3: Badger`, `6: Goat`, `7: Giraffe`, `12: Mango`, `25: Zebra`.

2. **Tombstone Necessity on `remove("Zebra")`**:
   - Removing `"Zebra"` marks Slot `25` as `DELETED` (Tombstone).
   - `get("Zucchini")` starts at $h(\text{"Zucchini"}) = 25$, sees `DELETED` at Slot `25` (continues probing!), checks Slot `0` (`Ambulance`), checks Slot `1` (`Apricot`), and finds `"Zucchini"` at Slot `2`. If Slot `25` had been marked `EMPTY`, `get("Zucchini")` would have halted at Slot `25` and falsely reported a miss!

3. **Pathological Cluster Comparison**:
   - In **Separate Chaining**, all $n$ keys starting with `'a'` sit in Bucket `0`'s linked list, while the single `'m'` key sits alone in Bucket `12`. Therefore `get("Mango")` is **$O(1)$ worst-case**!
   - In **Open Addressing with Linear Probing**, if $n \ge 13$ keys starting with `'a'` are inserted first, they fill Slots `0, 1, 2, ..., n-1` contiguously (spanning across Slot `12`!). When the `'m'` key (`h = 12`) is inserted, it must probe from Slot `12` all the way to Slot $n$, taking **$O(n)$ time** even though no other key hashed to `12` (primary clustering). $\blacksquare$

---

<a id="solution-3"></a>
### Solution 3: Single-Pass $k$-th from End and Internal Iterator Reductions

1. **Two-Pointer Single-Pass `kth_from_end`**:
   - Advance `fast` $k$ steps from `_head`. Then initialize `slow = _head` and advance both `fast` and `slow` one node per iteration while `fast is not None`.
   - **Loop Invariant**: At the start of each step of the second loop, `fast` is exactly $k$ nodes ahead of `slow`. When `fast` reaches `None` (position $n$ past the head), `slow` is at position $n - k$ ($0$-indexed), which is the $k$-th node from the end.
   - **Complexity**: `fast` traverses $n$ links total and `slow` traverses $n - k$ links total in a single pass: $\Theta(n)$ time and $\Theta(1)$ auxiliary memory.

2. **Even Sum Until Negative via Internal Iterator**:
   ```python
   def sum_even_until_negative(lst: SinglyLinkedList[int]) -> int:
       total = 0

       def visit(x: int) -> bool:
           nonlocal total
           if x < 0:
               return False  # Stop internal iterator immediately
           if x % 2 == 0:
               total += x
           return True

       lst.iterate(visit)
       return total
   ```
   Because `visit` returns `False` upon seeing the first negative number, `lst.iterate` terminates early in $O(p)$ time, where $p \le n$ is the index of the first negative element. $\blacksquare$

---

<a id="solution-4"></a>
### Solution 4: Non-Destructive Stack Ordering Check and Deduplicated Stack Merge

1. **Non-Destructive `is_ascending_stack`**:
   ```python
   def is_ascending_stack(s: DynamicStack[int]) -> bool:
       if s.is_empty():
           return True
       aux = DynamicStack[int]()
       ascending = True
       prev = s.pop()
       aux.push(prev)

       while not s.is_empty():
           curr = s.pop()
           aux.push(curr)
           if not (prev < curr):
               ascending = False
               break
           prev = curr

       # Restore original stack state completely
       while not aux.is_empty():
           s.push(aux.pop())
       return ascending
   ```
   - **Complexity**: $O(n)$ time and $O(n)$ space in the worst case ($O(k)$ early exit if a violation occurs at depth $k$).

2. **Deduplicated Merge of Two Ordered Stacks (`merge_unique_stacks`)**:
   Since elements were pushed in non-decreasing order, the tops of `s1` and `s2` hold their **maximum** elements. Popping from the stack with the larger top extracts elements in non-increasing order; appending each distinct value and reversing the output list at the end yields a strictly increasing array in $\Theta(N + M)$ time:
   ```python
   def merge_unique_stacks(s1: DynamicStack[int], s2: DynamicStack[int]) -> list[int]:
       descending_unique: list[int] = []

       while not s1.is_empty() or not s2.is_empty():
           if s2.is_empty() or (not s1.is_empty() and s1.peek() >= s2.peek()):
               val = s1.pop()
           else:
               val = s2.pop()
           if not descending_unique or descending_unique[-1] != val:
               descending_unique.append(val)

       descending_unique.reverse()
       return descending_unique
   ```
   Each of the $N + M$ elements is popped once in $O(1)$ time, and reversing a list of length $\le N + M$ takes $O(N + M)$ time, giving $\Theta(N + M)$ total time. $\blacksquare$

---

<a id="solution-5"></a>
### Solution 5: Dictionary Symmetric Difference and $O(n)$ Two-Sum

1. **Symmetric Difference**:
   ```python
   def symmetric_difference_dict(
       d1: ChainedHashTable[K, V], d2: ChainedHashTable[K, V]
   ) -> ChainedHashTable[K, V]:
       result = ChainedHashTable[K, V]()
       for k in d1.keys():
           if not d2.contains(k):
               result.put(k, d1.get(k))
       for k in d2.keys():
           if not d1.contains(k):
               result.put(k, d2.get(k))
       return result
   ```
   - **Complexity**: Iterating over $n_1$ keys of `d1` performs $n_1$ $O(1)$-expected membership checks in `d2` and at most $n_1$ insertions into `result`; similarly for the $n_2$ keys of `d2`. Total expected time is $\Theta(n_1 + n_2)$.

2. **$O(n)$ Two-Sum**:
```python
from data_structures import ChainedHashTable


def has_two_sum(arr: list[int], target: int) -> bool:
    seen = ChainedHashTable[int, bool]()
    for x in arr:
        if seen.contains(target - x):
            return True
        seen.put(x, True)
    return False
```
   - **Complexity**: Performs at most $n$ hash lookups and $n$ insertions, running in $O(n)$ expected time and $O(n)$ space. $\blacksquare$

---

<a id="solution-6"></a>
### Solution 6: Sorting a Stack Using Only One Auxiliary Stack

```python
from data_structures import DynamicStack


def sort_stack(s: DynamicStack[int]) -> None:
    aux = DynamicStack[int]()
    while not s.is_empty():
        curr = s.pop()
        while not aux.is_empty() and aux.peek() > curr:
            s.push(aux.pop())
        aux.push(curr)
```
Let's make the order explicit: to leave `s` with the **largest element at the top** (so popping from `s` yields elements from largest to smallest, or `[1, 2, 3, 4, 5]` from bottom to top):
```python
from data_structures import DynamicStack


def sort_stack_ascending(s: DynamicStack[int]) -> None:
    aux = DynamicStack[int]()
    while not s.is_empty():
        curr = s.pop()
        while not aux.is_empty() and aux.peek() < curr:
            s.push(aux.pop())
        aux.push(curr)
    while not aux.is_empty():
        s.push(aux.pop())
```
- **Loop Invariant**: At the start of each iteration of the outer `while` loop, `aux` contains a subset of the original elements sorted in **descending** order from bottom to top (smallest element at the top of `aux`), and the union of multisets $s \cup \text{aux}$ equals the original multiset of elements.
- **Maintenance**: When `curr = s.pop()` is extracted, all elements in `aux` strictly smaller than `curr` are popped back onto `s`, `curr` is pushed onto `aux` in its exact sorted position, and subsequent iterations re-insert the displaced smaller elements back on top of `curr` in the exact order they were removed.
- **Termination**: When `s` becomes empty, `aux` holds all $n$ elements with the smallest at the top and largest at the bottom. Transferring `aux` back to `s` reverses their order so `s` has the largest element at the top (`[1, 2, 3, 4, 5]` bottom-to-top).
- **Complexity**: Worst-case $\Theta(n^2)$ time (when `s` is initially sorted in reverse order, causing $1 + 2 + \dots + (n-1)$ inner transfers) and best-case $\Theta(n)$ time. Auxiliary space is $\Theta(n)$ for the single auxiliary stack. $\blacksquare$

---

<a id="solution-7"></a>
### Solution 7: `MaxStack` in Worst-Case $O(1)$ and `MinQueue` in Amortized $O(1)$

1. **`MaxStack[T]`**:
   Maintain two internal `DynamicStack` instances: `_items` (storing all elements) and `_maxima` (storing running non-decreasing prefix maxima).
   - `push(x)`: Push $x$ onto `_items`. If `_maxima.is_empty()` or $x \ge \text{\_maxima.peek}()$, also push $x$ onto `_maxima`. (Note: using $\ge$ instead of $>$ is crucial so duplicate occurrences of the current maximum are tracked properly!)
   - `pop()`: Let $x = \text{\_items.pop}()$. If $x == \text{\_maxima.peek}()$, also call `_maxima.pop()`. Return $x$.
   - `get_max()`: Return `_maxima.peek()` in $O(1)$ time.

2. **`MinQueue[T]`**:
   Maintain two `MinStack[T]` instances $S_{\text{in}}$ and $S_{\text{out}}$.
   - `enqueue(x)`: Call $S_{\text{in}}.\text{push}(x)$ in $O(1)$ time.
   - `dequeue()`: If $S_{\text{out}}$ is empty, pop all elements from $S_{\text{in}}$ and push them onto $S_{\text{out}}$; then return $S_{\text{out}}.\text{pop}()$. By the potential function $\Phi = 2|S_{\text{in}}|$ (Module `00.1` Problem 8), this takes $O(1)$ amortized time.
   - `get_min()`: Since the elements of the queue are partitioned across $S_{\text{in}}$ and $S_{\text{out}}$, the overall minimum is:
     - $S_{\text{in}}.\text{get\_min}()$ if $S_{\text{out}}$ is empty;
     - $S_{\text{out}}.\text{get\_min}()$ if $S_{\text{in}}$ is empty;
     - $\min\bigl(S_{\text{in}}.\text{get\_min}(), S_{\text{out}}.\text{get\_min}()\bigr)$ if both are non-empty, which takes **$O(1)$ worst-case time**. $\blacksquare$

---

<a id="solution-8"></a>
### Solution 8: Binary Tree Bends (`Quiebres`), Inorder Successor Property, and Bounded-Depth Range Search

1. **Proof that Inorder Predecessor/Successor of a 2-Child Node Has At Most One Child**:
   Let $u$ be a node with both $u.\text{left} \ne \text{None}$ and $u.\text{right} \ne \text{None}$.
   - In an inorder traversal (`Left -> u -> Right`), the **inorder successor** $s$ of $u$ is the very first node visited in $u.\text{right}$, which is the minimum (leftmost) node of $u.\text{right}$. Suppose for contradiction that $s$ had a left child $x = s.\text{left} \ne \text{None}$. Then in the inorder traversal of $u.\text{right}$, $x$ would be visited **before** $s$ and **after** $u$, contradicting that $s$ is the immediate inorder successor of $u$. Thus $s.\text{left} = \text{None}$.
   - Symmetrically, the **inorder predecessor** $p$ of $u$ is the last (rightmost) node visited in $u.\text{left}$. If $p$ had a right child $y = p.\text{right} \ne \text{None}$, then $y$ would be visited after $p$ and before $u$, a contradiction. Thus $p.\text{right} = \text{None}$.

2. **Counting Bends (`Quiebres`)**:
   ```python
   def count_bends(root: Optional[_BSTNode[Any, Any]]) -> int:
       def _dfs(node: Optional[_BSTNode[Any, Any]], is_left_child: Optional[bool]) -> int:
           if node is None:
               return 0
           has_only_left = (node.left is not None) and (node.right is None)
           has_only_right = (node.left is None) and (node.right is not None)
           is_bend = (
               (is_left_child is True and has_only_right)
               or (is_left_child is False and has_only_left)
           )
           return (
               (1 if is_bend else 0)
               + _dfs(node.left, True)
               + _dfs(node.right, False)
           )

       return _dfs(root, None)
   ```
   Visits every node exactly once in $\Theta(n)$ preorder time.

3. **Bounded-Depth BST Range Search**:
   ```python
   def range_search_depth_bounded(
       root: Optional[_BSTNode[K, V]], max_level: int, low: K, high: K
   ) -> list[K]:
       result: list[K] = []

       def _dfs(node: Optional[_BSTNode[K, V]], level: int) -> None:
           if node is None or level > max_level:
               return
           if low < node.key:
               _dfs(node.left, level + 1)
           if low <= node.key <= high:
               result.append(node.key)
           if node.key < high:
               _dfs(node.right, level + 1)

       _dfs(root, 1)
       return result
   ```
   - **Complexity**: Prunes both by depth ($level > M$) and by BST key intervals. Since at most $2^M - 1$ nodes exist in the first $M$ levels and at most $n$ nodes exist overall, it visits at most $O(\min(n, 2^M))$ nodes in the worst case (and $O(\min(h, M) + k)$ when returning $k$ keys). $\blacksquare$

---

<a id="solution-9"></a>
### Solution 9: AVL Rotations Trace and B-Tree Proactive Node Splitting

1. **AVL Tree Trace**:
   - **Initial Tree** from preorder `15 - 6 - 4 - 7 - 50 - 23`:
     Root `15` has left child `6` (children `4`, `7`) and right child `50` (left child `23`). Every node has $|\text{bf}| \le 1$.
   - **Insert `71`**: Attached as right child of `50`. No imbalance (`50` has children `23` and `71`).
   - **Insert `27`**: Attached as right child of `23`. $\text{bf}(23) = -1, \text{bf}(50) = +1, \text{bf}(15) = -1$. Still balanced!
   - **Insert `38`**: Attached as right child of `27`. Now node `23` has $\text{bf}(23) = -2$ and its right child `27` has $\text{bf}(27) = -1$: **RR imbalance at `23`** $\implies$ Single Left Rotation at `23` promotes `27` (with children `23` and `38`) as the left child of `50`. Preorder: `15 - 6 - 4 - 7 - 50 - 27 - 23 - 38 - 71`.
   - **Insert `19`**: Attached as left child of `23`. Now $\text{bf}(50) = +2$ (left subtree at `27` has height $2$, right child `71` has height $0$) and $\text{bf}(27) = +1$: **LL imbalance at `50`** $\implies$ Single Right Rotation at `50` promotes `27` as right child of `15`, with left child `23` (left child `19`) and right child `50` (children `38`, `71`). Preorder: `15 - 6 - 4 - 7 - 27 - 23 - 19 - 50 - 38 - 71`.
   - **Insert `11`**: Attached as right child of `7`. Balanced ($\text{bf}(6) = -1$).
   - **Insert `21`**: Attached as right child of `19`. Now $\text{bf}(23) = +2$ and $\text{bf}(19) = -1$: **LR imbalance at `23`** $\implies$ Double Rotation (`rotate_left(19)` then `rotate_right(23)`) makes `21` the left child of `27` with children `19` and `23`.
   - **Insert `24`**: Attached as right child of `23`. Balanced.
   - **Insert `25`**: Attached as right child of `24`. **RR imbalance at `23`** $\implies$ Single Left Rotation at `23` promotes `24` (with children `23` and `25`). Final preorder: `15 - 6 - 4 - 7 - 11 - 27 - 21 - 19 - 24 - 23 - 25 - 50 - 38 - 71`.

2. **B-Tree Trace (Max $3$ Keys per Node)**:
   - Insert `14, 2, 10`: Root is `[2, 10, 14]`.
   - Insert `6`: Root overflows to `[2, 6, 10, 14]` $\implies$ splits around median `6` (or `10`): Root `[10]`, left child `[2, 6]`, right child `[14]`.
   - Insert `7, 1`: Left child becomes `[1, 2, 6, 7]` $\implies$ splits around `2`: Root `[2, 10]`, children `[1]`, `[6, 7]`, `[14]`.
   - Insert `4, 8`: Middle child becomes `[4, 6, 7, 8]` $\implies$ splits around `6`: Root `[2, 6, 10]`, children `[1]`, `[4]`, `[7, 8]`, `[14]`. $\blacksquare$

---

<a id="solution-10"></a>
### Solution 10: $O(n)$ Binary Tree Reconstruction from Traversals and Balanced BST Insertion Order

1. **Hand Reconstruction (`Preorder: E U R M A O N D V S Z T`, `Inorder: M R A U O Z S V D N E T`)**:
   - Root is `E` (first in preorder). In inorder, `M R A U O Z S V D N` is the left subtree of `E`, and `T` is the right subtree of `E`.
   - Recursively decomposing the left subtree (root `U`, left `M R A` with root `R`, right `O Z S V D N` with root `O` and right child `N` -> left child `D` -> left child `V` -> left child `S` -> left child `Z`):
   - **Postorder Traversal (`Left -> Right -> Root`)**: `M A R Z S V D N O U T E`.

2. **$O(n)$ Reconstruction Implementation**:
   ```python
   def build_tree_from_pre_in(
       preorder: list[K], inorder: list[K]
   ) -> Optional[_BSTNode[K, None]]:
       in_pos = {val: idx for idx, val in enumerate(inorder)}

       def _build(pre_l: int, pre_r: int, in_l: int, in_r: int) -> Optional[_BSTNode[K, None]]:
           if pre_l > pre_r:
               return None
           root_key = preorder[pre_l]
           mid = in_pos[root_key]
           left_size = mid - in_l
           root = _BSTNode(key=root_key, value=None)
           root.left = _build(pre_l + 1, pre_l + left_size, in_l, mid - 1)
           root.right = _build(pre_l + left_size + 1, pre_r, mid + 1, in_r)
           return root

       return _build(0, len(preorder) - 1, 0, len(inorder) - 1)
   ```
   - **Why $\Theta(n)$**: Precomputing `in_pos` takes $\Theta(n)$ expected time, and each of the $n$ recursive calls performs $O(1)$ arithmetic and dictionary lookup without copying sublists ($T(n) = T(k) + T(n-1-k) + \Theta(1) = \Theta(n)$). Without the hash map (or if list slicing `inorder[:mid]` is used), a skewed tree gives $T(n) = T(n-1) + \Theta(n) = \Theta(n^2)$.

3. **Balanced BST Insertion Order**:
   Repeatedly emit the median element $A[\lfloor(\text{low} + \text{high})/2\rfloor]$ before recursively emitting the medians of the left half and right half (preorder of the implicit balanced binary search tree):
   ```python
   def balanced_bst_insertion_order(sorted_arr: list[T]) -> list[T]:
       result: list[T] = []

       def _emit(low: int, high: int) -> None:
           if low > high:
               return
           mid = (low + high) // 2
           result.append(sorted_arr[mid])
           _emit(low, mid - 1)
           _emit(mid + 1, high)

       _emit(0, len(sorted_arr) - 1)
       return result
   ```
   Runs in $\Theta(n)$ time and guarantees height $\lfloor \log_2 n \rfloor$. $\blacksquare$

---

<a id="solution-11"></a>
### Solution 11: Heap Comparators, FIFO/LIFO Simulation, and Top-$K$ Subset Selection

1. **Queue and Stack via Priority Queue**:
   Maintain an integer counter `seq = 0` incremented on every insertion, and store pairs `(seq, item)`:
   - **FIFO Queue**: Use a **Min-Heap** ordered by `seq`. Older items have smaller `seq` and are extracted first.
   - **LIFO Stack**: Use a **Max-Heap** ordered by `seq`. Newer items have larger `seq` and are extracted first.
   - **Trade-off**: Each insertion/extraction takes $O(\log n)$ time instead of $O(1)$ time for a dedicated `LinkedQueue` or `DynamicStack`.

2. **Re-Heapifying with a New Comparator in $\Theta(n)$**:
   Simply update `self._key = new_key` and invoke `self._floyd_heapify()`. By Theorem 5.1, Floyd's bottom-up `sift_down` pass from $\lfloor n/2 \rfloor - 1$ down to $0$ establishes the heap invariant for any total preorder in $\Theta(n)$ worst-case time.

3. **Top-$K$ Selection Comparison**:
   - **Approach A (Max-Heap Floyd `heapify` + $k$ pops)**: $\Theta(n)$ to heapify + $k$ extractions of $O(\log n)$ each = **$\Theta(n + k \log n)$** time.
   - **Approach B (Size-$k$ Min-Heap of largest seen)**: $O(k)$ to initialize on the first $k$ elements + $(n - k)$ steps each taking $O(1)$ comparison and at most $O(\log k)$ `sift_down` = **$O(n \log k)$** worst-case time and $\Theta(k)$ memory.
   - When $k = \Theta(1)$ or $n$ is a massive stream that cannot fit in memory, Approach B requires only $O(k)$ space and $O(n \log k)$ time; when $n$ is already in an array in memory, Approach A's $\Theta(n + k \log n)$ is faster whenever $k = o(n / \log n)$ (and in fact strictly $\Theta(n)$ for all $k = O(n / \log n)$!). $\blacksquare$

---

<a id="solution-12"></a>
### Solution 12: $K$-Way Sorted Array Merge and Greedy Heap Element Combination

1. **$K$-Way Sorted Array Merge in $O(n \log k)$**:
   ```python
   from data_structures import BinaryHeap

   def k_way_merge(arrays: list[list[int]]) -> list[int]:
       initial = [
           (arr[0], arr_idx, 0)
           for arr_idx, arr in enumerate(arrays)
           if len(arr) > 0
       ]
       heap = BinaryHeap(initial)  # Floyd O(k) initialization
       merged: list[int] = []

       while not heap.is_empty():
           val, arr_idx, elem_idx = heap.pop()
           merged.append(val)
           next_idx = elem_idx + 1
           if next_idx < len(arrays[arr_idx]):
               heap.push((arrays[arr_idx][next_idx], arr_idx, next_idx))

       return merged
   ```
   - **Complexity**: The heap holds at most $k$ elements at any time. Initializing takes $O(k)$, and each of the $n$ elements is popped once and triggers at most one push of cost $O(\log k)$, giving $O(n \log k)$ total time and $O(k)$ heap space.

2. **Threshold Combination (`combine_above_threshold`)**:
```python
from typing import Optional
from data_structures import BinaryHeap


def combine_above_threshold(arr: list[int], k_threshold: int) -> Optional[list[int]]:
    heap = BinaryHeap(arr)  # Copies `arr` and runs O(n) Floyd heapify
    while not heap.is_empty() and heap.peek() <= k_threshold:
        if len(heap) < 2:
            return None
        smallest = heap.pop()
        second_smallest = heap.pop()
        heap.push(smallest + 2 * second_smallest)
    return [heap.pop() for _ in range(len(heap))]
```
   - **Trace on `[11, 14, 8, 19, 42, 3, 1, 9]`, $K = 13$**:
     - Initial min elements: `1, 3` $\to 1 + 2(3) = 7$. Remaining $\le 13$: `7, 8, 9, 11`.
     - Next: `7, 8` $\to 7 + 2(8) = 23 > 13$. Remaining $\le 13$: `9, 11`.
     - Next: `9, 11` $\to 9 + 2(11) = 31 > 13$.
     - Now minimum in heap is `14 > 13`. Loop terminates with `[14, 19, 23, 31, 42]`.
   - **Complexity**: Heapify takes $\Theta(n)$ time. Each iteration reduces the heap size by $1$, so at most $n - 1$ iterations occur, each costing $O(\log n)$ time: $O(n \log n)$ worst-case time. $\blacksquare$

---

<a id="solution-13"></a>
### Solution 13: Streaming Median ADT via Dual Heaps

```python
from data_structures import BinaryHeap

class StreamingMedian:
    """Maintain the median of a dynamic number stream in O(log n) per insertion and O(1) per query."""

    def __init__(self) -> None:
        self._low = BinaryHeap[float]   # Max-heap of smaller half
        self._high = BinaryHeap[float] # Min-heap of larger half

    def add(self, x: float) -> None:
        if self._low.is_empty() or x <= self._low.peek():
            self._low.push(x)
        else:
            self._high.push(x)

        # Rebalance sizes to maintain |low| in {|high|, |high| + 1}
        if len(self._low) > len(self._high) + 1:
            self._high.push(self._low.pop())
        elif len(self._high) > len(self._low):
            self._low.push(self._high.pop())

    def get_median(self) -> float:
        if self._low.is_empty():
            raise ValueError("No elements in stream.")
        if len(self._low) > len(self._high):
            return self._low.peek()
        return 0.5 * (self._low.peek() + self._high.peek())
```
- **Correctness & Complexity**:
  - **Order Invariant**: Every $u \in H_{\text{low}}$ and $v \in H_{\text{high}}$ satisfies $u \le v$.
  - **Size Invariant**: $|H_{\text{low}}| = \lceil n / 2 \rceil$ and $|H_{\text{high}}| = \lfloor n / 2 \rfloor$.
  - Thus when $n$ is odd, the median is $\max(H_{\text{low}})$; when $n$ is even, it is $\frac{1}{2}(\max(H_{\text{low}}) + \min(H_{\text{high}}))$, both accessible via `peek()` in **$O(1)$ worst-case time**, while `add(x)` performs at most two heap pushes and one pop in **$O(\log n)$ worst-case time**. $\blacksquare$

---

<a id="solution-14"></a>
### Solution 14: Dictionary with $O(1)$ Global `add_all(m)` Offset

```python
from data_structures import ChainedHashTable

class OffsetDictionary(Generic[K]):
    """Dictionary supporting get, put, remove, add, and global add_all in O(1) expected time."""

    def __init__(self) -> None:
        self._table = ChainedHashTable[K, int]()
        self._global_offset: int = 0

    def put(self, x: K, y: int) -> None:
        self._table.put(x, y - self._global_offset)

    def get(self, x: K) -> int:
        return self._table.get(x) + self._global_offset

    def remove(self, x: K) -> int:
        return self._table.remove(x) + self._global_offset

    def add(self, x: K, delta: int) -> None:
        curr_stored = self._table.get(x)
        self._table.put(x, curr_stored + delta)

    def add_all(self, m: int) -> None:
        self._global_offset += m
```
- **Representation Invariant**: At any state, for every key $x$ present in `_table`, its true logical value is:
  $$
  v_{\text{logical}}(x) = v_{\text{stored}}(x) + G,
  $$
  where $G = \text{\_global\_offset}$.
  - When `put(x, y)` stores $v_{\text{stored}}(x) = y - G$, subsequent queries return $(y - G) + G = y$.
  - When `add_all(m)` increments $G \gets G + m$, every key's logical value increases by $m$ simultaneously in $O(1)$ time without touching `_table`. $\blacksquare$

---

<a id="solution-15"></a>
### Solution 15: Union-Find Rank Invariants and Path Compression Analysis

1. **Strict Rank Monotonicity ($\text{rank}[x] < \text{rank}[\text{parent}[x]]$ for $x \ne \text{parent}[x]$)**:
   - Initially all nodes are roots ($x = \text{parent}[x]$), so the condition holds vacuously.
   - When `union(x, y)` merges two roots $r_x \ne r_y$:
     - If $\text{rank}[r_x] < \text{rank}[r_y]$, $\text{parent}[r_x]$ becomes $r_y$, satisfying $\text{rank}[r_x] < \text{rank}[r_y]$.
     - If $\text{rank}[r_x] = \text{rank}[r_y] = r$, $\text{parent}[r_y]$ becomes $r_x$ and $\text{rank}[r_x]$ is incremented to $r + 1 > r = \text{rank}[r_y]$.
   - Once a node $u$ becomes a non-root child, it is never a root again, so $\text{rank}[u]$ is permanently frozen. Path compression replaces $\text{parent}[u]$ with an ancestor $r$ higher up the parent chain; by induction along the chain, $\text{rank}[u] < \text{rank}[\text{parent}[u]] \le \text{rank}[r]$, preserving strict inequality.

2. **Subtree Size Lower Bound ($\ge 2^{\text{rank}[x]}$)**:
   We prove by induction on the number of operations that any root $r$ of rank $k$ has at least $2^k$ nodes in its tree:
   - **Base Case ($k = 0$)**: A newly created singleton set has $1 = 2^0$ node.
   - **Inductive Step**: A root's rank increases to $k+1$ only when two distinct roots $r_1, r_2$ both of rank $k$ are merged by `union`. By the inductive hypothesis, their disjoint trees contain at least $2^k$ and $2^k$ nodes respectively, so the merged tree has at least $2^k + 2^k = 2^{k+1}$ nodes. Path compression only re-parents nodes to the root of the *same* tree, so it never changes the set of descendants of a root! When a node $x$ ceases to be a root, its rank is frozen forever, and any future path compression on a node inside $x$'s subtree only moves nodes to ancestors of $x$. To state the subtree bound precisely for non-roots under path compression, define $S(x)$ as the set of nodes that were descendants of $x$ at the moment $x$ ceased to be a root; $|S(x)| \ge 2^{\text{rank}[x]}$, and for any two distinct nodes $x, y$ of the **same** rank $r$, neither can ever be an ancestor of the other (by Part 1, since ancestors have strictly larger rank!), so their frozen descendant sets $S(x)$ and $S(y)$ are **pairwise disjoint**!

3. **Maximum Rank and Node Count Bound**:
   Because all nodes of a fixed rank $r$ have pairwise disjoint descendant sets $S(x)$ each of size $|S(x)| \ge 2^r$ within the $n$-element universe:
   $$
   (\text{number of nodes of rank } r) \cdot 2^r \le n \implies (\text{number of nodes of rank } r) \le \frac{n}{2^r}.
   $$
   In particular, for at least $1$ node of rank $r$ to exist, we must have $2^r \le n \implies r \le \lfloor \log_2 n \rfloor$. $\blacksquare$
