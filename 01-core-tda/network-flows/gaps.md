# Curriculum Gap Analysis & Legacy Corrections (`01-core-tda/network-flows/gaps.md`)

**Subject**: `01.06 — Network Flows`  
**Compared Baselines**:
1. Official FIUBA TB024 Lectures (`15 - Redes de Flujo y Ford-Fulkerson.pptx`, `16 - Aplicaciones de Redes de Flujo.pptx`, `19a - Clase de Ejercitación III.pptx`), Guide (`tda/guia/6_networkFlow/`), RPL (`tda/rpl/6_redes/`), and Parcial 2 exams (`2_Parcial2/`).
2. Legacy `teoria/unidad_01_redes_flujo_tiempo_expandidas/` (audited in [`../../docs/audit/legacy-mathematics.md`](../../docs/audit/legacy-mathematics.md)).

---

## 1. Gaps in the Undergraduate FIUBA Material (`tda/`)

While the undergraduate FIUBA course provides strong practical training in modeling assignment, disjoint-path, and circulation problems via Ford-Fulkerson (`15_16_redes/`), it omits several foundational theoretical pillars required for graduate-level mastery:

| Topic | Undergraduate Coverage (`tda/`) | What Was Missing | How This Module Bridges the Gap |
| :--- | :--- | :--- | :--- |
| **Max-Flow Min-Cut Proof** | Stated as a fact (*"Teorema max flow min cut"*, Slide 44 of Lecture 15) and used to extract cuts from $G_f$. | Omit the net-flow across a cut lemma ($\lvert f \rvert = f^{\text{out}}(A) - f^{\text{in}}(A)$) and the 3-way equivalence proof $(i) \iff (ii) \iff (iii)$. | Full formal proof of Lemma 2.4, Corollary 2.5, and Theorem 10.1 in [`theory/fundamentals.md`](theory/fundamentals.md#101-the-max-flow-min-cut-theorem). |
| **Edmonds-Karp $O(VE^2)$ Proof** | Stated without proof (*"Teorema Edmonds-Karp: si se hace por BFS... es $O(V \cdot E^2)$"*, Slide 42 of Lecture 15). | No proof of BFS distance monotonicity $\delta_{f'}(s, v) \ge \delta_f(s, v)$ or critical-edge counting. | Complete inductive proof of Lemma 11.1 and Theorem 11.2 in [`theory/fundamentals.md`](theory/fundamentals.md#111-proof-of-ove2-time-for-edmonds-karp). |
| **Irrational Non-Termination** | Mentioned qualitatively (*"Puede demorar muchísimo, o ni siquiera converger!"*, Slide 42). | No explicit network construction showing how irrational capacities ($1, \phi, \phi^2$) cause infinite execution and suboptimal convergence. | Explicit Golden Ratio counterexample (Ford-Fulkerson / Zwick 1995) in Section 12.2 and Exercise 8. |
| **Dinic's Blocking-Flow & Push-Relabel** | Omitted entirely (only Ford-Fulkerson / Edmonds-Karp is taught; Slide 72 claims $O(EV)$ for Bipartite Matching without mentioning Hopcroft-Karp / Dinic $O(E\sqrt{V})$). | Level graphs $L_f$, blocking flows, current-arc invariant, unit-network $O(E\sqrt{V})$ proof, and Goldberg-Tarjan preflows/heights. | Complete theoretical derivation in Sections 8.3, 8.4, and 11.2, plus tested implementations `Dinic` and `PushRelabel` in [`python/network_flows.py`](python/network_flows.py). |
| **König's & Hall's Theorems** | Bipartite matching is modeled via max-flow, and Parcial 2 (`3_10-11-25_PC2.pdf`) asks for an approximation of weighted bipartite Vertex Cover without noting that bipartite Vertex Cover is solvable *exactly* in polynomial time! | Proof of König's Theorem ($\max \lvert M \rvert = \min \lvert C \rvert$) and constructive extraction of a minimum vertex cover from the residual cut; Hall's condition. | Full Max-Flow Min-Cut proof of König's and Hall's Theorems in Section 13.1, implemented in `bipartite_matching_and_vertex_cover`, and explored in Exercise 12. |
| **Minimum-Cost Flow** | Omitted entirely from the undergraduate syllabus. | Cycle-canceling optimality criterion, Successive Shortest Path, and Johnson node potentials $\pi(v)$. | Complete theory in Section 13.6, `MinCostMaxFlow` in [`python/network_flows.py`](python/network_flows.py), and Exercises 15–16. |
| **Baseball Elimination** | Omitted from the lecture slides and guide. | Non-trivial Min-Cut modeling where the cut capacity certifies mathematical elimination via averaging. | Full derivation in Section 13.4 and Exercise 14. |

---

## 2. Scientific Corrections to Legacy `teoria/unidad_01`

As documented in [`docs/audit/legacy-mathematics.md`](../../docs/audit/legacy-mathematics.md), the legacy `teoria/unidad_01_redes_flujo_tiempo_expandidas/` directory suffered from severe mathematical fabrications and scope contamination (`estilista` laundry/clothing references), all of which have been purged and corrected:

1. **Purged Fabricated Dantzig Quotation & Literacy Statistics**:  
   Removed the fabricated quote attributed to George Dantzig and the invented `< 0.8%` / `> 90%` PhD qualifying exam literacy claims.
2. **Purged `estilista` Contamination**:  
   Removed all references to wardrobe planning, dirty laundry baskets, washing machines, and non-separable bilinear "social memory" penalties $\sum_{t'<t} x_{i,t'} x_{i,t} \gamma^{t-t'}$ (which were falsely labeled as "block-separable quadratic circulations").
3. **Corrected Exercise 13 (False P-Completeness of Zero-Storage Dynamic Flow)**:  
   Legacy Exercise 13 claimed that zero-storage ($S_v = 0$) single-commodity dynamic flow requires non-linear "pressure threshold gates" and is uniquely hard. Section 13.7, [`python/network_flows.py`](python/network_flows.py), and Exercise 17 rigorously prove **Ford and Fulkerson's (1958) Temporally Repeated Flow Theorem**, showing that single-commodity Maximum Flow Over Time achieves the exact optimum in strongly polynomial time with **zero intermediate storage ($S_v = 0$)**!
4. **Purged Fabricated 3SUM Reduction (Legacy Exercise 16) and Off-Topic FRT Exercise (Legacy Exercise 17)**:  
   Replaced with genuine, mathematically verified Level 4 and Level 5 exercises on parametric minimum cuts, Hoffman's circulation theorem, dynamic flows over time, and DAG minimum path covers (Dilworth's Theorem).

---

## 3. Bridge to Stage 02 (`02.05 Dynamic & Nearly-Linear-Time Network Flows`)

Once you complete the Mastery Checklist in [`README.md`](README.md), advance to [`02-advanced-tda/dynamic-and-nearly-linear-flows/`](../../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md) to study:
- Continuous-time Quickest Transshipment (Hoppe & Tardos, 2000) vs. NP-hardness of Multicommodity Flows Over Time without storage (Hall, Hippler & Skutella, 2007).
- Electrical Flows, Graph Laplacians, and $\ell_2$- vs. $\ell_1$-Interior Point Methods culminating in the **$O(m^{1+o(1)} \log U \log C)$ exact Minimum-Cost Flow algorithm** of Chen et al. (FOCS 2022).
