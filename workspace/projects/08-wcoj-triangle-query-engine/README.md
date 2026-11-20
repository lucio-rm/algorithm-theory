# Project 08: Worst-Case Optimal Join (WCOJ) Triangle & Cyclic Query Engine (`08-wcoj-triangle-query-engine/`)

> **Curriculum Integration**: [Branch 16 — Database Theory & Worst-Case Optimal Joins](../../../03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/README.md) | Reference Companion: [`worst_case_optimal_joins.py`](../../../03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/worst_case_optimal_joins.py)  
> **Industrial Systems Blueprint**: [Real-World Systems & Industrial Applications](../../../docs/industry-applications.md)  
> **Implementation**: Pure Python 3 Standard Library (`project.py`, zero external dependencies)

---

## 1. Algorithmic Overview & Theoretical Foundations

Traditional relational engines compile multi-way joins via trees of pairwise **binary joins** (for example, $(R(A,B) \bowtie S(B,C)) \bowtie T(A,C)$). On cyclic queries such as triangles, 4-cycles ($C_4$), and cliques, binary join plans are **provably asymptotically suboptimal**: even when the final output has size $0$ or $O(m^{3/2})$, every pairwise join order can materialize $\Omega(m^2)$ intermediate tuples.

This capstone builds a complete **Leapfrog Triejoin** (Veldhuizen, ICDT 2014) engine from scratch and benchmarks it head-to-head against a Binary Hash Join baseline on adversarial star, lollipop, and symmetric 3-hub instances:

1. **Atserias–Grohe–Marx (AGM) Bound via Dual Fractional Edge Cover LP (`compute_agm_bound`)**:  
   Given query variables $V$ and relations $R_e$ of cardinality $N_e$, solves the fractional edge cover linear program using a pure-Python Simplex tableau to certify the tight worst-case output upper bound:
   $$|Q(D)| \le \prod_{e \in E} |R_e|^{x_e^*}, \qquad \sum_{e \ni v} x_e^* \ge 1 \;\; \forall v \in V, \;\; x_e^* \ge 0.$$
   For the triangle query $Q_\Delta(A,B,C) = R(A,B) \bowtie S(B,C) \bowtie T(A,C)$ with $|R|=|S|=|T|=m$, the optimal cover $x^* = (1/2, 1/2, 1/2)$ gives $\mathrm{AGM}(Q_\Delta) = m^{3/2}$.

2. **Sorted Prefix Tries & Stateful `TrieIterator` (`SortedRelationTrie`, `TrieIterator`)**:  
   Deduplicates and indexes each relation in $O(|R| \log |R|)$ time into a hierarchical trie ordered along the global attribute sequence. Provides Veldhuizen's cursor interface:
   - `open()` / `up()` for trie depth traversal,
   - `key()` / `next()` / `at_end()` for level iteration,
   - `seek(target)` via **exponential galloping + binary search**, locating the smallest key $\ge \text{target}$ in $O(\log \Delta)$ comparisons without scanning skipped tuples.

3. **Multi-Way Leapfrog Ring Intersection (`leapfrog_init`, `leapfrog_next`, `leapfrog_seek`)**:  
   Coordinates $r$ participating iterators in cyclic key order at each global variable depth, advancing only the lagging iterator via `seek(x_max)` until all $r$ iterators reach consensus.

4. **Generic Backtracking Triejoin (`LeapfrogTrieJoin`)**:  
   Evaluates arbitrary full conjunctive queries (triangles, $C_4$, cliques, bowties, 3-hub joins) with **zero materialized intermediate relations** (`intermediate_tuples_materialized == 0`), matching the AGM bound up to logarithmic seek overhead $O(N^{\rho^*} \log N)$.

---

## 2. Adversarial Complexity Separation: Lollipop & Symmetric 3-Hub Graphs

To expose the $\Omega(m^2)$ vs. $O(m^{3/2} \log m)$ algorithmic gap, [`project.py`](project.py) implements three adversarial graph generators:

- **Adversarial Star ($K_{1, k}$)**: `0` triangles, $m = 2k$ directed edges, yet $E \bowtie E$ produces $k^2 = \Omega(m^2)$ wedges.
- **Adversarial Lollipop Graph (`build_adversarial_lollipop_graph`)**: Combines a star tail of $k$ leaves (inducing $\ge k^2 = \Omega(m^2)$ binary intermediate wedges) with a clique head of size $\lceil \sqrt{k} \rceil$ (producing $\Theta(m^{3/2})$ output triangles saturating the AGM bound).
- **Ngo–Porat–Ré–Rudra Symmetric 3-Hub (`build_three_hub_adversarial_relations`)**: Constructs $(R, S, T)$ each of size $2k$ such that **all three** binary join orders $(R \bowtie S)$, $(S \bowtie T)$, and $(R \bowtie T)$ blow up to $k^2$ intermediates while the final triangle output is empty ($\emptyset$).

### Verified Benchmark Output (`python3 workspace/projects/08-wcoj-triangle-query-engine/project.py`)

```text
[1] Adversarial Lollipop Graph Scaling (star_leaves=k, clique=ceil(sqrt(k)))
    k | Edges m | Triangles | AGM m^1.5 | BHJ Interm | WCOJ Interm | WCOJ Seeks | BHJ (ms) | WCOJ (ms)
--------------------------------------------------------------------------------------------
   50 |     158 |       336 |    1986.0 |       3058 |           0 |        678 |     2.14 |      2.19
  100 |     292 |       720 |    4989.7 |      11130 |           0 |       1354 |     6.26 |      4.21
  200 |     612 |      2730 |   15140.0 |      43570 |           0 |       4004 |    23.21 |     12.13
  400 |    1182 |      6840 |   40637.4 |     168460 |           0 |       9304 |    87.76 |     28.84

[2] Symmetric 3-Hub Adversarial Query (All 3 Binary Join Orders Blow Up)
  k=200 (|R|=|S|=|T|= 400): BHJ Interm=  40200 (18.75 ms) | WCOJ Interm=0, Seeks= 1000 (4.13 ms)
  k=500 (|R|=|S|=|T|=1000): BHJ Interm= 250500 (125.42 ms) | WCOJ Interm=0, Seeks= 2500 (11.51 ms)
```

---

## 3. Industrial Lineage

- **Relational & Datalog Engines**: LogicBlox (Aref et al., SIGMOD 2015) pioneered commercial deployment of Leapfrog Triejoin; TU Munich's **Umbra** compiles hybrid WCOJ/hash multi-way operators into native execution pipelines (Freitag et al., PVLDB 2020).
- **Graph Databases & Subgraph Pattern Matching**: **Graphflow** / **Kùzu** (Mhedhbi & Salihoglu, PVLDB 2019; Feng et al., CIDR 2023) deploy worst-case optimal multi-way cyclic joins for fraud ring, triangle, and k-clique detection without $\Omega(m^2)$ high-degree supernode blowup.
- **Query Optimizer Research Frontier**: **Free Join** (Wang, Willsey, Suciu, SIGMOD 2023) unifies binary hash joins and generic WCOJ into a single algebraic framework.

---

## 4. Running the Engine & Master Tests

```bash
# Run the adversarial Lollipop & 3-Hub WCOJ vs Binary Hash Join benchmarks
python3 workspace/projects/08-wcoj-triangle-query-engine/project.py

# Run all capstone unit tests (including TestProject08WCOJ)
python3 workspace/projects/test_all_projects.py -v
```
