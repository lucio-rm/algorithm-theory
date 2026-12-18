# Backtracking & State-Space Search — Exercise Set (`problems.md`)

**Module**: `01.03` — Backtracking  
**Scale**: Exact 15-problem pedagogical distribution (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem in your physical notebook before expanding any `<details>` hint or consulting [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (Exactly 1)

### Exercise 1: Complete State-Space Tree Trace of 4-Queens
- **Difficulty**: `Level 0`
- **Learning Objectives**: Draw the exact state-space tree explored by chronological backtracking, distinguishing pruned nodes from fully expanded paths.
- **Prerequisites**: [`theory/fundamentals.md` §3](../theory/fundamentals.md)
- **Statement**:
  Consider the 4-Queens problem where row $i \in \{0, 1, 2, 3\}$ is assigned a column $x_i \in \{0, 1, 2, 3\}$.
  1. Draw the complete tree of recursive calls made by backtracking when searching for **all** solutions (visiting branches in column order $0, 1, 2, 3$).
  2. For every node, indicate whether it is pruned (and by which queen: column, main diagonal, or anti-diagonal) or explored.
  3. How many total recursive calls are made to discover both solutions: $(1, 3, 0, 2)$ and $(2, 0, 3, 1)$?

<details>
<summary><strong>Hint 1</strong></summary>
The root makes 4 calls for $x_0 \in \{0, 1, 2, 3\}$. Under $x_0 = 0$, $x_1$ can only try $2$ and $3$ ($0$ and $1$ are attacked).
</details>

---

## Level 1 — Standard Baseline Implementation (Exactly 1)

### Exercise 2: Baseline Implementation: Subset Sum with Dual Pruning
- **Difficulty**: `Level 1`
- **Learning Objectives**: Implement standard recursive backtracking with overcapacity and suffix-sum sufficiency bounds.
- **Prerequisites**: [`theory/fundamentals.md` §7.1, §8.2](../theory/fundamentals.md)
- **Statement**:
  Given positive integers $A = [14, 11, 8, 5, 2]$ and target $T = 21$:
  1. Precompute suffix sums `suffix[i] = sum(A[i:])`.
  2. Trace the search tree using the dual pruning invariants:
     - Prune branch $x_i = 1$ if $\text{curr\_sum} + A[i] > T$.
     - Prune node if $\text{curr\_sum} + \text{suffix}[i] < T$.
  3. Provide a pure Python function `subset_sum(numbers, target)` with strict Choose-Explore-Unchoose state restoration.

<details>
<summary><strong>Hint 1</strong></summary>
Sort descending initially. At root, $0 + 40 \ge 21$. Branch 14: sum=14. Next +11=25 > 21 (pruned).
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (Exactly 5)

### Exercise 3: Graph 3-Coloring on Cycles and Planar Graphs
- **Difficulty**: `Level 2`
- **Learning Objectives**: Trace vertex color assignments and immediate neighbor conflict pruning.
- **Prerequisites**: [`theory/fundamentals.md` §8.4](../theory/fundamentals.md)
- **Statement**:
  Consider a 5-cycle graph $C_5 = (V, E)$ with vertices $\{0, 1, 2, 3, 4\}$ and edges $(0,1), (1,2), (2,3), (3,4), (4,0)$.
  We wish to find a valid 3-coloring using colors $\{1, 2, 3\}$.
  1. Fix vertex 0 to color 1 (symmetry breaking).
  2. Trace the search tree as colors are assigned to vertices $1, 2, 3, 4$ in order.
  3. Show the first complete 3-coloring found and identify how many partial colorings were pruned due to neighbor conflicts.

<details>
<summary><strong>Hint 1</strong></summary>
With color $0 = 1$, vertex 1 can be color 2. Then vertex 2 can be color 1 or 3.
</details>

---

### Exercise 4: Knight's Tour and Warnsdorff's Heuristic (MRV for Grid Paths)
- **Difficulty**: `Level 2`
- **Learning Objectives**: Relate Warnsdorff's heuristic for the Knight's Tour to the Minimum Remaining Values (MRV) principle.
- **Prerequisites**: [`theory/fundamentals.md` §7.2](../theory/fundamentals.md)
- **Statement**:
  A Knight's Tour on an $N \times N$ chessboard is a sequence of legal knight moves visiting every square exactly once.
  Warnsdorff's algorithm is a greedy backtracking heuristic: from the current square, always move to the unvisited neighbor that has the **minimum number of available unvisited neighbors**.
  1. Explain why Warnsdorff's heuristic is a direct instance of the "Fail-First" / MRV principle.
  2. Implement a backtrack search that uses Warnsdorff's heuristic to find a Knight's Tour on an $8 \times 8$ board in milliseconds.

<details>
<summary><strong>Hint 1</strong></summary>
Squares with few outgoing moves are bottlenecks. Visiting them early prevents them from becoming isolated unvisited dead ends later.
</details>

---

### Exercise 5: Boggle / 2D Word Search with Trie-Pruned Backtracking
- **Difficulty**: `Level 2`
- **Learning Objectives**: Maintain grid-visited invariants and avoid mutable state leakage in 2D word search.
- **Prerequisites**: [`theory/fundamentals.md` §7.1, §12.1](../theory/fundamentals.md)
- **Statement**:
  Given an $M \times N$ grid of characters and a dictionary of words, find all words in the dictionary that can be formed by sequentially adjacent cells (horizontally, vertically, or diagonally), where no cell may be used more than once in the same word.
  1. Formulate the Choose-Explore-Unchoose recursive structure.
  2. Explain how a Trie (Prefix Tree) pruned backtracking search terminates word searches that cannot form any valid dictionary prefix.
  3. What is the time complexity with and without Trie prefix pruning?

<details>
<summary><strong>Hint 1</strong></summary>
If the current string prefix is "XYQ" and no word in the dictionary starts with "XYQ", prune all 8 branches immediately.
</details>

---

### Exercise 6: Sum of Subsets with Arbitrary Integers (Negative Numbers)
- **Difficulty**: `Level 2`
- **Learning Objectives**: Adapt pruning predicates when the monotonicity of prefix sums is destroyed by negative values.
- **Prerequisites**: [`theory/fundamentals.md` §8.2, §12.2](../theory/fundamentals.md)
- **Statement**:
  Suppose the Subset Sum problem allows both positive and negative integers: $A = [w_1, \dots, w_n]$ with $w_i \in \mathbb{Z}$.
  1. Explain why the standard overcapacity test ($S + w_i > T$) fails.
  2. Let $P_k = \sum_{j=k}^n \max(0, w_j)$ and $N_k = \sum_{j=k}^n \min(0, w_j)$.
     Derive sound bounding conditions for testing whether target $T$ can still be reached from current sum $S$.

<details>
<summary><strong>Hint 1</strong></summary>
The maximum possible sum achievable from step $k$ is $S + P_k$, and the minimum possible sum is $S + N_k$.
</details>

---

### Exercise 7: Maximum Independent Set via Degree-Guided Binary Branching
- **Difficulty**: `Level 2`
- **Learning Objectives**: Design a branching rule on graph vertices and prove that branching on the maximum-degree vertex accelerates pruning.
- **Prerequisites**: [`theory/fundamentals.md` §7.2](../theory/fundamentals.md)
- **Statement**:
  An Independent Set in graph $G = (V, E)$ is a set of vertices $I \subseteq V$ such that no two vertices in $I$ are adjacent.
  Consider vertex $v$:
  - Branch 1: Exclude $v$ ($v \notin I$). The remaining graph is $G \setminus \{v\}$.
  - Branch 2: Include $v$ ($v \in I$). Then all neighbors $N(v)$ must be excluded from $I$. The remaining graph is $G \setminus (\{v\} \cup N(v))$.
  1. Write the recurrence for the size of the search tree if we always choose a vertex $v$ of degree $d$.
  2. Prove why picking a vertex of maximum degree minimizes the search tree size compared to picking an arbitrary vertex.

<details>
<summary><strong>Hint 1</strong></summary>
If $\deg(v) = d$, Branch 2 removes $1 + d$ vertices in a single step!
</details>

---

## Level 4 — Rigorous Mathematical Proofs & Adversary Arguments (Exactly 5)

### Exercise 8: 0/1 Knapsack Branch-and-Bound with Continuous LP Relaxation Upper Bound
- **Difficulty**: `Level 4`
- **Learning Objectives**: Compute fractional knapsack upper bounds at internal tree nodes and trace pruning events.
- **Prerequisites**: [`theory/fundamentals.md` §8.3, §10.2](../theory/fundamentals.md)
- **Statement**:
  Given items with values $V = [40, 50, 100, 95, 30]$ and weights $W = [2, 3.14, 1.98, 5, 3]$, capacity $C = 10$.
  1. Compute the value densities $v_i / w_i$ and sort items.
  2. Trace Branch-and-Bound: at each node, compute the LP fractional upper bound.
  3. Show the exact step where a branch is pruned because its upper bound is less than the incumbent value.

<details>
<summary><strong>Hint 1</strong></summary>
Sort items by density descending: item 3 ($100/1.98 \approx 50.5$), item 1 ($40/2 = 20$), item 4 ($95/5 = 19$), item 2 ($50/3.14 \approx 15.9$), item 5 ($30/3 = 10$).
</details>

---

### Exercise 9: Symmetric TSP Branch-and-Bound with Held-Karp 1-Tree Lower Bound
- **Difficulty**: `Level 4`
- **Learning Objectives**: Understand the Held-Karp 1-Tree admissible lower bound in Branch-and-Bound for TSP.
- **Prerequisites**: [`theory/fundamentals.md` §8.4](../theory/fundamentals.md)
- **Statement**:
  Let $G = (V, E, w)$ be a complete undirected graph with non-negative edge weights.
  1. Define a *1-Tree* with respect to a designated vertex $v_1$: a tree on $V \setminus \{v_1\}$ plus the two lightest edges connecting $v_1$ to $V \setminus \{v_1\}$.
  2. Prove that every TSP tour is a 1-tree, and conclude that the Minimum 1-Tree weight is an admissible lower bound on the optimal TSP tour length.
  3. How fast can a Minimum 1-Tree be computed?

<details>
<summary><strong>Hint 1</strong></summary>
A TSP tour is a cycle of length $n$. Removing $v_1$ leaves a path of length $n-1$, which is a spanning tree of $V \setminus \{v_1\}$. The two edges incident to $v_1$ complete the cycle.
</details>

---

### Exercise 10: Symmetry Breaking in $N$-Queens (Eliminating $D_4$ Isomorphisms)
- **Difficulty**: `Level 4`
- **Learning Objectives**: Eliminate rotational and reflective search space duplication by imposing symmetry-breaking constraints.
- **Prerequisites**: [`theory/fundamentals.md` §12.3](../theory/fundamentals.md)
- **Statement**:
  The chessboard has the symmetry group $D_4$ of order 8 (rotations by 0, 90, 180, 270 degrees, and 4 reflections).
  1. Prove that for any board size $N$, every valid $N$-queens solution has an orbit of size 1, 2, 4, or 8 under $D_4$.
  2. Show that restricting the first queen $x_0$ to columns $\{0, 1, \dots, \lfloor (N-1)/2 \rfloor\}$ cuts the search space approximately in half without missing any equivalence classes.
  3. When $N$ is odd and $x_0 = (N-1)/2$ (the center column), how can the second queen $x_1$ be restricted to break the remaining vertical reflection symmetry?

<details>
<summary><strong>Hint 1</strong></summary>
Vertical reflection maps column $c$ to $N - 1 - c$. If $x_0 < N - 1 - x_0$, no reflection can produce a board already visited.
</details>

---

### Exercise 11: Knuth's Algorithm X Trace for Exact Cover
- **Difficulty**: `Level 4`
- **Learning Objectives**: Trace Knuth's Algorithm X on a binary matrix, applying column selection and row covering.
- **Prerequisites**: [`theory/fundamentals.md` §8.5](../theory/fundamentals.md)
- **Statement**:
  Consider the universe $U = \{1, 2, 3, 4, 5, 6, 7\}$ and subsets:
  - $A = \{1, 4, 7\}, B = \{1, 4\}, C = \{4, 5, 7\}, D = \{3, 5, 6\}, E = \{2, 3, 6, 7\}, F = \{2, 7\}$.
  1. Formulate this as an Exact Cover binary matrix $M \in \{0, 1\}^{6 \times 7}$.
  2. Trace Algorithm X:
     - Select column with minimum number of 1s (MRV).
     - For each row covering that column, cover conflicting rows and columns, and recurse.
  3. Identify the unique exact cover.

<details>
<summary><strong>Hint 1</strong></summary>
Column 1 is covered by $A$ and $B$. Under branch $A$, columns 1, 4, 7 and conflicting rows $B, C, E, F$ are eliminated, leaving only row $D$, which leaves column 2 uncovered (dead end). Branch $B$ leads to the solution.
</details>

---

### Exercise 12: Exact Cover Matrix Formulation for $9 \times 9$ Sudoku ($729 \times 324$)
- **Difficulty**: `Level 4`
- **Learning Objectives**: Transform a popular puzzle into an Exact Cover matrix formulation suitable for Dancing Links (DLX).
- **Prerequisites**: [`theory/fundamentals.md` §8.5](../theory/fundamentals.md)
- **Statement**:
  A standard $9 \times 9$ Sudoku puzzle can be mapped into an exact cover problem $M \in \{0, 1\}^{729 \times 324}$.
  1. Explain why there are exactly $9 \times 9 \times 9 = 729$ candidate rows.
  2. Prove why there are exactly $324$ constraint columns, partitioned into 4 categories of 81 columns each:
     - Cell constraint (each cell $(r, c)$ must contain exactly one digit).
     - Row-Digit constraint (each row $r$ must contain each digit $d$ exactly once).
     - Column-Digit constraint (each column $c$ must contain each digit $d$ exactly once).
     - Box-Digit constraint (each $3 \times 3$ subgrid $b$ must contain each digit $d$ exactly once).
  3. Verify that every row contains exactly four 1s.

<details>
<summary><strong>Hint 1</strong></summary>
There are $9 \times 9 = 81$ cells, and each of the 4 rules creates 81 distinct constraints: $4 \times 81 = 324$.
</details>

---

## Level 5 — Research Frontier Challenge / State-of-the-Art (Exactly 3)

### Exercise 13: Chromatic Number Lower Bound & Maximum Clique Pruning in Graph Coloring
- **Difficulty**: `Level 5`
- **Learning Objectives**: Integrate clique lower bounds into Graph Coloring branch-and-bound.
- **Prerequisites**: [`theory/fundamentals.md` §8.4, §10.2](../theory/fundamentals.md)
- **Statement**:
  In graph coloring, the chromatic number $\chi(G)$ is the minimum number of colors needed.
  1. Prove that for any graph $G$, $\chi(G) \ge \omega(G)$, where $\omega(G)$ is the size of the maximum clique in $G$.
  2. Describe how finding a large clique in preprocessing can be used to fix colors for $\omega$ vertices, breaking permutation symmetries of colors.
  3. If at an intermediate node in the search tree the number of colors used already reaches the size of an independently found clique, how does this prune the search?

<details>
<summary><strong>Hint 1</strong></summary>
In a clique of size $k$, all $k$ vertices are mutually adjacent. No two can share a color, requiring at least $k$ distinct colors.
</details>

---

### Exercise 14: Fixed-Parameter Tractable (FPT) Vertex Cover in $O(2^k \cdot n)$ via Bounded Search Trees
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove the running time of a bounded search tree algorithm in Parameterized Complexity.
- **Prerequisites**: [`theory/fundamentals.md` §14](../theory/fundamentals.md)
- **Statement**:
  Given graph $G = (V, E)$ and integer $k$, determine if there exists a vertex cover of size at most $k$.
  Algorithm:
  - If $|E| = 0$, return True.
  - If $k = 0$ and $|E| > 0$, return False.
  - Pick an arbitrary edge $(u, v) \in E$. Since any vertex cover must include at least one endpoint:
    - Branch 1: Include $u$, recurse on $(G \setminus \{u\}, k - 1)$.
    - Branch 2: Include $v$, recurse on $(G \setminus \{v\}, k - 1)$.
  1. Prove the correctness of this branching rule.
  2. Draw the recursion tree and prove that its depth is at most $k$.
  3. Prove that the total running time is $O(2^k \cdot (n + m))$, demonstrating that Vertex Cover is Fixed-Parameter Tractable (FPT).

<details>
<summary><strong>Hint 1</strong></summary>
The search tree is a binary tree of depth at most $k$. A binary tree of depth $k$ has at most $2^{k+1} - 1$ nodes.
</details>

---

### Exercise 15: Soundness and Completeness of Branch-and-Bound under General Lower Bounding Functions
- **Difficulty**: `Level 5`
- **Learning Objectives**: Formalize the mathematical proof of termination, soundness, and completeness of Branch-and-Bound.
- **Prerequisites**: [`theory/fundamentals.md` §10.1, §10.2](../theory/fundamentals.md)
- **Statement**:
  Let $\mathcal{S}$ be a finite solution space and $f: \mathcal{S} \to \mathbb{R}$ an objective function to minimize.
  Let $h: \mathcal{P}(\mathcal{S}) \to \mathbb{R}$ be a bounding function defined on subsets of $\mathcal{S}$ satisfying:
  - **Admissibility**: For any subset $A \subseteq \mathcal{S}$, $h(A) \le \min_{x \in A} f(x)$.
  - **Exactness at singletons**: For any $x \in \mathcal{S}$, $h(\{x\}) = f(x)$.
  Prove formally that a Branch-and-Bound algorithm using bounding function $h$:
  1. Terminates in finite steps.
  2. Never returns a suboptimal solution (Soundness).
  3. Never declares no solution exists if $\mathcal{S} \ne \emptyset$ (Completeness).

<details>
<summary><strong>Hint 1</strong></summary>
Use contradiction. If optimal solution $x^*$ were pruned, some ancestor subset $A$ containing $x^*$ had $h(A) \ge f^*_{\text{incumbent}}$, but $h(A) \le f(x^*) < f^*_{\text{incumbent}}$, contradiction.
</details>
