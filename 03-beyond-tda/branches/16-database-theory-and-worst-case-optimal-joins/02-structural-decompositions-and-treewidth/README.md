# Sub-Branch 16.2: Structural Decompositions and Fractional Hypertree Width

> **Parent Treatise**: [Branch 16 Monograph](../../16-database-theory-and-worst-case-optimal-joins.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`worst_case_optimal_joins.py`](../worst_case_optimal_joins.py) (`TrieNode`, `RelationTrie`, `LeapfrogTrieJoin`)  
> **Exercise Suite**: [`problems.md`](../exercises/problems.md) (Exercises 3, 5) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

While worst-case optimal join algorithms (WCOJ) prevent catastrophic polynomial blowups on dense cyclic queries (such as triangles or cliques), they are oblivious to the topological structure of sparse or tree-like queries. For example, on a long path query $R_1(A_1, A_2) \bowtie R_2(A_2, A_3) \dots \bowtie R_k(A_k, A_{k+1})$, WCOJ treats the query as a general hypergraph with fractional edge cover $\rho^* \approx k/2$, predicting a runtime of $O(N^{k/2})$. 

However, path queries are **$\alpha$-acyclic**: they can be arranged into a tree structure where variables only interact locally. For acyclic queries, the seminal **Yannakakis algorithm** (1981) solves the join in linear time $O(N + |\text{OUT}|)$, completely independent of the path length $k$. 

To bridge cyclic and acyclic queries, modern database theory uses **Fractional Hypertree Decompositions (FHD)**. By grouping variables into bags that form a tree and covering each bag with fractional edge covers, the **fractional hypertree width ($\text{fhw}$)** characterizes the exact boundary of tractable query evaluation: any conjunctive query can be solved in time $\tilde{O}(N^{\text{fhw}(\mathcal{H})} + |\text{OUT}|)$.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathcal{H} = (\mathcal{V}, \mathcal{E})$ | Relational query hypergraph with variables $\mathcal{V}$ and relation schemas $\mathcal{E}$. |
| $\mathcal{T} = (T, \chi, \lambda)$ | Generalized Hypertree Decomposition (GHD) where $T = (V_T, E_T)$ is a tree. |
| $\chi: V_T \to 2^{\mathcal{V}}$ | Vertex bag mapping assigning a subset of variables to each tree node $t \in V_T$. |
| $\lambda: V_T \to 2^{\mathcal{E}}$ (or $[0, 1]^{|\mathcal{E}|}$) | Edge cover mapping covering the variables of bag $\chi(t)$ using hyperedges. |
| $\text{ghw}(\mathcal{H})$ | Generalized hypertree width: $\min_{\mathcal{T}} \max_{t \in V_T} |\lambda(t)|$. |
| $\text{fhw}(\mathcal{H})$ | Fractional hypertree width: $\min_{\mathcal{T}} \max_{t \in V_T} \rho^*(\chi(t))$. |
| $R \ltimes S = \pi_{\text{attrs}(R)}(R \bowtie S)$ | Semi-join operator: selects tuples in $R$ that have at least one join partner in $S$. |

### Structural Invariants of Hypertree Decompositions
1. **Edge Coverage**: For every hyperedge $e \in \mathcal{E}$, there exists a node $t \in V_T$ such that $e \subseteq \chi(t)$.
2. **Running Intersection Property**: For every variable $v \in \mathcal{V}$, the set of tree nodes $\{t \in V_T : v \in \chi(t)\}$ induces a connected subtree of $T$.
3. **Bag Covering**: For every node $t \in V_T$, the bag variables $\chi(t)$ are covered by $\lambda(t)$: $\chi(t) \subseteq \bigcup_{e \in \lambda(t)} e$ (or fractionally covered with weight $\ge 1$).

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### Theorem 1 (Yannakakis' Theorem for $\alpha$-Acyclic Queries)
Let $Q$ be an $\alpha$-acyclic conjunctive query with join tree $T$, and let $\mathbf{D}$ be a database instance of size $N$. The Yannakakis algorithm evaluates $Q(\mathbf{D})$ in time:
$$O\big(|T| \cdot N \log N + |\text{OUT}|\big),$$
and determines if $Q(\mathbf{D}) = \emptyset$ in $O(|T| \cdot N \log N)$ time with zero intermediate blowup.

**Step-by-Step Proof**:
1. *Rooting the Join Tree*: Choose an arbitrary node $r \in V_T$ as root, defining parent-child directions.
2. *Bottom-Up Semi-Join Pass*: Process nodes in post-order (leaves to root). For each node $u$ with parent $p$:
   $$R_p \leftarrow R_p \ltimes R_u.$$
   Because each tuple in $R_p$ is looked up via hash table or binary search in $O(\log N)$ time, this filtering pass takes $O(|E_T| \cdot N \log N)$ time.
   *Invariant*: Upon processing node $p$, every remaining tuple in $R_p$ has a valid matching tuple in the entire subtree rooted at $p$.
3. *Top-Down Semi-Join Pass*: Process nodes in pre-order (root to leaves). For each child $u$ of node $p$:
   $$R_u \leftarrow R_u \ltimes R_p.$$
   *Invariant*: After the top-down pass, every remaining tuple in every relation is **globally consistent**—it belongs to at least one valid output tuple in $Q(\mathbf{D})$. In particular, if any relation becomes empty, $Q(\mathbf{D}) = \emptyset$ and the algorithm terminates immediately.
4. *Tuple Assembly*: Assemble output tuples by standard tree traversal. Because every partial tuple is guaranteed to extend to a full answer, no backtracking is required. The enumeration cost is exactly $O(|\text{OUT}|)$. $\blacksquare$

### Theorem 2 (Fractional Hypertree Width Tractability Bound)
For any class of queries with bounded fractional hypertree width $\text{fhw}(\mathcal{H}) \le k$, conjunctive queries can be solved in time:
$$O\big(N^k \log N + |\text{OUT}|\big).$$

---

## 4. Worked Numerical Trace: Yannakakis on a 3-Path Query

Consider the query $Q = R(A, B) \bowtie S(B, C) \bowtie T(C, D)$ with relations:
- $R(A, B) = \{(1, 10), (2, 20), (3, 30)\}$
- $S(B, C) = \{(10, 100), (20, 200), (40, 400)\}$
- $T(C, D) = \{(100, 1000), (300, 3000)\}$

Here $N = 3$. The query hypergraph is a path tree: $R \leftrightarrow S \leftrightarrow T$. Root the tree at $S$.

### Phase 1: Bottom-Up Semi-Join Reduction
1. **Child $R \to$ Parent $S$**:
   - $S \leftarrow S \ltimes R$: Match on attribute $B$.
   - Valid $B$ in $R$: $\{10, 20, 30\}$.
   - In $S$: $(10, 100)$ matches ($B=10$); $(20, 200)$ matches ($B=20$); $(40, 400)$ has $B=40 \notin \{10, 20, 30\}$ $\implies$ pruned!
   - Reduced $S = \{(10, 100), (20, 200)\}$.
2. **Child $T \to$ Parent $S$**:
   - $S \leftarrow S \ltimes T$: Match on attribute $C$.
   - Valid $C$ in $T$: $\{100, 300\}$.
   - In $S$: $(10, 100)$ matches ($C=100$); $(20, 200)$ has $C=200 \notin \{100, 300\}$ $\implies$ pruned!
   - Fully reduced $S = \{(10, 100)\}$.

### Phase 2: Top-Down Semi-Join Reduction
1. **Parent $S \to$ Child $R$**:
   - $R \leftarrow R \ltimes S$: Match on $B \in \{10\}$.
   - Reduced $R = \{(1, 10)\}$. (Tuple $(2, 20)$ pruned!)
2. **Parent $S \to$ Child $T$**:
   - $T \leftarrow T \ltimes S$: Match on $C \in \{100\}$.
   - Reduced $T = \{(100, 1000)\}$. (Tuple $(300, 3000)$ pruned!)

### Phase 3: Assembly
Every remaining tuple is fully consistent:
$$(A=1, B=10) \bowtie (B=10, C=100) \bowtie (C=100, D=1000) \implies (1, 10, 100, 1000).$$
Exact output size $|\text{OUT}| = 1$. Total operations: 4 hash probes, 0 backtrack steps.

---

## 5. Complexity Comparison Table

| Metric / Parameter | Tree Width ($\text{tw}$) | Generalized Hypertree Width ($\text{ghw}$) | Fractional Hypertree Width ($\text{fhw}$) | Submodular Width ($\text{subw}$) |
| :--- | :--- | :--- | :--- | :--- |
| **Object Measured** | Primal graph $G_\mathcal{H}$ | Edge covers of bags $\chi(t)$ | Fractional covers $\rho^*(\chi(t))$ | Submodular function profiles |
| **Triangle Query $Q_\Delta$** | $\text{tw} = 2$ | $\text{ghw} = 1$ (single bag) | $\text{fhw} = 1$ (single bag) | $\text{subw} = 1$ |
| **4-Cycle $C_4$** | $\text{tw} = 2$ | $\text{ghw} = 2$ | $\text{fhw} = 1.5$ | $\text{subw} = 1.5$ |
| **$k$-Clique $K_k$** | $\text{tw} = k-1$ | $\text{ghw} = 1$ | $\text{fhw} = 1$ | $\text{subw} = 1$ |
| **Complexity Bound** | $O(N^{\text{tw}+1})$ | $O(N^{\text{ghw}})$ | $O(N^{\text{fhw}})$ | $O(N^{\text{subw}})$ |
| **Tractability Hierarchy** | $\text{tw} \ge \text{ghw} \ge \text{fhw} \ge \text{subw}$ (strictly more general moving right) |

---

## 6. Pseudocode with Invariant Assertions

```python
def yannakakis_join(tree: JoinTree, relations: dict[Node, list[Tuple]]) -> list[Tuple]:
    """Execute Yannakakis two-pass semi-join on an alpha-acyclic join tree.
    
    Precondition: tree satisfies running intersection property.
    Postcondition: Returns full join output in O(N log N + |OUT|) time.
    """
    root = tree.root
    
    # Bottom-up semi-join reduction
    for u in tree.post_order_traversal():
        if u != root:
            p = tree.parent(u)
            # Invariant: relations[p] retains only tuples with valid subtree matches in u
            relations[p] = semi_join(relations[p], relations[u], tree.shared_attrs(p, u))
            if not relations[p]:
                return []  # Output is provably empty
                
    # Top-down semi-join reduction
    for u in tree.pre_order_traversal():
        for child in tree.children(u):
            # Invariant: relations[child] retains only globally consistent tuples
            relations[child] = semi_join(relations[child], relations[u], tree.shared_attrs(child, u))
            
    # Output assembly without backtracking
    return assemble_tuples(tree, relations)
```

---

## 7. Edge Cases, Pathologies & Counterexamples

1. **Cyclic Queries Break Yannakakis**: Running Yannakakis on a cyclic query (e.g. triangle) without tree decomposition fails because no valid join tree exists satisfying the running intersection property. Pairwise semi-joins can enter infinite loops or terminate with locally consistent tuples that do not extend globally (e.g., the classic 3-variable XOR parity instance).
2. **GHW vs FHW Gap**: On hypergraphs with fractional covers strictly smaller than integral covers (such as $C_4$ or dual hypergraphs of projective planes), $\text{ghw}$ requires $N^2$ work while $\text{fhw}$ achieves $N^{1.5}$, demonstrating why modern optimizers must use fractional relaxations.

---

## 8. Verified Primary Bibliography

1. **Yannakakis, M.** (1981). *Algorithms for acyclic database schemes*. In Proc. 7th International Conference on Very Large Data Bases (VLDB '81), 82–94.
2. **Gottlob, G., Leone, N., & Scarcello, F.** (2002). *Hypertree decompositions and tractable queries*. Journal of Computer and System Sciences, 64(3), 579–627. DOI: `10.1006/jcss.2001.1809`.
3. **Grohe, M., & Marx, D.** (2014). *Constraint solving via fractional edge covers*. ACM Transactions on Algorithms, 11(1), Article 4. DOI: `10.1145/2635811`.
