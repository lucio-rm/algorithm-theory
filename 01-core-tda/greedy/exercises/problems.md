# Greedy Algorithms — Exercise Set (`problems.md`)

**Module**: `01.02` — Greedy Algorithms  
**Scale**: Internal 6-tier pedagogical scale (`Level 0` through `Level 5`).  
**Instructions**: Attempt each problem in your physical notebook before expanding any `<details>` hint or consulting [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces

### Exercise 1: Manual Trace of Interval Scheduling and Partitioning
- **Difficulty**: `Level 0`
- **Learning Objectives**: Execute Earliest Finish Time (EFT) and Earliest Start Time (EST) track allocation by hand, verifying the greedy invariants step-by-step.
- **Prerequisites**: [`theory/fundamentals.md` §3, §8.1, §8.2](../theory/fundamentals.md)
- **Statement**:
  Consider the set of 8 intervals given by $\mathcal{I} = \{I_1, \dots, I_8\}$:
  $$I_1 = [1, 4], \quad I_2 = [3, 5], \quad I_3 = [0, 6], \quad I_4 = [5, 7], \quad I_5 = [3, 8], \quad I_6 = [5, 9], \quad I_7 = [6, 10], \quad I_8 = [8, 11]$$
  1. Apply the Earliest Finish Time (EFT) greedy algorithm to select a maximum-cardinality mutually compatible subset. Show the sorted order, every acceptance/rejection decision, and the final set.
  2. Apply the Interval Partitioning algorithm (sorting by start time, allocating to the earliest-free track via min-heap). Show the track assigned to each interval and verify that the number of tracks used equals the maximum depth (concurrency) $d$ of $\mathcal{I}$.

<details>
<summary><strong>Hint 1</strong></summary>
For EFT, sort intervals by finish time $f_i$: $I_1(4), I_2(5), I_3(6), I_4(7), I_5(8), I_6(9), I_7(10), I_8(11)$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
For partitioning, sweep by start time. When an interval starts at $s_i$, if the minimum finish time in the heap $\le s_i$, pop that track and update it; otherwise increment track count.
</details>

---

### Exercise 2: Huffman Tree Construction and Average Codeword Length
- **Difficulty**: `Level 0`
- **Learning Objectives**: Construct a Huffman coding tree from symbol frequencies, generate prefix-free binary codes, and compute the entropy lower bound and expected length.
- **Prerequisites**: [`theory/fundamentals.md` §8.5](../theory/fundamentals.md)
- **Statement**:
  An alphabet $\Sigma = \{A, B, C, D, E, F\}$ has the following letter frequencies:
  $$f(A) = 0.32, \quad f(B) = 0.25, \quad f(C) = 0.18, \quad f(D) = 0.12, \quad f(E) = 0.08, \quad f(F) = 0.05$$
  1. Trace Huffman's greedy algorithm step-by-step by showing the priority queue contents and the two nodes merged at each iteration.
  2. Assign binary codewords ($0$ for left child, $1$ for right child) to each character.
  3. Compute the expected codeword length $L(T) = \sum_{c \in \Sigma} f(c) \cdot \text{depth}(c)$ and compare it against the fixed-length 3-bit encoding and Shannon entropy $H = -\sum f(c) \log_2 f(c)$.

<details>
<summary><strong>Hint 1</strong></summary>
The two lowest frequencies initially are $F (0.05)$ and $E (0.08)$. Merge them into a composite node of weight $0.13$.
</details>

---

### Exercise 3: Minimizing Maximum Lateness Step-by-Step Trace
- **Difficulty**: `Level 0`
- **Learning Objectives**: Trace Jackson's Earliest Deadline First (EDF) rule, verify contiguous schedule without idle time, and compute completion times and lateness.
- **Prerequisites**: [`theory/fundamentals.md` §8.3](../theory/fundamentals.md)
- **Statement**:
  A single processor must schedule 5 jobs with processing times $p_i$ and deadlines $d_i$:
  - Job 1: $p_1 = 2, d_1 = 5$
  - Job 2: $p_2 = 4, d_2 = 7$
  - Job 3: $p_3 = 1, d_3 = 4$
  - Job 4: $p_4 = 3, d_4 = 11$
  - Job 5: $p_5 = 5, d_5 = 9$
  1. Schedule the jobs according to Earliest Deadline First (EDF).
  2. For each job in the schedule, determine start time $s_i$, completion time $C_i$, and lateness $L_i = \max(0, C_i - d_i)$.
  3. What is the maximum lateness $L_{\max} = \max_i L_i$?

<details>
<summary><strong>Hint 1</strong></summary>
Sort jobs in ascending order of deadlines: $d_3 = 4, d_1 = 5, d_2 = 7, d_5 = 9, d_4 = 11$.
</details>

---

## Level 1 — Classical Exchange Arguments & Structural Lower Bounds

### Exercise 4: Highway Cellular Tower Placement (Greedy Stays Ahead)
- **Difficulty**: `Level 1`
- **Learning Objectives**: Formulate and prove the "Greedy Stays Ahead" structural induction argument on a 1D covering problem.
- **Prerequisites**: [`theory/fundamentals.md` §2, §10.1](../theory/fundamentals.md)
- **Statement**:
  A set of $n$ houses are located along a straight highway at real-valued positions $x_1 < x_2 < \dots < x_n$. Cellular base stations with transmission radius $R$ can be placed anywhere along the highway; a station placed at position $z$ covers all houses $x_i \in [z - R, z + R]$.
  Design an $O(n)$ greedy algorithm to cover all houses with the minimum number of base stations. Prove its optimality using the **Greedy Stays Ahead** technique.

<details>
<summary><strong>Hint 1</strong></summary>
To cover the leftmost uncovered house $x_i$, what is the furthest right a station can be placed without leaving $x_i$ uncovered?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Place the station at $z = x_i + R$. For induction, prove that after placing $k$ stations, the greedy prefix covers a highway interval extending at least as far right as any valid set of $k$ stations.
</details>

---

### Exercise 5: Proof of the Interval Partitioning Depth Certificate
- **Difficulty**: `Level 1`
- **Learning Objectives**: Prove optimality by demonstrating that the greedy solution achieves a structural lower bound (depth $d$).
- **Prerequisites**: [`theory/fundamentals.md` §8.2, §10.2](../theory/fundamentals.md)
- **Statement**:
  Let $\mathcal{I}$ be a collection of intervals. The *depth* $d$ of $\mathcal{I}$ is the maximum number of mutually overlapping intervals at any point in time $t \in \mathbb{R}$.
  1. Prove that any valid interval partitioning requires at least $d$ tracks.
  2. Prove that the greedy algorithm sorting by start times never allocates more than $d$ tracks.
  3. Conclude that the algorithm is strictly optimal.

<details>
<summary><strong>Hint 1</strong></summary>
If $d$ intervals all overlap at time $t^*$, can any two of them share the same track?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Suppose greedy tries to allocate track $d + 1$ to interval $I$. What does that imply about the number of intervals active immediately before $s(I)$?
</details>

---

### Exercise 6: Minimizing Total Completion Time (Smith's Rule)
- **Difficulty**: `Level 1`
- **Learning Objectives**: Use an adjacent-job exchange argument to prove optimality of Shortest Processing Time (SPT).
- **Prerequisites**: [`theory/fundamentals.md` §2, §10.3](../theory/fundamentals.md)
- **Statement**:
  A single machine must process $n$ jobs without preemption. Job $i$ requires processing time $p_i > 0$. If job $i$ finishes at time $C_i$, we wish to minimize the total completion time $\sum_{i=1}^n C_i$ (or equivalently the average waiting time).
  1. Propose a greedy rule to order the jobs.
  2. Prove that your greedy rule is optimal using an exchange argument on adjacent inversions.
  3. Generalize to the case where each job has a positive weight $w_i > 0$ and we wish to minimize $\sum_{i=1}^n w_i C_i$ (Smith's rule).

<details>
<summary><strong>Hint 1</strong></summary>
Consider two adjacent jobs $i$ followed by $j$. Their completion times affect only themselves and subsequent jobs. How does swapping them change $C_i + C_j$?
</details>

---

## Level 2 — FIUBA TDA Canonical Problems & Counterexample Refutations

### Exercise 7: Refuting Greedy Heuristics for 0/1 Knapsack
- **Difficulty**: `Level 2`
- **Learning Objectives**: Construct minimal, unambiguous counterexamples refuting natural greedy heuristics for NP-hard problems.
- **Prerequisites**: [`theory/fundamentals.md` §5, §12.1](../theory/fundamentals.md)
- **Statement**:
  In the 0/1 Knapsack Problem, we are given $n$ items with values $v_i > 0$ and weights $w_i > 0$, and knapsack capacity $W > 0$. Each item must be chosen entirely or left ($x_i \in \{0, 1\}$).
  Construct a minimal concrete numerical counterexample showing that **each** of the following three greedy heuristics can produce a suboptimal solution:
  1. **Maximum Value First**: Sort items by $v_i$ descending.
  2. **Minimum Weight First**: Sort items by $w_i$ ascending.
  3. **Maximum Value Density First**: Sort items by $v_i / w_i$ descending.

<details>
<summary><strong>Hint 1</strong></summary>
For value density, imagine capacity $W = 100$. Item 1 has weight 1 and value 2 (density 2). Items 2 and 3 each have weight 50 and value 90 (density 1.8).
</details>

---

### Exercise 8: Canonical vs. Non-Canonical Monetary Coin Systems
- **Difficulty**: `Level 2`
- **Learning Objectives**: Demonstrate when greedy coin change fails and prove the canonical change-making condition.
- **Prerequisites**: [`theory/fundamentals.md` §12.2](../theory/fundamentals.md)
- **Statement**:
  In the Coin Change Problem, given coin denominations $c_1 > c_2 > \dots > c_k = 1$ and target amount $V$, we seek to minimize the number of coins summing to $V$.
  1. The greedy algorithm repeatedly takes the largest coin $c_i \le V$. Show that for denominations $\{1, 3, 4\}$, greedy fails on $V = 6$.
  2. Show that for denominations $\{1, 4, 5\}$, greedy fails on $V = 8$.
  3. Prove that for the standard European/US currency system $\{1, 5, 10, 25\}$ or any system where $c_i$ is an integer multiple of $c_{i+1}$ (super-increasing), the greedy algorithm is always optimal.

<details>
<summary><strong>Hint 1</strong></summary>
For $\{1, 3, 4\}$ and $V = 6$: greedy chooses $4$, leaving $2$, which requires two $1$s (total 3 coins: $4+1+1$). But $3+3=6$ uses 2 coins.
</details>

---

### Exercise 9: Gas Station / Vehicle Refueling on a Highway
- **Difficulty**: `Level 2`
- **Learning Objectives**: Formulate an exchange argument on a vehicle route with capacity limits.
- **Prerequisites**: [`theory/fundamentals.md` §2, §8.1](../theory/fundamentals.md)
- **Statement**:
  A car travels from point $0$ to point $D$ on a highway. A full tank allows travel for at most $M$ kilometers. There are $n$ gas stations along the highway at distances $0 < d_1 < d_2 < \dots < d_n < D$. The distance between any two consecutive gas stations (and between $0$ and $d_1$, and between $d_n$ and $D$) is at most $M$.
  1. Describe a greedy algorithm that minimizes the number of refueling stops.
  2. Prove its optimality using a "Greedy Stays Ahead" or Exchange argument.
  3. What is the time complexity if station distances are already sorted?

<details>
<summary><strong>Hint 1</strong></summary>
Drive as far as possible: stop at the furthest reachable gas station from your current position without running out of gas.
</details>

---

## Level 3 — Graph and Tree Greedy Algorithms

### Exercise 10: Minimum Bottleneck Spanning Tree (MBST) vs MST
- **Difficulty**: `Level 3`
- **Learning Objectives**: Relate structural properties of trees, proving that any MST is an MBST, while the converse is false.
- **Prerequisites**: [`theory/fundamentals.md` §8.6, §10.5](../theory/fundamentals.md)
- **Statement**:
  Let $G = (V, E, w)$ be a connected, undirected graph with real edge weights. A Spanning Tree $T$ is a *Minimum Bottleneck Spanning Tree (MBST)* if its maximum edge weight $\max_{e \in T} w(e)$ is minimized over all spanning trees of $G$.
  1. Prove that every Minimum Spanning Tree (MST) of $G$ is also a Minimum Bottleneck Spanning Tree (MBST).
  2. Provide a concrete counterexample showing that an MBST is **not** necessarily an MST.
  3. Does Kruskal's algorithm find an MBST? Justify.

<details>
<summary><strong>Hint 1</strong></summary>
Suppose $T$ is an MST and $e^* \in T$ is its heaviest edge. Deleting $e^*$ splits $T$ into two components $S$ and $V \setminus S$. Apply the Cut Property.
</details>

---

### Exercise 11: Maximum Weight Acyclic Subgraph (Feedback Edge Set Duality)
- **Difficulty**: `Level 3`
- **Learning Objectives**: Apply greedy matroid duality to compute maximum weight forests and minimum feedback edge sets.
- **Prerequisites**: [`theory/fundamentals.md` §7, §8.6](../theory/fundamentals.md)
- **Statement**:
  Let $G = (V, E, w)$ be an undirected connected graph with positive edge weights $w(e) > 0$.
  1. Formulate a greedy algorithm to find a spanning forest that *maximizes* the total edge weight $\sum_{e \in F} w(e)$.
  2. Prove that sorting edges in descending order of weights and adding edge $e$ if and only if it does not form a cycle produces an optimal Maximum Weight Spanning Forest.
  3. Relate this problem to finding a *Minimum Weight Feedback Edge Set* (a minimum-weight set of edges whose removal makes $G$ acyclic).

<details>
<summary><strong>Hint 1</strong></summary>
The graphic matroid $\mathcal{M} = (E, \mathcal{I})$ is a matroid. Edmonds' theorem guarantees that the greedy algorithm maximizes linear weight functions on any matroid.
</details>

---

### Exercise 12: Minimum Dominating Set and Vertex Cover on Trees
- **Difficulty**: `Level 3`
- **Learning Objectives**: Design and prove a linear-time greedy bottom-up algorithm on trees for an NP-hard problem on general graphs.
- **Prerequisites**: [`theory/fundamentals.md` §8, §10](../theory/fundamentals.md)
- **Statement**:
  While Minimum Vertex Cover is NP-hard on general graphs, it can be solved in $O(n)$ time on trees.
  1. Design a greedy bottom-up algorithm: root the tree arbitrarily, traverse nodes in post-order (bottom-up), and whenever a leaf $v$ has an incident edge to its parent $p(v)$ not yet covered, decide whether to include $v$ or $p(v)$.
  2. Prove by an exchange argument that choosing $p(v)$ is always at least as good as choosing $v$.
  3. Extend this argument to Minimum Dominating Set on trees: if a node $u$ is not yet dominated, prove why picking its parent $p(u)$ is optimal.

<details>
<summary><strong>Hint 1</strong></summary>
A leaf covers only 1 edge (the edge to its parent). The parent covers that edge plus the edge to the grandparent and edges to all other siblings.
</details>

---

## Level 4 — Advanced Caching, Matroids & Scheduling Variants

### Exercise 13: Optimality of Belady's Farthest-in-Future Offline Caching
- **Difficulty**: `Level 4`
- **Learning Objectives**: Formalize the invariant exchange proof for Belady's MIN caching algorithm.
- **Prerequisites**: [`theory/fundamentals.md` §8.4, §10.3](../theory/fundamentals.md)
- **Statement**:
  Given a cache of capacity $k$ and a request sequence $d_1, d_2, \dots, d_m$, the algorithm *Farthest-in-Future* (FF) evicts the item in the cache that will not be requested for the longest time into the future.
  1. Define a *reduced schedule* and explain why any schedule can be transformed into a reduced schedule without increasing cache misses.
  2. Prove by induction on the step number $i$ that there exists an optimal schedule $\mathcal{S}^*$ that makes the exact same caching decisions as FF for the first $i$ requests.
  3. Conclude that FF is strictly optimal.

<details>
<summary><strong>Hint 1</strong></summary>
Suppose optimal schedule $\mathcal{S}$ agrees with FF up to step $i-1$, but at step $i$, on a miss, FF evicts $e$ (farthest in future) while $\mathcal{S}$ evicts $f \ne e$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Construct $\mathcal{S}'$ that evicts $e$ instead of $f$. Since $e$'s next access occurs after $f$'s next access, $\mathcal{S}'$ can maintain the invariant that its cache differs from $\mathcal{S}$ by at most $\{e, f\}$ until either $e$ or $f$ is requested.
</details>

---

### Exercise 14: Unit-Length Job Scheduling with Deadlines and Penalties
- **Difficulty**: `Level 4`
- **Learning Objectives**: Formulate unit-job scheduling with deadlines as a Matroid and prove the $O(n \log n)$ greedy algorithm via disjoint sets.
- **Prerequisites**: [`theory/fundamentals.md` §7](../theory/fundamentals.md)
- **Statement**:
  Given $n$ unit-length jobs, where each job $i$ has deadline $d_i \in \{1, \dots, n\}$ and penalty $w_i > 0$ incurred if the job completes after $d_i$. We wish to find a schedule that minimizes total penalty (or equivalently maximizes total profit of on-time jobs).
  1. Define the system $(S, \mathcal{I})$ where $S = \{1, \dots, n\}$ is the set of jobs and $A \in \mathcal{I}$ iff all jobs in $A$ can be scheduled on-time. Prove that $(S, \mathcal{I})$ satisfies the Matroid axioms (Hereditary and Augmentation).
  2. Describe the greedy algorithm: sort jobs by profit $w_i$ descending, and schedule each job into the latest available time slot $t \le d_i$.
  3. Show how to implement slot lookup and reservation in $O(n \alpha(n))$ time using Disjoint Set Union (Union-Find).

<details>
<summary><strong>Hint 1</strong></summary>
A set $A$ is independent iff for all $t \in \{1, \dots, n\}$, $|\{j \in A \mid d_j \le t\}| \le t$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Maintain sets of empty slots: when slot $t$ is used, union $t$ with $t-1$.
</details>

---

### Exercise 15: Huffman Coding Structural Bounds & Fibonacci Trees
- **Difficulty**: `Level 4`
- **Learning Objectives**: Analyze structural properties of Huffman trees under extreme frequency distributions.
- **Prerequisites**: [`theory/fundamentals.md` §8.5, §10.4](../theory/fundamentals.md)
- **Statement**:
  1. Prove that if symbol frequencies are strictly decreasing Fibonacci numbers $f_i = F_i$ for $i = 1, \dots, n$ (where $F_1 = 1, F_2 = 1, F_3 = 2, F_4 = 3, \dots$), the resulting Huffman tree is completely degenerate (a vine of depth $n-1$).
  2. Prove that if all $n$ symbol frequencies are powers of 2 (i.e. $f_i = 2^{-k_i}$ such that $\sum f_i = 1$), the expected length of the Huffman code matches the Shannon entropy exactly: $L(T) = H(\Sigma)$.

<details>
<summary><strong>Hint 1</strong></summary>
Recall the Fibonacci identity $\sum_{j=1}^k F_j = F_{k+2} - 1 < F_{k+2}$. What is the sum of the two smallest remaining elements at each step?
</details>

---

## Level 5 — Research-Grade Combinatorial Optimization & Submodular Bounds

### Exercise 16: Greedy Set Cover and the Harmonic Number Approximation Ratio
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove the tight $H_n = \ln n + 1$ approximation bound for greedy Set Cover and construct the worst-case instance.
- **Prerequisites**: [`theory/fundamentals.md` §5, §14](../theory/fundamentals.md)
- **Statement**:
  In the Set Cover Problem, universe $U = \{1, \dots, n\}$ is covered by a collection of sets $\mathcal{S} = \{S_1, \dots, S_m\}$. The greedy algorithm iteratively chooses the set that covers the maximum number of currently uncovered elements until all elements are covered.
  1. Let $k^*$ be the size of the optimal set cover $\mathcal{C}^*$. Prove that at each step, if $r$ elements remain uncovered, there exists a set covering at least $r / k^*$ of them.
  2. Prove that the greedy algorithm selects at most $k^* \cdot (\ln n + 1) = k^* \cdot H_n$ sets.
  3. Construct a family of instances where the greedy algorithm selects $\Theta(\log n)$ sets while the optimum is $2$.

<details>
<summary><strong>Hint 1</strong></summary>
The optimal cover $\mathcal{C}^*$ uses $k^*$ sets to cover the remaining $r$ elements. By the Pigeonhole Principle, at least one set in $\mathcal{C}^*$ must cover at least $r / k^*$ elements.
</details>

---

### Exercise 17: Proof of Edmonds' Matroid Greedy Theorem
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove the foundational theorem connecting Matroids and greedy optimality (Rado–Edmonds–Jolley Theorem).
- **Prerequisites**: [`theory/fundamentals.md` §7](../theory/fundamentals.md)
- **Statement**:
  Let $M = (E, \mathcal{I})$ be an independence system, and let $w: E \to \mathbb{R}^+$ be any non-negative weight function.
  The greedy algorithm sorts elements $e_1, \dots, e_m$ such that $w(e_1) \ge \dots \ge w(e_m)$, starts with $X = \emptyset$, and iteratively adds $e_i$ to $X$ if $X \cup \{e_i\} \in \mathcal{I}$.
  1. State the three Matroid axioms (Non-empty, Hereditary, Independent Set Exchange).
  2. Prove that if $M$ is a matroid, the greedy algorithm produces a maximum-weight independent set for *every* weight function $w$.
  3. Prove the converse: if the greedy algorithm produces an optimal independent set for *every* non-negative weight function $w$, then $M$ must be a matroid.

<details>
<summary><strong>Hint 1</strong></summary>
For (2), write the weight $w(A) = \sum_{e \in A} w(e)$ as a telescoping sum $\sum_{i=1}^m (w(e_i) - w(e_{i+1})) |A \cap E_i|$ where $E_i = \{e_1, \dots, e_i\}$.
</details>

---

### Exercise 18: Competitive Ratio Lower Bound for Online Interval Scheduling
- **Difficulty**: `Level 5`
- **Learning Objectives**: Formulate an adversary argument proving competitive ratio lower bounds for online greedy decisions.
- **Prerequisites**: [`theory/fundamentals.md` §14](../theory/fundamentals.md)
- **Statement**:
  In *Online Interval Scheduling*, intervals arrive one by one ordered by their start times. Upon the arrival of an interval $I$, the algorithm must immediately decide whether to accept or reject $I$. Overlapping accepted intervals are not allowed.
  1. Show that for any deterministic online algorithm without preemption, an adaptive adversary can force a competitive ratio of $\infty$ (or arbitrarily large).
  2. Now allow *preemption*: an accepted interval can be aborted later (yielding zero value) to accept a newly arrived interval. Show that even with preemption, no deterministic online algorithm can achieve a competitive ratio better than $4$ on weighted intervals.

<details>
<summary><strong>Hint 1</strong></summary>
For (1), adversary presents $[0, 100]$. If algorithm rejects, adversary sends nothing more. If algorithm accepts, adversary sends 1,000 short disjoint intervals inside $[0, 100]$.
</details>
