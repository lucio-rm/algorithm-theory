# Sub-Branch 16.1: Worst-Case Optimal Joins and the AGM Inequality

> **Parent Treatise**: [Branch 16 Monograph](../../16-database-theory-and-worst-case-optimal-joins.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`worst_case_optimal_joins.py`](../worst_case_optimal_joins.py) (`TrieNode`, `RelationTrie`, `LeapfrogTrieJoin`, `leapfrog_search`)  
> **Exercise Suite**: [`problems.md`](../exercises/problems.md) (Exercises 1, 2, 4) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Relational database systems have for decades evaluated multi-table SQL queries using sequences of binary joins (hash joins, sort-merge joins, or index nested loops). When a query graph contains cycles—such as the classic triangle pattern $Q_\Delta = R(A, B) \bowtie S(B, C) \bowtie T(A, C)$—any sequence of binary joins is fundamentally broken in the worst case:
1. Joining $R(A, B) \bowtie S(B, C)$ produces an intermediate table of pairs $(A, B, C)$ that can grow to size $\Theta(N^2)$ (where each relation has $N$ tuples).
2. Joining this huge intermediate table against $T(A, C)$ may filter out almost everything, resulting in a final output of size $0$ or $O(N)$.
3. The database engine wastes quadratic time and memory materializing and scanning an intermediate Cartesian product that never survives the final join condition.

The **Atserias–Grohe–Marx (AGM) Inequality** (2008, 2013) proved that the maximum possible number of output tuples in $Q_\Delta$ is at most $N^{3/2}$, never $N^2$. **Worst-Case Optimal Join (WCOJ)** algorithms—most prominently **Leapfrog Triejoin** (Veldhuizen 2014) and **NPRR** (Ngo, Porat, Ré, Rudra 2012)—evaluate multi-way joins variable-by-variable across prefix tries, intersecting all matching relations simultaneously and eliminating the materialization of non-surviving intermediate tuples.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathcal{V} = \{A_1, \dots, A_n\}$ | Set of attributes (variables) in the conjunctive query schema. |
| $\mathcal{E} \subseteq 2^{\mathcal{V}}$ | Hyperedges representing relation schemas; each edge $e \in \mathcal{E}$ indexes relation $R_e$. |
| $\mathcal{H} = (\mathcal{V}, \mathcal{E})$ | Relational query hypergraph. |
| $\mathbf{D} = (R_e)_{e \in \mathcal{E}}$ | Database instance over hypergraph $\mathcal{H}$; $N = \max_{e \in \mathcal{E}} |R_e|$. |
| $Q(\mathbf{D}) = \big\{t \in \operatorname{dom}(\mathcal{V}) : \forall e \in \mathcal{E},\, \pi_e(t) \in R_e\big\}$ | Full natural join result of the conjunctive query. |
| $x \in \mathbb{R}_{\ge 0}^{|\mathcal{E}|}$ | Fractional edge cover assignment satisfying $\sum_{e: v \in e} x_e \ge 1$ for all $v \in \mathcal{V}$. |
| $\rho^*(\mathcal{H}) = \min \sum_{e \in \mathcal{E}} x_e$ | Fractional edge cover number of hypergraph $\mathcal{H}$. |
| $\operatorname{AGM}(\mathcal{H}, \mathbf{D}) = \prod_{e \in \mathcal{E}} |R_e|^{x^*_e}$ | AGM upper bound on maximum possible join output size $|Q(\mathbf{D})|$. |

### Fractional Edge Cover Linear Program
$$\begin{aligned}
\rho^*(\mathcal{H}) = \min_{x \ge 0} \quad & \sum_{e \in \mathcal{E}} x_e \\
\text{subject to} \quad & \sum_{e \in \mathcal{E}:\, v \in e} x_e \ge 1 \quad \forall v \in \mathcal{V}.
\end{aligned}$$

For the triangle query $Q_\Delta$ on vertices $\{A, B, C\}$ with edges $e_1 = \{A,B\}$, $e_2 = \{B,C\}$, $e_3 = \{A,C\}$, the constraints are $x_1 + x_3 \ge 1$, $x_1 + x_2 \ge 1$, $x_2 + x_3 \ge 1$. Summing these inequalities gives $2(x_1 + x_2 + x_3) \ge 3 \implies \rho^*(\mathcal{H}_\Delta) = 3/2$, achieved at $x_1 = x_2 = x_3 = 1/2$.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### Theorem 1 (Atserias–Grohe–Marx Bound via Information Theory)
For any relational database instance $\mathbf{D} = (R_e)_{e \in \mathcal{E}}$ over hypergraph $\mathcal{H} = (\mathcal{V}, \mathcal{E})$, the join output size satisfies:
$$|Q(\mathbf{D})| \le \prod_{e \in \mathcal{E}} |R_e|^{x^*_e} = \operatorname{AGM}(\mathcal{H}, \mathbf{D}).$$

**Proof (Information-Theoretic via Shearer's Lemma)**:
1. Let $T$ be a random variable chosen uniformly at random from the output relation $Q(\mathbf{D})$.
2. The Shannon entropy of $T$ is $H(T) = \log_2 |Q(\mathbf{D})|$.
3. Each tuple $T = (Y_v)_{v \in \mathcal{V}}$ is a vector of coordinate random variables. For any relation $e \in \mathcal{E}$, the projected variable $Y_e = \pi_e(T)$ takes values in $R_e$, so its marginal entropy is bounded by uniform cardinality: $H(Y_e) \le \log_2 |R_e|$.
4. By **Shearer's Entropy Lemma**, for any collection of subsets $\mathcal{E}$ and non-negative weights $x = (x_e)_{e \in \mathcal{E}}$ such that each variable $v \in \mathcal{V}$ is covered with weight at least 1 ($\sum_{e: v \in e} x_e \ge 1$):
   $$H(T) \le \sum_{e \in \mathcal{E}} x_e H(Y_e).$$
5. Substituting the entropy bounds:
   $$\log_2 |Q(\mathbf{D})| \le \sum_{e \in \mathcal{E}} x_e \log_2 |R_e| = \log_2 \Big(\prod_{e \in \mathcal{E}} |R_e|^{x_e}\Big).$$
6. Taking the exponential base 2 and minimizing over all valid fractional edge covers $x$ yields $|Q(\mathbf{D})| \le \prod_{e \in \mathcal{E}} |R_e|^{x^*_e} = \operatorname{AGM}(\mathcal{H}, \mathbf{D})$. $\blacksquare$

### Theorem 2 (Worst-Case Optimality of Leapfrog Triejoin)
Leapfrog Triejoin evaluates any conjunctive query $Q$ over instance $\mathbf{D}$ in time:
$$O\big(|\mathcal{V}| \cdot |\mathcal{E}| \cdot \operatorname{AGM}(\mathcal{H}, \mathbf{D}) \cdot \log N\big) = \tilde{O}\big(\operatorname{AGM}(\mathcal{H}, \mathbf{D})\big),$$
which is within logarithmic factors of the worst-case output size for any database instance.

---

## 4. Worked Numerical Trace: Triangle Query Execution

Let $Q_\Delta = R(A, B) \bowtie S(B, C) \bowtie T(A, C)$ with schemas:
- $R(A, B) = \{(1, 2), (1, 3), (2, 3)\}$
- $S(B, C) = \{(2, 4), (3, 4), (3, 5)\}$
- $T(A, C) = \{(1, 4), (2, 5)\}$

Here $N = 3$. We fix global attribute order $(A, B, C)$.

### Step 1: Matching Attribute $A$
- Relations mentioning $A$: $R(A, B)$ and $T(A, C)$.
- Active keys for $A$: $\pi_A(R) = \{1, 2\}$, $\pi_A(T) = \{1, 2\}$.
- Multi-way leapfrog intersection:
  - Iterator $I_R$ at $1$, $I_T$ at $1$. Match found at $A = 1$!
  - Advance: $I_R$ at $2$, $I_T$ at $2$. Match found at $A = 2$!
- Candidates for $A$: $\{1, 2\}$.

### Step 2: Branching under $A = 1$
- Filtered relations:
  - $R[A=1] = \{B: (1, B) \in R\} = \{2, 3\}$.
  - $T[A=1] = \{C: (1, C) \in T\} = \{4\}$.
  - $S$ is unconstrained: $S(B, C) = \{(2, 4), (3, 4), (3, 5)\}$.
- Matching Attribute $B$:
  - Relations mentioning $B$: $R[A=1]$ and $S$.
  - Candidate $B \in \{2, 3\} \cap \pi_B(S) = \{2, 3\} \cap \{2, 3\} = \{2, 3\}$.
  - **Sub-case $B = 2$**:
    - $S[B=2] = \{C: (2, C) \in S\} = \{4\}$.
    - $T[A=1] = \{4\}$.
    - Intersection for $C$: $\{4\} \cap \{4\} = \{4\}$.
    - Emitted Triangle: $(A=1, B=2, C=4)$.
  - **Sub-case $B = 3$**:
    - $S[B=3] = \{C: (3, C) \in S\} = \{4, 5\}$.
    - $T[A=1] = \{4\}$.
    - Intersection for $C$: $\{4, 5\} \cap \{4\} = \{4\}$.
    - Emitted Triangle: $(A=1, B=3, C=4)$.

### Step 3: Branching under $A = 2$
- Filtered relations:
  - $R[A=2] = \{3\}$.
  - $T[A=2] = \{5\}$.
- Matching Attribute $B$:
  - $R[A=2] = \{3\}$, $S$ has $B \in \{2, 3\}$. Match at $B = 3$.
  - Filtered $S[B=3] = \{4, 5\}$.
  - $T[A=2] = \{5\}$.
  - Intersection for $C$: $\{4, 5\} \cap \{5\} = \{5\}$.
  - Emitted Triangle: $(A=2, B=3, C=5)$.

**Output**: Exactly 3 triangles: $(1, 2, 4)$, $(1, 3, 4)$, $(2, 3, 5)$. Intermediate tuples generated: 0 non-surviving Cartesian pairs.

---

## 5. Complexity Comparison Table

| Plan / Architecture | Triangle Query Time ($Q_\Delta$) | $k$-Clique Query Time ($Q_{K_k}$) | Intermediate Materialization | Optimality Class |
| :--- | :--- | :--- | :--- | :--- |
| **Traditional Binary Join Tree** | $O(N^2)$ | $O(N^{k-1})$ | $\Omega(N^2)$ non-surviving tuples | Suboptimal on cycles |
| **Yannakakis Algorithm** | Fails (cycles present) | Fails (not $\alpha$-acyclic) | Requires tree decomposition | Optimal only on acyclic |
| **NPRR Algorithm** | $O(N^{3/2} \log N)$ | $O(N^{k/2} \log N)$ | Zero intermediate relation tables | Worst-case optimal |
| **Leapfrog Triejoin (WCOJ)** | $O(N^{3/2} \log N)$ | $O(N^{k/2} \log N)$ | In-place iterator leaps | Worst-case optimal |
| **Hybrid WCOJ + Yannakakis (PANDA)** | $O(N^{\text{fhw}} + \text{OUT})$ | $O(N^{\text{fhw}} + \text{OUT})$ | Decomposed sub-hypergraphs | Fractional hypertree optimal |

---

## 6. Pseudocode with Invariant Assertions

```python
def leapfrog_search(iterators: list[TrieIterator]) -> list[Key]:
    """Multi-way sorted iterator intersection via leapfrogging.
    
    Invariant: At each step, every iterator is positioned at a key >= max_key
    or has terminated. If an iterator overshoots, max_key is updated.
    Termination: All iterators coincide on key k (yield k) or at least one
    iterator reaches end-of-range (terminate).
    """
    if not iterators:
        return []
    
    # Sort iterators by current key
    iterators.sort(key=lambda it: it.key())
    p = 0
    max_key = iterators[-1].key()
    matches = []
    
    while True:
        min_key = iterators[p].key()
        if min_key == max_key:
            # Loop Invariant: All k iterators point to identical key
            matches.append(min_key)
            iterators[p].next()
            if iterators[p].at_end():
                break
            max_key = iterators[p].key()
            p = (p + 1) % len(iterators)
        else:
            # Leap ahead past max_key via binary seek
            iterators[p].seek(max_key)
            if iterators[p].at_end():
                break
            max_key = iterators[p].key()
            p = (p + 1) % len(iterators)
            
    return matches
```

---

## 7. Edge Cases, Pathologies & Counterexamples

1. **Cartesian Product Degradation**: If hyperedge schemas share no attributes (e.g. $R(A) \bowtie S(B)$), fractional edge cover gives $x_R = x_S = 1 \implies \rho^* = 2$. Leapfrog Triejoin correctly incurs $O(N^2)$ work since the output itself is $N^2$.
2. **Variable Ordering Sensitivity**: While worst-case AGM complexity holds under any variable permutation, practical performance varies widely. For a star query $R(A, B_1) \bowtie S(A, B_2)$, choosing root attribute $A$ first executes in $O(N \log N)$ time, whereas ordering $(B_1, B_2, A)$ scans an intermediate Cartesian space of size $N^2$ before filtering on $A$.
3. **High Degree Skew**: When a graph contains a few "hub" vertices with degree $\Theta(N)$ alongside sparse vertices, vanilla WCOJ can be combined with heavy/light threshold partitioning to achieve subquadratic triangle counting in $O(m^{3/2})$ time without prefix-tree overhead.

---

## 8. Verified Primary Bibliography

1. **Atserias, A., Grohe, M., & Marx, D.** (2013). *Size bounds and query plans for relational joins*. SIAM Journal on Computing, 42(4), 1737–1767. DOI: `10.1137/110859440`.
2. **Ngo, H. Q., Porat, E., Ré, C., & Rudra, A.** (2018). *Worst-case optimal join algorithms*. Journal of the ACM, 65(3), Article 16. DOI: `10.1145/3180143`.
3. **Veldhuizen, T. L.** (2014). *Leapfrog Triejoin: a simple, worst-case optimal join algorithm*. In Proc. 17th International Conference on Database Theory (ICDT 2014), 214–224. DOI: `10.4230/LIPIcs.ICDT.2014.214`.
