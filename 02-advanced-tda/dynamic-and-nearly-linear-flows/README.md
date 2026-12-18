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
2. **Continuous-Combinatorial Revolution ($m^{1+o(1)}$ Solvers)**: Beginning with the breakthrough **Spielman–Teng (2004)** nearly-linear time Symmetric Diagonally Dominant (SDD) Laplacian solver, network flow problems are recast as minimizing quadratic Dirichlet energy (electrical flows). Combining electrical flows with Multiplicative Weights Updates (MWU) (**Christiano et al., STOC 2011**), $\ell_1$-interior point methods (**van den Brand et al., STOC 2021**), and dynamic cycle data structures culminated in the celebrated **Chen, Kyng, Liu, Peng, Probst Gutenberg & Sachdeva (FOCS 2022)** $m^{1+o(1)} \log U \log C$ almost-linear time randomized Minimum Cost Flow algorithm (subsequently derandomized in FOCS 2023 by van den Brand et al.).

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
$$B_{v, e} = \begin{cases} +1 & \text{if } v \text{ is the tail } u \text{ of } e = (u, v) \\ -1 & \text{if } v \text{ is the head } v \text{ of } e = (u, v) \\ 0 & \text{otherwise} \end{cases}$$
Let $C = \text{diag}(c) \in \mathbb{R}^{E \times E}$ be the diagonal conductance matrix. The **Graph Laplacian** $L \in \mathbb{R}^{V \times V}$ is:
$$L = B C B^T = \sum_{e = (u,v)} c_e (e_u - e_v)(e_u - e_v)^T$$
- $L$ is symmetric, positive semidefinite ($L \succeq 0$), and has rank $n - 1$ on connected graphs.
- Its null space is spanned by the all-ones vector: $\ker(L) = \text{span}(\mathbf{1})$.

**Definition 3.3 (Electrical Flow & Potentials).** Given an external current demand vector $b \in \mathbb{R}^V$ with $\sum_v b_v = 0$ (e.g., $b_s = F, b_t = -F$):
1. **Node Potentials $\phi \in \mathbb{R}^V$**: Satisfy the Poisson equation $L \phi = b$. Since $\ker(L) = \text{span}(\mathbf{1})$ on a connected graph, the solutions are unique up to an additive constant shift:
   $$L \phi = b \iff \phi = L^\dagger b + \alpha \mathbf{1} \quad (\alpha \in \mathbb{R}),$$
   where $L^\dagger$ is the Moore–Penrose pseudoinverse of $L$ (giving the canonical zero-mean potential $\phi = L^\dagger b$).
2. **Currents $f \in \mathbb{R}^E$**: Defined by Ohm's Law (invariant under adding $\alpha \mathbf{1}$ to $\phi$):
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
   - Flow entering edge $e = (v_{j-1}, v_j)$ at time $\theta$ (sent from $s$ during $[0, T - \tau(P_i)]$, hence departing $v_{j-1}$ during $[\tau(P_i[s, v_{j-1}]),\, T - \tau(P_i[v_{j-1}, t])]$ where $\tau(P_i[v_{j-1}, t]) = \tau_e + \tau(P_i[v_j, t])$) is:
     $$f_e(\theta) = \sum_{i : e \in P_i} \gamma_i \cdot \mathbf{1}_{[\tau(P_i[s, v_{j-1}]), \; T - \tau(P_i[v_{j-1}, t])]}(\theta)$$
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

The breakthrough of **Chen, Kyng, Liu, Peng, Probst Gutenberg & Sachdeva (FOCS 2022)** solved directed Minimum Cost Flow in randomized $m^{1+o(1)} \log(U) \log(C)$ time (derandomized in FOCS 2023) by combining:
1. An $\ell_1$-regularized interior point method requiring $\tilde{O}(m)$ iterations (amortizing total update cost across all iterations).
2. At each iteration, the IPM step reduces to finding an approximate **Minimum Ratio Cycle** (a directed cycle minimizing $\frac{\langle g, \Delta \rangle}{\|\Delta\|_{\ell}}$).
3. A dynamic data structure maintaining expander hierarchies and low-stretch spanning trees that finds and routes minimum-ratio cycles in amortized $m^{o(1)}$ time per iteration, giving total runtime $\tilde{O}(m) \cdot m^{o(1)} = m^{1+o(1)}$.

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
| **van den Brand et al. (STOC 2021)** | Dense Bipartite Matching / Min-Cost Flow | $\tilde{O}((m + n^{1.5}) \log U)$ via $\ell_1$-IPM | **Exact Min-Cost Flow** |
| **Chen et al. (FOCS 2022)** | Directed Min-Cost Flow / Max-Flow | **$m^{1+o(1)} \log(U)\log(C)$** (rand.; det. FOCS 2023) | **Exact Global Optimum** |

---

## 7. Limitations

1. **Storage at Nodes ($h_v > 0$)**: When vertices are permitted intermediate storage ($h_v > 0$ with holding costs), the flow over time problem no longer decomposes into simple temporally repeated paths and requires time-expanded networks or condensed event-based LPs.
2. **Earliest Arrival Flows**: If we demand an earliest arrival flow (a single dynamic flow that simultaneously maximizes net arrival at *every* moment $\theta \in [0, T]$), temporally repeated flows fail, and polynomial-time algorithms require successive min-cost circulations (Gale 1959, Minieka 1973).
3. **Multi-Commodity Dynamic Flows**: Dynamic flows with multiple independent commodities sharing edge capacities are **NP-hard** even with zero storage (Hall, Hippler & Skutella, *Math. Program.* 2007).

---

## 8. Known Lower Bounds

1. **Dynamic $s$-$t$ Reachability and Max-Flow OMv Lower Bound (Henzinger et al., *STOC* 2015)**:
   Under the Online Matrix-Vector Multiplication ($\text{OMv}$) conjecture, any dynamic algorithm maintaining $s$-$t$ connectivity or maximum flow in a directed graph over $\Theta(n^2)$ edge updates and queries requires **$\Omega(n^{1 - o(1)})$ amortized time per operation**, or $\Omega(n^{3 - o(1)})$ total time across $\Theta(n^2)$ operations.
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

## 12. Graded Exercises (Levels 0–5)

The complete pedagogical suite of **15 standardized exercises** with detailed mathematical proofs, progressive `<details>` hints, and pure Python verification tests is organized in dedicated files:

- **Problem Set**: [`exercises/problems.md`](exercises/problems.md) — 15 exercises spanning Levels 0 through 5 (1 L0, 1 L1, 5 L2, 5 L4, 3 L5).
- **Complete Solutions**: [`exercises/solutions.md`](exercises/solutions.md) — Full step-by-step proofs, induction derivations, and executable verification harnesses.
- **Student Workspace**: [`workspace/my-solutions/02-advanced-tda/`](../../workspace/my-solutions/02-advanced-tda/) — Active worksheets for independent problem solving.
