# Practical Project 08: Worst-Case Optimal Join (WCOJ) Triangle & Cyclic Query Engine

**Identifier**: `08-wcoj-triangle-query-engine`  
**Project Tier**: `Intermediate`  
**Difficulty**: `Level 3`  
**Estimated Hours**: `9 hours`  
**Stage / Branch Alignment**: [Stage 03 Branch 16 — Database Theory & Worst-Case Optimal Joins (`03-dbtheory`)](../../../03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/README.md) × [Stage 01 — Divide & Conquer (`01-dyc`)](../../../01-core-tda/divide-and-conquer/README.md) × [Stage 01 — Linear Programming (`01-lp`)](../../../01-core-tda/linear-programming/README.md)  
**Two-Month Roadmap Subset**: `Optional Depth Elective (Week 7 in 5h/6h/day mode) / Post-Two-Month Track (Weeks 9–12)`  
**Language**: Pure Python 3.10+ standard library only (zero external dependencies)

---

## 1. Problem Statement & Motivation

Traditional relational query engines compile multi-way joins as trees of pairwise **binary joins**—for example, $(R(A,B) \bowtie S(B,C)) \bowtie T(A,C)$. On cyclic queries such as triangles ($Q_\Delta$), 4-cycles ($C_4$), and cliques, pairwise binary join plans are **provably asymptotically suboptimal**: even when the final output size is $0$ or $O(m^{3/2})$, every binary join order can materialize $\Omega(m^2)$ intermediate tuples.

This capstone implements Todd Veldhuizen's **Leapfrog Triejoin** (*ICDT* 2014) in [`project.py`](project.py) and benchmarks it head-to-head against a Binary Hash Join baseline on adversarial star, lollipop, symmetric 3-hub, and skewed $C_4$ instances:
- **Zero Intermediate Materialization**: Evaluates full conjunctive queries attribute-by-attribute across sorted prefix tries (`intermediate_tuples_materialized == 0`) using $O(1)$ extra query RAM.
- **AGM Optimal Bounds**: Certifies worst-case query output limits via a pure-Python Simplex LP solver over fractional edge covers (`compute_agm_bound`).

---

## 2. Mathematical Foundations & Algorithms

1. **Atserias–Grohe–Marx (AGM) Bound via Dual Fractional Edge Cover LP (`compute_agm_bound`)**:
   Given query variables $V$ and relations $R_e$ of cardinality $N_e$, the Simplex solver computes an optimal fractional edge cover $x^*$ satisfying:
   $$|Q(D)| \le \prod_{e \in E} |R_e|^{x_e^*}, \qquad \sum_{e \ni v} x_e^* \ge 1 \;\; \forall v \in V, \;\; x_e^* \ge 0.$$
   For the triangle query $Q_\Delta(A,B,C) = R(A,B) \bowtie S(B,C) \bowtie T(A,C)$ with $|R|=|S|=|T|=m$, the optimal fractional cover $x^* = (1/2, 1/2, 1/2)$ yields $\mathrm{AGM}(Q_\Delta) = m^{3/2}$ (strictly beating the $\Omega(m^2)$ binary join bound).

2. **Sorted Prefix Tries & Stateful `TrieIterator` (`SortedRelationTrie`, `TrieIterator`)**:
   Deduplicates and indexes each relation in $O(|R| \log |R|)$ time into a hierarchical prefix trie ordered along the global attribute sequence, exposing `open()`, `up()`, `key()`, `next()`, `at_end()`, and exponential-galloping + binary-search `seek(target)` in $O(\log \Delta)$ comparisons.

3. **Multi-Way Leapfrog Ring Intersection (`leapfrog_init`, `leapfrog_next`, `leapfrog_seek`)**:
   Maintains participating iterators in cyclic key order at each variable depth, advancing only the minimum-key iterator via `seek(x_max)` until all $r$ iterators align on a common key (`x_min == x_max`), achieving $O(N^{\rho^*} \log N)$ worst-case optimal evaluation inside `LeapfrogTrieJoin`.

4. **Adversarial Complexity Separation Generators**:
   - **Adversarial Star (`build_adversarial_star_graph`)**: `0` triangles on $m = 2k$ edges, yet $E \bowtie E$ produces $k^2 = \Omega(m^2)$ wedges.
   - **Adversarial Lollipop (`build_adversarial_lollipop_graph`)**: Star tail of $k$ leaves plus a clique head of size $\lceil \sqrt{k} \rceil$ producing $\Theta(m^{3/2})$ triangles while binary joins explode to $\Omega(m^2)$.
   - **Ngo–Porat–Ré–Rudra Symmetric 3-Hub (`build_three_hub_adversarial_relations`)**: **All three** pairwise join orders $(R \bowtie S)$, $(S \bowtie T)$, and $(R \bowtie T)$ blow up to $k^2$ intermediates while the triangle output is $\emptyset$.

### Verified Sample Benchmark Snippet

```text
[1] Adversarial Lollipop Graph Scaling (star_leaves=k, clique=ceil(sqrt(k)))
    k | Edges m | Triangles | AGM m^1.5 | BHJ Interm | WCOJ Interm | WCOJ Seeks | BHJ (ms) | WCOJ (ms)
--------------------------------------------------------------------------------------------
   50 |     158 |       336 |    1986.0 |       3058 |           0 |        678 |     2.14 |      2.19
  100 |     292 |       720 |    4989.7 |      11130 |           0 |       1354 |     6.26 |      4.21
  200 |     612 |      2730 |   15140.0 |      43570 |           0 |       4004 |    23.21 |     12.13
  400 |    1182 |      6840 |   40637.4 |     168460 |           0 |       9304 |    87.76 |     28.84
```

---

## 3. Evidence-Backed Real-World Relevance

| Organization / System | Engineering Domain | Documented Deployment & Verifiable Public Reference |
| :--- | :--- | :--- |
| **LogicBlox** | Enterprise Datalog & Predictive Analytics Engine | Pioneered commercial deployment of Leapfrog Triejoin for cyclic multi-way Datalog queries with worst-case optimal guarantees (Aref et al., *SIGMOD* 2015; Veldhuizen, *ICDT* 2014). |
| **TU Munich (`Umbra`)** | High-Performance Hybrid Relational DBMS | Compiles hybrid WCOJ and hash-join multi-way operators into native machine code for cyclic analytical workloads (Freitag et al., *PVLDB* 2020). |
| **`Graphflow` / `Kùzu` Graph DB** | Embedded Property Graph DBMS | Deploys worst-case optimal multi-way cyclic joins for triangle, $k$-clique, and fraud-ring subgraph matching without $\Omega(m^2)$ supernode blowup (Mhedhbi & Salihoglu, *PVLDB* 2019; Feng et al., *CIDR* 2023). |
| **UW Database Group (`Free Join`)** | Next-Generation Query Optimization | Algebraically unifies classical binary hash joins and generic WCOJ via factorized column plans (Wang, Willsey & Suciu, *SIGMOD* 2023). |

**Systems Engineering Trade-Offs**: Binary Hash Joins remain competitive or faster on acyclic/PK–FK tree joins because hash tables exploit flat sequential memory and vectorized probing, whereas WCOJ requires pre-sorted trie/CSR indices and shines when cyclic patterns encounter high-degree hub vertices.

**Primary Literature**:
- Atserias, A., Grohe, M., & Marx, D. (2013). *Size bounds and query plans for relational joins*. *SIAM J. Comput.*, 42(4), 1737–1767.
- Veldhuizen, T. L. (2014). *Triejoin: A simple, worst-case optimal join algorithm*. *ICDT* 2014, 96–106.
- Ngo, H. Q., Porat, E., Ré, C., & Rudra, A. (2018). *Worst-case optimal join algorithms*. *J. ACM*, 65(3), Article 16.

---

## 4. Testing Strategy

Automated verification in [`test_wcoj_triangle_query_engine.py`](test_wcoj_triangle_query_engine.py) (`TestProject08WCOJ`) spans all four [`integrative-project-design`](../../../.agents/skills/integrative-project-design/SKILL.md) tiers:

1. **Smoke / Minimal Inputs**: `test_empty_relations_and_single_edge_boundary` tests empty relations (`[]`) and single disjoint edge tuples; `test_trie_iterator_seek_and_leapfrog_primitives` validates single-attribute `seek`, `leapfrog_init`, `leapfrog_seek`, and `leapfrog_next`.
2. **Differential / Oracle Baseline Comparison**: `test_wcoj_matches_hash_join_on_triangles_and_4cycles` compares `LeapfrogTrieJoin` against `execute_binary_hash_join_plan` on directed $K_4$ (`24` triangles) and asymmetric cyclic $C_4$ (`6` tuples).
3. **Boundary & Pathological Cases**: `test_adversarial_star_and_lollipop_zero_blowup` and `test_symmetric_three_hub_and_agm_bound` verify zero-triangle star, lollipop, and all 3 join orders of Ngo–Porat–Ré–Rudra 3-hub relations; `test_self_loops_and_duplicate_tuples_deduplication` checks deduplication and self-loop triangles `(7, 7, 7)`.
4. **Structural Invariants**: Every query checks `intermediate_tuples_materialized == 0` for WCOJ vs. $\ge k^2$ intermediate explosion for Binary Hash Join, and `compute_agm_bound` certifies $x^* = (0.5, 0.5, 0.5)$ and $|Q(D)| \le \mathrm{AGM}$.

```bash
python3 -B -m unittest workspace/projects/08-wcoj-triangle-query-engine/test_wcoj_triangle_query_engine.py -v
```

---

## 5. Benchmark Protocol

[`benchmark.py`](benchmark.py) executes three scaling comparisons measuring wall-clock time (`ms`), intermediate tuples materialized, and `tracemalloc` peak extra query memory (`KB`):
- **Part 1 — Adversarial Lollipop Graph Scaling**: $k \in \{50, 100, 200, 300, 400\}$, verifying `WCOJ / (m^{1.5} log2 m)` stability and 0 materialized intermediates vs. $\Omega(m^2)$ BHJ blowup.
- **Part 2 — Symmetric 3-Hub Adversarial Query**: $k \in \{100, 200, 300, 400\}$ across all three BHJ join orders vs. WCOJ edges/sec throughput.
- **Part 3 — Skewed 4-Cycle ($C_4$) Scaling**: $k \in \{50, 100, 200, 300\}$ against the AGM $m^2$ bound.

```bash
python3 -B workspace/projects/08-wcoj-triangle-query-engine/benchmark.py
```

---

## 6. Evaluation Criteria & Rubric

Passing requires **100% unit test pass rate** (`6/6` tests) and a total score $\ge 80/100$:

| Criterion | Max Points | Grading Standard |
| :--- | :---: | :--- |
| **Correctness & Algorithmic Invariants** | 35 | Exact set parity with Binary Hash Join on $K_4$, $C_4$, lollipop, and self-loops; strictly `0` intermediate tuples materialized by WCOJ; exact fractional edge cover LP (`compute_agm_bound`). |
| **Asymptotic & Empirical Scaling** | 25 | `WCOJ / (m^{1.5} log2 m)` convergence on lollipop graphs; $O(1)$ extra query RAM in `tracemalloc` vs. $\Omega(m^2)$ BHJ memory growth on lollipop and 3-hub adversaries. |
| **Mathematical Documentation & Proofs** | 20 | Clear derivation of AGM fractional edge cover duality, why every binary join plan fails on 3-hub graphs, and galloping `seek` amortized intersection complexity. |
| **Edge Cases & Pure-Python Code Quality** | 20 | Pure Python 3.10+ stdlib only, type-annotated `SortedRelationTrie` / `TrieIterator`, duplicate-edge deduplication, and empty/self-loop boundary handling. |
| **Total** | **100** | **Pass threshold: $\ge 80/100$ with zero failing tests** |

---

## 7. Deliverables

- [ ] [`project.py`](project.py): Complete `SortedRelationTrie`, `TrieIterator`, `leapfrog_*`, `LeapfrogTrieJoin`, `compute_agm_bound`, `execute_binary_hash_join_plan`, and adversarial graph generators.
- [ ] [`test_wcoj_triangle_query_engine.py`](test_wcoj_triangle_query_engine.py): Passing `unittest` suite across all 6 tests.
- [ ] [`benchmark.py`](benchmark.py): Clean exit-0 benchmark log comparing WCOJ vs. Binary Hash Join across lollipop, 3-hub, and $C_4$ queries.
- [ ] Short analytical note proving why all 3 binary join orders materialize $\Omega(k^2)$ tuples on the Ngo–Porat–Ré–Rudra 3-hub relation while Leapfrog Triejoin runs in $O(k \log k)$.

---

## 8. Skills Demonstrated

- **Algorithmic Skills**: Worst-case optimal join execution (Leapfrog Triejoin), AGM fractional edge cover LP duality, exponential galloping + binary search, adversarial complexity lower-bound construction.
- **Systems Engineering Skills**: Prefix trie indexing, stateful cursor backtracking without materialization, differential query testing against hash-join baselines, `tracemalloc` query-memory profiling.
- **Related Engineering Domains**: Relational and Datalog database query engines, property-graph pattern matching, query optimizers.

---

## 9. Two-Month Roadmap Fit & File Organization

- **Catalog Reference**: [`docs/projects-catalog.md`](../../../docs/projects-catalog.md)
- **Two-Month Schedule Placement**: **Optional Depth Elective (Week 7 in `5h/day` and `6h/day` scenarios)** (`optional_advanced` / `recommended_depth`), or **Post-Two-Month Track Phase 1 (Weeks 9–12, Intermediate Tier)**.
- **Prerequisites**: [`01-core-tda/divide-and-conquer/`](../../../01-core-tda/divide-and-conquer/README.md) (`01-dyc`), [`01-core-tda/linear-programming/`](../../../01-core-tda/linear-programming/README.md) (`01-lp`), [`03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/`](../../../03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/README.md) (`03-dbtheory`).

| File | Description |
| :--- | :--- |
| [`project.py`](project.py) | Pure-Python Leapfrog Triejoin engine, `SortedRelationTrie`, `TrieIterator`, AGM Simplex LP solver, Binary Hash Join baseline, and adversarial graph builders. |
| [`test_wcoj_triangle_query_engine.py`](test_wcoj_triangle_query_engine.py) | 6 unit tests verifying iterator/leapfrog primitives, $K_4$/$C_4$ oracle equivalence, star/lollipop/3-hub blowup avoidance, empty boundaries, and self-loops. |
| [`benchmark.py`](benchmark.py) | 3-part benchmark comparing WCOJ vs. Binary Hash Join scaling and `tracemalloc` peak memory on lollipop, 3-hub, and $C_4$ instances. |

```bash
# Run unit test suite
python3 -B -m unittest workspace/projects/08-wcoj-triangle-query-engine/test_wcoj_triangle_query_engine.py -v

# Run adversarial Lollipop, 3-Hub, and C_4 scaling benchmark
python3 -B workspace/projects/08-wcoj-triangle-query-engine/benchmark.py
```
