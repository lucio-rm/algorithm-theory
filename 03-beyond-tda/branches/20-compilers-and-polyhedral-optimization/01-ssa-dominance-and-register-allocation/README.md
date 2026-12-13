# Sub-Branch 20.1 — SSA Dominance, Iterated Dominance Frontiers & Register Allocation

> **Parent Treatise**: [Branch 20 Monograph](../README.md)  
> **Companion Module**: [`compilers_and_polyhedral.py`](../compilers_and_polyhedral.py) (`ControlFlowGraph`, `lengauer_tarjan_idom`, `compute_dominance_frontiers`, `iterated_dominance_frontier`, `build_interference_graph`, `chaitin_briggs_color`, `is_chordal_and_simplicial`, `greedy_color_peo`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) (Exercises 1–2, 4) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Optimizing compilers face a fundamental tension between **program representation** and **machine resource limits**. On the intermediate representation (IR) side, an imperative program may assign to the same variable `x` inside multiple branches and loops; to reason algebraically about `x` (constant propagation, dead-code elimination, global value numbering), every use of a value should point directly to a *single unique definition*. On the hardware target side, a CPU offers only a tiny fixed bank of $k$ architectural registers (typically $k \in \{16, 32\}$), whereas a transformed program may hold hundreds of simultaneously live temporary values.

**Static Single Assignment (SSA)** form and **Graph-Coloring Register Allocation** solve these twin bottlenecks via clean graph-theoretic reductions:

1. **Dominance Trees & Minimal $\phi$-Placement**: A basic block $d$ *dominates* block $n$ ($d \operatorname{dom} n$) if every execution path from the CFG entry to $n$ must pass through $d$. Rather than inserting costly $\phi$-merge nodes everywhere variables could collide ($O(|V| \cdot |\mathcal{V}|)$ worst-case naive placement), Cytron et al. (1991) place $\phi$-nodes strictly at the **Iterated Dominance Frontier** $\operatorname{DF}^+(S)$—the exact boundary where control-flow paths from distinct definitions reconverge.
2. **Almost-Linear Dominator Tree Construction**: Naive iterative dataflow dominance takes $O(|V| \cdot |E|)$ bitvector passes on irreducible CFGs. **Lengauer–Tarjan (1979)** exploits DFS spanning-tree timestamps and semidominators with path-compressed Union-Find to compute immediate dominators in $O(|E|\,\alpha(|E|, |V|))$ time.
3. **Register Allocation as Graph Coloring & SSA Chordality**: Modeling simultaneous variable liveness as an **interference graph** $G = (V_{\text{var}}, E_{\text{int}})$ reduces register assignment to proper $k$-coloring (Chaitin et al. 1981)—which is NP-complete for general CFGs. Remarkably, when a program is still in **strict SSA form**, every variable's live range forms a connected subtree of the dominator tree; consequently, SSA interference graphs are **chordal**, making optimal coloring ($\chi(G) = \omega(G)$) solvable in **linear time** $O(|V_{\text{var}}| + |E_{\text{int}}|)$!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $G_{\text{cfg}} = (V, E, r)$ | Control Flow Graph with basic blocks $V$, directed edges $E \subseteq V \times V$, and unique entry block $r \in V$. |
| $d \operatorname{dom} n$ | Dominance relation: every directed path from $r$ to $n$ passes through $d$. Strict dominance: $d \operatorname{sdom} n \iff (d \operatorname{dom} n \land d \neq n)$. |
| $\operatorname{idom}(n)$ | Immediate dominator of $n \neq r$: the unique strict dominator $d$ of $n$ dominated by every other strict dominator of $n$. |
| $\operatorname{DF}(x)$ | Dominance frontier of node $x \in V$: $\{y \in V : \exists p \in \operatorname{Pred}(y)\text{ such that } x \operatorname{dom} p \land \neg(x \operatorname{sdom} y)\}$. |
| $\operatorname{DF}^+(S)$ | Iterated dominance frontier of block set $S \subseteq V$: least fixpoint $\operatorname{DF}_1 = \operatorname{DF}(S)$, $\operatorname{DF}_{i+1} = \operatorname{DF}(S \cup \operatorname{DF}_i)$. |
| $\operatorname{dfn}(v),\, \operatorname{sdom}(w)$ | DFS preorder number of $v$; semidominator $\operatorname{sdom}(w) = \arg\min_{u} \{\operatorname{dfn}(u) : \exists \text{ path } u = v_0, v_1, \dots, v_k = w \text{ with } \operatorname{dfn}(v_i) > \operatorname{dfn}(w)\ \forall\, 0 < i < k\}$. |
| $G_{\text{int}} = (V_{\text{var}}, E_{\text{int}})$ | Undirected interference graph where $(u, v) \in E_{\text{int}}$ iff live intervals of $u$ and $v$ overlap (or $u$ is defined while $v$ is live-out and $u \neq v$). |
| $\chi(G_{\text{int}}),\, \omega(G_{\text{int}})$ | Chromatic number (minimum physical registers without spilling) and clique number (maximum simultaneously live variables). |

- **Minimal SSA Construction Problem**: Given $G_{\text{cfg}}$ and variable definition sets $\operatorname{Defs}(x) \subseteq V$, insert $\phi$-functions for $x$ at the minimum block set guaranteeing every use of $x$ is dominated by a single reaching definition along every path.
- **$k$-Register Allocation Problem**: Given $G_{\text{int}}$, register budget $k \in \mathbb{Z}_{>0}$, and spill costs $c: V_{\text{var}} \to \mathbb{R}_{>0}$, find a partial coloring $\kappa: V_{\text{var}} \setminus S \to \{0, \dots, k-1\}$ minimizing $\sum_{v \in S} c(v)$ such that $\kappa(u) \neq \kappa(v)$ for all $(u, v) \in E_{\text{int}}$ with $u, v \notin S$.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Lengauer–Tarjan Semidominator Theorem (1979)
**Statement**: Let $T$ be a DFS tree of $G_{\text{cfg}}$ rooted at $r$ with preorder numbers $\operatorname{dfn}(\cdot)$. For every $w \neq r$:
1. $\operatorname{idom}(w)$ is a proper ancestor of $w$ in $T$, and $\operatorname{sdom}(w)$ is a proper ancestor of $w$ in $T$.
2. Let $u$ be a vertex with minimum $\operatorname{dfn}(\operatorname{sdom}(u))$ among all ancestors $x$ of $w$ in $T$ satisfying $\operatorname{dfn}(\operatorname{sdom}(w)) < \operatorname{dfn}(x) \le \operatorname{dfn}(w)$. Then:
   $$\operatorname{idom}(w) = \begin{cases} \operatorname{sdom}(w) & \text{if } \operatorname{sdom}(u) = \operatorname{sdom}(w), \\ \operatorname{idom}(u) & \text{otherwise.} \end{cases}$$

**Proof Mechanism**:
1. *Why $\operatorname{sdom}(w)$ is a tree ancestor*: By the DFS white-path/parenthesis property, any edge $(x, y)$ in $G_{\text{cfg}}$ with $\operatorname{dfn}(x) < \operatorname{dfn}(y)$ must go from an ancestor $x$ to a descendant $y$ in $T$. Consider the semidominator path $u = v_0 \to v_1 \to \dots \to v_k = w$ where $\operatorname{dfn}(v_i) > \operatorname{dfn}(w)$ for $0 < i < k$. Because $v_0$ has the smallest DFS number on this path and $\operatorname{dfn}(v_0) \le \operatorname{dfn}(\operatorname{parent}(w)) < \operatorname{dfn}(w) < \operatorname{dfn}(v_1)$, the edge $(v_0, v_1)$ crosses from smaller DFS number to larger DFS number, forcing $v_0$ to be an ancestor of $v_1$ and inductively (via the lowest-numbered vertex invariant along the subpath) an ancestor of $w$ in $T$.
2. *Why $\operatorname{idom}(w) = \operatorname{sdom}(w)$ when $\operatorname{sdom}(u) \ge \operatorname{sdom}(w)$*: If some path from $r$ to $w$ bypassed $\operatorname{sdom}(w)$, it would leave the ancestor spine above $\operatorname{sdom}(w)$, enter a vertex $x$ strictly between $\operatorname{sdom}(w)$ and $w$ via vertices of DFS number $> \operatorname{dfn}(x)$, contradicting minimality of $\operatorname{sdom}(u)$ unless $\operatorname{sdom}(u) < \operatorname{sdom}(w)$. When $\operatorname{sdom}(u) < \operatorname{sdom}(w)$, every dominator of $u$ that also precedes $\operatorname{sdom}(w)$ dominates $w$, and no vertex strictly between $\operatorname{idom}(u)$ and $w$ can dominate $w$, yielding $\operatorname{idom}(w) = \operatorname{idom}(u)$. $\blacksquare$

### B. Cytron–Ferrante–Rosen–Wegman–Zadeck Dominance Frontier Criterion (1991)
**Statement**: A block $y$ belongs to $\operatorname{DF}(x)$ iff $x$ dominates a predecessor $p$ of $y$ but does not strictly dominate $y$. A $\phi$-node for variable $v$ is needed at block $y$ iff $y \in \operatorname{DF}^+(\operatorname{Defs}(v))$.

**Proof Mechanism**: Suppose $v$ is defined in block $x$ and reaches $y$ along some edge $p \to y$ where $x \operatorname{dom} p$. If $x$ strictly dominated $y$, then *every* path from $r$ to $y$ would pass through $x$, so no competing non-$x$-dominated definition could arrive at $y$ along another predecessor edge without passing through $x$ (or a nested dominance frontier inside $x$'s subtree). Conversely, if $\neg(x \operatorname{sdom} y)$, there exists a path from $r$ to $y$ avoiding $x$ after $r$ (or entering $y$ directly when $y=x$ in a loop), meaning two distinct reaching definitions converge at $y$, forcing a $\phi$-join. Iterating $\operatorname{DF}$ propagates newly created $\phi$-definitions until closure. $\blacksquare$

### C. Chordality & Linear-Time Optimality of Strict-SSA Interference Graphs (Hack et al. 2006)
**Statement**: In a strict SSA program (every use of $v$ is dominated by $v$'s unique definition), each variable's live set induces a **connected subtree** of the dominator tree $T_{\text{dom}}$. Consequently, the SSA interference graph $G_{\text{int}}$ is an intersection graph of subtrees of a tree—i.e., a **chordal graph**—for which $\chi(G_{\text{int}}) = \omega(G_{\text{int}})$, and Maximum Cardinality Search (Tarjan–Yannakakis 1984) yields an optimal coloring in $O(|V_{\text{var}}| + |E_{\text{int}}|)$ time!

**Proof Mechanism**:
1. *Subtree property*: Let $d_v$ be the unique block defining $v$ and let $B$ be any block where $v$ is live. Walk upward in $T_{\text{dom}}$ from $B$ to $d_v$: every intermediate block $A$ on this dominator-tree path dominates $B$ and is strictly dominated by $d_v$ (or equals $d_v$). Since $v$ is live at $B$, there is a CFG path from $B$ to a use $u$ without redefining $v$; because $d_v \operatorname{dom} A \operatorname{dom} B$, every path from $r$ to $B$ goes through $A$ and never passes $d_v$ again after leaving $d_v$ before reaching $B$. Thus $v$ is live throughout the entire dominator-tree path from $d_v$ to $B$, proving the live region of $v$ is a rooted subtree of $T_{\text{dom}}$.
2. *Gavril's Intersection Characterization*: By Gavril (1974), a graph is chordal if and only if it is the intersection graph of a family of subtrees of a tree. Two SSA variables interfere iff their live subtrees share a dominator-tree block (handling $\phi$-inputs carefully via parallel copy semantics). Because every chordal graph admits a simplicial Perfect Elimination Ordering (PEO), coloring in reverse PEO never encounters a non-clique neighborhood and uses exactly $\omega(G_{\text{int}})$ colors. $\blacksquare$

---

## 4. Worked Numerical Trace

Consider the 7-block CFG `entry -> {B1, B2}`, `B1 -> B3`, `B2 -> B3`, `B3 -> {B4, exit}`, `B4 -> {B5, B3}`, `B5 -> B3` executed by [`compilers_and_polyhedral.py`](../compilers_and_polyhedral.py):

1. **Lengauer–Tarjan `idom`**:
   - $\operatorname{idom}(\text{B1}) = \text{entry}$, $\operatorname{idom}(\text{B2}) = \text{entry}$, $\operatorname{idom}(\text{B3}) = \text{entry}$ (both `B1` and `B2` merge at `B3`), $\operatorname{idom}(\text{B4}) = \text{B3}$, $\operatorname{idom}(\text{B5}) = \text{B4}$, $\operatorname{idom}(\text{exit}) = \text{B3}$.
2. **Dominance Frontiers**:
   - Join nodes with $\ge 2$ predecessors are `B3` (preds `B1, B2, B4, B5`).
   - Walking `runner` up from `B1` stops at `idom(B3) = entry`, adding `B3` to $\operatorname{DF}(\text{B1})$. Same for `B2` ($\operatorname{DF}(\text{B2}) = \{\text{B3}\}$).
   - Walking from `B5` visits `B5 -> B4 -> B3` before hitting `entry`, adding `B3` to $\operatorname{DF}(\text{B5})$, $\operatorname{DF}(\text{B4})$, and $\operatorname{DF}(\text{B3})$!
   - Thus if variable `x` is defined in `{B1, B5}`, its iterated dominance frontier is $\operatorname{DF}^+(\{\text{B1}, \text{B5}\}) = \{\text{B3}\}$, placing **one** $\phi$-node at the loop header `B3`.
3. **Chaitin–Briggs $k$-Coloring vs Spill**:
   - Take a triangle $K_3 = \{x, y, z\}$ with spill costs $c(x) = 10, c(y) = 5, c(z) = 1$.
   - For $k = 3$: every vertex has degree $2 < 3$, so simplify pushes $x, y, z$ with zero spills and selects colors $\{0, 1, 2\}$.
   - For $k = 2$: no vertex has degree $< 2$. Chaitin's rule picks $z$ minimizing $c(z)/\deg(z) = 1/2 = 0.5$ as a potential spill, leaving edge $(x, y)$ where $\deg(x) = \deg(y) = 1 < 2$. Select pops $y \mapsto 0$, $x \mapsto 1$, and finds both colors $\{0, 1\}$ occupied on $z$'s neighbors $\implies z$ is spilled cleanly.

---

## 5. Complexity Comparison Table

| Algorithm | Time Complexity | Space | Optimality / Exactness |
| :--- | :--- | :--- | :--- |
| **Iterative Dataflow Dominators** | $O(\lvert V \rvert \cdot \lvert E \rvert)$ worst-case | $O(\lvert V \rvert^2)$ bitsets | Exact `idom` |
| **Lengauer–Tarjan (Path Compression)** | $O(\lvert E \rvert\,\alpha(\lvert E \rvert, \lvert V \rvert))$ | $O(\lvert V \rvert + \lvert E \rvert)$ | Exact `idom` in almost-linear time |
| **Cytron et al. Dominance Frontier + IDF** | $O(\lvert V \rvert + \lvert E \rvert + \sum \lvert \operatorname{DF} \rvert)$ | $O(\lvert V \rvert + \sum \lvert \operatorname{DF} \rvert)$ | Minimal $\phi$-placement ($O(\lvert V \rvert^2)$ worst-case DF size) |
| **Chaitin–Briggs Coloring** | $O(\lvert V_{\text{var}} \rvert + \lvert E_{\text{int}} \rvert)$ per pass | $O(\lvert V_{\text{var}} \rvert + \lvert E_{\text{int}} \rvert)$ | Heuristic; exact $k$-coloring is NP-complete on general CFGs |
| **Chordal SSA PEO Coloring (MCS)** | $O(\lvert V_{\text{var}} \rvert + \lvert E_{\text{int}} \rvert)$ | $O(\lvert V_{\text{var}} \rvert + \lvert E_{\text{int}} \rvert)$ | **Exact optimal** ($\chi = \omega$) for strict SSA pre-coalescing! |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Coalescing Destroys Chordality**: Aggressively coalescing move-related variables $x \leftarrow y$ before register allocation fuses two subtrees in $T_{\text{dom}}$ whose union may no longer be connected, turning an SSA chordal graph into a non-chordal $C_4$ (`c4_graph` in `compilers_and_polyhedral.py` fails `is_chordal_and_simplicial`). *Fix*: separate optimal SSA spilling (lowering pressure to $\le k$) from post-coloring register coalescing.
2. **Naive $O(|V|^2)$ Dominance Frontier Blowup**: On pathological ladders of nested `if` diamonds, $|\operatorname{DF}|$ can reach $\Theta(|V|^2)$ even when only one variable is live; Sreedhar–Gao DJ-graphs compute $\operatorname{IDF}(S)$ in $O(|E|)$ per variable without materializing full $\operatorname{DF}$.
3. **Unreachable Dead Blocks in Lengauer–Tarjan**: Feeding unreachable CFG blocks into `lengauer_tarjan_idom` without filtering `preds` causes uninitialized DFS numbers; `compilers_and_polyhedral.py` explicitly restricts `preds` to `reachable`.
4. **Python Correspondence**:
   - `lengauer_tarjan_idom(cfg)` implements balanced `link`/`eval_node`/`compress`.
   - `compute_dominance_frontiers(cfg, idom)` and `iterated_dominance_frontier(df, defs)` compute $\operatorname{DF}$ and $\operatorname{DF}^+$.
   - `chaitin_briggs_color(graph, k, spill_cost)` implements simplify, $c(v)/\deg(v)$ potential spill, and select.
   - `is_chordal_and_simplicial(graph)` runs Tarjan–Yannakakis MCS and verifies the simplicial clique invariant.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Upstream Prerequisites**: [`graph-foundations`](../../../../00-prerequisites/graph-foundations/README.md) (DFS trees, topological order) | [`data-structures`](../../../../00-prerequisites/data-structures/README.md) (Union-Find path compression).
- **Verified Literature**: Chaitin et al. (1981, `chaitin1981register`, DOI `10.1016/0096-0551(81)90048-5`); Cytron et al. (1991, `cytron1991efficiently`, DOI `10.1145/115372.115320`); Aho, Lam, Sethi & Ullman (2006, `aho2006compilers`).
- **Mastery Check**:
  - [ ] Explain why $\operatorname{sdom}(w)$ is always an ancestor of $w$ in the DFS tree $T$ and why $\operatorname{idom}(w) = \operatorname{idom}(u)$ when $\operatorname{sdom}(u) < \operatorname{sdom}(w)$.
  - [ ] Prove that every variable's live set in strict SSA forms a connected subtree of $T_{\text{dom}}$ and deduce chordality.
  - [ ] Trace Chaitin–Briggs simplify/spill/select on a $4$-clique and a $4$-cycle ($C_4$) for $k = 2, 3$.
  - [ ] Execute `compilers_and_polyhedral.py` and verify `is_chordal_and_simplicial` separates $K_3$ from $C_4$.
