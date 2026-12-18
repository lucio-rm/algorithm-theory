# Core Data Structures: ADTs, Invariants & Complexity (`theory/fundamentals.md`)

**Module**: `00.2` — Stage 00: Prerequisites and Foundations  
**Reference Code**: [`python/data_structures.py`](../python/data_structures.py)  
**Exercise Set**: [`exercises/problems.md`](../exercises/problems.md) | [`exercises/solutions.md`](../exercises/solutions.md)

---

## 1. Abstract Data Types (ADTs) vs. Concrete Data Structures

A foundational principle of computer science is the separation between **what** a mathematical object does and **how** it is represented in physical memory:

- **Abstract Data Type (ADT)**: A mathematical model of a domain of values together with a collection of **primitives (operations)** specified purely by their preconditions, postconditions, and algebraic axioms—independent of any programming language or memory layout.
- **Concrete Data Structure**: A specific layout in memory (contiguous arrays, pointer-linked nodes, bit vectors) paired with algorithms implementing an ADT's primitives while maintaining a **Representation Invariant** $\mathcal{I}_{\text{rep}}$.

| Abstract Data Type (ADT) | Mathematical Behavior | Canonical Concrete Realizations |
| :--- | :--- | :--- |
| **Stack (LIFO)** | Last-In, First-Out sequence (`push`, `pop`, `peek`, `is_empty`) | Dynamic Array (`DynamicStack`), Singly Linked List |
| **Queue (FIFO)** | First-In, First-Out sequence (`enqueue`, `dequeue`, `peek`) | Pointer-Linked Queue (`LinkedQueue`), Circular Ring Buffer |
| **List** | Positional sequence with cursor iteration (`insert`, `delete`, `iter`) | Singly/Doubly Linked List (`SinglyLinkedList`), Dynamic Array |
| **Dictionary (Map)** | Key-value mapping $K \rightharpoonup V$ (`put`, `get`, `remove`, `contains`) | Hash Table (`ChainedHashTable`, `OpenAddressingHashTable`) |
| **Ordered Dictionary** | Dictionary over a totally ordered key universe $(K, \le)$ + range queries | `BST`, `AVLTree`, Red-Black Tree, B-Tree |
| **Priority Queue** | Dynamic set extracting extreme element (`push`, `pop_min`/`max`, `peek`) | `BinaryHeap` (Floyd array), Binomial/Fibonacci Heap |
| **Disjoint-Set (Partition)** | Dynamic equivalence relation (`make_set`, `find`, `union`) | Up-tree Forest (`DisjointSet`) with rank + path compression |

---

## 2. Linear Sequential Structures: Stacks, Queues, and Lists

### 2.1 Dynamic Stack (`DynamicStack`) and Hysteresis Resizing

A `DynamicStack` stores its $n$ elements in a contiguous backing array of capacity $C \ge c_{\min}$ at indices $0, 1, \dots, n-1$, where index $n-1$ is the top of the stack.

- **Push**: Write the new element at index $n$ and increment $n \gets n + 1$. If $n = C$ prior to insertion, allocate a new array of capacity $2C$ and copy all $n$ elements before inserting.
- **Pop**: Decrement $n \gets n - 1$ and return the element at index $n$. To reclaim unused memory **without thrashing**, we shrink the capacity to $C / 2$ only when $n \le C / 4$ (and $C > c_{\min}$).

**Theorem 2.1 (Amortized $O(1)$ Cost of Dynamic Stack Operations)**. *Using doubling at $n = C$ and halving at $n = C/4$, any sequence of $m$ `push`, `pop`, and `peek` operations on an initially empty `DynamicStack` takes $\Theta(m)$ total time ($O(1)$ amortized time per operation) while maintaining $C = \Theta(n + 1)$ space.*

*Proof*: As proved in Module `00.1` (Problem 11) via the potential function $\Phi(n, C) = \max(2n - C, C/2 - n) \ge 0$, immediately after any resize (either doubling from $C$ to $2C$ or halving from $C$ to $C/2$), the load factor is exactly $\alpha = n/C = 1/2$, where $\Phi = 0$. Therefore, at least $C/2$ insertions or $C/4$ deletions must occur before the next resize of cost $\Theta(C)$, bounding the amortized cost of every operation by $\hat{c}_i \le 3 = O(1)$. $\blacksquare$

### 2.2 Linked Queue (`LinkedQueue`)

To achieve **strict worst-case $O(1)$** time per operation without array resizing or shifting:
- Maintain a singly linked chain of nodes with two pointers: `head` (the front of the queue, where elements are dequeued) and `tail` (the back of the queue, where elements are enqueued).
- **Why direction matters**: In a singly linked list where each node stores `next`, deleting at `head` is $O(1)$ (`head = head.next`), and appending at `tail` is $O(1)$ (`tail.next = new_node; tail = new_node`). Reversing the roles would make `dequeue` require an $O(n)$ traversal to find the predecessor of `tail`!

### 2.3 Singly Linked List (`SinglyLinkedList`) and Internal vs. External Iterators

Traversing a linked list by calling `get(i)` inside a loop `for i in range(n)` takes $\sum_{i=0}^{n-1} \Theta(i) = \Theta(n^2)$ time. To process $n$ elements in $\Theta(n)$ time while preserving ADT encapsulation (never exposing raw node pointers to the user), we provide two distinct iterator abstractions:

1. **Internal Iterator (`iterate(visit: Callable[[T], bool])`)**:
   - The list controls the traversal loop internally, invoking `visit(item)` on each element in order until either the end of the list is reached or `visit(item)` returns `False` (early termination).
   - **Advantage**: Clean, safe, and impossible for the caller to corrupt node pointers; ideal for reductions (`sum`, `all`, `any`, `find`).
   - **Limitation**: Cannot interleave traversal of two lists simultaneously or pause/resume across external function calls, and cannot mutate structural links mid-iteration.
2. **External Iterator (`ListIterator`)**:
   - Exposes a stateful cursor with `has_next()`, `current()`, `next()`, `insert(x)`, and `delete()`, all running in **$O(1)$ worst-case time**.
   - **Representation Invariant**: To support $O(1)$ insertion *before* and deletion *of* the current element in a singly linked list, the external iterator maintains **two** pointers: `prev` (the node immediately preceding the cursor, or `None` if at `head`) and `curr` (the node currently under the cursor, or `None` if at the end), plus a reference to the parent list to update `head`, `tail`, and `size` on boundary mutations.

---

## 3. Dictionaries and Hash Tables

The **Dictionary ADT** manages a dynamic set of key-value pairs $\{(k_1, v_1), \dots, (k_n, v_n)\}$ with unique keys $k_i \in \mathcal{U}$, supporting `put(k, v)`, `get(k)`, `remove(k)`, and `contains(k)`.

### 3.1 Hash Functions, Universal Hashing, and FNV-1a

A hash table maps the massive universe of keys $\mathcal{U}$ into table slot indices $\{0, 1, \dots, m-1\}$ via a hash function $h : \mathcal{U} \to \{0, \dots, m-1\}$.

- **Simple Uniform Hashing Assumption (SUHA)**: An idealized mathematical model in which each key $k \in \mathcal{U}$ is mapped independently and uniformly across $\{0, \dots, m-1\}$.
- **Universal Hashing (Carter & Wegman, 1979)**: Since any single deterministic hash function $h$ has worst-case collision sets of size $|\mathcal{U}|/m$, a family of hash functions $\mathcal{H}$ is **universal** if for all distinct keys $x \ne y \in \mathcal{U}$:
  $$
  \Pr_{h \sim \mathcal{H}}\bigl[h(x) = h(y)\bigr] \le \frac{1}{m}.
  $$
  For a prime $p > |\mathcal{U}|$, the family $h_{a,b}(x) = ((ax + b) \bmod p) \bmod m$ with $a \in \{1, \dots, p-1\}$ and $b \in \{0, \dots, p-1\}$ is universal. By Linearity of Expectation, for any sequence of keys (even chosen by an adversary who knows $\mathcal{H}$ but not the random seed $(a,b)$), the expected number of keys colliding with $x$ is at most $\frac{n-1}{m} < \alpha$.
- **FNV-1a (Fowler-Noll-Vo)**: For arbitrary byte strings $b_0 b_1 \dots b_{L-1}$, 64-bit FNV-1a initializes `hash = 14695981039346656037` (the offset basis) and for each byte $b_i$ performs:
  $$
  \text{hash} \gets (\text{hash} \oplus b_i) \times \text{1099511628211} \pmod{2^{64}}.
  $$
  XORing before multiplying ensures rapid avalanche of bit differences across all bytes.

### 3.2 Separate Chaining (`ChainedHashTable`) vs. Open Addressing (`OpenAddressingHashTable`)

When two distinct keys $k_1 \ne k_2$ hash to the same index $h(k_1) = h(k_2)$, a **collision** occurs. Let $\alpha = n / m$ denote the **load factor** ($n$ stored keys, $m$ table buckets/slots).

#### 1. Separate Chaining (Open Hashing / *Hash Abierto*)
Each of the $m$ array buckets holds a secondary container (typically a singly linked list) of all $(k, v)$ pairs whose key hashes to that bucket.
- **Expected Lookup Cost under SUHA**:
  - **Unsuccessful search**: Inspects the entire chain at bucket $h(k)$, which has expected length $\mathbb{E}[L_{h(k)}] = \alpha$, taking $\Theta(1 + \alpha)$ expected time.
  - **Successful search**: Inspects $1$ plus the expected number of elements inserted into $k$'s bucket after $k$ (or before $k$), taking $1 + \frac{n-1}{2m} = \Theta(1 + \alpha)$ expected time.
- **Resizing Policy**: When $\alpha \ge \alpha_{\max}$ (typically $\alpha_{\max} = 2.0$), allocate a new table of capacity $2m$, rehash every existing key into the new table, and shrink when $\alpha \le 0.25$. Keeping $\alpha = O(1)$ ensures $\Theta(1)$ expected and amortized time.

#### 2. Open Addressing (Closed Hashing / *Hash Cerrado*)
All $(k, v)$ records are stored directly inside the table array of size $m$ (so necessarily $\alpha = n / m < 1$). Each key $k$ defines a probe sequence $h(k, 0), h(k, 1), \dots, h(k, m-1) \in \{0, \dots, m-1\}$:
- **Linear Probing**: $h(k, i) = (h(k) + i) \bmod m$. Excellent CPU cache locality, but susceptible to **primary clustering** (long contiguous runs of occupied slots grow faster because any key hashing into the run extends it).
- **Quadratic Probing**: $h(k, i) = (h(k) + c_1 i + c_2 i^2) \bmod m$ (e.g., $h(k, i) = (h(k) + (i + i^2)/2) \bmod 2^r$, which visits every slot of a power-of-two table).

#### Why Tombstones (`EMPTY`, `OCCUPIED`, `DELETED`) Are Mandatory in Open Addressing
Suppose keys $k_1$ and $k_2$ both have initial hash $h(k_1) = h(k_2) = 5$. We insert $k_1$ at slot $5$, and then insert $k_2$, which probes slot $5$ (occupied) and lands at slot $6$.
- If we subsequently delete $k_1$ by simply resetting slot $5$ to `EMPTY`, a future search for $k_2$ will probe slot $5$, see `EMPTY`, and **falsely conclude that $k_2$ is not in the table**!
- **Solution**: Each slot maintains one of three states:
  1. `EMPTY` (never occupied since the last rehash): **stops** a search probe immediately.
  2. `OCCUPIED` (currently holds a live $(k, v)$ pair): checked for key equality during search.
  3. `DELETED` (**Tombstone**): indicates a formerly occupied slot whose element was removed. During **search**, probing **continues past** `DELETED` slots; during **insertion**, the first `DELETED` slot encountered along the probe path can be recycled to store the new key (after verifying the key does not already appear later in the probe chain).
- Because accumulated `DELETED` tombstones lengthen unsuccessful search paths even when $n$ is small, the resize trigger in open addressing must account for `(n_occupied + n_deleted) / m >= 0.7`, clearing all tombstones during rehashing.

<details>
<summary><strong>Self-Assessment Checkpoint 3.1: Ordered Chains in Separate Chaining</strong></summary>

**Question (FIUBA AyED Guide 4.9)**: Suppose we modify a Separate Chaining hash table so that the linked list inside each bucket is kept **sorted by key**. How does this affect insertion, deletion, successful search, and unsuccessful search compared to standard unsorted chains?

**Answer**:
When the load factor is maintained at $\alpha = O(1)$ via resizing, the expected chain length is a small constant ($\le 2$). Sorting chains adds comparison overhead on **insertion** (must scan on average $\alpha/2$ nodes to find the sorted insertion point instead of $O(1)$ head prepending if keys are known unique, though checking for duplicate keys already scans the chain). For **unsuccessful search**, sorted chains allow stopping roughly halfway through the chain on average ($\alpha/2$ comparisons instead of $\alpha$), which is only a constant-factor ($2\times$) change and still $\Theta(1 + \alpha)$, while requiringkeys to be totally ordered (`Comparable`) rather than merely `Hashable`!
</details>

---

## 4. Search Trees: BST, AVL, Red-Black, and B-Trees

Hash tables achieve $O(1)$ expected lookup but destroy key ordering: finding the minimum, maximum, predecessor, successor, or all keys in a range $[a, b]$ requires a full $\Theta(m + n)$ table scan. **Search Trees** maintain keys in sorted order to support both dictionary primitives and ordered queries in $O(h)$ time, where $h$ is the tree height.

### 4.1 Binary Search Trees (`BST`)

**Definition 4.1 (BST Structural Invariant)**. A rooted binary tree is a **Binary Search Tree** if for every node $u$ with key $u.\text{key}$:
- Every node $x$ in the left subtree $u.\text{left}$ satisfies $x.\text{key} < u.\text{key}$.
- Every node $y$ in the right subtree $u.\text{right}$ satisfies $y.\text{key} > u.\text{key}$.

*(Note: This is a **global subtree property**, not merely a local parent-child check!)*

- **Traversals**:
  - **Preorder** (`Node -> Left -> Right`): Useful for cloning or serializing tree structure.
  - **Inorder** (`Left -> Node -> Right`): Visits keys in **strictly increasing sorted order** in $\Theta(n)$ time.
  - **Postorder** (`Left -> Right -> Node`): Useful for bottom-up aggregations (height, subtree sizes, freeing memory).
- **Hibbard Deletion (3 Cases for removing node $u$)**:
  1. **$u$ is a leaf ($0$ children)**: Replace $u$ with `None`.
  2. **$u$ has $1$ child**: Splice $u$ out by linking $u$'s parent directly to $u$'s unique child.
  3. **$u$ has $2$ children**: Find $u$'s **inorder successor** $s$ (the minimum node in $u.\text{right}$, or equivalently its **inorder predecessor**, the maximum in $u.\text{left}$). Because $s$ is the minimum of $u.\text{right}$, **$s$ cannot have a left child** (otherwise that left child would be smaller than $s$ and still in $u.\text{right}$). Copy $(s.\text{key}, s.\text{value})$ into $u$, and delete $s$ from $u.\text{right}$ using Case 1 or Case 2.
- **Range Search (`range_search(low, high)`)**: Prunes entire subtrees: if $u.\text{key} < \text{low}$, skip $u.\text{left}$ completely; if $u.\text{key} > \text{high}$, skip $u.\text{right}$ completely. Runs in $O(h + k)$ time, where $k$ is the number of reported keys.

> [!WARNING]
> **Degeneracy of Unbalanced BSTs**: Inserting $n$ keys in sorted (or reverse-sorted) order produces a degenerate chain of height $h = n - 1$, degrading `get`, `put`, and `remove` from $O(\log n)$ to $\Theta(n)$.

### 4.2 Self-Balancing AVL Trees (`AVLTree`)

Invented by **Adelson-Velsky and Landis (1962)**, an **AVL Tree** is a BST that enforces the **Height-Balance Invariant** at every node $u$:
$$
\text{bf}(u) = \text{height}(u.\text{left}) - \text{height}(u.\text{right}) \in \{-1, 0, +1\},
$$
where the height of an empty subtree is $-1$ and the height of a leaf is $0$.

#### The Four AVL Rebalancing Rotations
When an insertion or deletion causes $|\text{bf}(z)| = 2$ at the lowest unbalanced ancestor $z$, local $O(1)$ pointer rotations restore the balance factor:

```mermaid
flowchart LR
    subgraph "LL Imbalance -> Single Right Rotation"
        z1["z (bf=+2)"] --- y1["y (bf=+1 or 0)"]
        y1 --- x1["x (Left Heavy)"]
        z1 --- T4_1["T4"]
    end
    subgraph "LR Imbalance -> Left Rotate(y), Right Rotate(z)"
        z2["z (bf=+2)"] --- y2["y (bf=-1)"]
        y2 --- T1_2["T1"]
        y2 --- x2["x (Inner Grandchild)"]
    end
```

| Case | Condition at Unbalanced Node $z$ and Heavy Child $y$ | Rebalancing Operation |
| :--- | :--- | :--- |
| **LL (Left-Left)** | $\text{bf}(z) = +2$ and $\text{bf}(z.\text{left}) \ge 0$ | Single **Right Rotation** at $z$: `rotate_right(z)` |
| **RR (Right-Right)** | $\text{bf}(z) = -2$ and $\text{bf}(z.\text{right}) \le 0$ | Single **Left Rotation** at $z$: `rotate_left(z)` |
| **LR (Left-Right)** | $\text{bf}(z) = +2$ and $\text{bf}(z.\text{left}) = -1$ | Double Rotation: `z.left = rotate_left(z.left)`, then `rotate_right(z)` |
| **RL (Right-Left)** | $\text{bf}(z) = -2$ and $\text{bf}(z.\text{right}) = +1$ | Double Rotation: `z.right = rotate_right(z.right)`, then `rotate_left(z)` |

**Theorem 4.2 (Logarithmic Height Bound of AVL Trees)**. *An AVL tree of height $h \ge 0$ contains at least $N(h) = F_{h+3} - 1$ nodes, where $F_k$ is the $k$-th Fibonacci number ($F_0 = 0, F_1 = 1, F_2 = 1, F_3 = 2, \dots$). Consequently, an AVL tree with $n$ nodes has height:*
$$
h < \log_\varphi(\sqrt{5}(n+1)) - 2 \approx 1.4404 \log_2(n + 2) - 0.328 = O(\log n).
$$

*Proof*: Let $N(h)$ denote the minimum number of nodes in any valid AVL tree of height $h$.
- Base cases: $N(0) = 1 = F_3 - 1$ (a single root leaf) and $N(1) = 2 = F_4 - 1$ (a root with one child).
- For $h \ge 2$, any AVL tree of height $h$ has a root whose two subtrees cannot differ in height by more than $1$; to minimize total nodes while attaining height $h$, one subtree must have height $h-1$ and the other must have height $h-2$:
  $$
  N(h) = 1 + N(h-1) + N(h-2).
  $$
- Adding $1$ to both sides gives $\bigl(N(h) + 1\bigr) = \bigl(N(h-1) + 1\bigr) + \bigl(N(h-2) + 1\bigr)$, which satisfies the exact Fibonacci recurrence with $N(0)+1 = 2 = F_3$ and $N(1)+1 = 3 = F_4$. By induction, $N(h) = F_{h+3} - 1$.
- Since $F_k \ge \frac{\varphi^k}{\sqrt{5}} - \frac{1}{2}$ where $\varphi = \frac{1+\sqrt{5}}{2} \approx 1.618$, $n \ge N(h) \implies \varphi^{h+3} \le \sqrt{5}(n + 3/2)$, taking $\log_\varphi$ yields $h \le 1.4404 \log_2(n+2) = O(\log n)$. $\blacksquare$

### 4.3 Red-Black Trees and External-Memory B-Trees

1. **Red-Black Trees (Guibas & Sedgewick, 1978)**: Color each node `RED` or `BLACK` subject to: (a) root and NIL leaves are `BLACK`, (b) no `RED` node has a `RED` child, and (c) every path from a node to a descendant NIL leaf contains the same number of `BLACK` nodes (the *black-height* $bh$). Since at most half the nodes on any root-to-leaf path can be `RED`, the height satisfies $h \le 2 \log_2(n + 1)$, and insertions/deletions require at most **$O(1)$ rotations** (3 for insert, 3 for delete), making Red-Black trees ideal for persistent or concurrent dictionaries.
2. **B-Trees (Bayer & McCreight, 1972)**: Designed for **external memory (disks/SSDs)** and CPU cache hierarchies where reading a block of size $B$ (e.g., 4 KB) takes the same I/O time as reading a single word. A B-tree of minimum degree $t \ge 2$ stores between $t-1$ and $2t-1$ sorted keys per node (except the root, which stores $1$ to $2t-1$ keys) and has between $t$ and $2t$ children per internal node, with **all leaves at the exact same depth**.
   - **Insertion by Proactive Splitting**: When traversing down to insert a key, any full node ($2t-1$ keys) encountered is immediately split around its median key into two nodes of $t-1$ keys each, pushing the median key up into the parent. This guarantees that the parent has room without needing a second upward pass, achieving height and I/O complexity $O(\log_t n) = O(\log_B n)$.

---

## 5. Priority Queues and Binary Heaps (`BinaryHeap`)

A **Min-Heap** (or **Max-Heap**) implements the Priority Queue ADT using a **complete binary tree** (every level except possibly the last is completely filled, and the last level is filled from left to right) stored compactly in a $0$-indexed array $A[0 \dots n-1]$ **with zero pointer overhead**:
$$
\text{parent}(i) = \left\lfloor \frac{i - 1}{2} \right\rfloor, \quad \text{left}(i) = 2i + 1, \quad \text{right}(i) = 2i + 2.
$$

- **Heap Order Invariant (Min-Heap)**: For every node $i > 0$, $A[\text{parent}(i)] \le A[i]$. Thus the global minimum is always at the root $A[0]$ in $O(1)$ time.
- **`push(x)` (`sift_up` / *upheap*)**: Append $x$ at $A[n]$ and repeatedly swap with its parent while $A[i] < A[\text{parent}(i)]$. Takes $O(\log n)$ time.
- **`pop()` (`sift_down` / *downheap*)**: Save $A[0]$, move the last element $A[n-1]$ to $A[0]$, and repeatedly swap with its **smaller** child while the heap property is violated. Takes $O(\log n)$ time.

### 5.1 Floyd's $\Theta(n)$ Bottom-Up `heapify` (Theorem & Proof)

Given an unsorted array of $n$ elements, inserting them one by one via $n$ calls to `sift_up` takes $\sum_{i=1}^n \Theta(\log i) = \Theta(n \log n)$ worst-case time. **Floyd's algorithm (1964)** builds a valid binary heap in-place in **$\Theta(n)$ linear time** by calling `sift_down(i)` backwards from the last internal node $\lfloor n/2 \rfloor - 1$ down to $0$:

```python
for i in range(n // 2 - 1, -1, -1):
    sift_down(i)
```

**Theorem 5.1 (Linear Time Complexity of Floyd's `heapify`)**. *Floyd's bottom-up `heapify` transforms an arbitrary $n$-element array into a valid binary heap in $\Theta(n)$ time.*

*Proof*: In a complete binary tree on $n$ nodes, a node at height $h$ (measured from the leaves, so leaves have $h = 0$) has at most $\lceil \frac{n}{2^{h+1}} \rceil$ nodes across the entire tree, and `sift_down` on a node at height $h$ performs at most $O(h)$ swaps. Crucially, half of all nodes are leaves ($h=0$, zero swaps), a quarter are at height $1$ ($\le 1$ swap), an eighth are at height $2$ ($\le 2$ swaps), and only the single root is at height $\lfloor \log_2 n \rfloor$. Summing the total swaps across all heights $h = 0, \dots, \lfloor \log_2 n \rfloor$:
$$
T(n) \le \sum_{h=0}^{\lfloor \log_2 n \rfloor} \left\lceil \frac{n}{2^{h+1}} \right\rceil \cdot c h \le c n \sum_{h=0}^\infty \frac{h}{2^{h+1}}.
$$
Using the standard arithmetico-geometric identity $\sum_{h=0}^\infty h x^h = \frac{x}{(1-x)^2}$ for $|x| < 1$ with $x = 1/2$:
$$
\sum_{h=0}^\infty \frac{h}{2^{h+1}} = \frac{1}{2} \cdot \frac{1/2}{(1 - 1/2)^2} = \frac{1/4}{1/4} = 1.
$$
Thus the total number of comparisons in Floyd's `heapify` is at most $2n = \Theta(n)$. $\blacksquare$

<details>
<summary><strong>Self-Assessment Checkpoint 5.1: Top-Down `sift_up` vs. Bottom-Up `sift_down`</strong></summary>

**Question**: Why can't we get $O(n)$ `heapify` by running `sift_up` on every node?

**Answer**: `sift_up` moves elements toward the root, so the work for a node at depth $d$ is proportional to $d$. In a complete binary tree, the bottom level alone contains $\approx n/2$ leaves, all at depth $d = \lfloor \log_2 n \rfloor$! Thus $n/2$ leaves each can travel $\Theta(\log n)$ steps upward (e.g., when inserting keys in decreasing order into a min-heap), costing $\Omega(n \log n)$ total swaps. Bottom-up `sift_down` makes the $n/2$ bottom nodes do $0$ work and the $1$ top node do $\log_2 n$ work!
</details>

---

## 6. Disjoint-Set Union-Find (`DisjointSet`)

The **Disjoint-Set (Union-Find)** data structure maintains a partition of a universe of $n$ elements into disjoint dynamic sets $S_1, S_2, \dots, S_k$, supporting:
- `make_set(x)`: Create a singleton set $\{x\}$.
- `find(x)`: Return the canonical representative (root) of the set containing $x$. Two elements $x, y$ belong to the same set if and only if `find(x) == find(y)`.
- `union(x, y)`: Merge the sets containing $x$ and $y$.

### 6.1 Two Synergistic Optimizations

Each set is represented as a rooted tree where every node $u$ stores a pointer `parent[u]` to its parent (with `parent[r] = r` at the root).
1. **Union by Rank (or Size)**: Maintain an upper bound `rank[r]` on the height of each root $r$. When merging two roots $r_x \ne r_y$, attach the root of **smaller rank** as a child of the root of **larger rank**, incrementing `rank` by $1$ only when `rank[r_x] == rank[r_y]`.
   - *Invariant*: Any root of rank $k$ has a subtree of at least $2^k$ nodes, so without path compression the maximum tree height is at most $\lfloor \log_2 n \rfloor$.
2. **Path Compression**: During `find(x)`, after locating the root $r$, redirect `parent[u] = r` for **every node $u$ visited along the path** from $x$ to $r$:
   ```python
   def find(self, x: T) -> T:
       if self.parent[x] != x:
           self.parent[x] = self.find(self.parent[x])
       return self.parent[x]
   ```

**Theorem 6.1 (Tarjan, 1975)**. *With both Union by Rank and Path Compression, any sequence of $m$ `make_set`, `find`, and `union` operations on $n$ elements executes in $\Theta(m \cdot \alpha(n))$ worst-case total time, where $\alpha(n)$ is the inverse Ackermann function ($\alpha(n) \le 4$ for all $n \le 2^{2^{10^{19729}}}$, effectively $O(1)$ for all physically realizable inputs).*
