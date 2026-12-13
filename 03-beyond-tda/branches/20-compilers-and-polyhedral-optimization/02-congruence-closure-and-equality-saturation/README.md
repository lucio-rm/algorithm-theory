# Sub-Branch 20.2 — Congruence Closure, E-Graphs & Equality Saturation

> **Parent Treatise**: [Branch 20 Monograph](../README.md)  
> **Companion Module**: [`compilers_and_polyhedral.py`](../compilers_and_polyhedral.py) (`ENode`, `EGraph`, `nelson_oppen_congruence_closure`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) (Exercises 3, 6) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Classical peephole and algebraic compilers suffer from the **phase-ordering problem**: applying one destructive rewrite (such as factoring $a \cdot b + a \cdot c \to a \cdot (b + c)$) erases the original expression and may block another profitable rewrite (such as $a \cdot 2 \to a \ll 1$ or common-subexpression sharing). Choosing the wrong rewrite order permanently traps the optimizer in a local optimum.

**Equality Saturation** eliminates destructive choice by retaining *all* equivalent programs simultaneously inside a compact **E-graph** (equivalence graph):

1. **Congruence Closure (Nelson–Oppen 1980)**: Whenever two subterms $u$ and $v$ become equal ($u = v$), any identical operator applied to them must also be equal ($f(u) = f(v)$). Maintaining this *congruence invariant* over a hash-consed DAG using Union-Find takes $O(m \log m)$ time.
2. **E-Graphs & Amortized Rebuilding (`egg`, Willsey et al. 2021)**: An E-graph partitions expressions into **e-classes** containing sets of **e-nodes** whose children point back to e-classes. Instead of greedily restoring congruence after every individual rewrite, `egg` batches merges into a dirty worklist and runs **deferred rebuilding** once per saturation iteration—turning pathological quadratic cascades into amortized $O(m \log m)$ work.
3. **E-Matching, `egglog` & Extraction**: Rules match patterns across e-classes (`ematch`), add newly discovered equivalent e-nodes without deleting old ones, and finally extract the lowest-cost AST (tree cost in $O(|E|\log|V|)$ via Bellman–Ford DP, whereas minimum shared-DAG extraction is **NP-hard**!).

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\Sigma = \biguplus_{k \ge 0} \Sigma_k$ | Ranked signature of function symbols $f \in \Sigma_k$ of arity $k$. |
| $N = \{(f, (c_1, \dots, c_k))\}$ | Set of **e-nodes**, where $f \in \Sigma_k$ and each child $c_j \in \mathcal{C}$ is an e-class ID. |
| $\mathcal{C}$, $\operatorname{find}(c)$ | Set of **e-classes** partitioning $N$, maintained by a Union-Find equivalence relation $\equiv$ with canonical representative $\operatorname{find}(c)$. |
| $\operatorname{canon}(n)$ | Canonicalized e-node $(f, (\operatorname{find}(c_1), \dots, \operatorname{find}(c_k)))$ used as the lookup key in the **hashcons** table $H: N_{\text{canon}} \to \mathcal{C}$. |
| $\operatorname{Parents}(c)$ | Parent list storing $(n, p)$ for every e-node $n$ pointing to e-class $c$ inside parent e-class $p$. |
| $\ell \to r$ | Conditional or unconditional rewrite rule over pattern terms $\ell, r \in T(\Sigma, \mathcal{V}_{\text{pat}})$. |
| $\operatorname{Cost}(t)$ | Recursive tree cost $\operatorname{cost}(f) + \sum_{j=1}^k \operatorname{Cost}(t_j)$ (tree objective) or $\sum_{u \in \operatorname{nodes}(D)} \operatorname{cost}(\operatorname{op}(u))$ (shared DAG objective). |

- **Congruence Invariant**: Two e-nodes $n_1 = (f, \vec{c}_1)$ and $n_2 = (f, \vec{c}_2)$ belong to the same e-class whenever $\operatorname{find}(\vec{c}_1) = \operatorname{find}(\vec{c}_2)$ componentwise:
  $$\forall\, n_1, n_2 \in N:\quad \operatorname{canon}(n_1) = \operatorname{canon}(n_2) \implies \operatorname{eclass}(n_1) = \operatorname{eclass}(n_2).$$
- **Hashcons Invariant**: $H[\operatorname{canon}(n)] = \operatorname{find}(\operatorname{eclass}(n))$ for every live e-node $n$.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Nelson–Oppen Congruence Closure Completeness & $O(m \log m)$ Complexity (1980)
**Statement**: Let $G = (V, E)$ be a term DAG with $m = |E|$ subterm edges and $n = |V|$ vertices, and let $\mathcal{E} = \{u_i = v_i\}$ be a set of $k$ input equalities. The congruence closure $\equiv^*$ (smallest equivalence relation containing $\mathcal{E}$ and closed under $f(\vec{u}) \equiv^* f(\vec{v})$ whenever $\vec{u} \equiv^* \vec{v}$) is computed completely by iteratively merging congruent parents, and runs in $O(m \log m)$ time using Union-Find with smaller-into-larger parent-list merging (or $O(m \log m)$ amortized in `egg` rebuilding).

**Proof Mechanism**:
1. *Soundness & Completeness*: By induction on congruence-derivation depth, every merge added by `repair` links two terms whose symbols match and whose children are already proved equivalent in Union-Find, establishing soundness ($\equiv \subseteq \equiv^*$). Conversely, when the `worklist` empties, the congruence invariant holds globally on all nodes in the DAG; since $\equiv$ contains $\mathcal{E}$ and is closed under congruence, minimality of $\equiv^*$ yields $\equiv^* \subseteq \equiv$.
2. *Time Complexity*: Each node's parent list has initial size equal to its in-degree, summing to $m = |E|$ across the DAG. When merging two classes $c_1, c_2$, smaller-into-larger ("heavy-light") union guarantees each parent entry $(n, p)$ moves at most $\lfloor \log_2 m \rfloor$ times across class merges. Each re-canonicalization and hash-table lookup takes $O(1)$ expected time per argument, bounding total congruence maintenance at $O(m \log m)$! $\blacksquare$

### B. Willsey et al. (2021) Deferred Rebuilding Correctness & E-Graph Termination
**Statement**: Deferring congruence restoration across $B$ rewrite applications inside an equality saturation epoch (`merge` enqueues dirty IDs; `rebuild` runs once at epoch end) produces the **exact same canonical congruence closure** as eager per-merge closure, while reducing hashcons re-canonicalization overhead from $O(B \cdot m \log m)$ worst-case to $O(m \log m)$ per epoch.

**Proof Mechanism**: Congruence closure is a **monotone lattice closure operator** (join-semilattice over partitions of $N$ ordered by refinement). Because merging is associative, commutative, and idempotent, and `rebuild()` executes the congruence operator until `worklist == []`, the unique least congruence relation above $\equiv_{\text{old}} \cup \{(l_i, r_i)\}_{i=1}^B$ is independent of merge order. Batching avoids re-scanning shared parent chains $B$ separate times when multiple children of an operator are merged in one iteration. $\blacksquare$

### C. NP-Hardness of Minimum-Cost DAG Extraction (Tate et al. 2009 / Willsey et al. 2021)
**Statement**: While extracting a **minimum-cost tree** from an E-graph takes polynomial time via Bellman–Ford bottom-up relaxation, extracting a **minimum-cost shared DAG** (counting each distinct reused subterm once) from an E-graph is **NP-hard**, even when all e-node costs equal $1$.

**Proof Sketch (Reduction from Set Cover / Vertex Cover)**:
Given a Set Cover instance $(U, \mathcal{F}, k)$ with universe $U = \{u_1, \dots, u_n\}$ and subsets $\mathcal{F} = \{S_1, \dots, S_m\}$:
- Create an e-class $C_i$ for each element $u_i \in U$. For every subset $S_j \ni u_i$, insert a unary e-node $S_j(\bot)$ inside $C_i$ (so picking subset $S_j$ satisfies $C_i$ at shared cost $1$ once $S_j(\bot)$ is materialized in the DAG!).
- Combine all element e-classes under a root tuple $\operatorname{Root}(C_1, \dots, C_n)$ with cost $0$.
- Any valid extracted DAG must select at least one e-node $S_j(\bot)$ per $C_i$; because identical sub-DAGs $S_j(\bot)$ are shared across all $C_i$ that select them, the total DAG node count equals $|\{S_j \text{ selected}\}| + 1$. Thus a DAG of cost $\le k + 1$ exists iff $U$ admits a set cover of size $\le k$! $\blacksquare$

---

## 4. Worked Numerical Trace

Consider two classic traces executed in [`compilers_and_polyhedral.py`](../compilers_and_polyhedral.py):

1. **Nelson–Oppen Congruence Closure ($f^3(a) = a \land f^5(a) = a \models f(a) = a$)**:
   - Intern subterms `a` (`c0`), `f(a)` (`c1`), `f^2(a)` (`c2`), `f^3(a)` (`c3`), `f^4(a)` (`c4`), `f^5(a)` (`c5`).
   - Merge `(c3, c0)` ($f^3(a) = a$): `rebuild()` sees parent `f(c3) = c4` and `f(c0) = c1` now share canonical key `("f", (c0,))`, triggering congruence merge `c4 == c1`. Next `f(c4) = c5` and `f(c1) = c2` share `("f", (c1,))`, triggering `c5 == c2`.
   - Now merge `(c5, c0)` ($f^5(a) = a$): since `c5 == c2`, this forces `c2 == c0` ($f^2(a) = a$). Then `rebuild()` propagates `f(c2) == f(c0)`, merging `c3 == c1`—and since `c3 == c0`, we conclude `c1 == c0`, refuting $f(a) \neq a$!
2. **Equality Saturation on `(a * 2) / 2`**:
   - Initial E-graph creates 5 e-classes for `"a"`, `"2"`, `("mul", a, 2)`, `("div", mul, 2)`.
   - Rules: `(?x * 2) -> (?x << 1)`, `(?x * ?y) / ?z -> ?x * (?y / ?z)`, `(?y / ?y) -> 1`, `(?x * 1) -> ?x`.
   - Iteration 1 matches rule 1 and rule 2 simultaneously **without deleting `(a * 2) / 2`**, adding `a << 1` and `a * (2 / 2)`.
   - Iteration 2 matches `2 / 2 -> 1`, merging e-class `(2 / 2)` with `"1"`.
   - Iteration 3 matches `a * 1 -> a`, merging the root e-class with `"a"`.
   - Iteration 4 finds zero new e-classes or e-nodes (`saturated = True`, 4 e-classes, 8 e-nodes). Bellman–Ford extraction returns minimum tree cost `1.0` with term `"a"`.

---

## 5. Complexity Comparison Table

| Operation / Variant | Complexity | Notes |
| :--- | :--- | :--- |
| **Nelson–Oppen Congruence Closure** | $O(m \log m)$ | Hashcons + heavy-light parent-list Union-Find |
| **`egg` Deferred `rebuild()`** | $O(m \log m)$ per epoch | Amortizes across batched rewrites |
| **Top-Down `ematch` (Tree pattern)** | $O(\lVert N \rVert^{h})$ worst-case | $h$ = pattern depth; mitigated by **relational e-matching** (`egglog`) |
| **Tree Cost Extraction (Bellman–Ford)** | $O(\lVert E \rVert \cdot \lVert \mathcal{C} \rVert)$ | Polynomial exact optimum for tree cost (no cycles) |
| **Shared-DAG Cost Extraction** | **NP-hard** | Typically solved via ILP / greedy heuristics |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Cyclic E-Graphs & Infinite Extraction Loops**: Applying commutativity (`a + b -> b + a`) or associativity creates cycles inside e-classes (`c0` contains `("add", c0, c1)`). Naive recursive top-down extraction diverges infinitely! `EGraph.extract_min_cost` avoids cycles via monotone Bellman–Ford relaxation: cyclic paths strictly increase finite positive costs, so `best_cost` converges cleanly in $\le |\mathcal{C}|$ passes.
2. **Exponential E-Graph Blowup (`AC`-matching)**: Saturating associativity + commutativity + distributivity creates $O(n!)$ equivalent trees; bounded `max_iters` and `node_limit` guard termination.
3. **Forgetting Read-Only vs Write Phase Separation**: Mutating e-classes mid-pattern-search invalidates iterators and mixes pre-rebuild stale canonical IDs. `EGraph.saturate` collects all `(eid, rhs, env)` matches first, then applies instantiations + merges, then calls `rebuild()`.
4. **Python Correspondence**:
   - `EGraph.add_enode`, `add_expr`, `merge`, and `rebuild()` implement the `egg` core invariants.
   - `EGraph.ematch` / `saturate` execute read-then-write equality saturation.
   - `nelson_oppen_congruence_closure` implements QF_EUF satisfiability checking.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Cross-Branch Connections**: Branch 06 SMT & Automated Reasoning ([`06-formal-verification-and-program-logics`](../../06-formal-verification-and-program-logics/README.md)) | Branch 16 Worst-Case Optimal Joins ([`16-database-theory-and-worst-case-optimal-joins`](../../16-database-theory-and-worst-case-optimal-joins/README.md), relational e-matching in `egglog` uses WCOJ / Generic Join!).
- **Verified Literature**: Nelson & Oppen (1980, `nelson1980fast`, DOI `10.1145/322186.322198`; 1979, `nelson-oppen-1979`, DOI `10.1145/357073.357079`); Tate et al. (2009, `tate2009equality`, DOI `10.1145/1480881.1480915`); Willsey et al. (2021, `willsey2021egg`, DOI `10.1145/3434304`); Zhang et al. (2023, `zhang2023better`, DOI `10.1145/3591239`).
- **Mastery Check**:
  - [ ] Explain why `egg`'s deferred `rebuild()` maintains the exact same congruence closure as eager merging while cutting hashcons churn.
  - [ ] Prove that $f^3(a) = a \land f^5(a) = a \implies f(a) = a$ via congruence closure steps.
  - [ ] Explain why tree extraction from a cyclic E-graph takes polynomial time via Bellman–Ford while DAG extraction is NP-hard (Set Cover reduction).
  - [ ] Trace how `zhang2023better` (`egglog`) replaces naive backtracking E-matching with Worst-Case Optimal Joins over relational E-tables.
