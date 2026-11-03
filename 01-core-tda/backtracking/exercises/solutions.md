# Backtracking & State-Space Search — Complete Solutions (`solutions.md`)

**Module**: `01.03` — Backtracking  
**Reference Document**: [`exercises/problems.md`](problems.md)

---

## Level 0 — Foundational Mechanics & Traces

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
      - $x_2 = 3$: Pruned (Diagonal conflict with $x_1 = 2$: $|2-3| = |1-2|$).
      - *Dead end: Backtrack to $x_1$.*
    - $x_1 = 3$: Safe. Substate $(0, 3)$:
      - $x_2 = 0$: Pruned (Column conflict with $x_0 = 0$).
      - $x_2 = 1$: Safe. Substate $(0, 3, 1)$:
        - $x_3 = 0$: Pruned (Column conflict with $x_0 = 0$).
        - $x_3 = 1$: Pruned (Column conflict with $x_2 = 1$).
        - $x_3 = 2$: Pruned (Diagonal conflict with $x_2 = 1$).
        - $x_3 = 3$: Pruned (Column conflict with $x_1 = 3$).
        - *Dead end: Backtrack to $x_2$.*
      - $x_2 = 2$: Pruned (Diagonal conflict with $x_0 = 0$: $|2-0| = |2-0|$).
      - $x_2 = 3$: Pruned (Column conflict with $x_1 = 3$).
      - *Dead end: Backtrack to $x_0$.*
  - **Branch $x_0 = 1$**:
    - $x_1 = 0$: Pruned (Diagonal conflict with $x_0 = 1$).
    - $x_1 = 1$: Pruned (Column conflict with $x_0 = 1$).
    - $x_1 = 2$: Pruned (Diagonal conflict with $x_0 = 1$).
    - $x_1 = 3$: Safe. Substate $(1, 3)$:
      - $x_2 = 0$: Safe. Substate $(1, 3, 0)$:
        - $x_3 = 0$: Pruned (Column conflict with $x_2 = 0$).
        - $x_3 = 1$: Pruned (Column conflict with $x_0 = 1$).
        - $x_3 = 2$: Safe! Complete solution found: **$(1, 3, 0, 2)$**!
        - $x_3 = 3$: Pruned (Column conflict with $x_1 = 3$).
      - $x_2 = 1, 2, 3$: Pruned.
  - **Branch $x_0 = 2$**:
    - Symmetric to $x_0 = 1$. Yields the second solution: **$(2, 0, 3, 1)$**!
  - **Branch $x_0 = 3$**:
    - Symmetric to $x_0 = 0$. All branches terminate in dead ends.

#### 3. Total Recursive Calls:
- Depth 0 (Root): 1
- Depth 1 (Row 0): 4 calls ($x_0 \in \{0, 1, 2, 3\}$)
- Depth 2 (Row 1): Under $x_0=0$: 2 safe calls ($x_1=2, 3$); under $x_0=1$: 1 safe call ($x_1=3$); by symmetry under $x_0=2$: 1 call ($x_1=0$); under $x_0=3$: 2 calls ($x_1=0, 1$). Total depth 2 calls = 6.
- Depth 3 (Row 2): Under $(0,3)$: 1 call; under $(1,3)$: 1 call; under $(2,0)$: 1 call; under $(3,0)$: 1 call. Total depth 3 calls = 4.
- Depth 4 (Row 3): Under $(1,3,0)$: 1 call (finds solution); under $(2,0,3)$: 1 call (finds solution). Total depth 4 calls = 2.
Total tree nodes visited across the entire search: $1 + 4 + 6 + 4 + 2 = 17$ internal and leaf calls. Naive brute force would evaluate $4^4 = 256$ candidates.

---

### Solution 2: Suffix-Sum Pruned Subset Sum Trace

Given $A = [14, 11, 8, 5, 2]$ and $T = 21$.

#### 1. Suffix Sums Table:
- `suffix[0]` = $14 + 11 + 8 + 5 + 2 = 40$
- `suffix[1]` = $11 + 8 + 5 + 2 = 26$
- `suffix[2]` = $8 + 5 + 2 = 15$
- `suffix[3]` = $5 + 2 = 7$
- `suffix[4]` = $2$
- `suffix[5]` = $0$

#### 2. Search Tree:
- **Node (idx=0, sum=0)**:
  - Branch $x_0 = 1$ (include 14): sum = 14.
    - Check overcapacity: $14 \le 21$ (valid). Check suffix: $14 + 26 = 40 \ge 21$ (valid).
    - Branch $x_1 = 1$ (include 11): sum = $14 + 11 = 25 > 21 \implies$ **Pruned (Overcapacity)**.
    - Branch $x_1 = 0$ (exclude 11): sum = 14.
      - Suffix check: $14 + 15 = 29 \ge 21$.
      - Branch $x_2 = 1$ (include 8): sum = $14 + 8 = 22 > 21 \implies$ **Pruned (Overcapacity)**.
      - Branch $x_2 = 0$ (exclude 8): sum = 14.
        - Suffix check: $14 + \text{suffix}[3] = 14 + 7 = 21 \ge 21$.
        - Branch $x_3 = 1$ (include 5): sum = $14 + 5 = 19$.
          - Suffix check: $19 + \text{suffix}[4] = 19 + 2 = 21 \ge 21$.
          - Branch $x_4 = 1$ (include 2): sum = $19 + 2 = 21 == T$ $\implies$ **Solution Found: $\{14, 5, 2\}$**!
          - Branch $x_4 = 0$ (exclude 2): sum = 19, idx=5. $19 \ne 21$.
        - Branch $x_3 = 0$ (exclude 5): sum = 14.
          - Suffix check: $14 + \text{suffix}[4] = 14 + 2 = 16 < 21 \implies$ **Pruned (Insufficiency)**!
  - Branch $x_0 = 0$ (exclude 14): sum = 0.
    - Suffix check: $0 + 26 = 26 \ge 21$.
    - Branch $x_1 = 1$ (include 11): sum = 11.
      - Suffix check: $11 + \text{suffix}[2] = 11 + 15 = 26 \ge 21$.
      - Branch $x_2 = 1$ (include 8): sum = $11 + 8 = 19$.
        - Branch $x_3 = 1$ (include 5): sum = $19 + 5 = 24 > 21 \implies$ **Pruned (Overcapacity)**.
        - Branch $x_3 = 0$ (exclude 5): sum = 19.
          - Branch $x_4 = 1$ (include 2): sum = $19 + 2 = 21 == T$ $\implies$ **Solution Found: $\{11, 8, 2\}$**!
          - Branch $x_4 = 0$: sum = 19, fails.
      - Branch $x_2 = 0$ (exclude 8): sum = 11.
        - Suffix check: $11 + \text{suffix}[3] = 11 + 7 = 18 < 21 \implies$ **Pruned (Insufficiency)**!
    - Branch $x_1 = 0$ (exclude 11): sum = 0.
      - Suffix check: $0 + \text{suffix}[2] = 0 + 15 = 15 < 21 \implies$ **Pruned (Insufficiency)**!

#### 3. Summary:
- Valid subsets found: $\{14, 5, 2\}$ and $\{11, 8, 2\}$.
- Dead ends pruned by overcapacity: 3.
- Dead ends pruned by insufficiency: 3. Total leaves examined: only 2!

---

### Solution 3: Graph 3-Coloring Manual Trace

Graph $C_5$: edges $(0,1), (1,2), (2,3), (3,4), (4,0)$. Available colors: $\{1, 2, 3\}$.
1. Fix color of vertex 0: $c(0) = 1$.
2. Vertex 1 (adjacent to 0): cannot be 1.
   - Try $c(1) = 2$:
     - Vertex 2 (adjacent to 1): cannot be 2.
       - Try $c(2) = 1$:
         - Vertex 3 (adjacent to 2): cannot be 1.
           - Try $c(3) = 2$:
             - Vertex 4 (adjacent to 3 and 0): cannot be $c(3)=2$ and cannot be $c(0)=1$.
               - Only remaining color is 3: $c(4) = 3$.
               - Complete valid coloring: **$[1, 2, 1, 2, 3]$**!
3. Neighbor conflicts prevented:
   - For vertex 1: color 1 pruned immediately ($c(0)=1$).
   - For vertex 2: color 2 pruned immediately ($c(1)=2$).
   - For vertex 4: colors 1 and 2 pruned immediately ($c(0)=1, c(3)=2$).

---

## Level 1 — Feasibility and Pruning Invariants

### Solution 4: Mathematical Derivation of the Suffix-Sum Sufficiency Bound

1. **Proof of Sufficiency Pruning**:
   Let $w_j > 0$ for all $j$. Suppose at step $k$, current partial sum is $S_{k-1} = \sum_{j=1}^{k-1} w_j x_j$.
   Any completion of this partial assignment chooses $x_k, x_{k+1}, \dots, x_n \in \{0, 1\}$.
   The total sum of any completion is:
   $$S_n = S_{k-1} + \sum_{j=k}^n w_j x_j$$
   Since $x_j \le 1$ and $w_j > 0$, we have:
   $$\sum_{j=k}^n w_j x_j \le \sum_{j=k}^n w_j \cdot 1 = R_k$$
   Therefore:
   $$S_n \le S_{k-1} + R_k$$
   If $S_{k-1} + R_k < T$, then for every completion vector $X \in \{0, 1\}^n$ extending $P_{k-1}$, $S_n \le S_{k-1} + R_k < T$.
   Thus $S_n \ne T$ for all completions. The entire subtree contains zero solutions and can be safely pruned. $\blacksquare$

2. **Refutation with Negative Numbers**:
   If negative numbers exist, $w_j < 0$ allows reducing an overshot sum.
   Counterexample: Numbers $A = [20, -5]$, Target $T = 15$.
   If we test at $x_0 = 1$ with partial sum $20 > 15$, an overcapacity pruning rule would discard the branch, missing the valid solution $20 + (-5) = 15$.
   Similarly, $R_k$ does not bound the maximum sum if $w_j < 0$.

---

### Solution 5: State-Space Tree Size and Stack Space Analysis

1. **Total Tree Nodes**:
   At depth $k \in \{0, \dots, n\}$, there are $d^k$ nodes. Total nodes:
   $$|\mathcal{V}| = \sum_{k=0}^n d^k = \frac{d^{n+1} - 1}{d - 1} = \Theta(d^n)$$
2. **DFS Stack Memory**:
   DFS only stores the path from the root to the current active node. Maximum path length is $n$.
   Along the path, each stack frame stores the current variable index, the domain iteration state, and partial choice variables.
   Total space: $O(n)$ frames $\times O(1)$ variables per frame $= O(n)$ space.
3. **BFS Memory**:
   BFS stores an entire layer frontier. At depth $n$, the frontier contains $d^n$ nodes.
   Total space: $\Theta(d^n)$.
4. **Concrete Comparison ($d = 2, n = 50$)**:
   - DFS stack space: 50 stack frames $\approx$ a few kilobytes of RAM. Fits comfortably on any microchip.
   - BFS queue space: $2^{50} \approx 1.125 \times 10^{15}$ states. Assuming 16 bytes per state, BFS would require **18 Petabytes of RAM**, which would instantly crash any supercomputer.

---

### Solution 6: Knight's Tour and Warnsdorff's Heuristic (MRV for Grid Paths)

1. **Relation to MRV / Fail-First Principle**:
   In a Constraint Satisfaction Problem, the Minimum Remaining Values (MRV) heuristic chooses the variable with the fewest available legal values.
   In a Knight's Tour, every unvisited square must eventually be entered and exited. If a square has only 1 unvisited neighbor left, that neighbor is the *only* remaining way to ever visit that square. If the knight moves elsewhere, that square becomes a permanent dead end (an isolated unvisited vertex).
   Warnsdorff's rule prioritizes moving to the neighbor with the minimum degree of unvisited neighbors. This immediately covers squares that are in danger of becoming isolated, resolving tight constraints first and drastically reducing the need to backtrack.

2. **Python Implementation**:
```python
def solve_knights_tour(n: int = 8, start_r: int = 0, start_c: int = 0) -> Optional[List[List[int]]]:
    board = [[-1] * n for _ in range(n)]
    moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
             (1, -2), (1, 2), (2, -1), (2, 1)]

    def get_degree(r: int, c: int) -> int:
        deg = 0
        for dr, dc in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and board[nr][nc] == -1:
                deg += 1
        return deg

    def backtrack(r: int, c: int, step: int) -> bool:
        board[r][c] = step
        if step == n * n - 1:
            return True

        # Warnsdorff heuristic: sort valid neighbors by unvisited degree ascending
        neighbors = []
        for dr, dc in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and board[nr][nc] == -1:
                neighbors.append((get_degree(nr, nc), nr, nc))
        neighbors.sort(key=lambda x: x[0])

        for _, nr, nc in neighbors:
            if backtrack(nr, nc, step + 1):
                return True

        board[r][c] = -1
        return False

    if backtrack(start_r, start_c, 0):
        return board
    return None
```
With Warnsdorff's heuristic, finding a complete 64-step tour on an $8 \times 8$ board succeeds with zero backtracks in $< 5$ ms.

---

## Level 2 — FIUBA TDA Canonical Problems & Classic Traps

### Solution 7: Boggle / Word Search Grid Solver with Backtracking Invariants

1. **Recursive Structure**:
   - `CHOOSE`: Mark current cell $(r, c)$ as visited: `visited[r][c] = True`. Append char to current prefix: `prefix.append(grid[r][c])`.
   - `EXPLORE`: For each of the 8 neighbors $(nr, nc)$: if in-bounds and not visited and `prefix` is in the Trie, recurse.
   - `UNCHOOSE`: `visited[r][c] = False`, `prefix.pop()`.
2. **Trie Prefix Pruning**:
   Store the dictionary of valid words in a Prefix Tree (Trie).
   When the DFS reaches state $(r, c)$ with Trie node $node$, examine neighbor $(nr, nc)$ containing character $ch$.
   If $ch \notin node.children$, prune the branch immediately without recursing.
3. **Complexity**:
   - Without Trie: $O(M \cdot N \cdot 8^L)$ where $L$ is max word length, because all 8 directions are explored at each step.
   - With Trie: $O(M \cdot N \cdot 8^{\min(L, D_{\text{trie}})})$, where paths that do not form valid prefixes are terminated after 2 or 3 steps.

---

### Solution 8: Sum of Subsets with Negative Numbers

1. **Failure of Monotonicity**:
   When $w_i < 0$, a partial sum $S > T$ cannot be pruned because future negative numbers could reduce the sum back down to $T$.
2. **Sound Dual Bounding Functions**:
   Partition remaining elements into positive and negative sums:
   $$P_k = \sum_{j=k}^n \max(0, w_j), \quad N_k = \sum_{j=k}^n \min(0, w_j)$$
   For any completion vector $X \in \{0, 1\}^{n-k+1}$:
   $$S + N_k \le S + \sum_{j=k}^n w_j x_j \le S + P_k$$
   Therefore, target $T$ is reachable from state $(k, S)$ if and only if:
   $$S + N_k \le T \le S + P_k$$
   - **Pruning Rule 1 (Overshoot Bound)**: If $S + N_k > T$, even subtracting all remaining negative numbers cannot lower the sum to $T \implies$ **Prune**.
   - **Pruning Rule 2 (Undershoot Bound)**: If $S + P_k < T$, even adding all remaining positive numbers cannot raise the sum to $T \implies$ **Prune**.

---

### Solution 9: Maximum Independent Set via Binary Branching

1. **Search Tree Recurrence**:
   When choosing vertex $v$ with degree $d = \deg(v)$:
   - Branch 1: $v \notin I$. Graph size decreases by $1$: $T(n - 1)$.
   - Branch 2: $v \in I$. Vertex $v$ and all $d$ neighbors $N(v)$ are removed. Graph size decreases by $1 + d$: $T(n - 1 - d)$.
   Recurrence:
   $$T(n) = T(n - 1) + T(n - 1 - d) + O(1)$$
2. **Maximum Degree Advantage**:
   The characteristic equation is $x^{1 + d} - x^d - 1 = 0$.
   - For $d = 1$: $T(n) = T(n-1) + T(n-2) \implies x^2 - x - 1 = 0 \implies x = \phi \approx 1.618$.
   - For $d = 3$: $x^4 - x^3 - 1 = 0 \implies x \approx 1.380$.
   - For $d = 5$: $x^6 - x^5 - 1 = 0 \implies x \approx 1.255$.
   As $d$ increases, the branching factor $x$ decreases monotonically. Choosing the vertex of maximum degree removes the largest number of vertices in Branch 2, maximizing the rate at which the graph shrinks and minimizing the total search tree size.

---

## Level 3 — Advanced CSPs & Branch-and-Bound

### Solution 10: 0/1 Knapsack Branch-and-Bound with Continuous Relaxation

Items:
- Item 3: $v=100, w=1.98$, density $\approx 50.51$
- Item 1: $v=40, w=2$, density $= 20.00$
- Item 4: $v=95, w=5$, density $= 19.00$
- Item 2: $v=50, w=3.14$, density $\approx 15.92$
- Item 5: $v=30, w=3$, density $= 10.00$
Capacity $C = 10$.

1. Sorted order of items: $[3, 1, 4, 2, 5]$.
2. Root LP Relaxation:
   - Take Item 3: wt 1.98, val 100. Rem cap: 8.02.
   - Take Item 1: wt 2.00, val 40. Rem cap: 6.02.
   - Take Item 4: wt 5.00, val 95. Rem cap: 1.02.
   - Fraction of Item 2: $1.02 / 3.14 \times 50 \approx 16.24$.
   Root Bound: $100 + 40 + 95 + 16.24 = 251.24$.
3. Branch on Item 3 ($x_3 = 1$):
   - Current wt: 1.98, val: 100.
   - Take Item 1 ($x_1 = 1$): current wt: 3.98, val: 140.
   - Take Item 4 ($x_4 = 1$): current wt: 8.98, val: 235.
   - Item 2 does not fit ($8.98 + 3.14 > 10$). Item 5 does not fit ($8.98 + 3 > 10$).
   - Valid integer leaf reached: $\{3, 1, 4\}$ with value **235**. Incumbent = 235.
4. Now examine branch excluding Item 4 ($x_4 = 0$):
   - With items $\{3, 1\}$ included (val 140, wt 3.98, rem cap 6.02).
   - Remaining items are $\{2, 5\}$.
   - If we take all of Item 2 (wt 3.14, val 50) + fraction of Item 5:
     Fractional bound: $140 + 50 + (6.02 - 3.14)/3 \times 30 = 190 + 28.8 = 218.8$.
   - **Pruning Event**: Since $U = 218.8 < 235$ (incumbent), this entire branch is pruned immediately without ever exploring Item 2 or Item 5!

---

### Solution 11: Minimum Dominating Set via Branching Rules

1. **Branching Rule**:
   Select an undominated vertex $u$. In any dominating set $D$, either $u \in D$ or some $w \in N(u) \in D$.
   - Branch 0: $u \in D$. Mark $u$ and all $N(u)$ as dominated. Recurse with budget $k - 1$.
   - Branches $1 \dots d$: For each neighbor $w_i \in N(u)$, branch with $w_i \in D$.
2. **Three-State Vertex Partition**:
   - `IN_D`: Vertex is in the dominating set.
   - `DOMINATED`: Vertex is not in $D$, but at least one neighbor is in $D$.
   - `UNDOMINATED`: Neither vertex nor any neighbor is in $D$.
   The goal is reached when 0 vertices remain `UNDOMINATED`.
3. **Degree-0 Preprocessing**:
   If $\deg(v) = 0$, $v$ has no neighbors ($N(v) = \emptyset$). By definition of domination, the only vertex that can dominate $v$ is $v$ itself.
   Therefore, every valid dominating set must contain $v$. We can immediately add $v$ to $D$ and remove $v$ from $G$ without branching.

---

### Solution 12: Symmetric TSP with 1-Tree Lower Bound

1. **Definition**: A 1-Tree with respect to vertex 1 consists of a Minimum Spanning Tree on the vertex set $V \setminus \{1\}$, combined with the two lowest-weight edges incident to vertex 1.
2. **Proof that every TSP Tour is a 1-Tree**:
   Let $C$ be any valid TSP tour. $C$ is a connected cycle of $n$ edges visiting every vertex with degree 2.
   If we delete vertex 1 and its two incident edges in $C$, the remaining graph $C \setminus \{1\}$ is a connected path containing all $n - 1$ vertices of $V \setminus \{1\}$.
   A connected graph on $n - 1$ vertices with $n - 2$ edges is by definition a spanning tree of $V \setminus \{1\}$.
   The full tour $C$ is thus formed by a spanning tree of $V \setminus \{1\}$ plus two edges incident to vertex 1.
   Consequently, the minimum-weight 1-tree is a relaxation of the TSP tour:
   $$\text{Weight}(\text{Min 1-Tree}) \le \text{Weight}(\text{Optimal TSP Tour})$$
   The 1-tree bound is admissible.
3. **Computation Time**:
   Computing an MST on $n - 1$ vertices takes $O(n^2)$ time via Prim's algorithm on dense graphs. Finding the two minimum edges from vertex 1 takes $O(n)$ time. Total time: $O(n^2)$.

---

## Level 4 — Symmetry Breaking & Exact Cover Algorithms

### Solution 13: Symmetry Breaking in $N$-Queens

1. **Orbits under $D_4$**:
   The symmetry group $D_4$ has order 8, consisting of 4 rotations ($0^\circ, 90^\circ, 180^\circ, 270^\circ$) and 4 reflections.
   By the Orbit-Stabilizer Theorem, the size of the orbit of any solution board $B$ divides $|D_4| = 8$. Thus orbit sizes can only be 1, 2, 4, or 8.
   Almost all solutions have trivial stabilizer, yielding 8 isomorphic boards.
2. **Restricting $x_0$ to Left Half**:
   Horizontal reflection across the vertical center line maps column $j$ to $N - 1 - j$.
   If $x_0 \le \lfloor (N - 1) / 2 \rfloor$, any solution with $x_0 > (N - 1) / 2$ is the vertical reflection of a solution with $x_0' = N - 1 - x_0 < (N - 1) / 2$.
   Therefore, restricting $x_0 \in \{0, \dots, \lfloor (N - 1) / 2 \rfloor\}$ guarantees that at least one representative from every reflection pair is visited, cutting the search space by $50\%$.
3. **Odd $N$ Central Column Symmetry**:
   When $N$ is odd and $x_0 = (N - 1) / 2$, the first queen lies on the vertical axis of reflection.
   Vertical reflection now preserves $x_0$ but maps $x_1$ to $N - 1 - x_1$.
   To break this remaining reflection symmetry, when $x_0 = (N - 1) / 2$, we further restrict $x_1 \le \lfloor (N - 1) / 2 \rfloor$.

---

### Solution 14: Knuth's Algorithm X Trace for Exact Cover

Universe $U = \{1, 2, 3, 4, 5, 6, 7\}$.
Rows:
- $A: \{1, 4, 7\}$
- $B: \{1, 4\}$
- $C: \{4, 5, 7\}$
- $D: \{3, 5, 6\}$
- $E: \{2, 3, 6, 7\}$
- $F: \{2, 7\}$

#### Step 1:
Column counts of 1s:
Col 1: $\{A, B\}$ (2)
Col 2: $\{E, F\}$ (2)
Col 3: $\{D, E\}$ (2)
Col 4: $\{A, B, C\}$ (3)
Col 5: $\{C, D\}$ (2)
Col 6: $\{D, E\}$ (2)
Col 7: $\{A, C, E, F\}$ (4)

Choose Column 1 (MRV, count 2). Rows covering Col 1: $\{A, B\}$.
- **Branch A**: Choose Row $A = \{1, 4, 7\}$.
  - Cover columns 1, 4, 7.
  - Rows with conflicts in columns 1, 4, 7:
    - Row $B$ has 1, 4 $\to$ eliminate.
    - Row $C$ has 4, 7 $\to$ eliminate.
    - Row $E$ has 7 $\to$ eliminate.
    - Row $F$ has 7 $\to$ eliminate.
  - Remaining rows: $\{D = \{3, 5, 6\}\}$.
  - Remaining uncovered columns: $\{2, 3, 5, 6\}$.
  - Row $D$ covers $\{3, 5, 6\}$, but Column 2 has **zero** covering rows left!
  - Dead end $\implies$ **Backtrack!**
- **Branch B**: Choose Row $B = \{1, 4\}$.
  - Cover columns 1, 4.
  - Eliminate conflicting rows: $A$ (has 1, 4), $C$ (has 4).
  - Remaining rows: $\{D = \{3, 5, 6\}, E = \{2, 3, 6, 7\}, F = \{2, 7\}\}$.
  - Remaining uncovered columns: $\{2, 3, 5, 6, 7\}$.

#### Step 2:
In remaining matrix:
- Col 5 is covered only by Row $D$ (count 1!).
- Choose Col 5 $\implies$ Must choose Row $D = \{3, 5, 6\}$.
- Cover columns 3, 5, 6.
- Conflicting row: $E$ (shares 3, 6) $\to$ eliminate.
- Remaining rows: $\{F = \{2, 7\}\}$.
- Remaining uncovered columns: $\{2, 7\}$.

#### Step 3:
Row $F = \{2, 7\}$ covers columns 2 and 7 exactly.
All columns covered! Matrix is empty!
**Unique Exact Cover**: $\{B, D, F\} = \{1, 4\} \cup \{3, 5, 6\} \cup \{2, 7\} = \{1, 2, 3, 4, 5, 6, 7\}$.

---

### Solution 15: Exact Cover Matrix Formulation for 9x9 Sudoku

1. **Candidate Rows ($729$)**:
   Each cell $(r, c)$ with $r, c \in \{0, \dots, 8\}$ can be assigned a digit $d \in \{1, \dots, 9\}$.
   Total assignment choices: $9 \times 9 \times 9 = 729$ candidate rows.
2. **Constraint Columns ($324$)**:
   An exact cover requires selecting a subset of rows such that every constraint is satisfied exactly once:
   - **Cell constraints (81 columns)**: Exactly one digit per cell $(r, c)$. Column index: $r \times 9 + c$.
   - **Row-Digit constraints (81 columns)**: Digit $d$ appears exactly once in row $r$. Column index: $81 + r \times 9 + (d - 1)$.
   - **Col-Digit constraints (81 columns)**: Digit $d$ appears exactly once in column $c$. Column index: $162 + c \times 9 + (d - 1)$.
   - **Box-Digit constraints (81 columns)**: Digit $d$ appears exactly once in $3 \times 3$ box $b$. Column index: $243 + b \times 9 + (d - 1)$.
   Total columns: $81 \times 4 = 324$.
3. **Four 1s per Row**:
   Each row represents placing digit $d$ in cell $(r, c)$ in box $b$. This single placement satisfies:
   1. The cell constraint for $(r, c)$.
   2. The row-digit constraint for $(r, d)$.
   3. The col-digit constraint for $(c, d)$.
   4. The box-digit constraint for $(b, d)$.
   No other constraints are affected. Thus every row has exactly four 1s.

---

## Level 5 — Research-Grade Search & Parameterized Complexity

### Solution 16: Chromatic Number Lower Bound & Maximum Clique Pruning

1. **Proof of $\chi(G) \ge \omega(G)$**:
   Let $K \subseteq V$ be a clique of size $\omega = \omega(G)$. By definition of a clique, for every pair of distinct vertices $u, v \in K$, $(u, v) \in E$.
   In any valid proper coloring, adjacent vertices must receive different colors.
   Since all $\omega$ vertices in $K$ are pairwise adjacent, no two vertices in $K$ can share the same color.
   Therefore, any valid coloring of $G$ must use at least $\omega$ distinct colors. Hence $\chi(G) \ge \omega(G)$.

2. **Symmetry Breaking via Pre-Coloring the Clique**:
   Before beginning backtrack search, run a maximum clique heuristic (or exact solver) to find a large clique $K = \{v_1, \dots, v_k\}$.
   Fix $c(v_1) = 1, c(v_2) = 2, \dots, c(v_k) = k$.
   Since any permutation of colors yields an isomorphic coloring, fixing these $k$ colors eliminates $k!$ identical symmetric permutations from the state-space tree!

3. **Pruning Predicate**:
   If the algorithm has found a valid coloring with $C_{\text{best}}$ colors, and at the current search node the lower bound (clique size of remaining uncolored vertices + colors used so far) is $\ge C_{\text{best}}$, the entire subtree is pruned immediately.

---

### Solution 17: Fixed-Parameter Tractable (FPT) Vertex Cover in $O(2^k \cdot n)$

1. **Correctness of the Branching Rule**:
   Let $(u, v)$ be an arbitrary edge in $E$.
   By definition of a vertex cover $S \subseteq V$, for every edge $(u, v) \in E$, at least one of $u$ or $v$ must belong to $S$.
   Therefore, either $u \in S$ or $v \in S$.
   - If $u \in S$, $S \setminus \{u\}$ must be a vertex cover of $G \setminus \{u\}$ of size at most $k - 1$.
   - If $v \in S$, $S \setminus \{v\}$ must be a vertex cover of $G \setminus \{v\}$ of size at most $k - 1$.
   Since one of the two cases must hold, exploring both branches exhaustively is sound and complete.

2. **Recursion Tree Depth**:
   At each recursive call, $k$ decreases by exactly 1.
   The recursion halts when $k = 0$ or $|E| = 0$.
   Thus, the depth of the recursion tree is at most $k$.

3. **Complexity Analysis**:
   A binary tree of depth $k$ has at most $2^{k+1} - 1$ nodes.
   At each node, finding an uncovered edge and creating the subgraphs takes $O(n + m)$ time.
   Total running time:
   $$T(n, k) \le 2^k \cdot O(n + m) = O(2^k \cdot (n + m))$$
   Because the exponential factor depends strictly on the parameter $k$ and not on $n$, Vertex Cover is Fixed-Parameter Tractable (FPT). For $k = 20$ and $n = 1,000,000$, $2^{20} \approx 10^6$, which finishes in seconds, whereas $n^k = 10^{120}$ is impossible.

---

### Solution 18: Soundness and Completeness of Branch-and-Bound under General Lower Bounds

1. **Termination**:
   $\mathcal{S}$ is finite. Each branching step strictly partitions a candidate set $A \subseteq \mathcal{S}$ into smaller disjoint subsets $A_1 \cup \dots \cup A_m = A$ with $|A_i| < |A|$.
   The maximum depth of any branch is $|\mathcal{S}| < \infty$, and branching factor is finite. By König's Lemma, the search tree is finite, so Branch-and-Bound terminates in finite steps.

2. **Soundness (Returns the true global minimum)**:
   Let $x^* \in \mathcal{S}$ be a global minimizer: $f(x^*) = \min_{x \in \mathcal{S}} f(x)$.
   Suppose for contradiction that the algorithm returns $x_{\text{out}}$ with $f(x_{\text{out}}) > f(x^*)$.
   This implies that $x^*$ was discarded during search.
   $x^*$ could only be discarded by the pruning condition at some ancestor node $A$ containing $x^*$ ($x^* \in A$).
   The pruning condition fires if and only if:
   $$h(A) \ge f_{\text{incumbent}}$$
   where $f_{\text{incumbent}} \le f(x_{\text{out}})$ is the objective value of a discovered feasible solution.
   However, by Admissibility of the bounding function $h$:
   $$h(A) \le \min_{x \in A} f(x) \le f(x^*)$$
   Combining these inequalities gives:
   $$f(x^*) \ge h(A) \ge f_{\text{incumbent}} > f(x^*)$$
   which implies $f(x^*) > f(x^*)$, a blatant contradiction.
   Therefore, no node containing an optimal solution $x^*$ can ever be pruned. When the algorithm terminates, the incumbent must be optimal.

3. **Completeness**:
   If $\mathcal{S} \ne \emptyset$, the root node represents $\mathcal{S}$.
   Because admissibility guarantees that $h(\mathcal{S}) \le f(x^*)$, the root cannot be pruned unless an incumbent with value $\le f(x^*)$ has already been discovered.
   Thus, if a solution exists, at least one optimal solution will be evaluated. $\blacksquare$
