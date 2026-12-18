# Greedy Algorithms — Exercise Set (`problems.md`)

**Module**: `01.02` — Greedy Algorithms  
**Scale**: Exact 15-problem pedagogical distribution (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem in your physical notebook before expanding any `<details>` hint or consulting [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (Exactly 1)

### Exercise 1: Manual Trace of Interval Scheduling, Partitioning, and Huffman Tree
- **Difficulty**: `Level 0`
- **Learning Objectives**: Execute Earliest Finish Time (EFT), Earliest Start Time (EST) track allocation, and bottom-up Huffman merges step-by-step.
- **Prerequisites**: [`theory/fundamentals.md` §3, §8.1, §8.2, §8.5](../theory/fundamentals.md)
- **Statement**:
  1. Consider the set of 8 intervals:
     $$I_1 = [1, 4], \; I_2 = [3, 5], \; I_3 = [0, 6], \; I_4 = [5, 7], \; I_5 = [3, 8], \; I_6 = [5, 9], \; I_7 = [6, 10], \; I_8 = [8, 11]$$
     Apply Earliest Finish Time (EFT) to select a maximum-cardinality compatible subset. List every acceptance/rejection decision.
  2. For the same intervals, trace Interval Partitioning (sorted by start time) using a min-heap of track finish times. Show the track assigned to each interval and verify that total tracks allocated equals the maximum overlap depth $d$.
  3. Given symbol alphabet $\{A: 0.32, B: 0.25, C: 0.18, D: 0.12, E: 0.08, F: 0.05\}$, draw the Huffman coding tree, list all binary codewords, and calculate the expected codeword length $L(T)$.

<details>
<summary><strong>Hint 1</strong></summary>
For EFT, sort by finish time: $I_1(4), I_2(5), I_3(6), I_4(7), I_5(8), I_6(9), I_7(10), I_8(11)$.
For Huffman, merge $F(0.05)$ and $E(0.08)$ first into $0.13$.
</details>

---

## Level 1 — Standard Baseline Implementation (Exactly 1)

### Exercise 2: Baseline Implementation: Minimizing Maximum Lateness (EDF)
- **Difficulty**: `Level 1`
- **Learning Objectives**: Implement Jackson's Earliest Deadline First (EDF) rule and verify completion times and lateness invariants.
- **Prerequisites**: [`theory/fundamentals.md` §8.3](../theory/fundamentals.md)
- **Statement**:
  A single processor must schedule $n$ jobs without preemption. Job $i$ requires processing time $p_i > 0$ and has deadline $d_i$. The lateness of job $i$ is $L_i = \max(0, C_i - d_i)$.
  1. State Jackson's Earliest Deadline First rule.
  2. Trace EDF for 5 jobs: $(p_1=2, d_1=5), (p_2=4, d_2=7), (p_3=1, d_3=4), (p_4=3, d_4=11), (p_5=5, d_5=9)$.
  3. Provide a pure Python function `minimize_max_lateness(jobs)` returning $(L_{\max}, \text{schedule})$ and prove its $O(n \log n)$ time complexity.

<details>
<summary><strong>Hint 1</strong></summary>
Sort jobs in ascending order of deadlines: $d_3 = 4, d_1 = 5, d_2 = 7, d_5 = 9, d_4 = 11$.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (Exactly 5)

### Exercise 3: Highway Cellular Tower Placement (Greedy Stays Ahead)
- **Difficulty**: `Level 2`
- **Learning Objectives**: Formulate and prove the "Greedy Stays Ahead" structural induction argument on a 1D covering problem.
- **Prerequisites**: [`theory/fundamentals.md` §2, §10.1](../theory/fundamentals.md)
- **Statement**:
  A set of $n$ houses are located along a straight highway at sorted positions $x_1 < x_2 < \dots < x_n$. Base stations with transmission radius $R$ can be placed anywhere along the highway; a station at position $z$ covers all houses $x_i \in [z - R, z + R]$.
  1. Describe an $O(n)$ greedy algorithm to cover all houses with the minimum number of base stations.
  2. Prove its optimality using the **Greedy Stays Ahead** technique: show that after placing $k$ stations, the greedy prefix covers a highway interval extending at least as far right as any valid set of $k$ stations.

<details>
<summary><strong>Hint 1</strong></summary>
Place the first station at $z_1 = x_1 + R$. It covers up to $x_1 + 2R$. For the next uncovered house $x_j$, place at $x_j + R$.
</details>

---

### Exercise 4: Minimizing Total Weighted Completion Time (Smith's Rule)
- **Difficulty**: `Level 2`
- **Learning Objectives**: Use an adjacent-job exchange argument to prove optimality of ratio-based greedy sorting.
- **Prerequisites**: [`theory/fundamentals.md` §2, §10.3](../theory/fundamentals.md)
- **Statement**:
  A single machine must process $n$ jobs without preemption. Job $i$ requires processing time $p_i > 0$ and has positive weight $w_i > 0$. We wish to minimize the total weighted completion time $\sum_{i=1}^n w_i C_i$.
  1. Formulate the greedy rule (Smith's Rule) based on the ratio $w_i / p_i$.
  2. Prove that sorting jobs in descending order of $w_i / p_i$ is optimal using an exchange argument on adjacent inverted jobs.

<details>
<summary><strong>Hint 1</strong></summary>
Consider adjacent jobs $i$ and $j$ with $i$ immediately before $j$. Swapping them changes the objective by $w_j p_i - w_i p_j$.
</details>

---

### Exercise 5: Refuting Greedy Heuristics for 0/1 Knapsack
- **Difficulty**: `Level 2`
- **Learning Objectives**: Construct minimal, unambiguous counterexamples refuting natural greedy heuristics for NP-hard problems.
- **Prerequisites**: [`theory/fundamentals.md` §5, §12.1](../theory/fundamentals.md)
- **Statement**:
  In the 0/1 Knapsack Problem, items have values $v_i > 0$, weights $w_i > 0$, and knapsack capacity is $W > 0$.
  Construct a minimal concrete numerical counterexample showing that **each** of the following three greedy heuristics produces a suboptimal solution:
  1. **Maximum Value First**: Sort items by $v_i$ descending.
  2. **Minimum Weight First**: Sort items by $w_i$ ascending.
  3. **Maximum Value Density First**: Sort items by $v_i / w_i$ descending.

<details>
<summary><strong>Hint 1</strong></summary>
For value density: capacity $W = 100$. Item 1 has $v=12, w=10$ (density 1.2). Items 2 and 3 each have $v=50, w=50$ (density 1.0).
</details>

---

### Exercise 6: Canonical vs. Non-Canonical Monetary Coin Systems
- **Difficulty**: `Level 2`
- **Learning Objectives**: Demonstrate when greedy coin change fails and prove the canonical change-making condition.
- **Prerequisites**: [`theory/fundamentals.md` §12.2](../theory/fundamentals.md)
- **Statement**:
  Given coin denominations $c_1 > c_2 > \dots > c_k = 1$ and target amount $V$, the greedy algorithm repeatedly takes the largest coin $c_i \le V$.
  1. Show that for denominations $\{1, 3, 4\}$, greedy fails on $V = 6$.
  2. Show that for denominations $\{1, 4, 5\}$, greedy fails on $V = 8$.
  3. Prove that for any coin system where each denomination $c_i$ is an integer multiple of $c_{i+1}$ (super-increasing), the greedy algorithm is always optimal.

<details>
<summary><strong>Hint 1</strong></summary>
For $\{1, 3, 4\}$ and $V = 6$: greedy chooses $4+1+1$ (3 coins), but $3+3=6$ uses 2 coins.
</details>

---

### Exercise 7: Highway Vehicle Refueling with Limited Tank
- **Difficulty**: `Level 2`
- **Learning Objectives**: Formulate an exchange argument on a vehicle route with capacity limits.
- **Prerequisites**: [`theory/fundamentals.md` §2, §8.1](../theory/fundamentals.md)
- **Statement**:
  A car travels from $0$ to $D$ on a highway. A full tank allows travel for at most $M$ kilometers. There are $n$ gas stations at sorted distances $0 < d_1 < d_2 < \dots < d_n < D$. The distance between any two consecutive stations is $\le M$.
  1. Describe a greedy algorithm that minimizes the number of refueling stops.
  2. Prove its optimality using a "Greedy Stays Ahead" induction argument.
  3. What is the time complexity?

<details>
<summary><strong>Hint 1</strong></summary>
Drive as far as possible: stop at the furthest reachable gas station from current position without running out of fuel.
</details>

---

## Level 4 — Rigorous Mathematical Proofs & Adversary Arguments (Exactly 5)

### Exercise 8: Interval Partitioning Depth Certificate Theorem ($d = \text{OPT}$)
- **Difficulty**: `Level 4`
- **Learning Objectives**: Prove optimality by demonstrating that the greedy solution achieves a structural dual lower bound.
- **Prerequisites**: [`theory/fundamentals.md` §8.2, §10.2](../theory/fundamentals.md)
- **Statement**:
  Let $\mathcal{I}$ be a collection of intervals. The *depth* $d$ is the maximum number of mutually overlapping intervals at any point in time $t \in \mathbb{R}$.
  1. Prove that any valid interval partitioning requires at least $d$ tracks.
  2. Prove that the greedy algorithm sorting by start times never allocates more than $d$ tracks.
  3. Conclude that the algorithm is strictly optimal.

<details>
<summary><strong>Hint 1</strong></summary>
If greedy tries to allocate track $d + 1$ to interval $I$, then all $d$ tracks are occupied at start time $s(I)$. Together with $I$, this forms $d + 1$ overlapping intervals, contradicting max depth $d$.
</details>

---

### Exercise 9: Minimum Bottleneck Spanning Tree (MBST) vs MST Proof
- **Difficulty**: `Level 4`
- **Learning Objectives**: Relate structural properties of trees, proving that any MST is an MBST, while the converse is false.
- **Prerequisites**: [`theory/fundamentals.md` §8.6, §10.5](../theory/fundamentals.md)
- **Statement**:
  A Spanning Tree $T$ of connected graph $G = (V, E, w)$ is a *Minimum Bottleneck Spanning Tree (MBST)* if its maximum edge weight $\max_{e \in T} w(e)$ is minimized over all spanning trees.
  1. Prove that every Minimum Spanning Tree (MST) of $G$ is also a Minimum Bottleneck Spanning Tree (MBST).
  2. Provide a concrete counterexample showing that an MBST is **not** necessarily an MST.
  3. Does Kruskal's algorithm find an MBST? Justify.

<details>
<summary><strong>Hint 1</strong></summary>
Deleting the heaviest edge $e^*$ of an MST partitions $V$ into $(S, V \setminus S)$. Every spanning tree must cross $(S, V \setminus S)$ with weight $\ge w(e^*)$.
</details>

---

### Exercise 10: Minimum Dominating Set & Vertex Cover on Trees via Post-Order Greedy
- **Difficulty**: `Level 4`
- **Learning Objectives**: Design and prove a linear-time greedy bottom-up algorithm on trees for an NP-hard problem on general graphs.
- **Prerequisites**: [`theory/fundamentals.md` §8, §10](../theory/fundamentals.md)
- **Statement**:
  While Minimum Vertex Cover is NP-hard on general graphs, it can be solved in $O(n)$ time on trees.
  1. Design a greedy bottom-up algorithm: root the tree arbitrarily, traverse nodes in post-order (bottom-up), and whenever an edge $(v, p(v))$ is uncovered at leaf $v$, choose $p(v)$.
  2. Prove by an exchange argument that choosing $p(v)$ is always at least as good as choosing $v$.
  3. Extend this exchange argument to Minimum Dominating Set on trees: if a node $u$ is not yet dominated, prove why picking its parent $p(u)$ is optimal.

<details>
<summary><strong>Hint 1</strong></summary>
A leaf covers only 1 edge. The parent covers that edge plus edges to siblings and to the grandparent.
</details>

---

### Exercise 11: Belady's Farthest-in-Future Offline Caching Invariant Exchange Proof
- **Difficulty**: `Level 4`
- **Learning Objectives**: Formalize the multi-step invariant exchange proof for Belady's MIN caching algorithm.
- **Prerequisites**: [`theory/fundamentals.md` §8.4, §10.3](../theory/fundamentals.md)
- **Statement**:
  Given a cache of capacity $k$ and a request sequence $d_1, d_2, \dots, d_m$, the algorithm *Farthest-in-Future* (FF) evicts the item whose next access is furthest in the future.
  1. Define a *reduced schedule* and explain why any schedule can be transformed into a reduced schedule without increasing cache misses.
  2. Prove by induction on step $i$ that there exists an optimal reduced schedule $\mathcal{S}^*$ that makes the exact same caching decisions as FF for the first $i$ requests.
  3. Conclude that FF is strictly optimal.

<details>
<summary><strong>Hint 1</strong></summary>
If optimal schedule $\mathcal{S}$ evicts $f$ while FF evicts $e$, maintain the invariant that $\mathcal{S}'$ holds $f$ while $\mathcal{S}$ holds $e$ until the first request to either $e$ or $f$. Since $e$ is farthest, request must be $f$, yielding a cache hit for $\mathcal{S}'$!
</details>

---

### Exercise 12: Unit-Length Job Scheduling with Deadlines and Matroid Independence
- **Difficulty**: `Level 4`
- **Learning Objectives**: Formulate unit-job scheduling with deadlines as a Matroid and prove the $O(n \log n)$ greedy algorithm via disjoint sets.
- **Prerequisites**: [`theory/fundamentals.md` §7](../theory/fundamentals.md)
- **Statement**:
  Given $n$ unit-length jobs with deadlines $d_i \in \{1, \dots, n\}$ and profits $w_i > 0$. We wish to find a schedule maximizing total profit of on-time jobs.
  1. Define the system $(S, \mathcal{I})$ where $A \in \mathcal{I}$ iff all jobs in $A$ can be scheduled on-time. Prove that $(S, \mathcal{I})$ satisfies the Matroid axioms (Hereditary and Augmentation).
  2. Describe the greedy algorithm: sort jobs by profit $w_i$ descending, and schedule each into the latest available time slot $t \le d_i$.
  3. Show how to implement slot reservation in $O(n \alpha(n))$ time using Disjoint Set Union (Union-Find).

<details>
<summary><strong>Hint 1</strong></summary>
$A$ is independent iff for all $t$, $|\{j \in A \mid d_j \le t\}| \le t$. Maintain sets of available slots where `find(t)` points to the largest available slot $\le t$.
</details>

---

## Level 5 — Research Frontier Challenge / State-of-the-Art (Exactly 3)

### Exercise 13: Greedy Set Cover $H_n = \ln n + 1$ Bound and Tight Harmonic Lower Bound
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove the tight $H_n = \ln n + 1$ approximation bound for greedy Set Cover and construct the worst-case instance.
- **Prerequisites**: [`theory/fundamentals.md` §5, §14](../theory/fundamentals.md)
- **Statement**:
  In Set Cover, universe $U = \{1, \dots, n\}$ is covered by a collection of sets $\mathcal{S} = \{S_1, \dots, S_m\}$. The greedy algorithm iteratively chooses the set covering the maximum number of currently uncovered elements.
  1. Let $k^*$ be the size of the optimal set cover. Prove that if $r$ elements remain uncovered, there exists a set covering at least $r / k^*$ of them.
  2. Prove that the greedy algorithm selects at most $k^* \cdot (\ln n + 1) = k^* \cdot H_n$ sets.
  3. Construct a family of instances where greedy selects $\Theta(\log n)$ sets while the optimum is $2$.

<details>
<summary><strong>Hint 1</strong></summary>
The optimal cover uses $k^*$ sets to cover the remaining $r$ elements. By Pigeonhole Principle, at least one set covers $\ge r / k^*$ elements. Assign cost $1 / |S \cap R| \le k^* / r$ to each covered element.
</details>

---

### Exercise 14: Proof of Edmonds' Matroid Greedy Theorem (Rado–Edmonds–Jolley)
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove the foundational theorem connecting Matroids and greedy optimality.
- **Prerequisites**: [`theory/fundamentals.md` §7](../theory/fundamentals.md)
- **Statement**:
  Let $M = (E, \mathcal{I})$ be an independence system, and $w: E \to \mathbb{R}^+$ a non-negative weight function.
  The greedy algorithm sorts $w(e_1) \ge \dots \ge w(e_m)$, starts with $X = \emptyset$, and adds $e_i$ if $X \cup \{e_i\} \in \mathcal{I}$.
  1. State the three Matroid axioms (Non-empty, Hereditary, Independent Set Exchange).
  2. Prove that if $M$ is a matroid, the greedy algorithm produces a maximum-weight independent set for *every* weight function $w$.
  3. Prove the converse: if greedy is optimal for *every* non-negative weight function, then $M$ must be a matroid.

<details>
<summary><strong>Hint 1</strong></summary>
Express $w(A)$ as a telescoping sum $\sum_{i=1}^m (w(e_i) - w(e_{i+1})) |A \cap E_i|$. For (3), construct an adversary weight function with small $\epsilon$ separating violated exchange sets.
</details>

---

### Exercise 15: Online Interval Scheduling with Preemption and Competitive Ratio Lower Bound of 4
- **Difficulty**: `Level 5`
- **Learning Objectives**: Formulate an adversary argument proving competitive ratio lower bounds for online greedy decisions.
- **Prerequisites**: [`theory/fundamentals.md` §14](../theory/fundamentals.md)
- **Statement**:
  In *Online Interval Scheduling*, intervals arrive ordered by start times. Overlapping accepted intervals are not allowed.
  1. Show that for any deterministic online algorithm without preemption, an adaptive adversary forces a competitive ratio of $\infty$.
  2. Now allow *preemption*: an accepted interval can be aborted later (yielding zero value) to accept a newly arrived interval. Show that even with preemption, no deterministic online algorithm can achieve a competitive ratio better than $4$ on weighted intervals.

<details>
<summary><strong>Hint 1</strong></summary>
For (1), adversary presents $[0, 100]$. If accepted, adversary releases $N$ short disjoint intervals inside $[0, 100]$.
For (2), construct a geometric cascade of intervals where preemption costs force the ratio $c \ge 4$.
</details>
