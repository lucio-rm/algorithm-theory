# 01.06 — Network Flows and Circulations (`01-core-tda/network-flows/`)

**Stage**: `01-core-tda` (Core Theory of Algorithms)  
**Prerequisites**: [`00.3 Graph Foundations`](../../00-prerequisites/graph-foundations/README.md), [`01.02 Greedy Algorithms`](../greedy/README.md), [`01.05 Linear Programming`](../linear-programming/README.md)  
**Unlocks**: [`01.07 Reductions & Complexity`](../reductions-and-complexity/README.md), [`02.05 Dynamic & Nearly-Linear-Time Network Flows`](../../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md), [`03.01 Algorithmic Game Theory`](../../03-beyond-tda/algorithmic-game-theory/README.md)

---

## 1. Subject Overview

Network flow theory stands at the crossroads of **graph algorithms**, **polyhedral combinatorics**, and **linear programming duality**. Whereas shortest-path algorithms route a single unit of traffic along an optimal path and greedy algorithms commit irrevocably to local choices, **network flows** introduce a controlled mechanism for *reversible decisions*: the **residual graph** $G_f$ and backward residual arcs.

This module develops the complete mathematical and algorithmic edifice of static and dynamic network flows:
1. **The Ford-Fulkerson Method & Max-Flow Min-Cut Duality**: Residual networks, augmenting paths, the Integrality Theorem, and the constructive proof of the **Max-Flow Min-Cut Theorem** (Ford & Fulkerson, 1956; Elias, Feinstein & Shannon, 1956).
2. **Strongly Polynomial Max-Flow Algorithms**: Why unguided Ford-Fulkerson takes $\Omega(|f^*|)$ iterations on integer capacities and fails to terminate on irrational capacities (Zwick, 1995); **Edmonds-Karp** $O(V E^2)$ shortest-augmenting-path analysis; **Dinic's blocking-flow algorithm** in $O(V^2 E)$ and $O(E\sqrt{V})$ on unit networks; and **Goldberg-Tarjan Push-Relabel** preflows with height invariants in $O(V^2 E)$ / $O(V^3)$.
3. **Combinatorial Reductions to Max-Flow & Min-Cut**: Maximum Bipartite Matching, **König's Theorem**, **Hall's Marriage Theorem**, **Menger's Theorems** (edge-disjoint and vertex-disjoint paths via vertex splitting), **Project Selection** (Maximum Weight Closure), **Baseball Elimination**, and image segmentation.
4. **Circulations, Lower Bounds, and Minimum-Cost Flows**: Node supplies/demands, edge lower bounds $[L_e, C_e]$, Hoffman's circulation theorem, Klein's Cycle-Canceling algorithm, and **Successive Shortest Path with Johnson potentials**.
5. **Dynamic Flows Over Time**: Discrete **Time-Expanded Networks** $G_T$ and **Ford-Fulkerson Temporally Repeated Flows** (1958) achieving exact dynamic maximum flow in strongly polynomial time with *zero intermediate storage*—explicitly refuting and correcting the mathematical errors audited from the legacy `teoria/unidad_01` corpus.
6. **Bridge to the Research Frontier**: How classical combinatorial augmenting paths and interior-point barrier methods converged in **Chen, Kyng, Liu, Peng, Probst Gutenberg & Sachdeva (FOCS 2022)** to solve exact Minimum-Cost Flow in almost-linear time $O(m^{1+o(1)} \log U \log C)$.

---

## 2. Module File Guide

| Path | Description |
| :--- | :--- |
| [`theory/fundamentals.md`](theory/fundamentals.md) | Complete 15-part treatise covering Max-Flow Min-Cut, Edmonds-Karp, Dinic, Push-Relabel, Matching, Menger, Project Selection, Baseball Elimination, Circulations, Min-Cost Flow, Time-Expanded/Temporally Repeated Dynamic Flows, and self-assessment checkpoints. |
| [`exercises/problems.md`](exercises/problems.md) | **18 graded exercises (Levels 0–5)** with learning objectives, prerequisites, and progressive collapsible `<details>` hints—incorporating and elevating all FIUBA `6_networkFlow` guide, RPL, and Parcial 2 problems alongside Kleinberg-Tardos and Ahuja-Magnanti-Orlin classics. |
| [`exercises/solutions.md`](exercises/solutions.md) | Complete mathematical proofs, cut-capacity invariants, complexity analyses, and executable Python 3 solutions for all 18 exercises. |
| [`python/network_flows.py`](python/network_flows.py) | Pure Python 3 (standard library only) implementations of `EdmondsKarp`, `Dinic`, `PushRelabel`, `MinCostMaxFlow`, `bipartite_matching`, `max_weight_closure`, `circulation_with_demands_and_lower_bounds`, and `time_expanded_max_flow` with automated verification tests. |
| [`references.md`](references.md) | Verified primary research papers (1931–2024) and graduate textbooks with DOIs and canonical mappings. |
| [`gaps.md`](gaps.md) | Audit of undergraduate curriculum omissions and scientific corrections to legacy `unidad_01`. |

---

## 3. Prerequisite & Unlock Map

```mermaid
flowchart LR
    G["00.3 Graph Foundations\n(BFS, DFS, Dijkstra, Bellman-Ford)"] --> NF["01.06 Network Flows\n(Max-Flow, Min-Cut, Matching,\nCirculations, Min-Cost Flow)"]
    GR["01.02 Greedy Algorithms\n(Exchange Arguments)"] --> NF
    LP["01.05 Linear Programming\n(Strong Duality, Total Unimodularity)"] --> NF
    NF --> RED["01.07 Reductions & Complexity\n(P vs NP Boundary)"]
    NF --> ADV["02.05 Dynamic & m^{1+o(1)} Flows\n(Electrical Flows, Interior-Point)"]
    NF --> AGT["03.01 Algorithmic Game Theory\n(Market Clearing & Fisher Equilibria)"]
```

---

## 4. Mastery Checklist

Before advancing to [`01.07 Reductions & Complexity`](../reductions-and-complexity/README.md) or [`02.05 Dynamic & Nearly-Linear-Time Network Flows`](../../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md), verify that you can perform every item below from memory in your physical notebook:

- [ ] **Naive Failure Analysis**: Draw the 4-vertex zig-zag flow network and show why greedy path packing without backward residual edges gets stuck at $|f|=1$ when $|f^*|=2$.
- [ ] **Residual Graph Mechanics**: Given a flow $f$ on $G=(V,E,c)$, construct $G_f=(V,E_f,c_f)$ with both forward capacities $c(e)-f(e)$ and backward capacities $f(e)$, and prove why pushing $\Delta$ along a backward arc $(v,u)$ corresponds to *canceling* previously routed flow on $(u,v)$ while preserving flow conservation.
- [ ] **Max-Flow Min-Cut Proof**: Prove all three implications $(i) \implies (ii) \implies (iii) \implies (i)$ of the Max-Flow Min-Cut Theorem, including the exact net-flow lemma $|f| = f^{\text{out}}(A) - f^{\text{in}}(A)$ across any $s$-$t$ cut $(A,B)$.
- [ ] **Edmonds-Karp Monotonicity Proof**: Prove by induction on the number of BFS augmentations that $\delta_f(s,v)$ never decreases, and deduce that each edge can become critical at most $|V|/2$ times, yielding $O(VE^2)$ time.
- [ ] **Dinic's Blocking Flow**: Explain the BFS level graph $L_f$, why the current-arc pointer advances at most $O(E)$ times per phase, and why Dinic runs in $O(E\sqrt{V})$ time on unit-capacity networks (such as bipartite matching).
- [ ] **Push-Relabel Invariants**: State the preflow relaxation $e_f(v) \ge 0$ and the height invariant $h(u) \le h(v) + 1$ for all $(u,v) \in E_f$, and explain why $h(s)=|V|, h(t)=0$ prevents any $s$-$t$ augmenting path in $G_f$.
- [ ] **Graph & Scheduling Reductions**: Formulate Maximum Bipartite Matching, Minimum Vertex Cover on bipartite graphs (König's Theorem), Edge- and Vertex-Disjoint Paths (Menger's Theorem via vertex splitting $v_{\text{in}} \to v_{\text{out}}$), Project Selection (Max-Weight Closure), and Baseball Elimination as max-flow/min-cut instances.
- [ ] **Circulations with Lower Bounds**: Transform a network with node demands $d(v)$ and edge bounds $L_e \le f(e) \le C_e$ into a standard $s^*$-$t^*$ max-flow instance by pre-saturating $L_e$ and adjusting demands $d'(v) = d(v) + \sum_{e \in \delta^+(v)} L_e - \sum_{e \in \delta^-(v)} L_e$.
- [ ] **Minimum-Cost Flow**: Derive the Successive Shortest Path algorithm using Johnson node potentials $\pi(v)$ so that reduced costs $c_\pi(u,v) = c(u,v) + \pi(u) - \pi(v) \ge 0$ allow Dijkstra augmentations.
- [ ] **Dynamic Flows Over Time**: Construct the time-expanded graph $G_T$ and prove Ford and Fulkerson's (1958) theorem that temporally repeated flows maximize $s$-$t$ flow over horizon $T$ in strongly polynomial time with zero intermediate node storage.
