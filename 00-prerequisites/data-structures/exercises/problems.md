# Exercises: Core Data Structures (`problems.md`)

**Module**: `00.2` — Stage 00: Prerequisites and Foundations  
**Companion Solutions**: [`solutions.md`](solutions.md)  
**Difficulty Scale**: Internal 6-tier progression (`Level 0` through `Level 5`). Adapted and expanded from the FIUBA *Algorithms and Data Structures* (AyED) problem sets on stacks, queues, lists, hash tables, trees, and heaps.

---

<a id="problem-1"></a>
### Problem 1: Balanced Delimiters and `multitop(n)` Stack Primitive
- **Difficulty**: `Level 0`
- **Learning Objectives**: Distinguish ADT client functions from internal data-structure primitives and apply LIFO invariants to nested delimiter matching (AyED Guide 1.1 & 1.19).
- **Prerequisites**: Section 2.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. Implement a **primitive** method `multitop(self, n: int) -> list[T]` on `DynamicStack[T]` that returns a list containing the top $n$ elements of the stack (in the order they would be popped) **without modifying the stack or using any auxiliary data structure**. If the stack contains fewer than $n$ elements, return all elements currently in the stack. State its worst-case time complexity.
2. Implement a **client function** `is_balanced(text: str) -> bool` (using only public stack ADT methods `push`, `pop`, `peek`, `is_empty`) that determines whether a string containing brackets `(`, `)`, `[`, `]`, `{`, `}` is properly balanced. Trace your algorithm on `"[{([])}]"`, `"[(])"`, and `"(()"`.

<details>
<summary><strong>Hint 1</strong></summary>
In part 1, because `multitop` is a *primitive* of `DynamicStack`, it has direct read access to `self._data` and `self._size`. In part 2, push opening brackets onto a stack and match each closing bracket against `stack.pop()`.
</details>

---

<a id="problem-2"></a>
### Problem 2: Separate Chaining vs. Open Addressing Collision & Tombstone Trace
- **Difficulty**: `Level 1`
- **Learning Objectives**: Trace collision resolution under Separate Chaining and Linear Probing with `EMPTY`/`OCCUPIED`/`DELETED` tombstones, and analyze pathological hash functions (AyED Guide 4.8).
- **Prerequisites**: Section 3.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Consider a hash table of initial capacity $m = 26$ whose hash function maps an English word $w$ to the $0$-indexed alphabetical position of its first letter: $h(w) = \text{ord}(w[0].\text{lower}()) - \text{ord}(\text{'a'})$.
1. Show the final state of (a) a **Separate Chaining** hash table and (b) an **Open Addressing (Linear Probing)** hash table after inserting the sequence of keys (with their initial hash indices in parentheses):
   `Ambulance (0)`, `Goat (6)`, `Mango (12)`, `Apricot (0)`, `Giraffe (6)`, `Zebra (25)`, `Zucchini (25)`, `Mango (12, update)`, `Badger (1)`.
2. In the Open Addressing table from part 1(b), suppose we now execute `remove("Zebra")` followed by `get("Zucchini")` and `get("Badger")`. Explain step by step which slots are probed and why replacing `Zebra`'s slot with `EMPTY` instead of `DELETED` would break both lookups.
3. Suppose $n$ distinct keys starting with `'a'` and $1$ key starting with `'m'` are inserted into this table (assuming capacity $m > 2n$). Compare the worst-case time of `get` for the `'m'` key in Separate Chaining vs. Linear Probing.

<details>
<summary><strong>Hint 1</strong></summary>
When `Zucchini (25)` is inserted into the Open Addressing table, slot $25$ (`Zebra`) is occupied, so Linear Probing wraps around modulo $26$ to slot $0$ (`Ambulance`), slot $1$ (`Apricot`), and lands at slot $2$! Where does `Badger (1)` land?
</details>

---

<a id="problem-3"></a>
### Problem 3: Single-Pass $k$-th from End and Internal Iterator Reductions
- **Difficulty**: `Level 2`
- **Learning Objectives**: Use two-pointer lead-lag traversal on singly linked lists and write closures for internal iterators (AyED Guide 1.5 & 1.13).
- **Prerequisites**: Section 2.3 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. Given a `SinglyLinkedList[T]` that has **only** a `_head` pointer (assume `_size` is unknown), implement a primitive `kth_from_end(self, k: int) -> T` that returns the element $k$ positions from the end ($k=1$ returns the last element; for `[1, 5, 10, 3, 6, 8]` and $k=4$, it returns `10`) by traversing the list **only once** and using $O(1)$ auxiliary memory. Prove its loop invariant and complexity.
2. Using **only** the list's **internal iterator** `iterate(visit: Callable[[int], bool])` (and not the external iterator), implement a function `sum_even_until_negative(lst: SinglyLinkedList[int]) -> int` that computes the sum of all even integers in `lst` that appear **before** the first negative integer (stopping traversal immediately as soon as a negative integer is encountered).

<details>
<summary><strong>Hint 1</strong></summary>
For part 1, advance a `fast` pointer $k$ steps ahead of `slow`, then advance both `fast` and `slow` one step at a time until `fast` reaches `None`.
</details>

---

<a id="problem-4"></a>
### Problem 4: Non-Destructive Stack Ordering Check and Deduplicated Stack Merge
- **Difficulty**: `Level 2`
- **Learning Objectives**: Preserve input state using auxiliary LIFO reversals and merge ordered stacks in linear time (AyED Guide 1.6 & 1.16).
- **Prerequisites**: Section 2.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. A stack of integers is said to be *strictly ascending from top to bottom* if each element popped is strictly smaller than the element immediately below it. Implement a client function `is_ascending_stack(s: DynamicStack[int]) -> bool` that returns whether `s` is strictly ascending **and leaves `s` in its exact original state** upon return. Justify the time and space complexity.
2. Given two stacks `s1` and `s2` of sizes $N$ and $M$ whose elements were pushed in non-decreasing order (so the largest elements are at the tops of `s1` and `s2`, with possible duplicates), implement `merge_unique_stacks(s1: DynamicStack[int], s2: DynamicStack[int]) -> list[int]` returning a strictly increasing sorted array of all distinct values from both stacks in $\Theta(N + M)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
In part 1, pop elements from `s` into an auxiliary stack `aux` while checking the inequality, then pop everything from `aux` back into `s` before returning. In part 2, popping from `s1` and `s2` yields elements in *non-increasing* order (largest to smallest).
</details>

---

<a id="problem-5"></a>
### Problem 5: Dictionary Symmetric Difference and $O(n)$ Two-Sum
- **Difficulty**: `Level 2`
- **Learning Objectives**: Achieve $O(n)$ expected complexity by replacing nested $O(n^2)$ searches with hash table lookups (AyED Guide 4.11 & 4.14).
- **Prerequisites**: Section 3.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. The **symmetric difference** of two dictionaries $D_1, D_2$ is a new dictionary containing all key-value pairs $(k, v)$ whose key $k$ belongs to $D_1$ but not $D_2$, or belongs to $D_2$ but not $D_1$. Implement `symmetric_difference_dict(d1: ChainedHashTable[K, V], d2: ChainedHashTable[K, V]) -> ChainedHashTable[K, V]` and analyze its expected time complexity in terms of $n_1 = |D_1|$ and $n_2 = |D_2|$.
2. Given an unsorted array $A[0 \dots n-1]$ of $n$ integers and a target integer $K$, design and implement an algorithm `has_two_sum(arr: list[int], target: int) -> bool` that determines in $O(n)$ expected time whether there exist two distinct indices $i \ne j$ such that $A[i] + A[j] = K$.

<details>
<summary><strong>Hint 1</strong></summary>
In part 2, as you iterate through $x = A[i]$, check whether the complement $K - x$ is already in a hash set of previously seen elements *before* inserting $x$ into the set (this automatically handles the case $x + x = K$ cleanly).
</details>

---

<a id="problem-6"></a>
### Problem 6: Sorting a Stack Using Only One Auxiliary Stack
- **Difficulty**: `Level 2`
- **Learning Objectives**: Formulate an Insertion-Sort invariant across two LIFO stacks (AyED Guide 1.11).
- **Prerequisites**: Section 2.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Implement a client function `sort_stack(s: DynamicStack[int]) -> None` that sorts `s` in ascending order (so that upon completion, the largest element is at the top of `s` and the smallest is at the bottom) using **only one additional `DynamicStack[int]`** as auxiliary storage (no arrays, queues, or recursion).
State the loop invariant maintained by the auxiliary stack, prove correctness, and analyze the worst-case and best-case time complexity.

<details>
<summary><strong>Hint 1</strong></summary>
Maintain the invariant that the auxiliary stack `aux` is always sorted. When you pop `curr = s.pop()`, if `curr` is smaller than `aux.peek()`, pop elements from `aux` back onto `s` until `curr` can be placed in its correct sorted position on `aux`.
</details>

---

<a id="problem-7"></a>
### Problem 7: `MaxStack` in Worst-Case $O(1)$ and `MinQueue` in Amortized $O(1)$
- **Difficulty**: `Level 2`
- **Learning Objectives**: Augment sequential ADTs with prefix-extrema tracking to answer aggregate queries in $O(1)$ time (AyED Guide 1.14).
- **Prerequisites**: Section 2.1 & Section 4.3 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. Design and implement a `MaxStack[T]` ADT supporting `push(x)`, `pop()`, `peek()`, and `get_max()`, where **every** primitive runs in **strict worst-case $O(1)$ time**. Show how to optimize space so the auxiliary maximum stack only pushes when $x \ge \text{current\_max}$.
2. Using two augmented stacks (`MinStack` instances), design a `MinQueue[T]` FIFO queue supporting `enqueue(x)`, `dequeue()`, and `get_min()` in **$O(1)$ amortized time** per operation.

<details>
<summary><strong>Hint 1</strong></summary>
In a stack, because elements leave in strict reverse order of arrival, the maximum of the bottom $k$ elements depends only on those $k$ elements and cannot be invalidated until the $k$-th element itself is popped. For `MinQueue`, combine the Two-Stack Queue (Module `00.1` Problem 8) with `MinStack`: the global minimum of the queue is simply $\min(S_{\text{in}}.\text{get\_min}(), S_{\text{out}}.\text{get\_min}())$.
</details>

---

<a id="problem-8"></a>
### Problem 8: Binary Tree Bends (`Quiebres`), Inorder Successor Property, and Bounded-Depth Range Search
- **Difficulty**: `Level 4`
- **Learning Objectives**: Prove structural properties of binary trees and combine depth pruning with BST key-order pruning (AyED Guide 5.9, 5.15, 5.17).
- **Prerequisites**: Section 4.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. **Inorder Predecessor/Successor Structural Lemma (AyED Guide 5.15)**: Let $u$ be a node in a Binary Tree that has **both** a left child and a right child. Prove rigorously that:
   - $u$'s **inorder predecessor** $p$ cannot have a right child; and
   - $u$'s **inorder successor** $s$ cannot have a left child.
2. **Binary Tree Bends (`Quiebres`, AyED Guide 5.9)**: A *bend* (*quiebre*) in a binary tree occurs at a node $v$ when either:
   - $v$ is the **right child** of its parent, $v$ has **only one child**, and that child is $v$'s **left child**; or
   - $v$ is the **left child** of its parent, $v$ has **only one child**, and that child is $v$'s **right child**.
   Implement a recursive function `count_bends(root) -> int` in $\Theta(n)$ time.
3. **Bounded-Depth BST Range Search (AyED Guide 5.17)**: Implement a BST primitive `range_search_depth_bounded(self, max_level: int, low: K, high: K) -> list[K]` that returns all keys $k \in [\text{low}, \text{high}]$ located within the first $M = \text{max\_level}$ levels of the tree (counting the root as level $1$), performing the minimum possible number of node visits and key comparisons. Analyze its time complexity as a function of $M$, tree height $h$, and $n$.

<details>
<summary><strong>Hint 1</strong></summary>
For part 1, where is the inorder successor $s$ of a node $u$ with two children located? It is the leftmost node in $u.\text{right}$. If $s$ had a left child $x$, where would $x$ appear in the inorder traversal relative to $u$ and $s$?
</details>

---

<a id="problem-9"></a>
### Problem 9: AVL Rotations Trace and B-Tree Proactive Node Splitting
- **Difficulty**: `Level 4`
- **Learning Objectives**: Execute single (LL, RR) and double (LR, RL) AVL rotations by hand and trace B-tree splits (AyED Guide 5.7 & 5.8).
- **Prerequisites**: Section 4.2 & Section 4.3 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. **AVL Tree Trace (AyED Guide 5.7)**: An initial AVL tree of integers has preorder traversal `15 - 6 - 4 - 7 - 50 - 23`.
   - Reconstruct the initial AVL tree and verify that every node has balance factor in $\{-1, 0, +1\}$.
   - Trace the insertion of the keys `71, 27, 38, 19, 11, 21, 24, 25` one by one. For each insertion that causes an imbalance $|\text{bf}(z)| = 2$, identify the lowest unbalanced node $z$, classify the rotation type (**LL**, **RR**, **LR**, or **RL**), and give the preorder traversal of the tree after rebalancing.
2. **B-Tree Trace (AyED Guide 5.8)**: Consider an initially empty B-Tree with a maximum of $3$ keys per node (minimum degree $t = 2$, i.e., a 2-3-4 tree where a node splits upon exceeding $3$ keys). Trace the insertion of `14, 2, 10, 6, 7, 1, 4, 8`, showing each node split and median promotion.

<details>
<summary><strong>Hint 1</strong></summary>
In part 1, inserting `71` keeps the tree balanced; inserting `27` makes node `50` have left child `23` (with right child `27`, so $\text{bf}(23) = -1$) and right child `71` (so $\text{bf}(50) = +1$, still balanced!). Inserting `38` next causes an imbalance—at which node, and what type?
</details>

---

<a id="problem-10"></a>
### Problem 10: $O(n)$ Binary Tree Reconstruction from Traversals and Balanced BST Insertion Order
- **Difficulty**: `Level 4`
- **Learning Objectives**: Reconstruct trees from preorder + inorder traversals in $\Theta(n)$ time using hash-map index lookup and order array insertions to guarantee a balanced BST (AyED Guide 5.12, 5.13, 5.14).
- **Prerequisites**: Section 3.2 & Section 4.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. **Hand Reconstruction (AyED Guide 5.14)**: Reconstruct the unique binary tree whose preorder traversal is `E U R M A O N D V S Z T` and whose inorder traversal is `M R A U O Z S V D N E T`, and write its **postorder** traversal.
2. **$O(n)$ Algorithm vs. $O(n^2)$ Trap (AyED Guide 5.12)**: Implement `build_tree_from_pre_in(preorder: list[T], inorder: list[T]) -> Optional[_BSTNode[T, None]]`. Explain why slicing arrays or scanning `inorder` linearly at each recursive call leads to $O(n^2)$ worst-case time on skewed trees, and use a hash map of inorder indices plus integer index bounds to achieve $\Theta(n)$ worst-case time.
3. **Balanced Insertion Permutation (AyED Guide 5.13)**: Given a sorted array $A[0 \dots n-1]$ of distinct keys, implement `balanced_bst_insertion_order(sorted_arr: list[T]) -> list[T]` returning a permutation of $A$ such that inserting the keys in that order into a standard (unbalanced) `BST` produces a tree of height $\lfloor \log_2 n \rfloor$.

<details>
<summary><strong>Hint 1</strong></summary>
In `preorder`, the first element is always the root of the current subtree. Its position `mid` in `inorder` tells you the exact number of nodes `left_size = mid - in_start` in the left subtree!
</details>

---

<a id="problem-11"></a>
### Problem 11: Heap Comparators, FIFO/LIFO Simulation, and Top-$K$ Subset Selection
- **Difficulty**: `Level 4`
- **Learning Objectives**: Master binary heap invariants, Floyd's $O(n)$ re-heapification, and compare $O(n + k \log n)$ vs. $O(n \log k)$ Top-$K$ selection (AyED Guide 6.1, 6.6, 6.8, 6.12).
- **Prerequisites**: Section 5 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. **Simulating Queue and Stack with a Priority Queue (AyED Guide 6.6)**: Explain how to implement both a FIFO Queue and a LIFO Stack using only a Priority Queue (Binary Heap) and a monotonically increasing integer timestamp counter. What is the time complexity of each push/pop operation compared to `LinkedQueue` and `DynamicStack`?
2. **$O(n)$ Comparator Change (AyED Guide 6.1)**: Implement a method on `BinaryHeap` that receives a new comparison key function and reorders the internal array in-place in $\Theta(n)$ time so that it satisfies the heap invariant with respect to the new comparator.
3. **Two Approaches to Top-$K$ Longest Strings / Maximum-Sum $K$-Subset (AyED Guide 6.8 & 6.12)**: Given an array of $n$ items and an integer $1 \le k \le n$, we want to extract the $k$ largest items:
   - **Approach A**: Build a Max-Heap of all $n$ elements using Floyd's `heapify`, then call `pop()` $k$ times.
   - **Approach B**: Maintain a Min-Heap of size at most $k$ containing the $k$ largest elements seen so far; for each remaining element, if it is larger than `min_heap.peek()`, replace the root.
   Derive the tight complexity of Approach A and Approach B, and state when each is asymptotically superior.

<details>
<summary><strong>Hint 1</strong></summary>
Approach A takes $\Theta(n + k \log n)$ time and $\Theta(n)$ space (or $O(1)$ auxiliary if in-place), while Approach B takes $O(n \log k)$ time and $\Theta(k)$ auxiliary space (and works on infinite streams where $n$ cannot fit in RAM!).
</details>

---

<a id="problem-12"></a>
### Problem 12: $K$-Way Sorted Array Merge and Greedy Heap Element Combination
- **Difficulty**: `Level 4`
- **Learning Objectives**: Design $O(n \log k)$ multi-way merging and dynamic priority-queue simulation algorithms (AyED Guide 6.10 & 6.13).
- **Prerequisites**: Section 5 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. **$K$-Way Merge (AyED Guide 6.10)**: You are given $k$ sorted arrays $A_0, A_1, \dots, A_{k-1}$ containing a total of $n = \sum_{i=0}^{k-1} |A_i|$ integers. Implement `k_way_merge(arrays: list[list[int]]) -> list[int]` using a Min-Heap of size at most $k$ to produce a single sorted array of all $n$ elements in $O(n \log k)$ worst-case time and $O(k)$ auxiliary heap space. Explain why sequential pairwise merging takes $O(n k)$ time if done naively.
2. **Threshold Combination via Min-Heap (AyED Guide 6.13)**: Given an array of integers and a threshold $K$, we want every remaining element to be strictly greater than $K$. As long as the smallest element in the collection is $\le K$ (and at least $2$ elements remain), we extract the two smallest elements $x \le y$ and insert a single combined element:
   $$
   z = x + 2y.
   $$
   Implement `combine_above_threshold(arr: list[int], k_threshold: int) -> Optional[list[int]]` (returning `None` if a single element $\le K$ remains that cannot be combined) without mutating `arr`, trace it on `[11, 14, 8, 19, 42, 3, 1, 9]` with $K = 13$, and prove its worst-case time complexity.

<details>
<summary><strong>Hint 1</strong></summary>
In part 1, store 3-tuples `(value, array_index, element_index)` in the Min-Heap. In part 2, use Floyd's $\Theta(n)$ `heapify` to initialize the Min-Heap, then each combination performs two `pop()` calls and one `push()` call.
</details>

---

<a id="problem-13"></a>
### Problem 13: Streaming Median ADT via Dual Heaps
- **Difficulty**: `Level 5`
- **Learning Objectives**: Maintain order-statistic invariants dynamically across a Max-Heap and a Min-Heap (AyED Guide 6.11).
- **Prerequisites**: Section 5 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Design and implement the **`StreamingMedian`** ADT that receives a stream of numbers and supports:
- `add(x: float) -> None` in **$O(\log n)$ worst-case time**, and
- `get_median() -> float` in **$O(1)$ worst-case time** (returning the exact middle element when $n$ is odd, and the average of the two middle elements when $n$ is even).

State the exact two structural invariants relating the lower-half Max-Heap $H_{\text{low}}$ and the upper-half Min-Heap $H_{\text{high}}$, and prove that `add(x)` preserves both invariants in $O(\log n)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
Maintain: (1) **Order Invariant**: every element in $H_{\text{low}}$ is $\le$ every element in $H_{\text{high}}$ (i.e., $\max(H_{\text{low}}) \le \min(H_{\text{high}})$), and (2) **Size Balance Invariant**: $|H_{\text{low}}| \in \{|H_{\text{high}}|, |H_{\text{high}}| + 1\}$.
</details>

---

<a id="problem-14"></a>
### Problem 14: Dictionary with $O(1)$ Global `add_all(m)` Offset
- **Difficulty**: `Level 5`
- **Learning Objectives**: Eliminate $O(n)$ global update loops via lazy global offset invariants (AyED Guide 4.13).
- **Prerequisites**: Section 1 & Section 3.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Design and implement a dictionary ADT **`OffsetDictionary[K]`** mapping keys $x \in K$ to integer values $y \in \mathbb{Z}$ that supports **all five** of the following primitives in **$O(1)$ expected time**:
- `put(x: K, y: int) -> None`: Insert key $x$ with value $y$ (or overwrite $x$'s value to $y$).
- `get(x: K) -> int`: Return the current value associated with $x$.
- `remove(x: K) -> int`: Remove key $x$ and return its current value.
- `add(x: K, delta: int) -> None`: Add $\text{delta}$ to the value associated with key $x$.
- `add_all(m: int) -> None`: Add $m$ to the value of **every** key currently stored in the dictionary.

Prove the representation invariant that links the stored internal value $v_{\text{stored}}(x)$, the global accumulator $G$, and the logical value $v_{\text{logical}}(x)$.

<details>
<summary><strong>Hint 1</strong></summary>
Maintain a single integer variable `global_offset = 0`. When `add_all(m)` is called, simply increment `global_offset += m` in $O(1)$ time! If the logical value of any key $x$ is defined as `stored[x] + global_offset`, what value must `put(x, y)` store in `stored[x]` so that `stored[x] + global_offset == y`?
</details>

---

<a id="problem-15"></a>
### Problem 15: Union-Find Rank Invariants and Path Compression Analysis
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove the fundamental rank-size exponential lemma and rank-monotonicity invariants of Disjoint-Set forests.
- **Prerequisites**: Section 6 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Consider a `DisjointSet` forest on $n$ elements using **Union by Rank** and **Path Compression**. Recall that `rank[x]` is initialized to $0$ at `make_set(x)` and is only modified when two roots of equal rank $r$ are merged (one becomes the child of the other, whose rank increases to $r+1$). Path compression changes `parent[u]` pointers during `find`, but **never modifies `rank[u]`**.
Prove the following three structural lemmas by induction on the sequence of operations:
1. **Strict Rank Increase Along Parent Pointers**: For every node $x$ that is not a root ($x \ne \text{parent}[x]$), $\text{rank}[x] < \text{rank}[\text{parent}[x]]$. Moreover, once a node $x$ becomes a non-root child, $\text{rank}[x]$ never changes again, while $\text{rank}[\text{parent}[x]]$ can only strictly increase under future path compressions.
2. **Subtree Size Lower Bound**: Any node $x$ of rank $r = \text{rank}[x]$ has a subtree containing at least $2^r$ nodes (even after arbitrary path compressions have occurred).
3. **Maximum Rank and Node Count Bound**: For all $x$, $\text{rank}[x] \le \lfloor \log_2 n \rfloor$, and for each integer $r \ge 0$, there are at most $\frac{n}{2^r}$ nodes of rank $r$ in the entire forest.

<details>
<summary><strong>Hint 1</strong></summary>
For part 2, note that path compression only moves descendants of a root $z$ to become direct children of $z$ (or an ancestor of $z$); if $x$ is not an ancestor of $z$, path compression never removes nodes from $x$'s subtree, and while $x$ is a root its subtree size doubles whenever its rank increments from $r$ to $r+1$.
</details>
