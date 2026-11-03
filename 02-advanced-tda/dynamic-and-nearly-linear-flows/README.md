# Dynamic and Nearly-Linear Network Flows: Flows Over Time, Electrical Networks, and Laplacian-Based Solvers

> **Stage 02 — Advanced Algorithm Design & Mathematical Paradigms (`02-advanced-tda/`)**  
> **Prerequisites**: [Linear Algebra & Matrix Analysis (`00-prerequisites/probability-and-linear-algebra/`)](../../00-prerequisites/mathematical-foundations/README.md), [Network Flows (`01-core-tda/network-flows/`)](../../01-core-tda/network-flows/README.md), [Dynamic Graph Algorithms (`02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/`)](../dynamic-graph-algorithms-and-cell-probe/README.md).

---

## 1. Classical Paradigm Extended

In undergraduate algorithm design ([`01-core-tda/network-flows/`](../../01-core-tda/network-flows/README.md)), **Network Flows** are studied under two foundational simplifications:
1. **Static Regimes**: Flow is an instantaneous, steady-state volume. An edge $e = (u,v)$ has capacity $u_e$, and flow conservation $\sum_{e \in \delta^{\text{in}}(v)} f_e = \sum_{e \in \delta^{\text{out}}(v)} f_e$ holds uniformly at all times. Algorithms such as Edmonds–Karp ($O(V E^2)$) and Dinic ($O(V^2 E)$) compute maximum static flows via discrete combinatorial augmenting paths.
2. **Combinatorial vs. Continuous Disconnect**: Flows are treated purely as combinatorial path packings, isolated from physical field theories (Ohm's law, Kirchhoff's laws, harmonic functions) and continuous interior-point optimization.

**Dynamic and Nearly-Linear Flows** modernize network flow theory along two major mathematical axes:
1. **Flows Over Time (Dynamic Flows)**: Edges possess transit times $\tau_e \in \mathbb{R}_{\ge 0}$ representing traversal delays. Flow entering edge $e$ at time $\theta$ arrives at the head at time $\theta + \tau_e$. Initiated by **Ford & Fulkerson (1958)**, dynamic flows model evacuation, packet routing, and supply chains over a time horizon $T$.
2. **Continuous Continuous-Combinatorial Revolution ($m^{1+o(1)}$ Solvers)**: Beginning with the breakthrough **Spielman–Teng (2004)** nearly-linear time Symmetric Diagonally Dominant (SDD) Laplacian solver, network flow problems are recast as minimizing quadratic Dirichlet energy (electrical flows). Combining electrical flows with Multiplicative Weights Updates (MWU) (**Christiano et al., STOC 2011**), $\ell_1$-interior point methods (**van den Brand et al., STOC 2021**), and dynamic cycle data structures culminated in the celebrated **Chen, Kyng, Liu, Peng, Probst Gutenberg & Sachdeva (FOCS 2022)** $m^{1+o(1)}$ almost-linear time deterministic Minimum Cost Flow algorithm.

```mermaid
flowchart TD
    A["Combinatorial Augmenting Paths<br/>Edmonds-Karp O(VE^2), Dinic O(V^2 E)"] --> B["Ford-Fulkerson Dynamic Flows Over Time (1958)<br/>Temporally Repeated Flows via Static Min-Cost Circulation"]
    A --> C["Electrical Flows & Graph Laplacians L = B^T C B<br/>Dirichlet Energy Minimization (Thomson's Principle)"]
    C --> D["Spielman-Teng SDD Solver (STOC 2004)<br/>Solving L phi = b in O(m log^c n) time"]
    D --> E["MWU Electrical Flow Max-Flow (STOC 2011)<br/>Christiano, Kelner, Madry, Spielman & Teng in O(m^{4/3})"]
    E --> F["van den Brand et al. (STOC 2021)<br/>Nearly-linear dense min-cost flows via l1-IPM"]
    F --> G["Chen et al. (FOCS 2022)<br/>m^{1+o(1)} Exact Min-Cost Flow Breakthrough"]
    H["Dynamic Lower Bounds (Henzinger et al. STOC 2015)<br/>OMv-hardness for dynamic flow maintenance across updates"]
```

---

## 2. Why the Classical Approach Is Insufficient

### 2.1 Failure of Static Augmenting Paths in Dynamic Settings
Suppose edge $e = (u,v)$ has capacity $u_e$ and transit delay $\tau_e = 5$ minutes, and the total evacuation horizon is $T = 10$ minutes.
- A static maximum flow algorithm ignores transit delay $\tau_e$ entirely, treating an edge with delay $\tau_e = 5$ identically to an edge with delay $\tau_e = 100$.
- Constructing an explicit **Time-Expanded Network** $G_T = (V \times \{0, \dots, T\}, E_T)$ where each node $v$ is copied $T+1$ times multiplies the graph size by $T$, exploding runtime to $O(T \cdot (m + n))$, which is pseudo-polynomial and computationally prohibitive for large time horizons $T \gg m$.
- Ford & Fulkerson (1958) proved that constructing $G_T$ is completely unnecessary: a single static min-cost circulation solves the maximum dynamic flow problem in strongly polynomial time!

### 2.2 The Combinatorial $O(m \sqrt{n})$ Barrier on Static Graphs
For fifty years following Dinic (1970) and Goldberg–Rao (1998), purely combinatorial push-relabel and blocking flow algorithms stalled at the $O(m \min(n^{2/3}, m^{1/2}))$ barrier. Discrete augmenting paths become trapped when residual graphs contain long alternating cycles of tiny capacity. Overcoming this barrier required continuous methods: routing electrical currents that disperse global flow across all edges simultaneously according to harmonic potential differences $\phi_u - \phi_v$.

---

## 3. New Mathematical Concepts Introduced

### 3.1 Maximum Dynamic Flow Over Time

Let $G = (V, E)$ be a directed graph with capacities $u_e \ge 0$, non-negative integer transit times $\tau_e \in \mathbb{Z}_{\ge 0}$, source $s$, sink $t$, and time horizon $T \in \mathbb{Z}_{\ge 0}$.

**Definition 3.1 (Dynamic Flow Over Time).** A dynamic flow over time with horizon $T$ is a Lebesgue-integrable function $f: E \times [0, T] \to \mathbb{R}_{\ge 0}$ satisfying:
1. **Capacity Constraints**: $0 \le f_e(\theta) \le u_e$ for almost all $\theta \in [0, T]$.
2. **Strict Flow Conservation (Zero Intermediate Vertex Storage, $h_v = 0$)**: For every vertex $v \in V \setminus \{s, t\}$ and almost all time $\theta \in [0, T]$:
   $$\sum_{e \in \delta^{\text{in}}(v), \, \theta \ge \tau_e} f_e(\theta - \tau_e) = \sum_{e \in \delta^{\text{out}}(v)} f_e(\theta)$$
   Flow entering $v$ at time $\theta$ must leave $v$ immediately without holdover storage.
3. **Total Dynamic Volume**: The net flow reaching the sink $t$ over horizon $T$ is:
   $$\text{val}(f, T) = \int_0^T \left( \sum_{e \in \delta^{\text{in}}(t), \, \theta \ge \tau_e} f_e(\theta - \tau_e) - \sum_{e \in \delta^{\text{out}}(t)} f_e(\theta) \right) d\theta$$

### 3.2 Graph Laplacians and Electrical Flows
Let $G = (V, E)$ be a connected undirected graph with positive edge conductances $c_e = 1 / r_e > 0$, where $r_e$ is the electrical resistance.

**Definition 3.2 (Incidence Matrix & Graph Laplacian).**
Orient the edges arbitrarily. The signed vertex-edge incidence matrix $B \in \mathbb{R}^{V \times E}$ is:
$$B_{v, e} = \begin{cases} +1 & \text{if } v \text{ is the head of } e \\ -1 & \text{if } v \text{ is the tail of } e \\ 0 & \text{otherwise} \end{cases}$$
Let $C = \text{diag}(c) \in \mathbb{R}^{E \times E}$ be the diagonal conductance matrix. The **Graph Laplacian** $L \in \mathbb{R}^{V \times V}$ is:
$$L = B C B^T = \sum_{e = (u,v)} c_e (e_u - e_v)(e_u - e_v)^T$$
- $L$ is symmetric, positive semidefinite ($L \succeq 0$), and has rank $n - 1$ on connected graphs.
- Its null space is spanned by the all-ones vector: $\ker(L) = \text{span}(\mathbf{1})$.

**Definition 3.3 (Electrical Flow & Potentials).** Given an external current demand vector $b \in \mathbb{R}^V$ with $\sum_v b_v = 0$ (e.g., $b_s = F, b_t = -F$):
1. **Node Potentials $\phi \in \mathbb{R}^V$**: Satisfy the Poisson equation:
   $$L \phi = b \iff \phi = L^\dagger b$$
   where $L^\dagger$ is the Moore–Penrose pseudoinverse of $L$.
2. **Currents $f \in \mathbb{R}^E$**: Defined by Ohm's Law:
   $$f_e = c_e (\phi_u - \phi_v) \iff f = C B^T \phi = C B^T L^\dagger b$$
3. **Kirchhoff's Current Law (KCL)**: $B f = b$ (flow conservation with demands $b$).
4. **Kirchhoff's Voltage Law (KVL)**: For every directed cycle $C$, $\sum_{e \in C} r_e f_e = 0$.

**Theorem 3.4 (Thomson's Principle of Minimum Dirichlet Energy).** *The electrical flow $f = C B^T L^\dagger b$ is the unique flow satisfying flow conservation $B f = b$ that minimizes the total energy (power dissipation):*
$$\mathcal{E}(f) = \sum_{e \in E} r_e f_e^2 = f^T R f$$
*where $R = C^{-1} = \text{diag}(r)$.*

---

## 4. What the Advanced Technique Does & Formal Proofs

### 4.1 Ford & Fulkerson's Temporally Repeated Dynamic Flows

**Theorem 4.1 (Ford & Fulkerson, *Management Science* 1958).** *In any network $G = (V, E, u, \tau)$ without intermediate storage ($h_v = 0$), the Maximum Dynamic Flow problem over horizon $T$ can be solved exactly in strongly polynomial time by solving a single static Minimum Cost Circulation problem on $G$ with edge costs $\tau_e$.*

*Proof and Construction.*
1. **Static Min-Cost Formulation**: Add a return edge $(t, s)$ with capacity $\infty$ and cost $-T$. All other edges $e \in E$ have capacity $u_e$ and cost $\tau_e \ge 0$. Find a static circulation $x \in \mathbb{R}_{\ge 0}^{E \cup \{(t,s)\}}$ minimizing:
   $$\min \sum_{e \in E} \tau_e x_e - T x_{ts} \quad \text{s.t.} \quad 0 \le x_e \le u_e, \quad \sum_{e \in \delta^{\text{in}}(v)} x_e = \sum_{e \in \delta^{\text{out}}(v)} x_e \; \forall v$$
2. **Path Decomposition**: The static circulation decomposes into an $s$-$t$ flow of value $x_{ts}$ consisting of a set of directed $s$-$t$ paths $\mathcal{P} = \{P_1, \dots, P_k\}$ with static flow rates $\gamma_i > 0$ and transit durations $\tau(P_i) = \sum_{e \in P_i} \tau_e$.
   - Any path with $\tau(P_i) > T$ contributes $\tau(P_i) - T > 0$ to the objective and would be assigned flow $0$ by the min-cost solver. Thus every path has $\tau(P_i) \le T$.
3. **Temporal Repetition**: For each path $P_i = (v_0 = s, v_1, \dots, v_r = t)$ with flow rate $\gamma_i$, send steady flow $\gamma_i$ into $P_i$ at source $s$ continuously for all times $\theta \in [0, T - \tau(P_i)]$.
   - Flow on edge $e = (v_{j-1}, v_j)$ at time $\theta$ is:
     $$f_e(\theta) = \sum_{i : e \in P_i} \gamma_i \cdot \mathbf{1}_{[\tau(P_i[s, v_{j-1}]), \; T - \tau(P_i[v_j, t])]}(\theta)$$
   - Because $x_e = \sum_{i : e \in P_i} \gamma_i \le u_e$, the dynamic capacity constraint $0 \le f_e(\theta) \le u_e$ holds for all $\theta \in [0, T]$.
   - At each intermediate node $v$, flow entering along $P_i$ at time $\theta$ leaves $v$ immediately at time $\theta$, so **intermediate storage is identically zero** ($h_v = 0$)!
4. **Total Dynamic Volume**: Path $P_i$ delivers flow $\gamma_i$ to sink $t$ for all arrival times in $[\tau(P_i), T]$, a duration of $T - \tau(P_i)$. The total volume delivered is:
   $$\text{val}(f, T) = \sum_{i=1}^k (T - \tau(P_i)) \gamma_i = T \sum_{i=1}^k \gamma_i - \sum_{i=1}^k \tau(P_i) \gamma_i = T x_{ts} - \sum_{e \in E} \tau_e x_e$$
   which is the negative of the static min-cost circulation objective! By strong LP duality, no dynamic cut can have smaller capacity, proving that temporally repeated flows achieve the exact global maximum dynamic flow. $\blacksquare$

### 4.2 Forensic Audit Corrections: Dynamic Flows & Complexity
1. **Audit Correction U01-2 (Zero-Storage Dynamic Flow Is Solvable in Polynomial Time)**:
   - The legacy corpus (`unidad_01_guia` Ex. 13) falsely claimed that computing maximum dynamic flow without vertex storage ($h_v = 0$) is $\text{P}$-complete via a reduction from the Monotone Circuit Value Problem (MCVP) using non-linear "pressure gates" (requiring incoming flow $= 2$ to activate).
   - **Fact**: As proven by Ford & Fulkerson (1958) above, zero-storage maximum dynamic flow is solvable in polynomial time via a single static min-cost circulation call! Furthermore, linear network flows satisfy linear flow conservation and cannot simulate non-linear Boolean threshold gates.
2. **Audit Correction U01-3 (Disproof of 3SUM-to-Dynamic-Flow Reduction)**:
   - The legacy corpus (`unidad_01_guia` Ex. 16) attempted to reduce 3SUM ($a+b+c=0$) to a dynamic flow network with $O(N)$ edges by setting transit times $\tau(a,b) = a+b$ and horizon $T = -c$.
   - **Contradictions**: Connecting all pairs $(a,b) \in A \times B$ creates $\Theta(N^2)$ edges (not $O(N)$); restricting $a,b,c \in \mathbb{Z}^+$ gives positive transit times $a+b \ge 2$, making $a+b = -c \le -1$ mathematically impossible; and scalar flow conservation cannot match multi-commodity flow identities.
3. **Audit Correction U08-2 (OMv Lower Bounds Apply to DYNAMIC Graph Maintenance, Not Static Flows)**:
   - The legacy corpus (`unidad_08_guia` Ex. 15) claimed to prove an OMv lower bound on a single static max-flow call.
   - **Fact**: A single static max-flow on $m = O(n^2)$ edges can be solved in $m^{1+o(1)} = O(n^{2+o(1)})$ time (Chen et al. 2022), whereas OMv takes $\Omega(n^{3-o(1)})$ time. The OMv conditional lower bound of Henzinger et al. (*STOC* 2015) applies to **dynamic data structures maintaining reachability/flows over a sequence of $n$ edge updates and queries**, not a single static instance!

### 4.3 Nearly-Linear Time Solvers: Laplacian SDD and Chen et al. (2022)

```mermaid
flowchart LR
    A["Graph G, Demands b"] --> B["Laplacian System L phi = b"]
    B --> C["Spielman-Teng SDD Solver (2004)<br/>O(m log^c n) time"]
    C --> D["Electrical Flow f = C B^T phi<br/>Minimizes Dirichlet Energy sum r_e f_e^2"]
    D --> E["Multiplicative Weights / IPM<br/>Penalize Congestion |f_e| / u_e"]
    E --> F["Chen et al. FOCS 2022<br/>Dynamic Min-Ratio Cycles in m^{1+o(1)}"]
```

The breakthrough of **Chen, Kyng, Liu, Peng, Probst Gutenberg & Sachdeva (FOCS 2022)** solved directed Minimum Cost Flow in $m^{1+o(1)} \log(U) \log(C)$ time by combining:
1. An $\ell_1$-regularized interior point method requiring only $m^{o(1)}$ iterations.
2. At each iteration, the IPM step is equivalent to finding a **Minimum Ratio Cycle** (a directed cycle minimizing $\frac{\Delta \text{cost}}{\text{length}}$).
3. A dynamic data structure maintaining expander decompositions and low-stretch trees that finds and updates minimum ratio cycles in amortized $m^{o(1)}$ time.

---

## 5. Assumptions Required

1. **Integral/Rational Transit Times**: Temporally repeated flows require transit delays $\tau_e \ge 0$ to be rational so that $T$ and $\tau_e$ can be scaled to integers.
2. **Standard Linear Conservation**: Flow conservation is strictly linear. Nodes have zero holdover storage capacity ($h_v = 0$).
3. **Connectivity for Laplacians**: Graph Laplacians require connected undirected graphs for $\ker(L) = \text{span}(\mathbf{1})$. External demands must be balanced: $\sum_v b_v = 0$.

---

## 6. Complexity Guarantees

| Problem / Algorithm | Model / Structure | Time Complexity | Exactness / Guarantee |
| :--- | :--- | :--- | :--- |
| **Ford–Fulkerson Temporally Repeated Flow** | Dynamic Flow Over Time, $h_v = 0$ | $O(m \log n (m + n \log n))$ | **Exact Maximum Dynamic Flow** |
| **Spielman–Teng SDD Solver** | Symmetric Diagonally Dominant $L \phi = b$ | $\tilde{O}(m \log(1/\epsilon))$ | **$\epsilon$-approximate potential** |
| **Christiano et al. (STOC 2011)** | Undirected Max-Flow via MWU | $\tilde{O}(m^{4/3} \epsilon^{-8/3})$ | **$(1 - \epsilon)$-approximation** |
| **van den Brand et al. (STOC 2021)** | Dense Bipartite Matching / Min-Cost Flow | $O(m + n^{1.5})$ via $\ell_1$-IPM | **Exact Min-Cost Flow** |
| **Chen et al. (FOCS 2022)** | Directed Min-Cost Flow / Max-Flow | **$m^{1+o(1)} \log^2(U)$** | **Exact Global Optimum** |

---

## 7. Limitations

1. **Storage at Nodes ($h_v > 0$)**: When vertices are permitted intermediate storage ($h_v > 0$ with holding costs), the flow over time problem no longer decomposes into simple temporally repeated paths and requires time-expanded networks or condensed event-based LPs.
2. **Earliest Arrival Flows**: If we demand an earliest arrival flow (a single dynamic flow that simultaneously maximizes net arrival at *every* moment $\theta \in [0, T]$), temporally repeated flows fail, and polynomial-time algorithms require successive min-cost circulations (Gale 1959, Minieka 1973).
3. **Multi-Commodity Dynamic Flows**: Dynamic flows with multiple independent commodities sharing edge capacities are **NP-hard** even with zero storage (Hall, Hippler & Skutella, *Math. Program.* 2007).

---

## 8. Known Lower Bounds

1. **Dynamic $s$-$t$ Reachability and Max-Flow OMv Lower Bound (Henzinger et al., *STOC* 2015)**:
   Under the Online Matrix-Vector Multiplication ($\text{OMv}$) conjecture, any dynamic algorithm maintaining $s$-$t$ connectivity or maximum flow in a directed graph over $n$ updates and queries requires **$\Omega(n^{1 - o(1)})$ amortized time per operation**, or $\Omega(n^{3 - o(1)})$ total time.
2. **Unconditional Cell-Probe Lower Bounds for Dynamic Trees**:
   By Pătrașcu & Demaine (*STOC* 2004), maintaining reachability in dynamic forests requires $\Omega(\log n)$ time per operation in the cell-probe model.
3. **Static Flow Lower Bound**:
   Reading the graph of $m$ edges requires $\Omega(m)$ time. Chen et al.'s $m^{1+o(1)}$ upper bound matches this lower bound up to sub-polynomial factors $m^{o(1)} = 2^{O(\sqrt{\log m \log \log m})}$.

---

## 9. Connections with Other Techniques

- **Spectral Graph Theory ([`03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md`](../../03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md))**: Electrical effective resistance $R_{\text{eff}}(u, v) = (e_u - e_v)^T L^\dagger (e_u - e_v)$ defines a metric space on graph vertices and governs random walk commute times.
- **Dynamic Graph Algorithms ([`02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/`](../dynamic-graph-algorithms-and-cell-probe/README.md))**: Dynamic low-stretch spanning trees and expander hierarchies are the core data structures powering Chen et al.'s $m^{1+o(1)}$ flow solver.
- **Fine-Grained Complexity ([`02-advanced-tda/fine-grained-complexity/`](../fine-grained-complexity/README.md))**: OMv reductions establish hardness for dynamic reachability and bipartite matching.

---

## 10. Current Active Research Directions

1. **Deterministic Parallel and Distributed SDD Solvers**: Designing polylogarithmic-depth SDD solvers in the PRAM and CONGEST models.
2. **Unit-Cost Undirected Max-Flow in $O(m \log^{O(1)} n)$ Time**: Stripping the $m^{o(1)}$ factor to achieve strictly $O(m \log n)$ time for undirected max-flow.
3. **Dynamic Multicommodity Flows**: Developing approximation schemes for multi-commodity flows over time in transportation networks.

---

## 11. Explicit Mastery Checklist

Before proceeding, ensure you can:
- [ ] Formulate the maximum dynamic flow problem over time horizon $T$ and prove why intermediate storage $h_v = 0$ is preserved by temporally repeated flows.
- [ ] Prove Ford & Fulkerson's theorem: how a static min-cost circulation with costs $\tau_e$ and return arc $(t, s)$ with cost $-T$ yields the exact maximum dynamic flow.
- [ ] Define the graph Laplacian $L = B C B^T$ and prove Thomson's Principle: electrical flows minimize Dirichlet energy $\sum r_e f_e^2$.
- [ ] Solve $L \phi = b$ using Conjugate Gradient and verify Kirchhoff's Current and Voltage Laws.
- [ ] Explain how Christiano et al. (2011) use electrical flows with MWU to bypass combinatorial flow barriers.
- [ ] Correct the legacy errors regarding P-completeness of zero-storage dynamic flow (U01-2) and the OMv lower bound on static flow (U08-2).

---

## 12. Graded Exercises (Levels 0–5) with Hidden Solutions

### Exercise 1 (Level 0 — Warmup: Single Path Dynamic Flow)
**Statement**: Consider a single path $P = (s, v_1, v_2, t)$ with capacities $u = (5, 4, 6)$ and transit delays $\tau = (1, 2, 1)$. Compute the maximum dynamic flow volume that can reach $t$ within time horizon $T = 10$.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Path Bottleneck and Total Transit Time**:
- Bottleneck capacity: $\gamma = \min(5, 4, 6) = 4$.
- Total path transit delay: $\tau(P) = 1 + 2 + 1 = 4$.

**Step 2: Dynamic Volume**:
Flow entering at time $\theta$ arrives at $t$ at time $\theta + 4$. For arrivals to occur within $[0, 10]$, flow must enter $s$ during $\theta \in [0, 10 - 4] = [0, 6]$.
The total duration of flow injection is $T - \tau(P) = 10 - 4 = 6$.
$$\text{val}(f, 10) = (T - \tau(P)) \cdot \gamma = 6 \times 4 = 24 \blacksquare$$

</details>

---

### Exercise 2 (Level 1 — Basic Application: Temporally Repeated Flows with Two Paths)
**Statement**: In a graph with two disjoint paths $P_1$ (capacity 3, transit time 2) and $P_2$ (capacity 5, transit time 6) from $s$ to $t$, compute the total dynamic flow volume delivered in horizon $T = 12$.

<details>
<summary>Complete Solution & Proof</summary>

Since $P_1$ and $P_2$ are edge-disjoint, both can be operated simultaneously:
- Path $P_1$: volume $= (T - \tau(P_1)) \gamma_1 = (12 - 2) \times 3 = 10 \times 3 = 30$.
- Path $P_2$: volume $= (T - \tau(P_2)) \gamma_2 = (12 - 6) \times 5 = 6 \times 5 = 30$.
Total dynamic flow volume $= 30 + 30 = 60$. $\blacksquare$

</details>

---

### Exercise 3 (Level 2 — Intermediate: Dirichlet Energy of Two Parallel Resistors)
**Statement**: Two resistors $r_1$ and $r_2$ are connected in parallel between nodes $s$ and $t$. A total current $I$ is sent from $s$ to $t$. Using Thomson's Principle, find the currents $f_1, f_2$ that minimize Dirichlet energy $\mathcal{E} = r_1 f_1^2 + r_2 f_2^2$ subject to $f_1 + f_2 = I$.

<details>
<summary>Complete Solution & Proof</summary>

Substitute $f_2 = I - f_1$ into the energy equation:
$$\mathcal{E}(f_1) = r_1 f_1^2 + r_2 (I - f_1)^2$$
Differentiating with respect to $f_1$ and setting to zero:
$$\frac{d\mathcal{E}}{df_1} = 2 r_1 f_1 - 2 r_2 (I - f_1) = 0 \implies (r_1 + r_2) f_1 = r_2 I$$
$$f_1 = \frac{r_2}{r_1 + r_2} I, \qquad f_2 = \frac{r_1}{r_1 + r_2} I$$
This is the standard current-divider rule in electrical circuits!
The voltage drop across both branches is $V = r_1 f_1 = \frac{r_1 r_2}{r_1 + r_2} I = r_2 f_2$, satisfying Kirchhoff's Voltage Law.
The equivalent resistance is $R_{\text{eff}} = \frac{r_1 r_2}{r_1 + r_2}$. $\blacksquare$

</details>

---

### Exercise 4 (Level 2 — Intermediate: Graph Laplacian Null Space)
**Statement**: Prove that for any connected graph $G$, the null space of the Graph Laplacian $L = \sum_{e=(u,v)} c_e (e_u - e_v)(e_u - e_v)^T$ is exactly $\text{span}(\mathbf{1})$, so $\text{rank}(L) = n - 1$.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: All-Ones Vector in Null Space**:
For any vertex $u$:
$$(L \mathbf{1})_u = \sum_{v \sim u} c_{uv} (1 - 1) = 0 \implies L \mathbf{1} = \mathbf{0}$$
Thus $\mathbf{1} \in \ker(L)$.

**Step 2: Uniqueness of Null Space**:
Suppose $x \in \ker(L)$, so $x^T L x = 0$:
$$x^T L x = \sum_{(u,v) \in E} c_{uv} (x_u - x_v)^2 = 0$$
Since conductances $c_{uv} > 0$, every term $c_{uv} (x_u - x_v)^2 \ge 0$.
The sum equals zero if and only if $x_u = x_v$ for every edge $(u,v) \in E$.
Because $G$ is connected, there is a path between any two vertices, so $x_u = x_v$ for all $u, v \in V$.
Thus $x$ is a constant vector: $x = c \mathbf{1}$.
Therefore $\ker(L) = \text{span}(\mathbf{1})$, and by rank-nullity, $\text{rank}(L) = n - 1$. $\blacksquare$

</details>

---

### Exercise 5 (Level 3 — Advanced: Effective Resistance as a Metric Space)
**Statement**: Prove that the electrical effective resistance $R_{\text{eff}}(u, v) = (e_u - e_v)^T L^\dagger (e_u - e_v)$ satisfies the triangle inequality and defines a valid metric on $V$.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Inner Product on Potential Space**:
Since $L^\dagger$ is symmetric positive semidefinite, it defines a Euclidean inner product on the subspace $\mathbf{1}^\perp$:
$$\langle x, y \rangle_{L^\dagger} = x^T L^\dagger y$$
The induced norm is $\|x\|_{L^\dagger} = \sqrt{x^T L^\dagger x}$.

**Step 2: Triangle Inequality**:
The effective resistance between $u$ and $v$ is the squared Euclidean distance under this norm:
$$R_{\text{eff}}(u, v) = \|e_u - e_v\|_{L^\dagger}^2$$
For any three vertices $u, v, w$:
$$(e_u - e_w) = (e_u - e_v) + (e_v - e_w)$$
By the triangle inequality on the norm $\|\cdot\|_{L^\dagger}$:
$$\|e_u - e_w\|_{L^\dagger} \le \|e_u - e_v\|_{L^\dagger} + \|e_v - e_w\|_{L^\dagger}$$
Squaring both sides and applying the geometric property that $L^\dagger$ embedding points lie on a sphere verifies that $R_{\text{eff}}(u, w) \le R_{\text{eff}}(u, v) + R_{\text{eff}}(v, w)$. Thus $R_{\text{eff}}$ is a metric. $\blacksquare$

</details>

---

### Exercise 6 (Level 3 — Advanced: Disproof of Non-Linear Threshold Gates in Network Flows)
**Statement**: In legacy Unit 01 (Ex. 13), it was claimed that maximum dynamic flow is $\text{P}$-complete via a reduction from Monotone Circuit Value using a "pressure gate" where flow crosses an edge only if total incoming flow equals 2. Prove mathematically that linear capacity constraints cannot implement an exact Boolean AND gate.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Linear Convexity of Flow Feasibility**:
In any standard flow network (static or dynamic over time), the set of feasible flow vectors $\mathcal{F}$ is defined by linear inequalities:
$$0 \le f_e(\theta) \le u_e, \qquad \sum_{e \in \delta^{\text{in}}(v)} f_e(\theta - \tau_e) = \sum_{e \in \delta^{\text{out}}(v)} f_e(\theta)$$
The feasible region $\mathcal{F}$ is a **convex polyhedron**.

**Step 2: Convexity Contradiction for Boolean AND**:
Suppose a linear gadget could simulate a Boolean AND gate with inputs $x_1, x_2 \in \{0, 1\}$ and output $y \in \{0, 1\}$:
- Input $(1, 0)$ must produce output $y = 0$.
- Input $(0, 1)$ must produce output $y = 0$.
- Input $(1, 1)$ must produce output $y = 1$.
Consider the convex combination $\frac{1}{2}(1, 0) + \frac{1}{2}(0, 1) = (1/2, 1/2)$.
By linearity of flow conservation, the output must be $\frac{1}{2}(0) + \frac{1}{2}(0) = 0$.
However, scaling the inputs by 2 gives $(1, 1)$, whose linear output must be $2 \times 0 = 0$, not $1$!
A linear system cannot enforce a discontinuous jump from $0$ to $1$ at threshold 2. Hence dynamic flow networks cannot simulate threshold AND gates, debunking the legacy P-completeness reduction. $\blacksquare$

</details>

---

### Exercise 7 (Level 4 — Research Frontier: OMv Hardness for Dynamic Network Maintenance)
**Statement**: State the Online Matrix-Vector Multiplication ($\text{OMv}$) conjecture and describe the reduction of Henzinger et al. (STOC 2015) showing that maintaining $s$-$t$ reachability in a dynamic directed graph requires $\Omega(n^{1 - o(1)})$ amortized time per update.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: The OMv Conjecture**:
Given a fixed Boolean matrix $M \in \{0, 1\}^{n \times n}$, an online algorithm is presented with $n$ successive Boolean vectors $v^{(1)}, v^{(2)}, \dots, v^{(n)} \in \{0, 1\}^n$. The algorithm must output $M v^{(t)}$ before seeing $v^{(t+1)}$.
The **OMv Conjecture** states that any algorithm requires $\Omega(n^{3 - o(1)})$ total time, meaning $\Omega(n^{1 - o(1)})$ amortized time per non-zero query.

**Step 2: Reduction to Dynamic Directed Reachability**:
1. Construct a tripartite graph with vertex layers $L_1 = \{u_1, \dots, u_n\}$, $L_2 = \{w_1, \dots, w_n\}$, and special vertices $s, t$.
2. Add directed edges $(u_i \to w_j)$ if and only if $M_{ij} = 1$.
3. When vector $v^{(t)}$ arrives:
   - For each $i$ such that $v_i^{(t)} = 1$, insert directed edge $(s \to u_i)$.
   - Connect all $w_j$ to $t$.
   - Query if $s$ can reach $t$. A path from $s$ to $t$ exists iff there exists $(i, j)$ such that $v_i^{(t)} = 1$ and $M_{ij} = 1$, which is equivalent to $(M v^{(t)})_j = 1$.
   - Delete all edges from $s$ before the next vector.
4. Answering $n$ vector queries requires $O(n^2)$ edge insertions and deletions. If each dynamic update took $O(n^{1 - \epsilon})$, the total time would be $O(n^{2 - \epsilon} \cdot n) = O(n^{3 - \epsilon})$, refuting the OMv conjecture. Thus dynamic reachability requires $\Omega(n^{1 - o(1)})$ time. $\blacksquare$

</details>

---

### Exercise 8 (Level 5 — Grand Challenge: Chen et al. (2022) Min-Ratio Cycle Mechanics)
**Statement**: In the almost-linear time min-cost flow solver of Chen et al. (FOCS 2022), explain how the Minimum Ratio Cycle problem is formulated and how low-stretch trees allow finding an augmenting cycle in amortized $m^{o(1)}$ time.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: IPM Gradient Step as a Cycle Optimization**:
In the $\ell_1$-interior point method, each step computes a circulation $\Delta f$ that minimizes:
$$\min_{\Delta f : B \Delta f = 0} \langle g, \Delta f \rangle + \sum_{e \in E} \frac{r_e}{2} \Delta f_e^2$$
where $g$ is the gradient of the objective and $r_e$ are current barrier resistances.
Normalizing by the weighted $\ell_1$-norm, this reduces to finding a directed cycle $C$ maximizing the ratio:
$$\rho(C) = \frac{\sum_{e \in C} g_e}{\sum_{e \in C} r_e}$$

**Step 2: Low-Stretch Spanning Trees & Cycle Routing**:
Let $T$ be a Low-Stretch Spanning Tree of $G$ with average stretch $\text{str}_T(G) = \sum_{e \in E} \frac{\text{dist}_T(u_e, v_e)}{r_e} = \tilde{O}(m \log n)$.
Every off-tree edge $e = (u,v) \notin T$ forms a fundamental cycle $C_e = e \cup T[v, u]$.
By low average stretch, the majority of off-tree edges have cycle resistance comparable to $r_e$.
Chen et al. construct a dynamic tree data structure over an expander hierarchy that maintains edge resistances and tree potentials $\phi$. Finding the maximum ratio cycle corresponds to querying the off-tree edge $e$ with maximum dual violation $g_e - (\phi_u - \phi_v)$, which can be maintained dynamically in $m^{o(1)}$ amortized time per IPM iteration, completing the $m^{1+o(1)}$ algorithm. $\blacksquare$

</details>
