# Database Theory & Worst-Case Optimal Joins — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins`  
**Companion Implementation**: `../worst_case_optimal_joins.py`  
**Distribution**: Exactly 7 problems across the 7-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 1, `Level 3`: 1, `Level 4`: 1, `Level 5`: 1, `Level 6`: 1).  
**Instructions**: Attempt each problem independently and record your derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: AGM Bound Analytical Evaluation for Triangle Query
- **Difficulty**: `Level 0`
- **Problem Focus**: Formulate and evaluate the Atserias-Grohe-Marx (AGM) inequality for the Triangle Query $Q_\Delta = R(A, B) \bowtie S(B, C) \bowtie T(A, C)$ with $|R| = |S| = |T| = N$.
- **Audit Criteria**: Fractional edge cover LP formulation, extreme point solution $x_R = x_S = x_T = 1/2$, and AGM bound proof $|Q_\Delta| \le N^{3/2}$.
- **Statement**:
  Consider three binary relations $R(A, B), S(B, C), T(A, C)$ each containing at most $N$ tuples.
  1. Formulate the fractional edge cover linear program over vertices $V = \{A, B, C\}$.
  2. Prove that the optimal fractional edge cover is $x^* = (1/2, 1/2, 1/2)$ with objective value $\rho^*(\mathcal{H}_\Delta) = 3/2$.
  3. Derive the AGM upper bound $|R \bowtie S \bowtie T| \le N^{3/2}$ and contrast this with the intermediate result size $O(N^2)$ produced by classical binary pairwise joins $(R \bowtie S) \bowtie T$.

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Prefix Trie Indexing & Binary-Search Seek Iterator
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the `LinearKeyIter` interface supporting `key()`, `next()`, `seek(target)`, and `at_end()` using binary search (`bisect_left`) over sorted trie keys.
- **Audit Criteria**: $O(\log d)$ seek complexity, proper handling of target boundary values, and end-of-iteration invariants.
- **Statement**:
  Given a set of tuples from relation $R$:
  1. Construct a prefix trie where each node maintains a sorted array of child keys.
  2. Implement `LinearKeyIter.seek(target)` using binary search such that `it.key() >= target` and `it.idx` is minimal.
  3. Verify that seeking past the maximum key sets `at_end() == True` without throwing exceptions.

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Exercise 3: Core Leapfrog Search Across Multiple Sorted Iterators
- **Difficulty**: `Level 2`
- **Problem Focus**: Implement the leapfrog search intersection algorithm (Todd L. Veldhuizen 2014) coordinating $k$ sorted iterators.
- **Audit Criteria**: Circular leapfrog stepping, min-key seeking to max-key, consensus condition detection, and worst-case comparison bound.
- **Statement**:
  Let $I_1, \dots, I_k$ be $k$ sorted iterators over universe $U$.
  1. Describe the leapfrog search invariant: at every iteration, the iterator with the minimum key leaps over intervening keys by seeking to the current maximum key.
  2. Prove that leapfrog search finds the exact set intersection $\bigcap_{i=1}^k \text{keys}(I_i)$ in at most $O(k \cdot \min_i |I_i| \cdot \log(\max_i |I_i|))$ comparisons.
  3. Write a Python function executing leapfrog search across 3 lists of integers and verify correct intersection.

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Exercise 4: Multi-Attribute Natural Join Execution via Leapfrog Triejoin
- **Difficulty**: `Level 3`
- **Problem Focus**: Implement the complete multi-attribute Leapfrog Triejoin engine across relations with arbitrary schemas under a global attribute ordering.
- **Audit Criteria**: Global attribute sequence projection, recursive trie traversal, and worst-case optimal output generation on triangle query.
- **Statement**:
  Given relations $R(A, B), S(B, C), T(A, C)$ representing edges in an undirected graph $G$:
  1. Establish the global attribute ordering $(A, B, C)$.
  2. Implement the recursive `LeapfrogTrieJoin` algorithm binding attributes level-by-level.
  3. Execute the join on a graph containing triangles and verify that all 3-cycles are identified correctly without materializing full Cartesian products.

---

## Level 4 — Advanced Reductions & Approximation Algorithms (1 Problem)

### Exercise 5: Fractional Edge Cover LP Solver for Arbitrary Hypergraph Schemas
- **Difficulty**: `Level 4`
- **Problem Focus**: Implement a dual simplex LP solver computing the optimal fractional edge cover and exact AGM bound for general conjunctive queries (such as 4-cycle and clique queries).
- **Audit Criteria**: Incidence matrix formulation, dual simplex pivoting, fractional optimal weights extraction, and bound calculation $\prod |R_i|^{x_i^*}$.
- **Statement**:
  Let $Q$ be the 4-cycle query $C_4: R(A, B) \bowtie S(B, C) \bowtie T(C, D) \bowtie U(A, D)$.
  1. Write down the hypergraph incidence matrix and fractional edge cover constraints.
  2. Prove that the optimal fractional edge cover has objective value $\rho^*(\mathcal{H}_{C_4}) = 2.0$.
  3. Solve the fractional edge cover LP programmatically and compute the AGM bound when each relation has size $N$.

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Exercise 6: Generalized Hypertree Decompositions and Treewidth Query Evaluation
- **Difficulty**: `Level 5`
- **Problem Focus**: Formulate Generalized Hypertree Decompositions (GHD) and prove the Yannakakis-style polynomial query evaluation bound $O(|D|^{\text{ghw}(Q)} + |Q(D)|)$.
- **Audit Criteria**: Tree decomposition axioms, fractional hypertree width $\text{fhtw}(Q)$, and tree-acyclic reduction.
- **Statement**:
  Let $Q$ be a conjunctive query with hypergraph $\mathcal{H} = (V, \mathcal{E})$.
  1. Define a Generalized Hypertree Decomposition $(T, (B_t)_{t \in V(T)}, (\chi_t)_{t \in V(T)})$.
  2. State the structural conditions: running intersection property and edge coverage property.
  3. Prove that acyclic queries ($\text{ghw} = 1$) can be evaluated in linear time $O(|D| + |Q(D)|)$ via the classical Yannakakis (1981) algorithm.

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Exercise 7: Dynamic Worst-Case Optimal Joins and Incremental Maintenance Barriers
- **Difficulty**: `Level 6`
- **Problem Focus**: Analyze the update-time barriers for dynamic worst-case optimal join maintenance under tuple insertions and deletions.
- **Audit Criteria**: Reductions from the Online Matrix-Vector Multiplication (OMv) conjecture and 3SUM conjecture; trade-offs between update time and triangle reporting time.
- **Statement**:
  In a dynamic relational database, tuples are inserted into or deleted from relations $R, S, T$.
  1. Formulate the conditional lower bound: under the OMv conjecture, no dynamic algorithm can maintain triangle queries with sublinear update time $O(N^{1/2 - \varepsilon})$ and sublinear query time.
  2. Implement an incremental prefix-trie update simulation supporting `insert_tuple` and `delete_tuple` while preserving sorted invariants for leapfrog iterators.
