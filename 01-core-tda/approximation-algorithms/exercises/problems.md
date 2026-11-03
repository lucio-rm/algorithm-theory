# Approximation Algorithms — Exercise Set (`problems.md`)

**Module**: `01.08` — Approximation Algorithms  
**Scale**: Internal 6-tier pedagogical scale (`Level 0` through `Level 5`, no Level 6).  
**Instructions**: Solve each problem in your physical notebook before revealing the progressive `<details>` hints or consulting [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces

### Exercise 1: Step-by-Step Trace of Christofides Metric TSP
- **Difficulty**: `Level 0`
- **Learning Objectives**: Execute each phase of Christofides algorithm (MST, odd-degree identification, min-weight matching, Eulerian circuit, shortcutting) and verify $c(\text{ALG}) \le 1.5 \cdot \text{OPT}$.
- **Statement**:
  Consider 5 points in the Euclidean plane:
  $$A=(0,0), \quad B=(2,0), \quad C=(2,2), \quad D=(0,2), \quad E=(1,1)$$
  All pairwise edge costs are given by standard Euclidean distances $d(p, q)$.
  1. Compute a Minimum Spanning Tree (MST) $T$. State its edges and total length $c(T)$.
  2. Identify the set of vertices $O$ with odd degree in $T$.
  3. Find a minimum-weight perfect matching $M$ on $O$.
  4. Form the Eulerian multigraph $G' = T \cup M$, find an Eulerian circuit, and shortcut it to produce a valid Hamiltonian tour.
  5. Compute the final tour length and verify that $c(\text{Tour}) \le 1.5 \cdot c(T)$.

<details>
<summary><strong>Hint 1</strong></summary>
The central point $E=(1,1)$ has distance $\sqrt{2} \approx 1.414$ to all four corners, while adjacent corners have distance $2$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If $E$ is connected to all four corners, its degree in $T$ would be 4, and $A, B, C, D$ would each have degree 1 (all odd!). Can you find a cheaper MST?
</details>

---

### Exercise 2: Graham's List Scheduling vs. LPT Trace
- **Difficulty**: `Level 0`
- **Learning Objectives**: Trace Graham's greedy list scheduling and Longest Processing Time (LPT) heuristics, observing the impact of sorting on the resulting makespan.
- **Statement**:
  Consider $m = 3$ identical parallel machines and $n = 7$ jobs with processing times:
  $$P = [7, 6, 5, 5, 4, 3, 2]$$
  1. Compute the two fundamental lower bounds for the optimal makespan $\text{OPT}$:
     - Maximum job bound: $L_{\max} = \max_j p_j$.
     - Average load bound: $L_{\text{avg}} = \frac{1}{m} \sum_{j=1}^n p_j$.
  2. Trace standard List Scheduling processing jobs in the given order. State the schedule of each machine and the resulting makespan $C_{\max}^{\text{List}}$.
  3. Trace Graham's LPT rule (processing sorted in descending order). State the resulting makespan $C_{\max}^{\text{LPT}}$.
  4. Compare both results against the theoretical guarantees $(2 - 1/m)$ and $(4/3 - 1/(3m))$.

<details>
<summary><strong>Hint 1</strong></summary>
Sum of all processing times is $7 + 6 + 5 + 5 + 4 + 3 + 2 = 32$. Average load is $32 / 3 = 10.67$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
In LPT, jobs are already in descending order. At each step, place the next job on whichever machine currently has the lowest total accumulated load.
</details>

---

## Level 1 — Elementary Modeling & Greedy Approximations

### Exercise 3: Tight Worst-Case Example for Maximal Matching Vertex Cover
- **Difficulty**: `Level 1`
- **Learning Objectives**: Construct families of graphs where the maximal matching 2-approximation algorithm achieves exactly a factor of 2.
- **Statement**:
  1. Show that for the complete bipartite graph $K_{n, n}$, the maximal matching 2-approximation algorithm can produce a vertex cover of size $2n$, whereas the minimum vertex cover has size $n$.
  2. Prove that the approximation ratio $2$ is strictly tight: for any $\epsilon > 0$, construct a graph $G$ where $\frac{|C|}{\text{OPT}} \ge 2 - \epsilon$.

<details>
<summary><strong>Hint 1</strong></summary>
A complete bipartite graph $K_{n, n}$ has a matching of size $n$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
What are the two endpoints of every edge in a matching in $K_{n, n}$? How many vertices are selected? What is the size of the optimal vertex cover in $K_{n, n}$?
</details>

---

### Exercise 4: Metric $k$-Center with Known Radius (Threshold Greedy)
- **Difficulty**: `Level 1`
- **Learning Objectives**: Design a 2-approximation for metric $k$-center when the optimal radius $r^*$ is given via binary search or guessing.
- **Statement**:
  Suppose you are given an instance of metric $k$-center $(V, d)$ and a candidate radius $r > 0$.
  Design a polynomial-time algorithm that either:
  1. Returns a set of at most $k$ centers $S \subseteq V$ such that every vertex in $V$ is within distance $2r$ of $S$, OR
  2. Correctly declares that no $k$ centers can cover $V$ with radius $r$ (implying $\text{OPT} > r$).
  Show how to use this algorithm with binary search over the $\binom{n}{2}$ distinct pairwise distances to obtain a 2-approximation algorithm for metric $k$-center.

<details>
<summary><strong>Hint 1</strong></summary>
Pick an uncovered vertex $v$, make it a center, and remove all vertices within distance $2r$ of $v$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If the algorithm selects more than $k$ centers, could $k$ centers with radius $r$ have covered them? Apply the triangle inequality between pairs of chosen centers.
</details>

---

## Level 2 — Dual Fitting & Primal-Dual Schemes

### Exercise 5: Primal-Dual for Weighted Vertex Cover on Paths and Trees
- **Difficulty**: `Level 2`
- **Learning Objectives**: Trace dual variable increments and verify the complementary slackness conditions of the primal-dual 2-approximation on weighted graphs.
- **Statement**:
  Consider a path graph $P_4$ with vertices $v_1, v_2, v_3, v_4$ and edge weights:
  $$w(v_1) = 4, \quad w(v_2) = 3, \quad w(v_3) = 5, \quad w(v_4) = 6$$
  with edges $e_1 = (v_1, v_2), e_2 = (v_2, v_3), e_3 = (v_3, v_4)$.
  1. Trace the primal-dual algorithm step-by-step: specify the dual variable assignment $y_{e_i}$ for each edge, the sequence in which vertices become tight, and the final vertex cover $C$.
  2. Compute the total weight of $C$, the dual objective $\sum_e y_e$, and the exact ratio $\frac{w(C)}{\sum y_e}$.
  3. Determine the true optimal weighted vertex cover $C^*$ by inspection, and verify that $w(C) \le 2 \cdot w(C^*)$.

<details>
<summary><strong>Hint 1</strong></summary>
Process $e_1 = (v_1, v_2)$: increase $y_{e_1}$ until $\min(w(v_1), w(v_2))$ is reached. Which vertex becomes tight first?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Once $v_2$ is tight ($s(v_2) = 0$), $v_2$ is added to $C$. Then for $e_2 = (v_2, v_3)$, one endpoint is already in $C$. Does $y_{e_2}$ increase?
</details>

---

### Exercise 6: Set Cover via Dual Fitting
- **Difficulty**: `Level 2`
- **Learning Objectives**: Formalize the method of dual fitting to prove the $H_n$-approximation ratio for greedy set cover.
- **Statement**:
  In unweighted Set Cover, let $c_e$ be the price paid to cover element $e$ when set $S$ is selected covering $|S \setminus U_{\text{covered}}|$ new elements:
  $$c_e = \frac{1}{|S \setminus U_{\text{covered}}|}$$
  1. Prove that for every set $S \in \mathcal{F}$ with $|S| = k$:
     $$\sum_{e \in S} c_e \le H_k \le H_n$$
     where $H_k = 1 + \frac{1}{2} + \dots + \frac{1}{k}$.
  2. Use this inequality to show that $y_e = \frac{c_e}{H_n}$ is a feasible solution to the dual LP of Set Cover.
  3. Conclude by Weak LP Duality that $\text{ALG} \le H_n \cdot \text{OPT}$.

<details>
<summary><strong>Hint 1</strong></summary>
Number the elements of $S$ in the reverse order in which they are covered by the greedy algorithm: $e_k, e_{k-1}, \dots, e_1$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
When element $e_j$ was covered, how many elements of $S$ remained uncovered? What bound does the greedy choice rule provide on $c_{e_j}$?
</details>

---

### Exercise 7: 2-Approximation for Metric Facility Location
- **Difficulty**: `Level 2`
- **Learning Objectives**: Extend primal-dual concepts to connection and facility opening costs.
- **Statement**:
  In the **Metric Uncapacitated Facility Location (UFL)** problem, we are given a set of facilities $\mathcal{F}$ with opening costs $f_i \ge 0$, a set of clients $\mathcal{C}$, and metric connection costs $c_{ij} = d(i, j)$ between facility $i$ and client $j$. We seek to open a subset $F \subseteq \mathcal{F}$ and connect each client $j$ to an open facility to minimize:
  $$\sum_{i \in F} f_i + \sum_{j \in \mathcal{C}} \min_{i \in F} c_{ij}$$
  1. Write the standard integer linear program (ILP) and its LP relaxation.
  2. Formulate the dual LP, giving an intuitive interpretation of the dual variables $\alpha_j$ (client budget) and $\beta_{ij}$ (contribution to facility $i$).
  3. Sketch how raising dual variables uniformly until facilities are paid for yields a primal-dual constant-factor approximation.

<details>
<summary><strong>Hint 1</strong></summary>
Primal variables: $y_i \in \{0, 1\}$ (is facility $i$ open?) and $x_{ij} \in \{0, 1\}$ (is client $j$ connected to facility $i$?).
</details>

<details>
<summary><strong>Hint 2</strong></summary>
The constraint $\sum_i x_{ij} \ge 1$ has dual variable $\alpha_j$; $x_{ij} \le y_i$ has dual variable $\beta_{ij}$.
</details>

---

## Level 3 — PTAS & Scaling Schemes

### Exercise 8: Complete Error Budget and Runtime Derivation of Knapsack FPTAS
- **Difficulty**: `Level 3`
- **Learning Objectives**: Derive the precise scaling factor $\theta$, prove the $(1 - \epsilon)$ value guarantee, and analyze the $O(n^3 / \epsilon)$ time complexity.
- **Statement**:
  Let an instance of 0/1 Knapsack have $n$ items with values $v_1, \dots, v_n \in \mathbb{Z}^+$ and weights $w_1, \dots, w_n \in \mathbb{Z}^+$, and knapsack capacity $W$. Let $v_{\max} = \max_i v_i$.
  Given $\epsilon \in (0, 1)$, define $\theta = \frac{\epsilon v_{\max}}{n}$, and scaled values $v'_i = \lfloor v_i / \theta \rfloor$.
  Let $S^*$ be the optimal set of items, and let $S$ be the optimal set computed by dynamic programming on the scaled values $v'_i$.
  1. Prove that for every item $i$, $\theta v'_i \le v_i \le \theta v'_i + \theta$.
  2. Prove that $\sum_{i \in S} v_i \ge (1 - \epsilon) \sum_{i \in S^*} v_i$.
  3. Show that the DP state space is bounded by $n \cdot \frac{n}{\epsilon} = O(n^2 / \epsilon)$, and determine the exact runtime.
  4. Explain why this algorithm is an FPTAS, whereas an algorithm with runtime $O(n^{1/\epsilon})$ is only a PTAS.

<details>
<summary><strong>Hint 1</strong></summary>
For any real $x$, $x - 1 < \lfloor x \rfloor \le x$. Multiply by $\theta$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
$S$ is optimal for the scaled values, so $\sum_{i \in S} v'_i \ge \sum_{i \in S^*} v'_i$. What is the relationship between $\text{OPT} = \sum_{i \in S^*} v_i$ and $v_{\max}$?
</details>

---

### Exercise 9: PTAS for Makespan Scheduling via Dual Approximation
- **Difficulty**: `Level 3`
- **Learning Objectives**: Construct a Polynomial-Time Approximation Scheme for $P \parallel C_{\max}$ by partitioning jobs into large and small items.
- **Statement**:
  To achieve a $(1 + \epsilon)$ approximation for makespan scheduling on $m$ identical machines:
  1. Given a guessed target makespan $T$, define a job $j$ to be **large** if $p_j \ge \epsilon T$, and **small** if $p_j < \epsilon T$.
  2. Prove that any valid schedule on a single machine can contain at most $\lfloor 1/\epsilon \rfloor$ large jobs.
  3. Round each large job's processing time up to the nearest power of $(1 + \epsilon)$ (or multiple of $\epsilon^2 T$). Show that the number of distinct large job sizes is bounded by a constant $K(\epsilon)$.
  4. Use dynamic programming to schedule the large jobs optimally, and greedily fit the small jobs into the remaining space.
  5. Prove that the resulting makespan does not exceed $(1 + \epsilon) T$.

<details>
<summary><strong>Hint 1</strong></summary>
If each large job has size $\ge \epsilon T$, packing more than $1/\epsilon$ large jobs on one machine would exceed load $T$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Small jobs have size $< \epsilon T$. If any machine exceeds $T$ after greedily packing small jobs, how much could it exceed $T$ by?
</details>

---

### Exercise 10: 2-Approximation for Connected Vertex Cover
- **Difficulty**: `Level 3`
- **Learning Objectives**: Extend vertex cover to enforce connectivity constraints on the chosen subgraph.
- **Statement**:
  In **Connected Vertex Cover (CVC)**, we are given a connected undirected graph $G = (V, E)$. We seek a subset $C \subseteq V$ of minimum size such that $C$ is a vertex cover and the subgraph induced by $C$, $G[C]$, is connected.
  1. Explain why simply taking the matching vertex cover $C_{\text{match}}$ and connecting its components does not immediately give a 2-approximation.
  2. Consider the following algorithm:
     - Compute a spanning tree $T$ of $G$.
     - Return the set of all non-leaf vertices of $T$: $C = \{ v \in V : \deg_T(v) \ge 2 \}$.
     Show that $C$ is a valid connected vertex cover.
  3. Prove that $|C| \le 2 \cdot \text{OPT}_{\text{CVC}}$ on any graph where $\text{OPT}_{\text{CVC}} \ge 2$.

<details>
<summary><strong>Hint 1</strong></summary>
If $u$ is a leaf in $T$, all its incident edges in $T$ connect to non-leaves. What about non-tree edges?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If an optimal connected vertex cover has size $k$, what is the relationship between $k$ and the number of leaves in any spanning tree?
</details>

---

## Level 4 — Metric & Geometric Approximations

### Exercise 11: 2-Approximation for Metric TSP via MST Doubling
- **Difficulty**: `Level 4`
- **Learning Objectives**: Contrast the 2-approximation (tree doubling) with Christofides' 3/2-approximation.
- **Statement**:
  Before Christofides (1976), the standard approximation for Metric TSP was the **Tree-Doubling Algorithm**:
  1. Compute an MST $T$ of $G$.
  2. Duplicate every edge of $T$ to create a multigraph $2T$ where every vertex has even degree.
  3. Find an Eulerian tour of $2T$ and shortcut it to a Hamiltonian cycle.
  - Prove that Tree-Doubling guarantees a 2-approximation: $c(\text{Tour}) \le 2 \cdot \text{OPT}$.
  - Construct a family of metric instances where Tree-Doubling achieves an approximation ratio arbitrarily close to 2.
  - Explain why Christofides' algorithm achieves $3/2$ on those exact same instances.

<details>
<summary><strong>Hint 1</strong></summary>
$c(2T) = 2 c(T)$. Since $c(T) \le \text{OPT}$, what does shortcutting guarantee?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Consider $n$ points equally spaced along a line: $x_1, x_2, \dots, x_n$. What does the MST look like, and what does the doubled tree Eulerian traversal do?
</details>

---

### Exercise 12: Inapproximability of General TSP
- **Difficulty**: `Level 4`
- **Learning Objectives**: Prove that without the triangle inequality, TSP admits no polynomial-time approximation algorithm of any factor unless $\mathbf{P} = \mathbf{NP}$.
- **Statement**:
  Let $f(n) \ge 1$ be any polynomial-time computable function of $n$ (for example, $f(n) = 2^n$ or $f(n) = 10^{100}$).
  Prove that if there exists a polynomial-time $f(n)$-approximation algorithm for the general Traveling Salesperson Problem (where edge weights are arbitrary positive integers not necessarily satisfying the triangle inequality), then $\mathbf{P} = \mathbf{NP}$.
  Reduce from the **Hamiltonian Cycle** problem.

<details>
<summary><strong>Hint 1</strong></summary>
Given graph $G = (V, E)$ with $n$ vertices, construct a complete graph $K_n$ where edges in $E$ have cost 1, and edges not in $E$ have cost $W$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Choose $W$ large enough so that any tour using even a single non-graph edge costs strictly more than $f(n) \cdot n$. What value of $W$ achieves this?
</details>

---

### Exercise 13: Local Search for Metric $k$-Median
- **Difficulty**: `Level 4`
- **Learning Objectives**: Analyze single-swap local search neighborhoods for clustering objectives.
- **Statement**:
  In the **Metric $k$-Median** problem, we seek a subset of $k$ facilities $S \subseteq V$ minimizing the total connection cost $\sum_{v \in V} d(v, S)$.
  Consider the **1-Swap Local Search** heuristic:
  - Start with an arbitrary set of $k$ facilities $S$.
  - While there exists $s \in S$ and $s' \in V \setminus S$ such that swapping $s$ for $s'$ strictly decreases the total cost by at least $\epsilon$, perform the swap.
  1. Prove that the number of local search steps is bounded by a polynomial in $n$ and $1/\epsilon$.
  2. Explain the technique of constructing $k$ test swaps between the local optimum $S$ and the global optimum $S^*$ to prove that any local optimum satisfies $\text{Cost}(S) \le 5 \cdot \text{OPT}$.

<details>
<summary><strong>Hint 1</strong></summary>
Each client $j$ is connected to its nearest facility $\phi(j) \in S$ and nearest optimal facility $\phi^*(j) \in S^*$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Pair each optimal facility with a unique local facility to construct $k$ independent swap moves. At a local optimum, the net change of each swap is $\ge 0$.
</details>

---

## Level 5 — Inapproximability & Hardness Thresholds

### Exercise 14: Gap-Preserving Reductions and Inapproximability of Vertex Cover
- **Difficulty**: `Level 5`
- **Learning Objectives**: Understand the mechanics of gap-producing and gap-preserving reductions from the PCP Theorem.
- **Statement**:
  The PCP Theorem implies that for some constants $0 < \epsilon_1 < \epsilon_2 < 1$, it is NP-hard to distinguish whether a 3-SAT formula has:
  - **YES instance**: All $m$ clauses satisfiable.
  - **NO instance**: At most $(1 - \epsilon) m$ clauses satisfiable.
  1. Define formally what a **gap-preserving reduction** is.
  2. Trace the standard reduction from 3-SAT to Independent Set and Vertex Cover on this gap instance.
  3. Show that this reduction transfers the gap into Vertex Cover, proving that there exists a constant $\rho > 1$ such that approximating Vertex Cover within $\rho$ is NP-hard.

<details>
<summary><strong>Hint 1</strong></summary>
In a YES instance, the max independent set has size $m$, so min vertex cover has size $3m - m = 2m$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
In a NO instance, at most $(1 - \epsilon) m$ clauses can be satisfied, so any independent set can contain at most $(1 - \epsilon) m$ vertices. What is the minimum vertex cover size?
</details>

---

### Exercise 15: Håstad's $7/8$ Inapproximability for MAX-3SAT
- **Difficulty**: `Level 5`
- **Learning Objectives**: Master Håstad's landmark 2001 theorem on the optimality of random assignment for MAX-3SAT.
- **Statement**:
  1. Show that a purely random assignment satisfies each clause of an exact 3-SAT formula with probability $7/8$.
  2. Prove that the derandomized method of conditional expectations yields a deterministic polynomial-time algorithm satisfying at least $7/8$ of the clauses of any 3-SAT formula.
  3. State **Håstad's Theorem (2001)** regarding MAX-3SAT.
  4. Explain why this implies that the trivial random choice algorithm is mathematically optimal among all polynomial-time algorithms unless $\mathbf{P} = \mathbf{NP}$.

<details>
<summary><strong>Hint 1</strong></summary>
A clause with 3 distinct literals is satisfied unless all 3 literals are False. Under uniform independent random bits, what is $\mathbb{P}(\text{all 3 False})$?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Håstad proved that for any $\epsilon > 0$, distinguishing whether a formula is satisfiable or at most $(7/8 + \epsilon)$ satisfiable is NP-hard.
</details>

---

### Exercise 16: The Unique Games Conjecture and the $2 - \epsilon$ Barrier for Vertex Cover
- **Difficulty**: `Level 5`
- **Learning Objectives**: Understand the role of Khot's Unique Games Conjecture (UGC) in establishing the optimality of the 2-approximation for Vertex Cover.
- **Statement**:
  1. Define the **Unique Games** problem and state Khot's **Unique Games Conjecture (UGC, 2002)**.
  2. Explain the significance of the Khot–Regev Theorem (2008): what does it prove about the approximability of Vertex Cover under UGC?
  3. Compare the known NP-hardness lower bound ($1.3606$, Dinur–Safra 2005) with the UGC lower bound ($2 - \epsilon$).
  4. Why has resolving whether UGC is true or false become the central open problem in the theory of approximation algorithms?

<details>
<summary><strong>Hint 1</strong></summary>
In Unique Games, each constraint between variable $x_u$ and $x_v$ is a permutation: $x_v = \pi_{uv}(x_u)$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Khot and Regev showed that if UGC holds, then for any $\epsilon > 0$, approximating Vertex Cover within $2 - \epsilon$ is NP-hard.
</details>
