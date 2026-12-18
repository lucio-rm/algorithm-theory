# Module 00.2: Core Data Structures

**Stage**: `00-prerequisites`  
**Directory**: `00-prerequisites/data-structures/`

---

## 1. Overview

Algorithmic efficiency depends on selecting representations whose structural invariants match the access patterns of the problem. Replacing a naive linear scan over an array with a Binary Heap reduces Dijkstra's shortest-path algorithm from $O(V^2 + E)$ to $O((V + E) \log V)$; replacing explicit component relabeling with a Disjoint-Set Union-Find structure reduces Kruskal's Minimum Spanning Tree maintenance to $O(E \alpha(V))$.

This module translates and elevates the complete FIUBA *Algorithms and Data Structures* (AyED) data-structure curriculum into rigorous English theoretical analysis and clean, type-annotated Python 3 reference implementations.

## 2. Contents of This Module

- **[`theory/fundamentals.md`](theory/fundamentals.md)**:
  1. Abstract Data Types (ADTs) vs. Concrete Data Structures: Specification, Encapsulation, and Representation Invariants.
  2. Sequential Linear Structures: Dynamic Array Stacks (`DynamicStack` with amortized $O(1)$ geometric resizing and $1/4$-threshold shrinking), Pointer-Based FIFO Queues (`LinkedQueue`), and Singly/Doubly Linked Lists (`SinglyLinkedList`) with **Internal Iterators** (visitor callback with early termination) vs. **External Iterators** (stateful cursor supporting $O(1)$ insertion and deletion).
  3. Dictionaries and Hash Tables: The Dictionary ADT, Universal Hashing (Carter-Wegman), FNV-1a Hash Function, **Separate Chaining** (`ChainedHashTable`) vs. **Open Addressing** (`OpenAddressingHashTable` with Linear/Quadratic Probing, `EMPTY`/`OCCUPIED`/`DELETED` Tombstone states, and Load Factor $\alpha = n/m$ complexity bounds).
  4. Search Trees: Binary Search Trees (`BST`: search, insertion, 3-case Hibbard deletion, range queries, inorder successor/predecessor), Self-Balancing **AVL Trees** (`AVLTree`: balance factor, single LL/RR and double LR/RL rotations, and the Fibonacci proof that $h \le 1.44 \log_2(n+2)$), Red-Black Trees, and External-Memory **B-Trees**.
  5. Priority Queues and Binary Heaps (`BinaryHeap`): Complete binary tree array indexing, $O(\log n)$ `sift_up` and `sift_down`, and the complete mathematical proof that **Floyd's bottom-up `heapify`** runs in $\Theta(n)$ worst-case time.
  6. Disjoint-Set Union-Find (`DisjointSet`): Forest representation, Union by Rank/Size, Path Compression, and Tarjan's $\Theta(m \alpha(n))$ inverse-Ackermann bound.
- **[`exercises/problems.md`](exercises/problems.md)**: 15 graded exercises (`Level 0` to `Level 5`) adapting and extending the classic FIUBA AyED problems on stacks, queues, lists, hash tables, trees, and heaps.
- **[`exercises/solutions.md`](exercises/solutions.md)**: Complete mathematical proofs, traces, complexity justifications, and Python implementations for all 15 problems.
- **[`python/data_structures.py`](python/data_structures.py)**: Tested, standard-library-only Python 3 implementations of `DynamicStack`, `LinkedQueue`, `SinglyLinkedList`, `ChainedHashTable`, `OpenAddressingHashTable`, `BST`, `AVLTree`, `BinaryHeap`, and `DisjointSet`.

## 3. Connections to Later Modules

- **Dynamic Resizing & Potential Analysis** $\longrightarrow$ [`00-prerequisites/mathematical-foundations/`](../mathematical-foundations/) and [`02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/`](../../02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/)
- **Universal Hashing & Load-Factor Bounds** $\longrightarrow$ [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/) and [`02-advanced-tda/streaming-algorithms-and-linear-sketches/`](../../02-advanced-tda/streaming-algorithms-and-linear-sketches/)
- **Balanced Trees & B-Tree Disk Hierarchies** $\longrightarrow$ [`03-beyond-tda/branches/24-parallel-and-cache-oblivious-algorithms/`](../../03-beyond-tda/branches/24-parallel-and-cache-oblivious-algorithms/README.md) and [`03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/`](../../03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/README.md)
- **Binary Heaps & Priority Queues** $\longrightarrow$ [`00-prerequisites/graph-foundations/`](../graph-foundations/) (Dijkstra & Prim) and [`00-prerequisites/elementary-algorithms/`](../elementary-algorithms/) (Heapsort & Top-$K$)
- **Disjoint-Set Union-Find ($\alpha(n)$)** $\longrightarrow$ [`00-prerequisites/graph-foundations/`](../graph-foundations/) (Kruskal MST) and [`03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/`](../../03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/README.md) (E-graph congruence closure)

## 4. Mastery Verification Checklist

Before advancing past Module `00.2`, verify every competency below without external notes:

- [ ] **ADTs & Representation Invariants**: Separate abstract interface contracts from concrete pointer/array invariants and prove preservation across every mutation operation.
- [ ] **Dynamic Array Amortized Resizing**: Prove $O(1)$ amortized push/pop with $2\times$ expansion and $1/4$-threshold shrinking via $\Phi(D) = |2n - m|$ (and explain the thrashing counterexample when shrinking at $1/2$).
- [ ] **Hashing & Collision Resolution**: Prove expected $O(1 + \alpha)$ lookup under Carter–Wegman universal hashing for `ChainedHashTable`, and explain `DELETED` tombstone handling and probe-sequence termination in `OpenAddressingHashTable`.
- [ ] **BST Deletion & AVL Height Bound**: Trace 3-case Hibbard BST deletion and all four AVL rotations (`LL`, `RR`, `LR`, `RL`), and derive $h < 1.4404 \log_2(n + 2) - 0.328$ from the Fibonacci minimum-node recurrence $N(h) = N(h-1) + N(h-2) + 1$.
- [ ] **Floyd's Linear-Time `heapify` & DSU**: Prove $\sum_{h=0}^{\lfloor \log_2 n \rfloor} \lceil n / 2^{h+1} \rceil O(h) = \Theta(n)$ for bottom-up heap construction, and trace union-by-rank plus path compression in `DisjointSet`.
- [ ] **Exercise & Code Verification**: Solved all 15 problems in [`exercises/problems.md`](exercises/problems.md), audited proofs against [`exercises/solutions.md`](exercises/solutions.md), and verified [`python/data_structures.py`](python/data_structures.py) invariants.
