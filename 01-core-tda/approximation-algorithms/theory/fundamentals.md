# Approximation Algorithms: Foundations, Duality Bounds, and Inapproximability

**Module ID**: `01.08`  
**Stage**: [`01-core-tda`](../README.md)  
**Prerequisites**: [`01.02 Greedy Algorithms`](../../greedy/README.md), [`01.04 Dynamic Programming`](../../dynamic-programming/README.md), [`01.05 Linear Programming`](../../linear-programming/README.md), [`01.07 Reductions & Complexity`](../../reductions-and-complexity/README.md)  
**Unlocks**: [`01.09 Randomized Algorithms`](../../randomized-algorithms/README.md), [`02.12 Parameterized Complexity & FPT`](../../../02-advanced-tda/parameterized-algorithms-and-treewidth/README.md), [`04.05 Approximation Algorithms & PCP`](../../../04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md)

---

## 1. Motivation & Historical Genesis

### 1.1 Historical Genesis and Practical Necessity
Approximation algorithms arose from the practical necessity of solving computationally intractable optimization problems in industrial, military, and telecommunication systems:

1. **The Pioneer of Worst-Case Bounds (Ronald L. Graham, 1966–1969)**:
   In his landmark 1966 paper *Bounds for Certain Multiprocessing Anomalies* (*Bell System Technical Journal*), Ronald Graham initiated the field of approximation algorithms. Analyzing multiprocessor job scheduling at Bell Labs, Graham discovered that greedy heuristics could exhibit bizarre counter-intuitive anomalies (e.g., adding more processors or speeding up tasks could lengthen the total makespan). To tame these anomalies, he proved the first rigorous worst-case approximation bound: $(2 - 1/m)$ for list scheduling. In 1969, he introduced the Longest Processing Time (LPT) rule, proving the tight $(4/3 - 1/(3m))$ performance guarantee.
2. **The Systematic Landscape (David S. Johnson, 1974)**:
   Following Karp's 1972 catalog of 21 NP-complete problems, David S. Johnson published *Approximation Algorithms for Combinatorial Problems* (1974), establishing the first unified framework classifying NP-hard optimization problems by how closely their optima could be approached in polynomial time (introducing ratio analyses for Set Cover, Vertex Cover, and Bin Packing).
3. **The First Approximation Schemes (Oscar H. Ibarra & Chul E. Kim, 1975)**:
   In *Fast Approximation Algorithms for the Knapsack and Related Problems* (JACM 1975), Ibarra and Kim introduced the paradigm of **input scaling and discretization**, designing the first **Fully Polynomial-Time Approximation Scheme (FPTAS)** for 0/1 Knapsack, proving that arbitrarily fine accuracy $(1 - \epsilon)$ can be purchased in $O(n^3/\epsilon)$ time.
4. **The Metric TSP Breakthrough (Nicos Christofides, 1976)**:
   Faced with the critical logistics problem of vehicle routing and postal delivery, Nicos Christofides (1976) designed the celebrated $3/2$-approximation algorithm for Metric TSP. By identifying the odd-degree vertices of a minimum spanning tree and computing a minimum-weight perfect matching on them, Christofides forged an Eulerian graph that bypassed the standard 2-approximation barrier.
5. **Semidefinite Programming & Random Rounding (Goemans & Williamson, 1995)**:
   Michel Goemans and David Williamson revolutionized approximation algorithms by using **Semidefinite Programming (SDP)** relaxations. By embedding vertices into unit spheres in $\mathbb{R}^n$ and cutting them with random hyperplanes, they achieved the celebrated $0.87856$ approximation ratio for Maximum Cut, transcending the LP integrality gap.
6. **The Inapproximability Era (PCP Theorem 1998, Håstad 2001, Khot 2002)**:
   Sanjoy Arora et al. (1998) established the **PCP Theorem**, proving that approximation is intrinsically tied to proof verification. Johan Håstad (2001) established optimal inapproximability bounds (including 7/8 for MAX-3SAT). Subhash Khot (2002) formulated the **Unique Games Conjecture (UGC)**, which underpins the optimality of the factor 2 for Vertex Cover and $0.878$ for Max-Cut.

### 1.2 The Algorithmic Paradigm Shift
In [`01.07 Reductions and Complexity`](../../reductions-and-complexity/README.md), we proved that hundreds of critical optimization problems are **NP-hard**: under the standard assumption that $\mathbf{P} \neq \mathbf{NP}$, no deterministic algorithm can compute their exact global optima in polynomial time.

Faced with this computational barrier, we must relax our demands. Rather than demanding an exact solution on every instance, an **approximation algorithm** guarantees:
1. **Polynomial Running Time**: The algorithm halts in time polynomial in the input size.
2. **Provable Performance Guarantee**: For *every* instance, the computed objective value $\text{ALG}$ is guaranteed to be within a bounded mathematical factor $\alpha$ of the unseen, unknowable optimum $\text{OPT}$.
3. **Worst-Case Robustness**: The ratio holds unconditionally across all possible inputs, requiring no statistical or distributional assumptions.

The mathematical core of approximation algorithms is the art of **lower bounding the optimum without computing it**. Because $\text{OPT}$ is intractable to calculate, an algorithm can only be proven $\alpha$-approximate by comparing $\text{ALG}$ against a tractable mathematical relaxation—a spanning tree, an average load, an LP dual feasible solution, or a maximal matching.

---

## 2. Mathematical Foundations

### 2.1 The Approximation Ratio
Let $\Pi$ be an optimization problem, and let $\mathcal{I}$ denote the set of instances. For an instance $I \in \mathcal{I}$, let $\text{OPT}(I)$ denote the optimal objective value, and $\text{ALG}(I)$ denote the value of the solution produced by algorithm $\mathcal{A}$.

- **Minimization Problems** (e.g., Vertex Cover, TSP, Makespan):
  An algorithm $\mathcal{A}$ is an **$\alpha$-approximation algorithm** (with $\alpha \ge 1$) if for all $I \in \mathcal{I}$:
  $$\text{ALG}(I) \le \alpha \cdot \text{OPT}(I)$$

- **Maximization Problems** (e.g., Max-Cut, Knapsack):
  An algorithm $\mathcal{A}$ is an **$\alpha$-approximation algorithm** (with $\alpha \le 1$ or $\alpha' = 1/\alpha \ge 1$) if for all $I \in \mathcal{I}$:
  $$\text{ALG}(I) \ge \alpha \cdot \text{OPT}(I)$$

A unified definition states that the approximation ratio is $\max \left( \frac{\text{ALG}(I)}{\text{OPT}(I)}, \frac{\text{OPT}(I)}{\text{ALG}(I)} \right) \le \alpha$.

### 2.2 The Hierarchy of Approximation Classes

```mermaid
flowchart TD
    FPTAS["FPTAS\nFully Polynomial-Time Approx Scheme\n(1+eps) in poly(n, 1/eps)\ne.g. Knapsack"]
    PTAS["PTAS\nPolynomial-Time Approx Scheme\n(1+eps) in poly(n) for fixed eps\ne.g. Euclidean TSP"]
    APX["APX\nConstant-Factor Approximable\nalpha = O(1)\ne.g. Vertex Cover, Christofides TSP, Metric k-Center"]
    LOGAPX["Log-APX\nO(log n)-Factor Approximable\ne.g. Set Cover, Dominating Set"]
    HARD["Inapproximable\nNo poly-time approx unless P=NP\ne.g. General TSP, Max-Clique"]

    FPTAS --> PTAS
    PTAS --> APX
    APX --> LOGAPX
    LOGAPX --> HARD
```

1. **FPTAS (Fully Polynomial-Time Approximation Scheme)**:
   For every $\epsilon > 0$, achieves $(1 + \epsilon)$ (or $1 - \epsilon$) in time polynomial in *both* $n$ and $1/\epsilon$, e.g., $O(n^3 / \epsilon)$.
2. **PTAS (Polynomial-Time Approximation Scheme)**:
   For every fixed $\epsilon > 0$, achieves $(1 + \epsilon)$ in time polynomial in $n$, but the exponent may depend arbitrarily on $\epsilon$, e.g., $O(n^{1/\epsilon^2})$.
3. **APX (Approximable within Constant Factor)**:
   Admits a polynomial-time $\alpha$-approximation for some fixed constant $\alpha > 1$.
4. **Log-APX**:
   Admits an $O(\log n)$-approximation, but no constant-factor approximation unless $\mathbf{P} = \mathbf{NP}$.
5. **Inapproximable**:
   Cannot be approximated within any factor $f(n)$ in polynomial time unless $\mathbf{P} = \mathbf{NP}$.

### 2.3 The PCP Theorem and Inapproximability
The **PCP Theorem (Probabilistically Checkable Proofs)** (Arora, Lund, Motwani, Sudan, Szegedy, 1998) established that computing an approximate solution can be as computationally intractable as computing the exact optimum. By transforming proofs into constraint satisfaction problems, the PCP theorem establishes tight hardness of approximation thresholds.

---

## 3. Intuition: The Vertex Cover Paradox

Consider the Minimum Vertex Cover problem: find a minimum subset of vertices covering all edges.

### The Naive Greedy Degree Trap
A natural greedy heuristic selects the vertex with the maximum current degree, removes its incident edges, and repeats.
- **Catastrophic Failure**: Consider a bipartite graph where left vertices have degrees $k, k-1, \dots, 2$ and the right side has an optimal vertex cover of size $k$. The greedy heuristic can be forced to pick all left vertices before picking any right vertex, selecting $\Theta(k \log k)$ vertices when $\text{OPT} = k$.
- The greedy degree heuristic achieves only a $\Theta(\log n)$-approximation ratio!

### The Maximal Matching Miracle
Instead of greedily picking vertices by degree, consider finding a **maximal matching** $M \subseteq E$:
1. Pick an arbitrary uncovered edge $e = (u, v)$.
2. Add *both* endpoints $u$ and $v$ to the cover $C$.
3. Remove all edges incident to $u$ or $v$, and repeat until no edges remain.

**Why does this guarantee a 2-approximation?**
- Because $M$ is a matching, no two edges in $M$ share an endpoint.
- Therefore, *every* valid vertex cover must select at least one distinct vertex to cover each edge in $M$. Hence:
  $$\text{OPT} \ge |M|$$
- The algorithm picks both endpoints of each edge in $M$:
  $$|C| = 2 |M|$$
- Combining the two equations:
  $$|C| = 2 |M| \le 2 \cdot \text{OPT}$$
A trivial, oblivious algorithm achieves a guaranteed **2-approximation**, beating the sophisticated greedy heuristic!

---

## 4. Naive Approaches across Canonical NP Optimization Domains

1. **Greedy Myopic Choice**: Select the element providing the largest immediate objective improvement (e.g., maximum degree in Vertex Cover, nearest neighbor in TSP).
2. **Unguided Local Search**: Start with a random candidate solution and accept moves that improve the objective until reaching a local optimum.
3. **Naive LP Rounding**: Solve an LP relaxation and round variables $> 0$ to $1$ without analyzing the fractional slack.

---

## 5. Why Naive Approaches Fail

1. **Absence of a Performance Certificate**: A heuristic that lacks a mathematical lower bound cannot distinguish between a solution that is 1.01 times optimal and one that is $10^6$ times optimal.
2. **Adversarial Traps**:
   - In **Metric TSP**, Nearest Neighbor can construct a path that accumulates high-cost detour edges at the final step, achieving an approximation ratio of $\Theta(\log n)$.
   - In **General TSP** (without triangle inequality), an edge of weight $2^n$ can be forced, making any approximation polynomial-time impossible.

---

## 6. Formal Problem Definitions

| Problem | Input | Objective | Approx Class |
| :--- | :--- | :--- | :--- |
| **Minimum Vertex Cover** | Graph $G = (V, E)$ | $\min \lvert C \rvert$ s.t. $\forall (u, v) \in E: u \in C \lor v \in C$ | $\mathbf{APX}$ (Ratio 2) |
| **Weighted Vertex Cover** | Graph $G$, vertex weights $w_v \ge 0$ | $\min \sum_{v \in C} w_v$ covering all edges | $\mathbf{APX}$ (Ratio 2) |
| **Set Cover** | Universe $U$, subsets $\mathcal{F} \subseteq 2^U$, costs $c_S$ | $\min \sum_{S \in \mathcal{C}} c_S$ covering $U$ | **Log-APX** ($H_n$) |
| **Makespan Scheduling ($P \parallel C_{\max}$)** | $m$ machines, $n$ jobs with times $p_j$ | $\min \max_{i} \sum_{j \in M_i} p_j$ | **PTAS / APX** ($4/3$) |
| **Metric $k$-Center** | Metric $(V, d)$, integer $k$ | $\min_{S \subseteq V, \lvert S \rvert=k} \max_{v \in V} d(v, S)$ | $\mathbf{APX}$ (Ratio 2) |
| **Metric TSP** | Metric graph $(V, d)$ | $\min$ Hamiltonian tour length | $\mathbf{APX}$ ($3/2$) |
| **0/1 Knapsack** | Items $(v_i, w_i)$, capacity $W$ | $\max \sum v_i x_i$ s.t. $\sum w_i x_i \le W$ | $\mathbf{FPTAS}$ ($1 - \epsilon$) |
| **Maximum Cut** | Graph $G = (V, E)$ | $\max \lvert E(A, V \setminus A) \rvert$ | $\mathbf{APX}$ ($1/2$ / $0.878$) |

---

## 7. Algorithmic Models and Invariants: Lower Bounding OPT

The universal recipe for designing approximation algorithms is identifying an easily computable **proxy lower bound** $L(I) \le \text{OPT}(I)$ (for minimization) such that:
$$\text{ALG}(I) \le \alpha \cdot L(I) \le \alpha \cdot \text{OPT}(I)$$

```mermaid
flowchart LR
    OPT["Unknown Optimum\nOPT(I)"]
    LB["Computable Proxy Lower Bound\nL(I) <= OPT(I)"]
    ALG["Algorithm Output\nALG(I)"]

    LB -.->|<=| OPT
    ALG -.->|<= alpha * L(I)| LB
    ALG ==>|<= alpha * OPT(I)| OPT
```

### The Canonical Lower Bounding Tools:
1. **Matching Lower Bound**: For Vertex Cover, any matching $M$ satisfies $|M| \le \text{OPT}$.
2. **MST Lower Bound**: For TSP, deleting any edge from an optimal Hamiltonian tour yields a spanning path, which is a spanning tree. Thus, $\text{Cost}(\text{MST}) \le \text{OPT}_{\text{TSP}}$.
3. **Average and Max Lower Bounds**: For Makespan scheduling, $\text{OPT} \ge \frac{1}{m} \sum p_j$ and $\text{OPT} \ge \max_j p_j$.
4. **LP Relaxation and Dual Feasibility**: For any IP minimization problem $\min c^T x$, the LP relaxation $\min \{ c^T x : A x \ge b, x \ge 0 \}$ satisfies $\text{OPT}_{\text{LP}} \le \text{OPT}_{\text{IP}}$. By Weak Duality, any dual feasible vector $y$ satisfies $b^T y \le \text{OPT}_{\text{LP}} \le \text{OPT}$.

---

## 8. The Eight Canonical Approximation Pillars

### 8.1 Pillar 1: Maximal Matching Vertex Cover (2-Approx)
- **Algorithm**: Greedily choose any uncovered edge $(u, v)$, add $\{u, v\}$ to $C$, remove all incident edges, and repeat.
- **Ratio**: $|C| = 2 |M| \le 2 \cdot \text{OPT}$. Time: $O(V + E)$.

### 8.2 Pillar 2: Primal-Dual Weighted Vertex Cover (2-Approx)
- **LP Formulation**:
  $$\min \sum_{v \in V} w_v x_v \quad \text{s.t.} \quad x_u + x_v \ge 1 \quad \forall (u, v) \in E, \quad x_v \ge 0$$
- **Dual LP**:
  $$\max \sum_{e \in E} y_e \quad \text{s.t.} \quad \sum_{e \ni v} y_e \le w_v \quad \forall v \in V, \quad y_e \ge 0$$
- **Primal-Dual Schema**:
  1. Initialize $y_e = 0$ for all $e$. All vertices have slack $s(v) = w_v$.
  2. For each edge $e = (u, v)$: if neither endpoint is in $C$, increase $y_e$ by $\Delta = \min(s(u), s(v))$.
  3. Decrease slacks $s(u) \leftarrow s(u) - \Delta$, $s(v) \leftarrow s(v) - \Delta$.
  4. If $s(v) = 0$, add $v$ to $C$ (vertex becomes tight).
- **Guarantee**: $\sum_{v \in C} w_v \le 2 \sum_{e \in E} y_e \le 2 \cdot \text{OPT}$.

### 8.3 Pillar 3: Greedy Set Cover ($H_n$-Approx)
- **Algorithm**: Iteratively pick the subset $S \in \mathcal{F}$ with minimum cost per newly covered element: $\frac{c(S)}{|S \setminus U_{\text{covered}}|}$.
- **Guarantee**: $\text{Cost}(\text{ALG}) \le H_d \cdot \text{OPT} \le (\ln |U| + 1) \cdot \text{OPT}$, where $d = \max |S|$.

### 8.4 Pillar 4: Graham's List Scheduling & LPT ($4/3$-Approx)
- **List Scheduling (1966)**: Assign incoming jobs to the machine with minimum load.
  Guarantee: $\text{Makespan} \le (2 - 1/m) \cdot \text{OPT}$.
- **LPT (Longest Processing Time, 1969)**: Sort jobs $p_1 \ge p_2 \ge \dots \ge p_n$, then run list scheduling.
  Guarantee: $\text{Makespan} \le \left(\frac{4}{3} - \frac{1}{3m}\right) \cdot \text{OPT}$.

### 8.5 Pillar 5: Gonzalez Farthest-First $k$-Center (2-Approx)
- **Algorithm**: Pick an arbitrary first center $c_1$. For $i = 2, \dots, k$, choose $c_i = \arg\max_{v \in V} d(v, \{c_1, \dots, c_{i-1}\})$.
- **Guarantee**: Radius $R \le 2 \cdot \text{OPT}$. Approximating metric $k$-center within $2 - \epsilon$ is NP-hard.

### 8.6 Pillar 6: Christofides-Serdyukov Metric TSP ($3/2$-Approx)
- **Algorithm**:
  1. Compute Minimum Spanning Tree $T$ ($c(T) \le \text{OPT}$).
  2. Let $O$ be the set of odd-degree vertices in $T$ ($|O|$ is even).
  3. Compute minimum-weight perfect matching $M$ on $O$ ($c(M) \le \frac{1}{2}\text{OPT}$).
  4. Form Eulerian multigraph $G' = T \cup M$ (all degrees even).
  5. Trace Eulerian circuit and shortcut repeated vertices to form a Hamiltonian cycle.
- **Guarantee**: $c(\text{Tour}) \le c(T) + c(M) \le \text{OPT} + \frac{1}{2}\text{OPT} = \frac{3}{2} \text{OPT}$.

### 8.7 Pillar 7: Knapsack FPTAS ($(1 - \epsilon)$-Approx)
- **Algorithm**:
  1. Let $v_{\max} = \max_i v_i$. Set scaling factor $\theta = \frac{\epsilon v_{\max}}{n}$.
  2. Define scaled values $v'_i = \lfloor v_i / \theta \rfloor$.
  3. Solve exact knapsack DP minimizing weight for scaled value in $O(n \cdot \sum v'_i) = O(n^2 v'_{\max}) = O(n^3 / \epsilon)$ time.
- **Guarantee**: Output value $\ge (1 - \epsilon) \cdot \text{OPT}$.

### 8.8 Pillar 8: Local Search Max-Cut ($1/2$-Approx)
- **Algorithm**: Start with partition $(A, B)$. If any vertex $v$ has strictly more neighbors on its own side than across the cut, move $v$ to the opposite side.
- **Guarantee**: At local optimum, every vertex has at least $\deg(v)/2$ cut edges. Thus, $\text{Cut}(A, B) \ge \frac{1}{2} |E| \ge \frac{1}{2} \text{OPT}$.

---

## 9. Reference Python Implementation

The complete, zero-dependency implementation of all 8 pillars is in [`python/approximation_algorithms.py`](../python/approximation_algorithms.py):
- `vertex_cover_matching_2approx`
- `weighted_vertex_cover_primal_dual`
- `set_cover_greedy`
- `makespan_lpt`
- `k_center_gonzalez`
- `metric_tsp_christofides`
- `knapsack_fptas`
- `max_cut_local_search`

---

## 10. Rigorous Correctness and Structural Proofs

### 10.1 Proof: Primal-Dual 2-Approximation for Weighted Vertex Cover

> **Theorem**: The primal-dual algorithm produces a valid vertex cover $C$ such that $\sum_{v \in C} w_v \le 2 \sum_{e \in E} y_e \le 2 \cdot \text{OPT}$.

#### Proof:
1. **Feasibility of Cover**: An edge $e = (u, v)$ is considered in the algorithm. Dual variable $y_e$ is increased until at least one endpoint has its slack reduced to 0, at which point that endpoint is added to $C$. Thus, every edge has at least one endpoint in $C$: $C$ is a valid vertex cover.
2. **Dual Feasibility**: For every vertex $v$, the total increase in dual variables for edges incident to $v$ cannot exceed $w_v$, because once slack $s(v) = 0$, $v$ is added to $C$ and no subsequent edge incident to $v$ increases its dual variable. Thus, $\sum_{e \ni v} y_e \le w_v$ for all $v \in V$, meaning $y$ is a feasible dual solution.
By Weak LP Duality:
$$\sum_{e \in E} y_e \le \text{OPT}_{\text{LP}} \le \text{OPT}$$
3. **Approximation Bound**:
   A vertex $v \in C$ only if it is tight: $w_v = \sum_{e \ni v} y_e$.
   Summing over all vertices in $C$:
   $$\sum_{v \in C} w_v = \sum_{v \in C} \sum_{e \ni v} y_e = \sum_{e \in E} |e \cap C| \cdot y_e$$
   Since every edge $e$ has at most 2 endpoints, $|e \cap C| \le 2$ for all $e \in E$.
   Therefore:
   $$\sum_{v \in C} w_v \le \sum_{e \in E} 2 \cdot y_e = 2 \sum_{e \in E} y_e \le 2 \cdot \text{OPT}$$
This completes the proof. $\blacksquare$

---

### 10.2 Proof: Christofides $3/2$-Approximation for Metric TSP

> **Theorem**: For any metric graph $G = (V, d)$, Christofides' algorithm outputs a tour of cost $\le \frac{3}{2} \text{OPT}$.

#### Proof:
1. **MST Bound**: Let $T$ be an MST of $G$, and let $H^*$ be the optimal TSP tour. Removing any edge from $H^*$ yields a spanning path, which is a spanning tree. Because $T$ is a minimum spanning tree:
   $$c(T) \le c(H^* \setminus \{e\}) < c(H^*) = \text{OPT}$$
2. **Matching Bound on Odd Vertices**:
   Let $O$ be the set of odd-degree vertices in $T$. By the Handshaking Lemma, $|O|$ is even, say $|O| = 2k$.
   Consider the optimal tour $H^*$. Shortcut $H^*$ to visit only the vertices in $O$ in the order they appear on $H^*$. By the triangle inequality, this shortcut cycle $C_O$ has cost $c(C_O) \le c(H^*) = \text{OPT}$.
   The cycle $C_O$ consists of $2k$ edges and can be decomposed into two edge-disjoint matchings $M_1$ and $M_2$ on $O$:
   $$c(M_1) + c(M_2) = c(C_O) \le \text{OPT}$$
   Therefore, $\min(c(M_1), c(M_2)) \le \frac{1}{2} \text{OPT}$.
   Since $M$ is the *minimum-weight* perfect matching on $O$:
   $$c(M) \le \min(c(M_1), c(M_2)) \le \frac{1}{2} \text{OPT}$$
3. **Eulerian Multigraph and Shortcutting**:
   In $G' = T \cup M$, every vertex has even degree because vertices in $O$ had odd degree in $T$ and exactly degree 1 in $M$, while vertices in $V \setminus O$ have even degree in $T$ and degree 0 in $M$.
   An Eulerian circuit $W$ exists with cost $c(W) = c(T) + c(M)$.
   Shortcutting repeated vertices using the triangle inequality produces a Hamiltonian tour $H$ with:
   $$c(H) \le c(W) = c(T) + c(M) \le \text{OPT} + \frac{1}{2} \text{OPT} = \frac{3}{2} \text{OPT}$$
$\blacksquare$

---

## 11. Inapproximability and Hardness Landscapes

| Problem | Best Known Upper Bound | Inapproximability Threshold (assuming $\mathbf{P} \neq \mathbf{NP}$) |
| :--- | :--- | :--- |
| **Vertex Cover** | $2 - o(1)$ | $1.3606$ (Dinur–Safra 2005); $2 - \epsilon$ under UGC (Khot–Regev 2008) |
| **Set Cover** | $H_n \approx \ln n$ | $(1 - o(1)) \ln n$ (Feige 1998) |
| **MAX-3SAT** | $7/8$ (Karlov–Zwick) | $7/8 + \epsilon$ is NP-hard (Håstad 2001) |
| **Metric $k$-Center** | $2$ (Gonzalez) | $2 - \epsilon$ is NP-hard (Hsu–Nemhauser 1979) |
| **Metric TSP** | $3/2 - 10^{-36}$ (Karlin et al. 2021) | $123/122 \approx 1.008$ (Karpinski et al. 2015) |
| **General TSP** | None | No $2^{\text{poly}(n)}$ approximation exists |

---

## 12. Limitations, Counterexamples, and Classic Traps

### Trap 1: Assuming Greedy Degree is 2-Approx for Vertex Cover
On complete bipartite graphs $K_{n, n}$, greedy degree finds the optimal cover $n$. But on bipartite graphs with skewed degree distributions (where sets of size $k/i$ have degree $i$), greedy chooses $\Theta(k \log k)$ vertices while $\text{OPT} = k$.

### Trap 2: General TSP vs Metric TSP
Attempting to run Christofides on a TSP instance without verifying the **triangle inequality** ($d(u, w) \le d(u, v) + d(v, w)$) leads to arbitrary failure: shortcutting can increase tour cost exponentially.

### Trap 3: Graham's LPT Tight Worst Case
For $m$ machines, consider $2m$ jobs of size $2m-1, 2m-1, 2m-2, 2m-2, \dots, m, m$ plus one job of size $m$. LPT achieves exactly the $\frac{4}{3} - \frac{1}{3m}$ ratio.

---

## 13. Alternative Approaches: Semidefinite Programming (SDP)

For Maximum Cut, linear programming relaxations suffer from an integrality gap of 2.
The groundbreaking **Goemans–Williamson Algorithm (1995)** formulates Max-Cut as an SDP:
$$\max \frac{1}{2} \sum_{(u, v) \in E} (1 - v_u \cdot v_v) \quad \text{s.t.} \quad \|v_i\| = 1 \quad \forall i \in V$$
By generating a random hyperplane with normal vector $r \sim \mathcal{N}(0, I)$ and placing vertex $i \in A \iff v_i \cdot r \ge 0$, Goemans and Williamson achieved an expected approximation ratio:
$$\alpha_{\text{GW}} = \min_{0 \le \theta \le \pi} \frac{\theta / \pi}{\frac{1}{2}(1 - \cos \theta)} \approx 0.87856$$
Under the Unique Games Conjecture, Khot et al. proved that $0.87856$ is the optimal approximation ratio for Max-Cut.

---

## 14. Connections with Other Paradigms and Stages

- **Greedy Algorithms (`01.02`)**: Set Cover and LPT use cost-effectiveness and ordering greedy heuristics.
- **Dynamic Programming (`01.04`)**: Knapsack FPTAS runs exact pseudo-polynomial DP on scaled inputs.
- **Linear Programming (`01.05`)**: LP relaxation and dual fitting form the backbone of primal-dual approximation.
- **Reductions (`01.07`)**: Reductions establish inapproximability bounds via gap-preserving reductions.
- **Randomized Algorithms (`01.09`)**: Randomized rounding of fractional LP solutions.

---

## 15. Self-Assessment Checkpoints

<details>
<summary><strong>Checkpoint 1: Why does deleting an edge from an optimal TSP tour yield a valid lower bound for the MST?</strong></summary>
An optimal TSP tour is a simple cycle passing through all n vertices. Deleting any single edge leaves a simple path spanning all n vertices. A spanning path is a connected subgraph with n-1 edges and no cycles—which is by definition a spanning tree. Because an MST has minimum cost among all spanning trees, its cost cannot exceed the cost of this spanning path, which is strictly less than the full TSP tour cost.
</details>

<details>
<summary><strong>Checkpoint 2: What is the exact difference between a PTAS and an FPTAS?</strong></summary>
A PTAS achieves a (1 + epsilon) approximation in polynomial time with respect to n for every fixed epsilon > 0 (for example, O(n^(1/epsilon))). An FPTAS requires the running time to be polynomial in both n AND 1/epsilon (for example, O(n^3 / epsilon)).
</details>

<details>
<summary><strong>Checkpoint 3: Why is metric k-center inapproximable within 2 - epsilon?</strong></summary>
A (2 - epsilon) approximation for metric k-center could be used to solve the Dominating Set problem in polynomial time by setting distance 1 between adjacent vertices and distance 2 between non-adjacent vertices. If a dominating set of size k exists, the radius is 1; if not, the radius is 2. A (2 - epsilon) approximation would distinguish radius 1 from radius 2, solving an NP-complete problem.
</details>
