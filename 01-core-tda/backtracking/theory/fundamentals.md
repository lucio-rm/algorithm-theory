# Backtracking: Mathematical Foundations, State-Space Pruning, and Exact Search

**Module**: `01.03` — Backtracking  
**Stage**: [`01-core-tda`](../README.md)  
**Prerequisites**: [`00.1 Mathematical Foundations`](../../../00-prerequisites/mathematical-foundations/README.md), [`00.2 Core Data Structures`](../../../00-prerequisites/data-structures/README.md), [`00.3 Graph Foundations`](../../../00-prerequisites/graph-foundations/README.md)

---

## 1. Motivation

In combinatorial optimization and decision theory, we routinely encounter computational problems for which no polynomial-time divide-and-conquer, greedy, or dynamic programming algorithm is known to exist. When a problem is **NP-hard**, every known exact algorithm requires exponential time in the worst case. 

However, "exponential worst-case time" does not imply that an algorithm must foolishly examine every point in the universe of candidates. A naive generate-and-test brute-force search over $n$ binary variables blindly inspects all $2^n$ configurations. In contrast, **Backtracking** organizes the solution space into an **implicit State-Space Tree** and explores it systematically via depth-first search (DFS). At every node of the tree, the algorithm evaluates **pruning predicates** (bounding functions). The moment a partial configuration is proved unable to lead to a feasible or optimal solution, **the entire subtree rooted at that node is pruned immediately**.

Backtracking is thus the foundational technique for exact combinatorial search, Constraint Satisfaction Problems (CSPs), automated theorem proving, SAT/SMT solvers, and combinatorial game engines.

### 1.1 Historical Genesis and Foundational Breakthroughs

The systematic formalization of Backtracking and Branch-and-Bound transformed combinatorial search from ad-hoc trial-and-error into a rigorous branch of computer science:

- **1960 — Ailsa Land and Alison Doig (Branch-and-Bound)**: At the London School of Economics, Land and Doig published *"An Automatic Method of Solving Discrete Programming Problems"*, introducing the **Branch-and-Bound** paradigm. Faced with discrete optimization problems where variables were constrained to integers, they proved that continuous linear programming relaxations could provide admissible dual bounds to prune vast subtrees.
- **1965 — Solomon W. Golomb and Leonard D. Baumert (Backtrack Programming)**: In their seminal *Journal of the ACM* paper *"Backtrack Programming"*, Golomb and Baumert coined the term "backtracking" and formalized the recursive state-space tree traversal with pruning predicates. Their practical motivation was solving combinatorial placement problems, including pentomino tilings and non-attacking $N$-Queens, on early mainframes where blind enumeration was intractable.
- **1970 — Michael Held and Richard Karp (1-Tree Bound for Symmetric TSP)**: In *"The Traveling-Salesman Problem and Minimum Spanning Trees"*, Held and Karp developed the 1-tree relaxation and Lagrangian subgradient ascent, showing that branch-and-bound could solve large-scale NP-hard Traveling Salesperson instances to exact optimality.
- **1980 — Robert Haralick and Gordon Elliott (Forward Checking and the Fail-First Principle)**: In *"Increasing Tree Search Efficiency for Constraint Satisfaction Problems"*, they formulated **Forward Checking** and the **Minimum Remaining Values (MRV)** heuristic, proving mathematically that selecting variables with the fewest remaining legal values minimizes the branching factor at the top of the search tree.
- **1999 — João Marques-Silva and Karem Sakallah (Conflict-Driven Clause Learning — CDCL)**: Backtracking was revolutionized in automated theorem proving with the GRASP and Chaff solvers, introducing conflict analysis, non-chronological backjumping (skipping irrelevant decision levels), and clause learning.
- **2000 — Donald E. Knuth (Algorithm X and Dancing Links — DLX)**: In his paper *"Dancing Links"*, Knuth introduced an optimal 2D circular doubly linked list representation for Exact Cover, showing that covering and uncovering rows/columns in $O(1)$ pointer manipulations accelerates backtrack search for polyomino tiling and generalized Sudoku by orders of magnitude.

```mermaid
flowchart TD
    Root["Root: Empty Configuration ∅"] --> S1["Assign X₁ = v₁"]
    Root --> S2["Assign X₁ = v₂"]
    S1 --> S11["Assign X₂ = w₁ (Valid)"]
    S1 --> S12["Assign X₂ = w₂ (Violates Constraint)"]
    S12 -. Pruned Subtree .-> Dead["✂ PRUNE (Backtrack to X₁)"]
    S11 --> S111["Leaf: Complete Valid Solution!"]
    S2 --> S21["Bounding Function > BestKnown"]
    S21 -. Suboptimal Branch .-> PruneOpt["✂ PRUNE (Branch and Bound)"]
```

---

## 2. Mathematical Foundations: State-Space Trees & Pruning Predicates

### 2.1 The Implicit State-Space Tree

Let an instance of a combinatorial problem be specified by an $n$-tuple of decision variables:
$$X = (x_1, x_2, \dots, x_n), \quad x_i \in D_i$$
where $D_i$ is the finite domain of values available to variable $x_i$. The unrestricted configuration space is the Cartesian product:
$$\Omega = D_1 \times D_2 \times \dots \times D_n, \quad |\Omega| = \prod_{i=1}^n |D_i|$$

The **State-Space Tree** $\mathcal{T} = (\mathcal{V}, \mathcal{E})$ is an implicit rooted directed tree where:
1. The **Root** represents the empty partial assignment $P_0 = ()$.
2. A node at depth $k \in \{0, 1, \dots, n\}$ represents a partial assignment of the first $k$ variables:
   $$P_k = (x_1 = v_1, x_2 = v_2, \dots, x_k = v_k), \quad v_i \in D_i$$
3. A directed edge $(P_k, P_{k+1})$ corresponds to making the decision $x_{k+1} = v_{k+1}$ for some $v_{k+1} \in D_{k+1}$.
4. The **Leaves** at depth $n$ represent complete assignments $P_n \in \Omega$.

### 2.2 Feasibility and Optimality Bounding Functions

Let $\Phi(P)$ denote a predicate or bounding functional evaluated on a partial assignment $P_k$:

1. **Feasibility Pruning (Constraint Satisfaction)**:  
   Let $\mathcal{C}$ be the set of global constraints. We define a monotonic rejection predicate $\text{Violates}(P_k)$:
   $$\text{Violates}(P_k) \implies \forall P_n \in \Omega \text{ such that } P_k \sqsubseteq P_n, \; P_n \text{ violates } \mathcal{C}$$
   If $\text{Violates}(P_k) = \text{True}$, the entire subtree $\mathcal{T}(P_k)$ contains zero feasible solutions and can be pruned without loss of completeness.

2. **Optimality Pruning (Branch and Bound)**:  
   In an optimization problem minimizing $f(X)$, let $f^*$ be the value of the best complete feasible solution discovered so far (*incumbent*).  
   Let $h(P_k)$ be an **admissible lower bound** on the cost of any completion of $P_k$:
   $$h(P_k) \le \min_{P_n \in \Omega, P_k \sqsubseteq P_n} f(P_n)$$
   If $h(P_k) \ge f^*$, no completion of $P_k$ can strictly improve upon the incumbent. The subtree $\mathcal{T}(P_k)$ is pruned immediately.

---

## 3. Intuition Through a Small Example: 4-Queens

Place $N = 4$ non-attacking queens on a $4 \times 4$ chessboard. Two queens attack each other if they share a row, column, or diagonal.

Let $x_i \in \{0, 1, 2, 3\}$ denote the column of the queen placed in row $i \in \{0, 1, 2, 3\}$.
The naive brute-force space has $4^4 = 256$ candidates. Restricting to permutations (one queen per column) leaves $4! = 24$ candidates.

Watch how Backtracking navigates the state-space tree:
1. Row 0: Place $x_0 = 0$.
2. Row 1:
   - Try $x_1 = 0$: Conflict (same column $0$) $\to$ **Prune**.
   - Try $x_1 = 1$: Conflict (diagonal $|0-1| = |0-1|$) $\to$ **Prune**.
   - Try $x_1 = 2$: Valid! Partial state: $(0, 2)$.
3. Row 2:
   - Try $x_2 = 0$: Conflict with $x_0=0$ $\to$ **Prune**.
   - Try $x_2 = 1$: Conflict (diagonal with $x_1=2$: $|1-2| = |2-1|$) $\to$ **Prune**.
   - Try $x_2 = 2$: Conflict with $x_1=2$ $\to$ **Prune**.
   - Try $x_2 = 3$: Conflict (diagonal with $x_1=2$: $|3-2| = |2-1|$) $\to$ **Prune**.
   - **All branches for row 2 exhausted!**
4. **Backtrack to Row 1**:
   - Undo $x_1 = 2$.
   - Try $x_1 = 3$: Valid! Partial state: $(0, 3)$.
5. Row 2:
   - Try $x_2 = 0$: Conflict with $x_0 = 0$ $\to$ **Prune**.
   - Try $x_2 = 1$: Valid! Partial state: $(0, 3, 1)$.
6. Row 3:
   - Try $x_3 = 0, 1, 2, 3$: All conflict with earlier queens!
   - **Backtrack to Row 2**, then Row 1, then Row 0.
7. Row 0: Try $x_0 = 1$.
   - Row 1: $x_1 = 3$.
   - Row 2: $x_2 = 0$.
   - Row 3: $x_3 = 2$.  
   **Complete valid solution found: $(1, 3, 0, 2)$!**

Out of 256 possible board configurations, Backtracking visited fewer than 30 partial states.

---

## 4. Naive Approaches across Canonical Backtracking Domains

| Domain | Naive Exhaustive Search | Combinatorial Complexity | Backtracking Pruning Strategy |
| :--- | :--- | :--- | :--- |
| **$N$-Queens** | Test all placements of $N$ queens on $N^2$ squares | $\binom{N^2}{N} \approx \Theta(N^{2N})$ | Row-by-row placement, check column/diagonal constraints in $O(1)$ |
| **Subset Sum / Knapsack** | Generate all binary indicator vectors $x \in \{0, 1\}^n$ | $2^n$ | Sort descending; prune if prefix sum $> W$ or prefix sum + remaining sum $< W$ |
| **Hamiltonian Path / TSP** | Generate all $n!$ vertex permutations | $\Theta(n!)$ | Extend simple path; prune if edge missing, degree $> 2$, or MST lower bound $\ge \text{best}$ |
| **Graph $k$-Coloring** | Assign every vertex all $k$ colors | $k^n$ | Assign colors sequentially; prune immediately when adjacent vertices clash |
| **Sudoku / Exact Cover** | Fill 81 empty cells with digits $1 \dots 9$ | $9^{81} \approx 1.96 \times 10^{77}$ | Constraint propagation (MRV), Dancing Links (DLX) |

---

## 5. Why Naive Approaches Fail: Combinatorial Explosion

The universe of combinatorial candidates grows superexponentially:
- For $n = 30$, $2^{30} \approx 1.07 \times 10^9$ operations (borderline for 1 second in C++, impossible in Python).
- For $n = 40$, $2^{40} \approx 1.1 \times 10^{12}$ operations (hours of CPU time).
- For $n = 60$, $2^{60} \approx 1.15 \times 10^{18}$ operations (centuries).
- For permutations, $15! \approx 1.3 \times 10^{12}$, $20! \approx 2.43 \times 10^{18}$.

Blind brute-force evaluates every candidate at the very leaves (depth $n$). In contrast, if a pruning predicate detects a conflict at depth $k = 5$ in a binary tree of depth $n = 40$, pruning that single node obliterates $2^{40 - 5} = 2^{35} \approx 3.4 \times 10^{10}$ leaves from the search tree simultaneously!

---

## 6. Formal Problem Definitions

### 6.1 Constraint Satisfaction Problem (CSP)
A CSP is a triple $(X, D, C)$:
- $X = \{x_1, \dots, x_n\}$ is a set of variables.
- $D = \{D_1, \dots, D_n\}$ is a collection of domains.
- $C = \{c_1, \dots, c_m\}$ is a set of constraints, where each $c_j$ specifies allowed value combinations for a subset of variables $\text{scope}(c_j)$.
A solution is a complete assignment that satisfies every constraint $c_j \in C$.

### 6.2 Subset Sum and 0/1 Knapsack
Given items with weights $w_i > 0$ and values $v_i > 0$, and maximum capacity $W$:
$$\max \sum_{i=1}^n v_i x_i \quad \text{subject to} \quad \sum_{i=1}^n w_i x_i \le W, \quad x_i \in \{0, 1\}$$

### 6.3 Traveling Salesperson Problem (TSP)
Given a complete weighted graph $K_n = (V, E, w)$, find a simple cycle $C = (v_1, v_2, \dots, v_n, v_1)$ visiting every vertex exactly once with minimum total weight $\sum_{i=1}^n w(v_i, v_{i+1})$.

---

## 7. Algorithmic Models and Invariants

### 7.1 The Canonical Backtracking Template

Every recursive backtracking algorithm adheres to the three-phase **Choose-Explore-Unchoose** structural invariant:

```python
def backtrack(state, depth):
    if is_solution(state):
        process_solution(state)
        return

    for choice in get_candidate_choices(state, depth):
        if is_feasible(state, choice):
            apply_choice(state, choice)       # 1. CHOOSE
            backtrack(state, depth + 1)        # 2. EXPLORE
            undo_choice(state, choice)        # 3. UNCHOOSE (Restore Invariant)
```

### 7.2 Variable and Value Ordering Heuristics
When exploring a CSP, the order in which variables and values are examined does not alter correctness, but can reduce runtimes by orders of magnitude:
1. **Minimum Remaining Values (MRV / "Fail-First")**: Choose the variable with the fewest legal values remaining in its domain. If a branch is doomed to fail, fail as early as possible.
2. **Degree Heuristic**: Tie-breaker for MRV: choose the variable involved in the largest number of constraints with other unassigned variables.
3. **Least Constrained Value (LCV)**: Given a variable, try the value that rules out the fewest choices for neighboring variables in the constraint graph.

---

## 8. Algorithm Construction across Five Pillars

### 8.1 Pillar 1: $N$-Queens with Bitmask Representation ($O(1)$ Operations)
Instead of scanning arrays to check column and diagonal safety, maintain three bitmasks representing blocked columns, left diagonals (`row - col`), and right diagonals (`row + col`).
At row $r$, safe positions are given by bitwise operations:
$$\text{safe\_cols} = \sim (\text{cols} \mid \text{diag1} \mid \text{diag2}) \ \& \ ((1 \ll N) - 1)$$
Each queen placement and removal is a single bitwise shift and XOR/OR operation in $O(1)$ time.

### 8.2 Pillar 2: Subset Sum with Dual Bound Pruning
Given sorted positive numbers $w_1 \ge w_2 \ge \dots \ge w_n$ and target $T$:
At step $k$ with current sum $S$:
1. **Feasibility Pruning (Overcapacity)**: If $S + w_k > T$, discard the branch $x_k = 1$.
2. **Optimality Pruning (Insufficiency)**: If $S + \sum_{i=k}^n w_i < T$, even taking *all* remaining numbers cannot reach $T$. Prune the entire node.

### 8.3 Pillar 3: 0/1 Knapsack via Branch-and-Bound (Continuous LP Relaxation)
Sort items by value-to-weight density $\frac{v_1}{w_1} \ge \frac{v_2}{w_2} \ge \dots \ge \frac{v_n}{w_n}$.
At state $(k, W_{\text{rem}}, V_{\text{curr}})$:
Compute the **upper bound** by solving the **Continuous (Fractional) Knapsack relaxation** on the remaining items $k \dots n$:
$$U = V_{\text{curr}} + \text{FractionalKnapsack}(\text{items}[k \dots n], W_{\text{rem}})$$
If $U \le V_{\text{best}}$, prune the node immediately. Because the fractional relaxation is an upper bound on the integer optimum ($V_{\text{opt}} \le U$), this pruning never discards an optimal solution.

### 8.4 Pillar 4: Traveling Salesperson Problem (TSP) with 1-Tree Lower Bounds
In Branch-and-Bound for symmetric TSP:
A valid tour is a 2-regular connected subgraph. For any vertex $v$, if we remove $v$ from a tour, the remaining path is a spanning tree on $V \setminus \{v\}$.
Thus, for any node in the search tree, the **Held-Karp 1-Tree bound** (MST on $V \setminus \{v\}$ plus the two lightest edges incident to $v$) provides an admissible lower bound $L \le \text{OPT}$. If $L \ge \text{cost}_{\text{best}}$, prune.

### 8.5 Pillar 5: Exact Cover & Knuth's Algorithm X (Dancing Links)
An Exact Cover problem asks for a sub-collection of rows in a binary matrix such that each column contains exactly one $1$.
Knuth's **Algorithm X** selects a column with the minimum number of 1s (MRV), chooses a row covering that column, removes that row and all conflicting columns/rows, and recurses. **Dancing Links (DLX)** implements this using 2D circular doubly linked lists, where removing and restoring an entire row/column takes $O(1)$ pointer manipulations:
```c
// Covering column c:
c->right->left = c->left;
c->left->right = c->right;
// Uncovering (restoring):
c->right->left = c;
c->left->right = c;
```

---

## 9. Reference Python Implementation

See [`python/backtracking.py`](../python/backtracking.py) for the complete runnable suite featuring:
- Bitmask $N$-Queens solver and counter.
- Branch-and-Bound 0/1 Knapsack with Fractional Relaxation bounding.
- Sudoku Solver with MRV and constraint propagation.
- Graph $k$-Coloring with adjacency pruning.
- Hamiltonian Cycle / TSP with nearest-neighbor bounding.

---

## 10. Rigorous Correctness and Structural Proofs

### 10.1 Proof of Completeness and Termination of Recursive Backtracking

**Theorem 10.1**: Let $\Omega$ be a finite configuration space of depth $n$ with finite domains $|D_i| \le d$. If the bounding predicate $\text{Violates}(P_k)$ satisfies the monotonicity property:
$$\text{Violates}(P_k) \implies \forall P_m \text{ with } P_k \sqsubseteq P_m, \; \text{Violates}(P_m)$$
then the Backtracking algorithm terminates in finite time and visits every feasible solution $X^* \in \Omega$.

**Proof**:
1. *Termination*: The state-space tree $\mathcal{T}$ has maximum depth $n < \infty$ and maximum branching factor $d < \infty$. By König's Infinity Lemma, $\mathcal{T}$ contains a finite number of nodes:
   $$|\mathcal{V}(\mathcal{T})| \le \sum_{k=0}^n d^k = \frac{d^{n+1} - 1}{d - 1} < \infty$$
   Since DFS visits each node at most twice (entry and exit) and never revisits an ancestor without fresh choices, execution terminates in at most $2 |\mathcal{V}(\mathcal{T})|$ steps.
2. *Completeness*: Let $X^* = (v_1, \dots, v_n)$ be any valid solution satisfying all constraints $\mathcal{C}$.
   Suppose for contradiction that $X^*$ is not discovered. Then some prefix $P_k^* = (v_1, \dots, v_k)$ ($k \le n$) must have been pruned by the bounding predicate.
   This implies $\text{Violates}(P_k^*) = \text{True}$.
   By the monotonicity property of the predicate, every completion of $P_k^*$, including $X^*$, must violate $\mathcal{C}$.
   This contradicts that $X^*$ is a valid solution.
   Hence no valid solution can ever be pruned. $\blacksquare$

### 10.2 Admissibility of Continuous Relaxation in Branch and Bound

**Theorem 10.2**: In Branch-and-Bound maximization, pruning a node when its relaxed upper bound $U(P) \le V_{\text{best}}$ preserves global optimality.

**Proof**:
Let $\mathcal{F}(P)$ be the set of integer feasible completions of partial assignment $P$.
Let $\mathcal{F}_{\text{cont}}(P)$ be the continuous relaxation of the subproblem.
Clearly $\mathcal{F}(P) \subseteq \mathcal{F}_{\text{cont}}(P)$.
Therefore:
$$V^*(P) = \max_{x \in \mathcal{F}(P)} f(x) \le \max_{x \in \mathcal{F}_{\text{cont}}(P)} f(x) = U(P)$$
If $U(P) \le V_{\text{best}}$, then $V^*(P) \le U(P) \le V_{\text{best}}$.
No integer completion of $P$ can achieve a value strictly greater than the already discovered feasible solution $V_{\text{best}}$.
Thus pruning $P$ cannot eliminate any strictly superior solution. $\blacksquare$

---

## 11. Complexity Analysis Summary

| Algorithm / Problem | Unpruned Search Space | Pruning Mechanism | Worst-Case Time | Typical Practical Time | Space Complexity |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **$N$-Queens** | $N^N$ | Row-by-row + Bitmask diagonals | $O(N!)$ | Sub-millisecond for $N \le 16$ | $O(N)$ stack space |
| **Subset Sum** | $2^n$ | Overcapacity + suffix sum bound | $O(2^n)$ | Milliseconds for $n \le 40$ | $O(n)$ |
| **0/1 Knapsack B&B** | $2^n$ | Fractional Knapsack upper bound | $O(2^n)$ | Fast for lightly correlated instances | $O(n)$ |
| **Sudoku (9x9)** | $9^{81} \approx 2 \times 10^{77}$ | MRV + constraint propagation | $O(9^{81})$ | $< 5$ ms for all standard 17-hint puzzles | $O(1)$ board stack |
| **TSP Branch & Bound** | $(n-1)! / 2$ | MST / 1-Tree lower bound | $O(n!)$ | Solves $n \le 30$ exactly | $O(n^2)$ |
| **Exact Cover (DLX)** | Exponential | Knuth Algorithm X + MRV | Exponential | Extremely rapid for matrix covers | $O(\text{elements})$ |

---

## 12. Limitations, Counterexamples, and Classic Traps

### 12.1 The Mutable State Leakage Trap
In languages with mutable collections (like Python lists or sets), modifying the state during step 1 (`CHOOSE`) without properly undoing it during step 3 (`UNCHOOSE`) corrupts sister branches:
```python
# BUGGY IMPLEMENTATION:
def bad_backtrack(path):
    if len(path) == n:
        solutions.append(path)  # Appends reference! Will mutate later!
        return
    for v in neighbors:
        path.append(v)
        bad_backtrack(path)
        # MISSING: path.pop()  <-- STATE LEAK!
```
*Correction*: Always pair every mutation with an explicit inverse (`append`/`pop`, `add`/`remove`), and deepcopy complete solutions when saving them.

### 12.2 Inadmissible Bounding Functions (The False Pruning Trap)
If an upper bounding function $U(P)$ under-estimates the true potential of a branch ($U(P) < V^*(P)$), the algorithm may prune a subtree containing the unique global optimum. The incumbent will be strictly suboptimal, breaking exact correctness.

### 12.3 Symmetry Redundancy Trap
In $N$-Queens, placing a queen at $(0, 0)$ is geometrically isomorphic to placing it at $(0, N-1)$, $(N-1, 0)$, or $(N-1, N-1)$ under 90-degree rotations and reflections. Failing to break symmetries causes the search to explore up to 8 identical subtrees.
*Fix*: Restrict the first variable $x_0$ to $0 \dots \lfloor N/2 \rfloor$.

---

## 13. Alternative Approaches and Trade-Offs

- **Backtracking vs. Dynamic Programming**: Dynamic Programming requires **overlapping subproblems** where intermediate states merge into a polynomial-sized DAG. Backtracking applies when states are tree-like and do not easily recombine, or when memory constraints prohibit storing large DP tables.
- **Backtracking vs. SAT/SMT Solvers (CDCL)**: Modern Conflict-Driven Clause Learning (CDCL) enhances pure backtracking with **clause learning** (deducing why a failure occurred and adding a new constraint) and **non-chronological backtracking (backjumping)**, which skips irrelevant decision levels.
- **Backtracking vs. Local Search**: Local search (Simulated Annealing, Tabu Search) scales to enormous instances ($n = 10,000+$) but provides no guarantee of optimality or proof of unsatisfiability. Backtracking provides an exact, certified answer.

---

## 14. Connections with Other Paradigms and Stages

- **Stage `01.07` (Reductions and Complexity)**: Backtracking is the canonical algorithm used to solve NP-complete decision problems (3-SAT, Clique, Vertex Cover).
- **Stage `01.08` (Approximation Algorithms)**: When Branch-and-Bound hits a wall at time limits, its current incumbent and lower bounds yield a certified approximation guarantee: $\frac{\text{incumbent}}{\text{lower\_bound}}$.
- **Stage `02.04` (Parameterized Complexity)**: Search tree depth can often be bounded by a parameter $k$ rather than input size $n$, yielding Fixed-Parameter Tractable (FPT) runtimes like $O(2^k \cdot \text{poly}(n))$.

---

## 15. Self-Assessment Checkpoints

1. What is the fundamental difference between Feasibility Pruning and Optimality Pruning?
2. Why is the state-space tree of Backtracking implicit rather than explicitly constructed in memory?
3. How does the MRV (Minimum Remaining Values) heuristic minimize the total number of explored nodes in a CSP?
4. What happens if a Branch-and-Bound bounding function is inadmissible?
5. Prove why bitwise operations allow checking diagonal conflicts in $N$-Queens in $O(1)$ time.
