# Practical Project 05: Spectral Graph Partitioning, Cheeger Sweep Cuts, and Semidefinite Max-Cut Relaxation Engine

**Identifier**: `spectral-graph-partitioner`  
**Project Tier**: `Advanced`  
**Difficulty**: `Level 4`  
**Estimated Hours**: `12 hours`  
**Stage / Branch Alignment**: [Stage 01 — Approximation Algorithms (`01-approx`)](../../../01-core-tda/approximation-algorithms/README.md) × [Stage 02 — Convex Hierarchies: SDP & Sum-of-Squares (`02-sdp-sos`)](../../../02-advanced-tda/convex-hierarchies-sdp-and-sos/README.md) × [Stage 03 Branch 05 — Continuous Optimization & Manifolds (`03-opt`)](../../../03-beyond-tda/branches/05-continuous-optimization-and-manifolds/README.md)  
**Two-Month Roadmap Subset**: `Post-Two-Month Track (Weeks 13–16)`  
**Language**: Pure Python 3.10+ standard library only (zero external dependencies)

---

## 1. Problem Statement & Motivation

Two fundamental NP-hard graph cut optimization problems lie at the heart of modern scientific computing, VLSI chip design, and distributed graph processing:

1. **Minimum Conductance Balanced Graph Partitioning (Sparsest Cut / Expansion)**: Partition the vertices of a weighted undirected graph $G = (V, E, w)$ into two non-empty sets $(S, \bar{S})$ minimizing the **Cheeger conductance** (isoperimetric ratio):
   $$\phi(S) = \frac{w(S, \bar{S})}{\min(\operatorname{vol}(S), \operatorname{vol}(\bar{S}))}, \qquad \phi(G) = \min_{\emptyset \subsetneq S \subsetneq V} \phi(S)$$
   where $w(S, \bar{S}) = \sum_{u \in S, v \in \bar{S}} w_{uv}$ and $\operatorname{vol}(S) = \sum_{u \in S} d_u$.
2. **Maximum Cut (Max-Cut)**: Partition $V$ into $(S, \bar{S})$ maximizing total weight $w(S, \bar{S})$ of edges crossing the cut.

While both problems are NP-hard to solve exactly (Karp 1972; Garey, Johnson & Stockmeyer 1976), spectral graph theory and semidefinite programming provide mathematically certified polynomial-time approximations:
- **Fiedler's Spectral Partitioning & Cheeger's Inequality** (Fiedler 1973; Cheeger 1970; Alon & Milman 1985; Chung 1997) extract the second-smallest eigenvector of the normalized Laplacian $\mathcal{L}$ and sweep through its sorted coordinates to produce a partition satisfying $\frac{\lambda_2(\mathcal{L})}{2} \le \phi(G) \le \phi(S^*) \le \sqrt{2 \lambda_2(\mathcal{L})}$.
- **The Goemans-Williamson SDP Relaxation** (Goemans & Williamson 1995) lifts $\{-1, +1\}$ spin variables to unit vectors on the $(n-1)$-sphere $S^{n-1}$ and rounds them with a uniform random hyperplane to achieve a guaranteed $\alpha_{\text{GW}} \approx 0.8785672$ approximation ratio—optimal under the Unique Games Conjecture (Khot, Kindler, Mossel & O'Donnell 2007).

### System Architecture

```text
                       +-----------------------------------+
                       | Weighted Undirected Graph G=(V,E) |
                       +-----------------------------------+
                                         |
                  +----------------------+----------------------+
                  |                                             |
                  v                                             v
+-----------------------------------+         +-----------------------------------+
| Normalized Laplacian Builder      |         | Combinatorial Laplacian Builder   |
| L_norm = I - D^{-1/2} A D^{-1/2}  |         | L = D - A                         |
+-----------------------------------+         +-----------------------------------+
                  |                                             |
                  v                                             v
+-----------------------------------+         +-----------------------------------+
| Cyclic Jacobi Symmetric Solver    |         | Oblique Manifold SDP Optimizer    |
| Orthogonal Givens Rotations       |         | max (1/4)<L, X> s.t. X>=0, X_ii=1 |
| A = V * Lambda * V^T (<10^-12)    |         | + Cholesky Factorization X=B*B^T  |
+-----------------------------------+         +-----------------------------------+
                  |                                             |
       +----------+----------+                                  v
       |                     |                +-----------------------------------+
       v                     v                | Random Hyperplane Rounding        |
+--------------+   +--------------------+     | r ~ N(0, I_n), S = {i: b_i.r>=0}  |
| Fiedler      |   | Bottom-k Spectral  |     | Certified >= 0.87856 Ratio        |
| Sweep-Cut    |   | Embedding + Sphere |     +-----------------------------------+
| Optimizer    |   | k-Means++ Cluster  |
+--------------+   +--------------------+
       |                     |
       v                     v
[Certified Cut S*    [k-Way Partition
 & Cheeger Bounds]    C_1, C_2, ..., C_k]
```

---

## 2. Mathematical Foundations & Algorithms

Implemented in [`spectral_partitioner.py`](spectral_partitioner.py) (`WeightedGraph`, `laplacian_matrix`, `normalized_laplacian`, `rayleigh_quotient`, `jacobi_eigensolver`, `cheeger_sweep_cut`, `spectral_k_way_partition`, `cholesky_factorization`, `goemans_williamson_max_cut`).

### 2.1 Combinatorial and Normalized Graph Laplacians

Let $G = (V, E, w)$ be an undirected weighted graph on $n = |V|$ vertices with symmetric adjacency matrix $A \in \mathbb{R}_{\ge 0}^{n \times n}$ (assuming no self-loops for simplicity) and diagonal degree matrix $D = \operatorname{diag}(d_1, \dots, d_n)$ where $d_u = \sum_{v \in V} w_{uv}$.

1. **Combinatorial Laplacian**:
   $$L = D - A, \qquad L_{uv} = \begin{cases} d_u & \text{if } u = v, \\ -w_{uv} & \text{if } u \ne v. \end{cases}$$
   For any vector $x \in \mathbb{R}^n$, expanding the quadratic form edge-by-edge yields:
   $$x^T L x = \sum_{u \in V} d_u x_u^2 - \sum_{u,v \in V} w_{uv} x_u x_v = \frac{1}{2} \sum_{u,v \in V} w_{uv} (x_u^2 - 2 x_u x_v + x_v^2) = \sum_{\{u,v\} \in E} w_{uv} (x_u - x_v)^2 \ge 0.$$
   Hence $L$ is symmetric positive semidefinite ($L \succeq 0$) with smallest eigenvalue $\lambda_1(L) = 0$ corresponding to the constant eigenvector $\mathbf{1} = (1, 1, \dots, 1)^T$.

2. **Symmetric Normalized Laplacian**:
   Assuming $d_u > 0$ for all $u \in V$, the symmetric normalized Laplacian is:
   $$\mathcal{L} = D^{-1/2} L D^{-1/2} = I - D^{-1/2} A D^{-1/2}.$$
   Substituting $y = D^{1/2} f$ (so $f = D^{-1/2} y$), its quadratic form is:
   $$y^T \mathcal{L} y = f^T L f = \sum_{\{u,v\} \in E} w_{uv} (f_u - f_v)^2 = \sum_{\{u,v\} \in E} w_{uv} \left(\frac{y_u}{\sqrt{d_u}} - \frac{y_v}{\sqrt{d_v}}\right)^2 \ge 0.$$
   Its eigenvalues satisfy $0 = \lambda_1(\mathcal{L}) \le \lambda_2(\mathcal{L}) \le \dots \le \lambda_n(\mathcal{L}) \le 2$, with ground-state eigenvector $y^{(1)} = D^{1/2} \mathbf{1}$ (where $(D^{1/2}\mathbf{1})_u = \sqrt{d_u}$).

### 2.2 Rayleigh Quotient & Courant-Fischer Min-Max Theorem

For a real symmetric matrix $M \in \mathbb{R}^{n \times n}$ with eigenvalues $\lambda_1 \le \lambda_2 \le \dots \le \lambda_n$, the **Rayleigh quotient** of $x \in \mathbb{R}^n \setminus \{0\}$ is $R_M(x) = \frac{x^T M x}{x^T x}$.

**Theorem 1 (Courant-Fischer Min-Max Theorem)**:
$$\lambda_k(M) = \min_{\substack{U \subseteq \mathbb{R}^n \\ \dim(U) = k}} \max_{x \in U \setminus \{0\}} \frac{x^T M x}{x^T x} = \max_{\substack{W \subseteq \mathbb{R}^n \\ \dim(W) = n - k + 1}} \min_{x \in W \setminus \{0\}} \frac{x^T M x}{x^T x}.$$

Applying Courant-Fischer to $M = \mathcal{L}$ for $k = 2$, and changing variables to $f = D^{-1/2} y$ (so $y \perp D^{1/2}\mathbf{1} \iff \sum_{u \in V} d_u f_u = 0$):
$$\lambda_2(\mathcal{L}) = \min_{\substack{y \ne 0 \\ y \perp D^{1/2}\mathbf{1}}} \frac{y^T \mathcal{L} y}{y^T y} = \min_{\substack{f \ne 0 \\ \sum_{u \in V} d_u f_u = 0}} \frac{\sum_{\{u,v\} \in E} w_{uv} (f_u - f_v)^2}{\sum_{u \in V} d_u f_u^2}.$$

### 2.3 Complete Proof of Cheeger's Inequality

**Theorem 2 (Discrete Cheeger Inequality — Alon & Milman 1985; Sinclair & Jerrum 1989; Chung 1997)**:
For any connected weighted graph $G = (V, E, w)$, the conductance $\phi(G)$ and the second eigenvalue $\lambda_2 = \lambda_2(\mathcal{L})$ satisfy:
$$\frac{\lambda_2}{2} \le \phi(G) \le \phi(S^*) \le \sqrt{2 \lambda_2}$$
where $S^*$ is the prefix cut returned by the spectral sweep-cut algorithm along $f = D^{-1/2} y^{(2)}$.

#### Proof of Part I (Lower Bound: $\frac{\lambda_2}{2} \le \phi(G)$)

Let $S \subsetneq V$ be an arbitrary non-empty subset achieving $\phi(G) = \phi(S)$, and without loss of generality assume $\operatorname{vol}(S) \le \operatorname{vol}(\bar{S})$, so $\operatorname{vol}(S) \le \frac{1}{2} \operatorname{vol}(V)$ and $\operatorname{vol}(\bar{S}) \ge \frac{1}{2} \operatorname{vol}(V)$. Define the test vector $f \in \mathbb{R}^V$ by:
$$f_u = \begin{cases} \frac{1}{\operatorname{vol}(S)} & \text{if } u \in S, \\ -\frac{1}{\operatorname{vol}(\bar{S})} & \text{if } u \in \bar{S}. \end{cases}$$

First, check that $f$ is orthogonal to $D \mathbf{1}$:
$$\sum_{u \in V} d_u f_u = \sum_{u \in S} \frac{d_u}{\operatorname{vol}(S)} - \sum_{u \in \bar{S}} \frac{d_u}{\operatorname{vol}(\bar{S})} = 1 - 1 = 0.$$

Second, evaluate the numerator of the Rayleigh quotient: edges internal to $S$ or $\bar{S}$ have $f_u - f_v = 0$, while edges crossing $(S, \bar{S})$ have $|f_u - f_v| = \frac{1}{\operatorname{vol}(S)} + \frac{1}{\operatorname{vol}(\bar{S})} = \frac{\operatorname{vol}(V)}{\operatorname{vol}(S)\operatorname{vol}(\bar{S})}$. Thus:
$$\sum_{\{u,v\} \in E} w_{uv} (f_u - f_v)^2 = w(S, \bar{S}) \left(\frac{\operatorname{vol}(V)}{\operatorname{vol}(S)\operatorname{vol}(\bar{S})}\right)^2.$$

Third, evaluate the denominator:
$$\sum_{u \in V} d_u f_u^2 = \frac{\operatorname{vol}(S)}{\operatorname{vol}(S)^2} + \frac{\operatorname{vol}(\bar{S})}{\operatorname{vol}(\bar{S})^2} = \frac{1}{\operatorname{vol}(S)} + \frac{1}{\operatorname{vol}(\bar{S})} = \frac{\operatorname{vol}(V)}{\operatorname{vol}(S)\operatorname{vol}(\bar{S})}.$$

By the Courant-Fischer variational characterization of $\lambda_2$:
$$\lambda_2 \le \frac{\sum_{\{u,v\} \in E} w_{uv} (f_u - f_v)^2}{\sum_{u \in V} d_u f_u^2} = w(S, \bar{S}) \frac{\operatorname{vol}(V)}{\operatorname{vol}(S)\operatorname{vol}(\bar{S})}.$$
Since $\operatorname{vol}(\bar{S}) \ge \frac{1}{2}\operatorname{vol}(V)$, we have $\frac{\operatorname{vol}(V)}{\operatorname{vol}(\bar{S})} \le 2$, whence:
$$\lambda_2 \le 2 \frac{w(S, \bar{S})}{\operatorname{vol}(S)} = 2 \phi(S) = 2 \phi(G) \implies \frac{\lambda_2}{2} \le \phi(G).$$

#### Proof of Part II (Upper Bound & Constructive Sweep Cut: $\phi(S^*) \le \sqrt{2 \lambda_2}$)

Let $f = D^{-1/2} y^{(2)}$ be the Fiedler test vector achieving $\lambda_2 = \frac{\sum_{\{u,v\}\in E} w_{uv}(f_u - f_v)^2}{\sum_{u\in V} d_u f_u^2}$. Order the vertices $v_1, v_2, \dots, v_n$ so that $f_{v_1} \le f_{v_2} \le \dots \le f_{v_n}$. Let $r \in \{1, \dots, n\}$ be the weighted median index where:
$$\sum_{i=1}^{r-1} d_{v_i} < \frac{1}{2}\operatorname{vol}(V) \quad \text{and} \quad \sum_{i=1}^{r} d_{v_i} \ge \frac{1}{2}\operatorname{vol}(V).$$
Shift $f$ by $c = f_{v_r}$ to define $h = f - c \mathbf{1}$. Shifting by a constant does not change differences $h_u - h_v = f_u - f_v$, and because $\sum_u d_u f_u = 0$, we have $\sum_u d_u h_u^2 = \sum_u d_u f_u^2 + c^2 \operatorname{vol}(V) \ge \sum_u d_u f_u^2$, so:
$$\frac{\sum_{\{u,v\}\in E} w_{uv}(h_u - h_v)^2}{\sum_{u\in V} d_u h_u^2} \le \lambda_2.$$
Split $h$ into its positive and negative parts: $h^+_u = \max(h_u, 0)$ and $h^-_u = \max(-h_u, 0)$. Since $(h_u - h_v)^2 \ge (h^+_u - h^+_v)^2 + (h^-_u - h^-_v)^2$ and $h_u^2 = (h^+_u)^2 + (h^-_u)^2$, at least one of $g \in \{h^+, h^-\}$ satisfies:
$$R(g) := \frac{\sum_{\{u,v\}\in E} w_{uv}(g_u - g_v)^2}{\sum_{u\in V} d_u g_u^2} \le \lambda_2, \qquad \operatorname{vol}(\operatorname{supp}(g)) \le \frac{1}{2}\operatorname{vol}(V).$$
Rescale $g$ so that $\max_{u \in V} g_u = 1$. Notice that every threshold set $S_t = \{u \in V : g_u^2 > t\}$ for $t \in [0, 1)$ is a prefix (or suffix) of the sorted ordering $v_1, \dots, v_n$, and has $\operatorname{vol}(S_t) \le \operatorname{vol}(\operatorname{supp}(g)) \le \frac{1}{2}\operatorname{vol}(V)$. Thus $\phi(S^*) \le \phi(S_t) = \frac{w(S_t, \bar{S}_t)}{\operatorname{vol}(S_t)}$ for all $t \in [0, 1)$, where $S^*$ is the best prefix cut.

Choose $t \in [0, 1]$ uniformly at random. First, the expected volume of $S_t$ is:
$$\mathbb{E}_t[\operatorname{vol}(S_t)] = \sum_{u \in V} d_u \Pr[g_u^2 > t] = \sum_{u \in V} d_u g_u^2.$$
Second, an edge $\{u,v\} \in E$ is cut by $S_t$ if and only if $t$ falls between $g_u^2$ and $g_v^2$, which occurs with probability $|g_u^2 - g_v^2| = |g_u - g_v|(g_u + g_v)$. By the Cauchy-Schwarz inequality:
$$\begin{aligned}
\mathbb{E}_t[w(S_t, \bar{S}_t)] &= \sum_{\{u,v\} \in E} w_{uv} |g_u - g_v|(g_u + g_v) \\
&\le \sqrt{\sum_{\{u,v\} \in E} w_{uv} (g_u - g_v)^2} \cdot \sqrt{\sum_{\{u,v\} \in E} w_{uv} (g_u + g_v)^2}.
\end{aligned}$$
Using the elementary inequality $(g_u + g_v)^2 \le 2(g_u^2 + g_v^2)$, the second factor is bounded by:
$$\sum_{\{u,v\} \in E} w_{uv} (g_u + g_v)^2 \le 2 \sum_{\{u,v\} \in E} w_{uv} (g_u^2 + g_v^2) = 2 \sum_{u \in V} d_u g_u^2.$$
Combining both factors:
$$\mathbb{E}_t[w(S_t, \bar{S}_t)] \le \sqrt{R(g) \sum_{u \in V} d_u g_u^2} \cdot \sqrt{2 \sum_{u \in V} d_u g_u^2} = \sqrt{2 R(g)} \sum_{u \in V} d_u g_u^2 \le \sqrt{2 \lambda_2} \, \mathbb{E}_t[\operatorname{vol}(S_t)].$$
Therefore $\mathbb{E}_t\big[w(S_t, \bar{S}_t) - \sqrt{2 \lambda_2}\operatorname{vol}(S_t)\big] \le 0$, so there exists at least one threshold $t^* \in [0, 1)$ with $S_{t^*} \ne \emptyset$ such that:
$$\phi(S^*) \le \phi(S_{t^*}) = \frac{w(S_{t^*}, \bar{S}_{t^*})}{\operatorname{vol}(S_{t^*})} \le \sqrt{2 \lambda_2}. \qquad \blacksquare$$

### 2.4 Goemans-Williamson 0.87856 SDP Relaxation & Hyperplane Rounding

Max-Cut can be written as the non-convex quadratic integer program:
$$\operatorname{MAX-CUT}(G) = \max_{y \in \{-1, +1\}^n} \frac{1}{2} \sum_{\{i,j\} \in E} w_{ij} (1 - y_i y_j) = \max_{y \in \{-1, +1\}^n} \frac{1}{4} y^T L y.$$

Relaxing each scalar spin $y_i \in \{-1, +1\}$ to a unit vector $v_i \in S^{n-1} \subset \mathbb{R}^n$ ($\|v_i\|_2 = 1$), or equivalently defining the Gram matrix $X_{ij} = v_i \cdot v_j$, yields the **Semidefinite Programming (SDP) Relaxation**:
$$\operatorname{SDP}(G) = \max_{X \succeq 0} \frac{1}{4} \langle L, X \rangle = \frac{1}{2} \sum_{\{i,j\} \in E} w_{ij} (1 - X_{ij}) \quad \text{subject to} \quad X_{ii} = 1 \ \forall i \in V.$$

Given optimal unit vectors $v_1, \dots, v_n \in S^{n-1}$ (extracted via Cholesky factorization $X = B B^T$), Goemans and Williamson (1995) sample a standard Gaussian vector $r \sim \mathcal{N}(0, I_n)$ and set $S = \{i \in V : v_i \cdot r \ge 0\}$. By rotational invariance of the Gaussian distribution, the probability that the hyperplane $r^\perp$ separates $v_i$ and $v_j$ is proportional to the angle $\theta_{ij} = \arccos(v_i \cdot v_j) \in [0, \pi]$:
$$\Pr[\operatorname{sgn}(v_i \cdot r) \ne \operatorname{sgn}(v_j \cdot r)] = \frac{\arccos(v_i \cdot v_j)}{\pi}.$$
By linearity of expectation:
$$\mathbb{E}[w(S, \bar{S})] = \sum_{\{i,j\} \in E} w_{ij} \frac{\arccos(v_i \cdot v_j)}{\pi} \ge \alpha_{\text{GW}} \cdot \frac{1}{2} \sum_{\{i,j\} \in E} w_{ij} (1 - v_i \cdot v_j) = \alpha_{\text{GW}} \cdot \operatorname{SDP}(G)$$
where $\alpha_{\text{GW}} = \min_{-1 \le \rho < 1} \frac{2}{\pi} \frac{\arccos(\rho)}{1 - \rho} \approx 0.8785672$.

---

## 3. Evidence-Backed Real-World Relevance

| Organization / System | Engineering Domain | Documented Deployment & Verifiable Public Reference |
| :--- | :--- | :--- |
| **Cadence Design Systems (`Innovus`) & Synopsys (`IC Compiler II`)** | Electronic Design Automation (EDA) & VLSI Placement | Spectral netlist partitioning and quadratic/spectral analytical placement use bottom Laplacian eigenvectors to place millions of standard cells while minimizing wirelength and routing congestion (Alpert & Kahng 1995, *Integration, the VLSI Journal*; Hall 1970, *Management Science*). |
| **`METIS` / `ParMETIS` & Apache Spark GraphX** | Distributed Graph Processing & Scientific Computing | Multilevel spectral/coarsening partitioning (`METIS`, Karypis & Kumar 1998, *SIAM J. Sci. Comput.*) computes Fiedler vectors on coarsened graphs to partition finite-element meshes and distributed graph shards with minimal cross-worker communication volume. |
| **Google Maps (Customizable Route Planning / `CRP`)** | Continental Road Network Routing | Low-conductance balanced graph separators partition continental road networks into bounded-overlay cells so live traffic updates recompute boundary shortcut cliques in milliseconds (Delling, Goldberg, Pajor & Werneck 2017, *Transportation Science*). |

**Systems Engineering Trade-Offs**: Exact dense Cyclic Jacobi eigensolving ($O(N^3)$) yields $<10^{-12}$ orthogonality without external LAPACK dependencies for small-to-medium matrices, whereas industrial graph partitioners (`METIS`, `CRP`) use multilevel coarsening and Lanczos/LOBPCG sparse matvec iterations to scale to $10^7+$ vertices.

---

## 4. Testing Strategy

Automated verification in [`test_spectral_partitioner.py`](test_spectral_partitioner.py) (`TestSpectralPartitioner`) implements all four [`integrative-project-design`](../../../.agents/skills/integrative-project-design/SKILL.md) tiers:

1. **Smoke / Minimal Inputs**: `test_02_laplacian_spectrum_and_courant_fischer` verifies exact closed-form spectrum on $K_6$ (`0` and `6` for $L$; `0` and `6/5` for $\mathcal{L}$) and Rayleigh quotient matching.
2. **Differential / Oracle Baseline Comparison**: `test_06_goemans_williamson_c5_and_petersen_graph` checks Goemans–Williamson against a brute-force $2^9$-subset Max-Cut oracle on the Petersen graph (exact cut `12.0`, SDP `12.5`) and analytical $C_5$ SDP optimum $\frac{25 + 5\sqrt{5}}{8}$; `test_05_k_way_spectral_clustering_planted_sbm` validates exact recovery of 3 planted Stochastic Block Model communities.
3. **Boundary & Pathological Cases**: `test_03_barbell_bottleneck_identification` tests a 10-node $K_5$–$K_5$ barbell joined by a single weight-`0.25` bridge; `test_04_cheeger_inequality_bounds_across_graph_families` tests path $P_{10}$, cycle $C_{12}$, 3D hypercube $Q_3$, and random weighted connected graphs.
4. **Structural Invariants**: `test_01_jacobi_eigensolver_orthogonality_and_reconstruction` enforces $\|V^T V - I\|_F < 10^{-10}$ and $\|A - V\Lambda V^T\|_F < 10^{-10}$; `test_04` enforces $\lambda_2 / 2 \le \phi(S^*) \le \sqrt{2 \lambda_2}$; `test_06` enforces $\alpha_{\text{GW}} \ge 0.87856$.

```bash
python3 -B -m unittest workspace/projects/05-spectral-graph-partitioner/test_spectral_partitioner.py -v
```

---

## 5. Benchmark Protocol

[`benchmark.py`](benchmark.py) evaluates two empirical scaling suites (`seed=42`):
- **Part 1 — Jacobi & Cheeger Sweep-Cut Scalability**: Planted bisection graphs over $N \in \{10, 16, 24, 32, 40\}$, comparing `cheeger_sweep_cut` conductance against 20 random balanced cuts and reporting `Time / N^3 (s)` asymptotic stability.
- **Part 2 — Goemans–Williamson SDP Max-Cut Approximation**: Reports `SDP Bound`, `GW Cut`, `Mean Trial`, `GW Ratio`, and runtime (`ms`) on $C_5$, $Q_3$, Petersen Graph, and a weighted Erdős–Rényi graph ($N=16$).

```bash
python3 -B workspace/projects/05-spectral-graph-partitioner/benchmark.py
```

---

## 6. Evaluation Criteria & Rubric

Passing requires **100% unit test pass rate** (`6/6` tests) and a total score $\ge 80/100$:

| Criterion | Max Points | Grading Standard |
| :--- | :---: | :--- |
| **Correctness & Algorithmic Invariants** | 35 | Jacobi orthogonality & reconstruction error $< 10^{-10}$; Cheeger bounds $\lambda_2/2 \le \phi(S^*) \le \sqrt{2\lambda_2}$ certified across families; Petersen & $C_5$ GW approximation ratio $\ge 0.87856$. |
| **Asymptotic & Empirical Scaling** | 25 | Empirical `Time / N^3` stabilization across $N \in [10, 40]$; Cheeger sweep-cut dominates random balanced partitions on planted bisections. |
| **Mathematical Documentation & Proofs** | 20 | Complete self-contained proofs of Courant–Fischer variational characterization, Cheeger lower/upper bounds, and Goemans–Williamson hyperplane rounding expectation. |
| **Edge Cases & Pure-Python Code Quality** | 20 | Pure Python 3.10+ stdlib only, type-annotated dataclasses (`CheegerSweepResult`, `MaxCutResult`), Cholesky jitter robustness, and clean handling of weighted/symmetric graphs. |
| **Total** | **100** | **Pass threshold: $\ge 80/100$ with zero failing tests** |

---

## 7. Deliverables

- [ ] [`spectral_partitioner.py`](spectral_partitioner.py): Complete Cyclic Jacobi eigensolver, Laplacian builders, Cheeger sweep cut, $k$-way spectral clustering, and Goemans–Williamson SDP solver.
- [ ] [`test_spectral_partitioner.py`](test_spectral_partitioner.py): Passing `unittest` suite across all 6 tests.
- [ ] [`benchmark.py`](benchmark.py): Clean exit-0 eigensolver scaling and GW Max-Cut ratio log.
- [ ] Concise analytical note summarizing why the barbell graph exhibits small $\lambda_2$ and how the $D^{-1/2} y^{(2)}$ scaling avoids degree-bias in sweep cuts.

---

## 8. Skills Demonstrated

- **Algorithmic Skills**: Spectral graph theory, Rayleigh–Ritz variational bounds, Cheeger sweep cuts, semidefinite programming relaxations, randomized hyperplane rounding, Cholesky matrix factorization.
- **Systems Engineering Skills**: Numerical stability in pure-Python matrix rotations (`1e-13` tolerance), oblique manifold optimization, brute-force oracle verification, deterministic seeded experimentation.
- **Related Engineering Domains**: Scientific computing, Electronic Design Automation (EDA) netlist placement, distributed graph partitioning, continental routing overlays.

---

## 9. Two-Month Roadmap Fit & File Organization

- **Catalog Reference**: [`docs/projects-catalog.md`](../../../docs/projects-catalog.md)
- **Two-Month Schedule Placement**: **Post-Two-Month Track (Weeks 13–16, Advanced Tier)** — deep mathematical synthesis following Stage 01 Approximation and Stage 02 Convex Hierarchies.
- **Prerequisites**: [`01-core-tda/approximation-algorithms/`](../../../01-core-tda/approximation-algorithms/README.md) (`01-approx`), [`02-advanced-tda/convex-hierarchies-sdp-and-sos/`](../../../02-advanced-tda/convex-hierarchies-sdp-and-sos/README.md) (`02-sdp-sos`), [`03-beyond-tda/branches/05-continuous-optimization-and-manifolds/`](../../../03-beyond-tda/branches/05-continuous-optimization-and-manifolds/README.md) (`03-opt`).

| File | Description |
| :--- | :--- |
| [`spectral_partitioner.py`](spectral_partitioner.py) | Pure Python Cyclic Jacobi eigensolver, Laplacian builders, Cheeger sweep-cut optimizer, $k$-way spectral clustering, and Goemans–Williamson SDP engine. |
| [`test_spectral_partitioner.py`](test_spectral_partitioner.py) | 6 unit tests verifying orthogonality, Courant–Fischer, barbell cuts, Cheeger bounds, SBM $k$-way recovery, and Goemans–Williamson ratios. |
| [`benchmark.py`](benchmark.py) | Empirical benchmark measuring $O(N^3)$ scaling, Cheeger conductance, and GW Max-Cut approximation ratios. |

```bash
# Run unit test suite
python3 -B -m unittest workspace/projects/05-spectral-graph-partitioner/test_spectral_partitioner.py -v

# Run empirical performance and approximation benchmark
python3 -B workspace/projects/05-spectral-graph-partitioner/benchmark.py
```
