# Sub-Branch 16.2: Structural Decompositions and Fractional Treewidth

**Parent Branch**: [`../`](../README.md) (Database Theory and Worst-Case Optimal Joins)  
**Classification**: Central Algorithmic Discipline  
**Difficulty**: Level 4 (Advanced Disciplinary Sub-Branch)

---

## 1. Hypergraph Structural Decompositions
While worst-case optimal joins eliminate intermediate blowup on dense relational instances, structural decompositions exploit sparsity and topological structure in the query hypergraph.

### 1.1 Hypertree Decompositions & Generalized Hypertree Width (ghw)
A generalized hypertree decomposition of hypergraph $\mathcal{H} = (\mathcal{V}, \mathcal{E})$ is a pair $(T, \chi, \lambda)$ where $T$ is a tree, $\chi(t) \subseteq \mathcal{V}$ are vertex bags, and $\lambda(t) \subseteq \mathcal{E}$ are edge covers such that:
1. For every edge $e \in \mathcal{E}$, there exists $t \in T$ with $e \subseteq \chi(t)$.
2. For every vertex $v \in \mathcal{V}$, the set $\{t \in T : v \in \chi(t)\}$ forms a connected subtree.
3. For every $t \in T$, the vertices $\chi(t)$ are covered by $\lambda(t)$: $\chi(t) \subseteq \bigcup_{e \in \lambda(t)} e$.

The width is $\max_{t \in T} |\lambda(t)|$. Deciding if $\text{ghw}(\mathcal{H}) \le k$ is NP-complete, but **fractional hypertree width** ($\text{fhw}$) relaxes $\lambda(t)$ to fractional edge covers and is tractable.

---

## 2. The Yannakakis Algorithm
For acyclic queries (queries with $\text{fhw}(\mathcal{H}) = 1$ under $\alpha$-acyclicity), Yannakakis (1981) evaluates the full join in $O(|D| + |\text{OUT}|)$ time using a two-pass semi-join reduction:
1. **Bottom-up pass**: Filter non-surviving tuples from leaves to root using semi-joins $R_u \leftarrow R_u \ltimes R_v$.
2. **Top-down pass**: Project consistent tuples back down the tree.
3. **Cartesian extension**: Output tuples without backtracking or intermediate explosion.

---

## 3. Recommended Readings
- Yannakakis (1981) — *Algorithms for Acyclic Database Schemes*. VLDB 1981.
- Gottlob, Leone, Scarcello (2002) — *Hypertree Decompositions and Tractable Queries*. JCSS 64(3).
- Grohe & Marx (2014) — *Constraint Solving via Fractional Edge Covers*. SODA 2006 / ACM TALG.
