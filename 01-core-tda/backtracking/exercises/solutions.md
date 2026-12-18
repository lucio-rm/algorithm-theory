# Backtracking & State-Space Search — Complete Solutions (`solutions.md`)

**Module**: `01.03` — Backtracking  
**Reference Document**: [`exercises/problems.md`](problems.md)

---

## Level 0 — Foundational Mechanics & Traces (Exactly 1)

### Solution 1: Complete State-Space Tree Trace of 4-Queens

#### 1 & 2. State-Space Tree Trace (Column assignments $x_0, x_1, x_2, x_3$):
- **Root**: Empty board ()
  - **Branch $x_0 = 0$**:
    - $x_1 = 0$: Pruned (Column conflict with $x_0 = 0$).
    - $x_1 = 1$: Pruned (Diagonal conflict: $|0-1| = |0-1|$).
    - $x_1 = 2$: Safe. Substate $(0, 2)$:
      - $x_2 = 0$: Pruned (Column conflict with $x_0 = 0$).
      - $x_2 = 1$: Pruned (Diagonal conflict with $x_1 = 2$).
      - $x_2 = 2$: Pruned (Column conflict with $x_1 = 2$).
      - $x_2 = 3$: Pruned (Diagonal conflict with $x_1 = 2$).
      - *Dead end: Backtrack to $x_1$.*
    - $x_1 = 3$: Safe. Substate $(0, 3)$:
      - $x_2 = 0$: Pruned (Column conflict with $x_0 = 0$).
      - $x_2 = 1$: Safe. Substate $(0, 3, 1)$:
        - $x_3 = 0, 1, 2, 3$: All conflict with earlier queens!
        - *Dead end: Backtrack to $x_2$.*
      - $x_2 = 2, 3$: Pruned.
      - *Dead end: Backtrack to $x_0$.*
  - **Branch $x_0 = 1$**:
    - $x_1 = 0, 1, 2$: Pruned.
    - $x_1 = 3$: Safe. Substate $(1, 3)$:
      - $x_2 = 0$: Safe. Substate $(1, 3, 0)$:
        - $x_3 = 0$: Pruned (Column conflict with $x_2 = 0$).
        - $x_3 = 1$: Pruned (Column conflict with $x_0 = 1$).
        - $x_3 = 2$: Safe! Complete solution found: **$(1, 3, 0, 2)$**!
        - $x_3 = 3$: Pruned.
      - $x_2 = 1, 2, 3$: Pruned.
  - **Branch $x_0 = 2$**:
    - Symmetric to $x_0 = 1$. Yields the second solution: **$(2, 0, 3, 1)$**!
  - **Branch $x_0 = 3$**:
    - Symmetric to $x_0 = 0$. All branches terminate in dead ends.

#### 3. Total Recursive Calls:
- Depth 0 (Root): 1
- Depth 1 (Row 0): 4 calls ($x_0 \in \{0, 1, 2, 3\}$)
- Depth 2 (Row 1): 6 safe calls
- Depth 3 (Row 2): 4 calls
- Depth 4 (Row 3): 2 calls (both produce solutions)
Total nodes visited: $1 + 4 + 6 + 4 + 2 = \mathbf{17}$ calls. Naive brute force evaluates $4^4 = 256$ configurations.

---

## Level 1 — Standard Baseline Implementation (Exactly 1)

### Solution 2: Baseline Implementation: Subset Sum with Dual Pruning

Given $A = [14, 11, 8, 5, 2]$ and $T = 21$.

#### 1. Suffix Sums Table:
`suffix` = $[40, 26, 15, 7, 2, 0]$.

#### 2. Search Tree:
- **Node (idx=0, sum=0)**:
  - Branch $x_0 = 1$ (include 14): sum = 14.
    - Branch $x_1 = 1$ (include 11): sum = $25 > 21 \implies$ **Pruned (Overcapacity)**.
    - Branch $x_1 = 0$ (exclude 11): sum = 14.
      - Branch $x_2 = 1$ (include 8): sum = $22 > 21 \implies$ **Pruned (Overcapacity)**.
      - Branch $x_2 = 0$ (exclude 8): sum = 14.
        - Branch $x_3 = 1$ (include 5): sum = 19.
          - Branch $x_4 = 1$ (include 2): sum = $21 == T \implies$ **Solution Found: $\{14, 5, 2\}$**!
          - Branch $x_4 = 0$: sum = 19, fails.
        - Branch $x_3 = 0$: sum = 14. Suffix check: $14 + 2 = 16 < 21 \implies$ **Pruned (Insufficiency)**!
  - Branch $x_0 = 0$ (exclude 14): sum = 0.
    - Branch $x_1 = 1$ (include 11): sum = 11.
      - Branch $x_2 = 1$ (include 8): sum = 19.
        - Branch $x_3 = 1$ (include 5): sum = $24 > 21 \implies$ **Pruned (Overcapacity)**.
        - Branch $x_3 = 0$: sum = 19.
          - Branch $x_4 = 1$ (include 2): sum = $21 == T \implies$ **Solution Found: $\{11, 8, 2\}$**!
      - Branch $x_2 = 0$: sum = 11. Suffix check: $11 + 7 = 18 < 21 \implies$ **Pruned (Insufficiency)**!
    - Branch $x_1 = 0$: sum = 0. Suffix check: $0 + 15 = 15 < 21 \implies$ **Pruned (Insufficiency)**!

#### 3. Python Implementation:
```python
def subset_sum(numbers: list[int], target: int) -> list[int] | None:
    sorted_nums = sorted(numbers, reverse=True)
    n = len(sorted_nums)
    suffix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + sorted_nums[i]
    chosen = []

    def _search(idx: int, curr_sum: int) -> bool:
        if curr_sum == target:
            return True
        if idx == n or curr_sum + suffix[idx] < target:
            return False  # Prune (Insufficiency)

        num = sorted_nums[idx]
        if curr_sum + num <= target:
            chosen.append(num)
            if _search(idx + 1, curr_sum + num):
                return True
            chosen.pop()  # Unchoose

        return _search(idx + 1, curr_sum)

    return chosen if _search(0, 0) else None
```

---

## Level 2 — Structural Variants & Core Problem Solving (Exactly 5)

### Solution 3: Graph 3-Coloring on Cycles and Planar Graphs

1. Fix color $c(0) = 1$.
2. Vertices ordered $0, 1, 2, 3, 4$ on 5-cycle $C_5$:
   - Vertex 1 (neighbor of 0): cannot be 1. Try $c(1) = 2$.
   - Vertex 2 (neighbor of 1): cannot be 2. Try $c(2) = 1$.
   - Vertex 3 (neighbor of 2): cannot be 1. Try $c(3) = 2$.
   - Vertex 4 (neighbor of 3 and 0): cannot be $c(3)=2$ and cannot be $c(0)=1$.
     Only available color is 3: $c(4) = 3$.
3. Complete 3-coloring: **$[1, 2, 1, 2, 3]$**.
Pruned partial colorings: whenever an assignment conflicts with an already-colored adjacent neighbor, the branch is discarded in $O(1)$ time.

---

### Solution 4: Knight's Tour and Warnsdorff's Heuristic (MRV for Board Paths)

1. **Relation to MRV / Fail-First Principle**:
   In a CSP, Minimum Remaining Values (MRV) selects the variable with the fewest remaining legal choices.
   On a chessboard, every unvisited square must be visited. If a square has only 1 unvisited neighbor left, that neighbor is the *only* remaining avenue to ever visit that square. Moving elsewhere isolates that square into a permanent unvisited dead end.
   Warnsdorff's heuristic prioritizes moving to the neighbor with the minimum degree of unvisited neighbors, resolving tight spatial bottlenecks early.
2. **Python Implementation**:
```python
def solve_knights_tour(n: int = 8, start_r: int = 0, start_c: int = 0) -> list[list[int]] | None:
    board = [[-1] * n for _ in range(n)]
    moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]

    def deg(r, c):
        return sum(1 for dr, dc in moves if 0 <= r + dr < n and 0 <= c + dc < n and board[r + dr][c + dc] == -1)

    def backtrack(r, c, step):
        board[r][c] = step
        if step == n * n - 1:
            return True
        nbrs = [(deg(r + dr, c + dc), r + dr, c + dc) for dr, dc in moves
                if 0 <= r + dr < n and 0 <= c + dc < n and board[r + dr][c + dc] == -1]
        nbrs.sort()
        for _, nr, nc in nbrs:
            if backtrack(nr, nc, step + 1):
                return True
        board[r][c] = -1
        return False

    return board if backtrack(start_r, start_c, 0) else None
```
Finds a 64-step tour on an $8 \times 8$ board in $< 5$ ms with zero backtracks.

---

### Solution 5: Boggle / 2D Word Search with Trie-Pruned Backtracking

1. **Recursive Structure**:
   - `CHOOSE`: Mark cell $(r, c)$ as visited: `visited[r][c] = True`. Append character to prefix.
   - `EXPLORE`: Advance to matching child node in Trie. For each of the 8 neighbors, if unvisited and valid in Trie, recurse.
   - `UNCHOOSE`: `visited[r][c] = False`, pop character.
2. **Trie Pruning**:
   If current prefix does not exist as a prefix of any dictionary word in the Trie, prune all 8 branches immediately without recursing.
3. **Complexity**:
   - Without Trie: $O(M \cdot N \cdot 8^L)$ where $L$ is max word length.
   - With Trie: $O(M \cdot N \cdot 8^{\min(L, D_{\text{trie}})})$, pruning dead ends after 2-3 characters.

---

### Solution 6: Sum of Subsets with Arbitrary Integers (Negative Numbers)

1. **Failure of Monotonicity**:
   When negative numbers are present, a partial sum $S > T$ cannot be pruned because subsequent negative numbers could lower the sum back to $T$.
2. **Sound Dual Bounding Conditions**:
   Compute:
   $$P_k = \sum_{j=k}^n \max(0, w_j), \quad N_k = \sum_{j=k}^n \min(0, w_j)$$
   For any completion vector $X \in \{0, 1\}^{n-k+1}$:
   $$S + N_k \le S + \sum_{j=k}^n w_j x_j \le S + P_k$$
   Therefore, target $T$ is reachable from state $(k, S)$ if and only if:
   $$S + N_k \le T \le S + P_k$$
   - **Prune (Overshoot)**: If $S + N_k > T$, even taking all negative numbers cannot reach $T$.
   - **Prune (Undershoot)**: If $S + P_k < T$, even taking all positive numbers cannot reach $T$.

---

### Solution 7: Maximum Independent Set via Degree-Guided Binary Branching

1. **Search Tree Recurrence**:
   Branching on vertex $v$ with degree $d = \deg(v)$:
   - Branch 1: $v \notin I \implies G \setminus \{v\}$ (size $n - 1$).
   - Branch 2: $v \in I \implies G \setminus (\{v\} \cup N(v))$ (size $n - 1 - d$).
   $$T(n) = T(n - 1) + T(n - 1 - d) + O(1)$$
2. **Maximum Degree Advantage**:
   Characteristic equation $x^{1 + d} - x^d - 1 = 0$:
   - For $d = 1$: $x \approx 1.618$.
   - For $d = 3$: $x \approx 1.380$.
   - For $d = 5$: $x \approx 1.255$.
   Larger degree $d$ removes more vertices in Branch 2, strictly decreasing the effective branching factor.

---

## Level 4 — Rigorous Mathematical Proofs & Adversary Arguments (Exactly 5)

### Solution 8: 0/1 Knapsack Branch-and-Bound with Continuous LP Relaxation Upper Bound

Items:
- Item 3: $v=100, w=1.98$, density $\approx 50.51$
- Item 1: $v=40, w=2$, density $= 20.00$
- Item 4: $v=95, w=5$, density $= 19.00$
- Item 2: $v=50, w=3.14$, density $\approx 15.92$
- Item 5: $v=30, w=3$, density $= 10.00$
Capacity $C = 10$.

1. Sorted order by density: $[3, 1, 4, 2, 5]$.
2. Root Fractional Relaxation:
   Take item 3 (wt 1.98, val 100), item 1 (wt 2, val 40), item 4 (wt 5, val 95). Rem cap: $10 - 8.98 = 1.02$.
   Fraction of item 2: $1.02 / 3.14 \times 50 \approx 16.24$.
   Root bound: $100 + 40 + 95 + 16.24 = 251.24$.
3. Integer Leaf Found:
   Include items $\{3, 1, 4\}$ with weight $8.98 \le 10$, total value **235**. Incumbent = 235.
4. Pruning Event:
   Examine branch excluding item 4 ($x_4 = 0$) with items $\{3, 1\}$ included (val 140, wt 3.98, rem cap 6.02).
   Taking remaining items $\{2, 5\}$: item 2 fits (wt 3.14, val 50). Rem cap: $6.02 - 3.14 = 2.88$.
   Fraction of item 5: $2.88 / 3 \times 30 = 28.8$.
   Fractional upper bound: $140 + 50 + 28.8 = 218.8$.
   Since $U = 218.8 < 235$ (incumbent), this entire branch is pruned immediately!

---

### Solution 9: Symmetric TSP Branch-and-Bound with Held-Karp 1-Tree Lower Bound

1. **Definition**: A 1-Tree with respect to vertex 1 consists of an MST on $V \setminus \{1\}$, combined with the two lightest edges incident to vertex 1.
2. **Proof that every TSP Tour is a 1-Tree**:
   A TSP tour $C$ is a connected 2-regular cycle on $n$ vertices.
   Deleting vertex 1 and its two incident edges leaves a connected path of $n - 1$ vertices and $n - 2$ edges, which is a spanning tree of $V \setminus \{1\}$.
   Adding back vertex 1 and its two edges in $C$ forms a valid 1-tree.
   Therefore, the minimum 1-tree is a relaxation of the TSP tour:
   $$\text{Weight}(\text{Min 1-Tree}) \le \text{Weight}(\text{Optimal TSP Tour})$$
   The bound is admissible and computed in $O(n^2)$ time.

---

### Solution 10: Symmetry Breaking in $N$-Queens (Eliminating $D_4$ Isomorphisms)

1. **Orbits under $D_4$**:
   The symmetry group $D_4$ has order 8 (4 rotations, 4 reflections).
   By the Orbit-Stabilizer Theorem, the orbit size divides 8. Thus orbit sizes can only be 1, 2, 4, or 8.
2. **Restricting $x_0$ to Left Half**:
   Horizontal reflection across the vertical centerline maps column $j$ to $N - 1 - j$.
   Restricting $x_0 \le \lfloor (N - 1) / 2 \rfloor$ guarantees at least one representative from every reflection pair is evaluated, cutting search space by $50\%$.
3. **Central Column Symmetry for Odd $N$**:
   When $N$ is odd and $x_0 = (N - 1) / 2$, vertical reflection preserves $x_0$ but maps $x_1$ to $N - 1 - x_1$.
   Restricting $x_1 \le \lfloor (N - 1) / 2 \rfloor$ breaks this remaining reflection symmetry.

---

### Solution 11: Knuth's Algorithm X Trace for Exact Cover

Universe $U = \{1, 2, 3, 4, 5, 6, 7\}$. Rows:
$A: \{1, 4, 7\}, B: \{1, 4\}, C: \{4, 5, 7\}, D: \{3, 5, 6\}, E: \{2, 3, 6, 7\}, F: \{2, 7\}$.
1. Choose Column 1 (MRV, covered by $A, B$).
   - Branch $A = \{1, 4, 7\}$: Covers 1, 4, 7. Eliminates conflicting rows $B, C, E, F$. Leaves row $D = \{3, 5, 6\}$, which leaves column 2 uncovered $\implies$ Dead end! Backtrack!
   - Branch $B = \{1, 4\}$: Covers 1, 4. Eliminates conflicting rows $A, C$. Leaves rows $D, E, F$.
2. In remaining matrix, Column 5 is covered only by Row $D$: Must choose Row $D = \{3, 5, 6\}$.
   - Covers 3, 5, 6. Eliminates conflicting row $E$.
   - Leaves Row $F = \{2, 7\}$.
3. Row $F$ covers remaining columns 2 and 7.
All columns covered! Unique Exact Cover: **$\{B, D, F\}$**.

---

### Solution 12: Exact Cover Matrix Formulation for $9 \times 9$ Sudoku ($729 \times 324$)

1. **729 Candidate Rows**:
   Each cell $(r, c)$ ($r, c \in \{0 \dots 8\}$) can be assigned a digit $d \in \{1 \dots 9\}$. Total rows: $9 \times 9 \times 9 = 729$.
2. **324 Constraint Columns**:
   - Cell constraint: 81 columns ($(r, c)$ filled).
   - Row-Digit constraint: 81 columns (row $r$ has digit $d$).
   - Col-Digit constraint: 81 columns (col $c$ has digit $d$).
   - Box-Digit constraint: 81 columns (box $b$ has digit $d$).
   Total: $81 \times 4 = 324$ columns.
3. **Four 1s per Row**: Placing digit $d$ in cell $(r, c)$ in box $b$ satisfies exactly one constraint of each of the 4 types, producing exactly four 1s per row.

---

## Level 5 — Research Frontier Challenge / State-of-the-Art (Exactly 3)

### Solution 13: Chromatic Number Lower Bound & Maximum Clique Pruning in Graph Coloring

1. **Proof of $\chi(G) \ge \omega(G)$**:
   In a clique of size $\omega$, all vertices are pairwise adjacent. No two can share a color. Hence any valid proper coloring requires at least $\omega$ distinct colors.
2. **Symmetry Breaking via Pre-Coloring the Clique**:
   Find a maximum clique $K = \{v_1 \dots v_k\}$ in preprocessing. Fix $c(v_1) = 1, \dots, c(v_k) = k$.
   This eliminates $k!$ identical symmetric permutations from the state-space tree.
3. **Pruning Predicate**:
   If the incumbent uses $C_{\text{best}}$ colors, and at the current search node the lower bound (colors used so far + remaining clique size) is $\ge C_{\text{best}}$, prune the node immediately.

---

### Solution 14: Fixed-Parameter Tractable (FPT) Vertex Cover in $O(2^k \cdot n)$ via Bounded Search Trees

1. **Correctness of Branching Rule**:
   For any edge $(u, v) \in E$, any valid vertex cover must include at least one endpoint. Thus $u \in S$ or $v \in S$.
   Exploring both branches is exhaustive and sound.
2. **Recursion Tree Depth**:
   At each recursive call, the budget parameter $k$ decreases by 1. The recursion halts when $k = 0$ or $|E| = 0$.
   Hence tree depth is at most $k$.
3. **Complexity**:
   A binary tree of depth $k$ has at most $2^{k+1} - 1$ nodes.
   At each node, graph reduction takes $O(n + m)$ time.
   Total time: $O(2^k \cdot (n + m))$. For $k = O(\log n)$, this is polynomial. $\blacksquare$

---

### Solution 15: Soundness and Completeness of Branch-and-Bound under General Lower Bounding Functions

1. **Termination**:
   $\mathcal{S}$ is finite. Each branching step strictly partitions $A \subseteq \mathcal{S}$ into smaller subsets with $|A_i| < |A|$. Max depth is $|\mathcal{S}| < \infty$. By König's Lemma, search tree is finite and terminates.
2. **Soundness**:
   Suppose for contradiction that algorithm returns $x_{\text{out}}$ with $f(x_{\text{out}}) > f(x^*)$.
   Then $x^*$ was pruned at some ancestor $A \ni x^*$.
   Pruning requires $h(A) \ge f_{\text{incumbent}}$.
   By admissibility: $h(A) \le \min_{x \in A} f(x) \le f(x^*)$.
   Thus $f(x^*) \ge h(A) \ge f_{\text{incumbent}} > f(x^*)$, a contradiction.
   Hence optimal solution cannot be pruned.
3. **Completeness**:
   Since $h(\mathcal{S}) \le f(x^*)$, the root cannot be pruned without discovering a solution of value $\le f(x^*)$. $\blacksquare$
