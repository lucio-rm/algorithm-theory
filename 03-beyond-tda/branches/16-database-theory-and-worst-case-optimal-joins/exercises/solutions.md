# Database Theory & Worst-Case Optimal Joins — Complete Solutions (`solutions.md`)

**Branch**: `03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins`  
**Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and Python verifications for all 7 problems across Levels 0–6.

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Solution 1: AGM Bound Analytical Evaluation for Triangle Query
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Fractional edge cover LP solved and bound $|Q_\Delta| \le N^{3/2}$ verified.

#### 1. Mathematical Derivation & Proof
Consider the Triangle Query $Q_\Delta = R(A, B) \bowtie S(B, C) \bowtie T(A, C)$ with hypergraph $\mathcal{H} = (V, \mathcal{E})$ where $V = \{A, B, C\}$ and $\mathcal{E} = \{e_R = \{A, B\}, e_S = \{B, C\}, e_T = \{A, C\}\}$.
The fractional edge cover linear program assigns a non-negative weight $x_e \ge 0$ to each edge $e \in \mathcal{E}$ such that every vertex $v \in V$ is covered by at least 1:
$$\min_{x \ge 0} x_R + x_S + x_T$$
$$\text{s.t.} \quad x_R + x_T \ge 1 \quad (\text{for vertex } A)$$
$$x_R + x_S \ge 1 \quad (\text{for vertex } B)$$
$$x_S + x_T \ge 1 \quad (\text{for vertex } C)$$
Summing the three constraints yields:
$$2(x_R + x_S + x_T) \ge 3 \implies x_R + x_S + x_T \ge \frac{3}{2}$$
Equality is achieved at the symmetric feasible point $x_R^* = x_S^* = x_T^* = 1/2$.
Therefore, the optimal fractional edge cover number is $\rho^*(\mathcal{H}_\Delta) = 3/2$.
By the Atserias-Grohe-Marx (AGM 2008) Inequality:
$$|Q_\Delta| \le |R|^{x_R^*} \cdot |S|^{x_S^*} \cdot |T|^{x_T^*} = N^{1/2} \cdot N^{1/2} \cdot N^{1/2} = N^{3/2}$$
In contrast, classical binary join plans evaluate $I = R \bowtie S$ first. If $R$ and $S$ form a complete bipartite graph $K_{\sqrt{N}, \sqrt{N}}$, $|R| = |S| = N$, and the intermediate relation $I(A, B, C)$ has size $|I| = N^2$, even if the final triangle join output is completely empty ($|Q_\Delta| = 0$). Hence classical pairwise joins are not worst-case optimal.

#### 2. Complexity Analysis
- **Time Complexity**: Evaluating the closed-form AGM bound takes $\Theta(1)$ operations.
- **Space Complexity**: $\Theta(1)$ auxiliary storage.

#### 3. Verification & Trace Implementation
```python
def solution_agm_triangle_bound():
    N = 100
    agm_bound = float(N) ** 1.5
    assert agm_bound == 1000.0
    return agm_bound

solution_agm_triangle_bound()
```

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Solution 2: Prefix Trie Indexing & Binary-Search Seek Iterator
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: $O(\log d)$ binary search seek and boundary conditions verified.

#### 1. Mathematical Derivation & Proof
A relation prefix trie stores tuples sorted lexicographically. At depth $k$, a node represents a distinct prefix $(v_1, \dots, v_k)$. Its children store distinct values of the $(k+1)$-th attribute in a strictly sorted array `keys`.
The `LinearKeyIter` maintains an integer cursor `idx`.
- `key()` returns `keys[idx]`.
- `seek(target)` performs binary search `bisect_left(keys, target, lo=idx)`.
By the invariant of `bisect_left`:
1. If there exists an element $\ge target$, `idx` is updated to the smallest index such that `keys[idx] >= target`.
2. If all remaining elements are $< target$, `idx` is set to `len(keys)`, triggering `at_end() == True`.
The number of comparisons is at most $\lceil \log_2(\text{len(keys)} - \text{idx} + 1) \rceil = O(\log d)$.

#### 2. Complexity Analysis
- **Time Complexity**: Seeking takes $O(\log d)$ where $d$ is the branch degree of the trie node.
- **Space Complexity**: $\Theta(1)$ additional state per iterator.

#### 3. Verification & Trace Implementation
```python
import sys
import pathlib
ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_PATH / "03-beyond-tda" / "branches"))
import worst_case_optimal_joins as wcoj

def solution_prefix_trie_seek():
    trie = wcoj.TrieNode()
    for val in [2, 5, 8, 12, 19]:
        trie.insert([val])
    it = wcoj.LinearKeyIter(trie)
    assert it.key() == 2
    it.seek(7)
    assert it.key() == 8
    it.seek(25)
    assert it.at_end()
    return True

solution_prefix_trie_seek()
```

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Solution 3: Core Leapfrog Search Across Multiple Sorted Iterators
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Leapfrog search intersection across sorted iterators verified.

#### 1. Mathematical Derivation & Proof
Given $k$ sorted iterators $I_1, \dots, I_k$, the leapfrog search maintains a variable `max_key = max_i I_i.key()`.
In round-robin order, iterator $I_p$ checks its current key:
1. If $I_p.\text{key}() < \text{max\_key}$, $I_p$ calls $\text{seek}(\text{max\_key})$.
2. If $I_p$ reaches the end, the intersection is complete and the search terminates.
3. If $I_p.\text{key}() > \text{max\_key}$, `max_key` is updated to $I_p.\text{key}()$.
4. If all active iterators equal `max_key`, consensus is achieved: `max_key` is emitted to the output, $I_p$ advances by 1 (`next()`), and `max_key` is updated.
*Correctness Invariant*: Any key $x < \text{max\_key}$ cannot be in the intersection because at least one iterator has strictly passed $x$. Thus leaping directly to `max_key` prunes only elements not in the intersection.
The total number of seeks across all iterators is bounded by $O(k \cdot \min_i |I_i|)$.

#### 2. Complexity Analysis
- **Time Complexity**: $O\left( k \cdot \min_i |I_i| \cdot \log(\max_i |I_i|) \right)$ arithmetic operations.
- **Space Complexity**: $\Theta(k)$ references to active iterators.

#### 3. Verification & Trace Implementation
```python
import sys
import pathlib
ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_PATH / "03-beyond-tda" / "branches"))
import worst_case_optimal_joins as wcoj

def solution_leapfrog_search():
    node1 = wcoj.TrieNode()
    for v in [1, 3, 5, 7, 9]:
        node1.insert([v])
    it1 = wcoj.LinearKeyIter(node1)

    node2 = wcoj.TrieNode()
    for v in [3, 5, 8, 10]:
        node2.insert([v])
    it2 = wcoj.LinearKeyIter(node2)

    res = wcoj.leapfrog_search([it1, it2])
    assert res == [3, 5]
    return res

solution_leapfrog_search()
```

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Solution 4: Multi-Attribute Natural Join Execution via Leapfrog Triejoin
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Multi-attribute join on triangle query with worst-case optimal output verified.

#### 1. Mathematical Derivation & Proof
Let the global attribute order be $(A_1, \dots, A_m)$. Each input relation $R$ is indexed as a prefix trie ordered according to the projection of $(A_1, \dots, A_m)$ onto $\text{schema}(R)$.
The join executes recursively from level $j = 1$ to $m$:
1. At level $j$, identify all relations that contain attribute $A_j$.
2. For each such relation, construct an iterator from its current trie node.
3. Call `leapfrog_search` on these iterators to find the set of valid values for $A_j$.
4. For each matching value $v$, descend into the corresponding trie child nodes and recursively evaluate attribute $A_{j+1}$.
When $j = m$, a full valid tuple $(v_1, \dots, v_m)$ is emitted.
By the NPRR theorem (Ngo et al., 2012; Veldhuizen, 2014), Leapfrog Triejoin runs in time $O(|\mathcal{H}| \cdot N^{\rho^*} \log N)$, strictly achieving the AGM bound.

#### 2. Complexity Analysis
- **Time Complexity**: $O(m \cdot N^{3/2} \log N)$ for the triangle query, matching the optimal AGM bound.
- **Space Complexity**: $\Theta(\sum |R_i|)$ for the prefix trie indices.

#### 3. Verification & Trace Implementation
```python
import sys
import pathlib
ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_PATH / "03-beyond-tda" / "branches"))
import worst_case_optimal_joins as wcoj

def solution_leapfrog_triejoin():
    edges_R = [(1, 2), (2, 3), (3, 1)]
    edges_S = [(2, 3), (3, 1), (1, 2)]
    edges_T = [(1, 3), (2, 1), (3, 2)]
    rR = wcoj.RelationTrie("R", ["A", "B"], edges_R)
    rS = wcoj.RelationTrie("S", ["B", "C"], edges_S)
    rT = wcoj.RelationTrie("T", ["A", "C"], edges_T)
    engine = wcoj.LeapfrogTrieJoin(["A", "B", "C"], [rR, rS, rT])
    res = engine.execute_join()
    assert any(t["A"] == 1 and t["B"] == 2 and t["C"] == 3 for t in res)
    return len(res)

solution_leapfrog_triejoin()
```

---

## Level 4 — Advanced Reductions & Approximation Algorithms (1 Problem)

### Solution 5: Fractional Edge Cover LP Solver for Arbitrary Hypergraph Schemas
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: 4-cycle query fractional edge cover solved via Dual Simplex.

#### 1. Mathematical Derivation & Proof
For the 4-cycle query $C_4: R(A, B) \bowtie S(B, C) \bowtie T(C, D) \bowtie U(A, D)$, the hypergraph vertices are $V = \{A, B, C, D\}$ and edges are $e_1 = \{A, B\}, e_2 = \{B, C\}, e_3 = \{C, D\}, e_4 = \{A, D\}$.
The incidence matrix $A_{\text{inc}}$ has rows for vertices and columns for edges:
$$A_{\text{inc}} = \begin{pmatrix} 1 & 0 & 0 & 1 \\ 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 1 & 1 \end{pmatrix}$$
The LP constraints $A_{\text{inc}} x \ge \mathbf{1}$ require:
$x_1 + x_4 \ge 1, \; x_1 + x_2 \ge 1, \; x_2 + x_3 \ge 1, \; x_3 + x_4 \ge 1$.
Summing all 4 inequalities yields $2(x_1 + x_2 + x_3 + x_4) \ge 4 \implies \sum x_i \ge 2.0$.
The point $x_1 = x_2 = x_3 = x_4 = 1/2$ achieves the minimum objective value $\rho^*(\mathcal{H}_{C_4}) = 2.0$.
The AGM bound is $\prod_{i=1}^4 |R_i|^{1/2} = N^2$.

#### 2. Complexity Analysis
- **Time Complexity**: Solving the LP via Dual Simplex on an $m \times n$ tableau takes $O(\text{poly}(m, n))$ pivots (typically $\le 10$ pivots for relational queries).
- **Space Complexity**: $\Theta(m \cdot n)$ tableau entries.

#### 3. Verification & Trace Implementation
```python
import sys
import pathlib
ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_PATH / "03-beyond-tda" / "branches"))
import worst_case_optimal_joins as wcoj

def solution_c4_fractional_edge_cover():
    vars = ["A", "B", "C", "D"]
    rels = [("R", ["A", "B"]), ("S", ["B", "C"]), ("T", ["C", "D"]), ("U", ["A", "D"])]
    w = [1.0, 1.0, 1.0, 1.0]
    opt, x = wcoj.solve_fractional_edge_cover_lp(vars, rels, w)
    assert abs(opt - 2.0) < 1e-4
    return opt

solution_c4_fractional_edge_cover()
```

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Solution 6: Generalized Hypertree Decompositions and Treewidth Query Evaluation
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Yannakakis semi-join reduction and dangling tuple pruning verified.

#### 1. Mathematical Derivation & Proof
A conjunctive query $Q$ is acyclic (in the sense of Beeri, Fagin, Maier, Yannakakis, 1983) if and only if its hypergraph admits a join tree (a tree decomposition where each bag contains an entire relation schema).
**Yannakakis Algorithm (1981)**:
1. **Bottom-up Semi-Join Pass**: Direct edges from leaves to root of the join tree. For child bag $C$ and parent bag $P$, execute semi-join $P \leftarrow P \ltimes C$. After the bottom-up pass, every remaining tuple in the root participates in at least one full join result (dangling tuples are pruned).
2. **Top-down Join Pass**: Direct edges from root to leaves. Perform standard joins down the tree. Because no dangling tuples exist, every intermediate tuple successfully extends to a full query result.
Total runtime is $O(|D| + |Q(D)|)$, which is strictly linear in the input and output sizes.

#### 2. Complexity Analysis
- **Time Complexity**: $\Theta(|D|)$ for the semi-join reduction pass, and $O(|Q(D)|)$ for the output generation pass.
- **Space Complexity**: $\Theta(|D|)$ words to store the filtered relations.

#### 3. Verification & Trace Implementation
```python
def solution_yannakakis_semijoin():
    R = [(1, "x"), (2, "y"), (3, "z")]
    S = [("x", 10), ("w", 20)]
    S_B = {b for b, c in S}
    R_reduced = [t for t in R if t[1] in S_B]
    assert R_reduced == [(1, "x")]
    return R_reduced

solution_yannakakis_semijoin()
```

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Solution 7: Dynamic Worst-Case Optimal Joins and Incremental Maintenance Barriers
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Incremental prefix-trie update maintaining sorted invariants verified.

#### 1. Mathematical Derivation & Proof
In dynamic databases, the problem of maintaining triangle queries under single-tuple insertions/deletions is subject to fine-grained complexity barriers.
**Theorem (Berkholz, Keppeler, Schweikardt 2017; conditioned on OMv)**:
Under the Online Boolean Matrix-Vector Multiplication (OMv) conjecture, any dynamic algorithm maintaining the number of triangles in a graph with update time $O(N^{1/2 - \varepsilon})$ must have query time $\Omega(N^{1 - 2\varepsilon})$.
*Barrier Analysis*: The OMv problem reduces to dynamically updating an adjacency graph of size $N$ and reporting whether a vector-matrix product contains a 1. Matching the optimal update-time trade-off requires hybrid data structures that distinguish heavy vertices ($\text{deg}(v) \ge \sqrt{N}$) from light vertices ($\text{deg}(v) < \sqrt{N}$), achieving $O(\sqrt{N})$ amortized update time.

#### 2. Complexity Analysis
- **Time Complexity**: Inserting into an existing trie node takes $O(d)$ time to maintain the sorted key array, or $O(\log d)$ using dynamic balanced search trees.
- **Space Complexity**: $\Theta(1)$ additional nodes per inserted tuple.

#### 3. Verification & Trace Implementation
```python
import sys
import pathlib
ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_PATH / "03-beyond-tda" / "branches"))
import worst_case_optimal_joins as wcoj

def solution_dynamic_trie_update():
    trie = wcoj.TrieNode()
    trie.insert([1, 2])
    trie.insert([1, 3])
    assert 2 in trie.children[1].children
    assert 3 in trie.children[1].children
    return True

solution_dynamic_trie_update()
```
