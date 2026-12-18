# Branch 20 — Compilers, Polyhedral Scheduling & Equality Saturation

> **Position in Curriculum**: Stage 03 (Beyond Core TDA) — Branch 20  
> **Primary Companion Module**: [`compilers_and_polyhedral.py`](./compilers_and_polyhedral.py)  
> **Lecture Deck**: [`20-compilers-and-polyhedral-optimization.html`](../../../slides/beyond-tda/20-compilers-and-polyhedral-optimization.html)  
> **Exercise Suite**: [`problems.md`](./exercises/problems.md) | [`hints.md`](./exercises/hints.md) | [`solutions.md`](./exercises/solutions.md)  
> **Sub-Branches**: [01 SSA Dominance & Register Allocation](./01-ssa-dominance-and-register-allocation/README.md) | [02 Congruence Closure & Equality Saturation](./02-congruence-closure-and-equality-saturation/README.md) | [03 Polyhedral Farkas Scheduling & Tiling](./03-polyhedral-farkas-scheduling-and-tiling/README.md)

---

## Stage A — Plain-Language Intuition: Lifting Programs from Syntax Trees to Graphs, Equivalences, and Polyhedra

Why do naive optimizing compilers hit a wall on modern hardware? Because source code is written as a brittle, one-dimensional string of statements where **naming**, **rewrite order**, and **loop nesting** obscure the underlying mathematical dependencies:

1. **The Mutable Variable Bottleneck (Solved by SSA & Chordal Coloring)**: When a program reuses variable `x` across ten branches and loops, a compiler cannot easily tell which assignment reaches which use, and it must map hundreds of temporary values onto a tiny fixed file of $k \in \{16, 32\}$ CPU registers. **Static Single Assignment (SSA)** gives every assignment a unique immutable name and merges control-flow branches strictly at the **Iterated Dominance Frontier** ($\operatorname{DF}^+$) discovered via Lengauer–Tarjan dominator trees. Even deeper: because every strict-SSA variable's live range is a connected subtree of the dominator tree, the resulting register interference graph is **chordal**—collapsing an NP-complete graph coloring problem into an exact $O(|V| + |E|)$ greedy elimination pass!
2. **The Phase-Ordering Bottleneck (Solved by E-Graphs & Equality Saturation)**: Classical peephole optimizers apply rewrite rules destructively: rewriting $(a \times 2) / 2 \to (a \ll 1) / 2$ erases the multiplication needed to trigger $(a \times (2/2)) \to a \times 1 \to a$. **Equality Saturation** maintains *all* discovered equivalent expressions simultaneously inside a hash-consed **E-graph** backed by Nelson–Oppen congruence closure (`egg` deferred rebuilding), deferring the choice of optimal implementation until a single final Bellman–Ford or ILP extraction pass.
3. **The Loop Nest Bottleneck (Solved by Polyhedral Affine Farkas Scheduling)**: Deeply nested tensor and stencil loops (`for i ... for j ... A[i][j] = A[i-1][j] + A[i][j-1]`) perform billions of arithmetic operations whose causality constraints vary across every iteration pair $(\vec{i}, \vec{j})$. The **Polyhedral Model** treats loop iterations as integer points inside convex polytopes $\mathcal{D}_S \subseteq \mathbb{Z}^d$ and applies the **Affine Farkas Lemma** (LP Strong Duality) to eliminate universal quantifiers $\forall (\vec{i}, \vec{j}) \in \mathcal{D}_e$, automatically synthesizing parallel wavefront schedules and cache-optimal rectangular tiles via Linear Programming.

### Curriculum Map of Branch 20 Sub-Branches

| Sub-Branch | Core Mathematical Object | Flagship Guarantee | Companion Code Target |
| :--- | :--- | :--- | :--- |
| [01 SSA Dominance & Register Allocation](./01-ssa-dominance-and-register-allocation/README.md) | Dominator tree $T_{\text{dom}}$, Iterated Dominance Frontier $\operatorname{DF}^+$, Chordal interference graph $G_{\text{int}}$ | $O(\lVert E \rVert\alpha(\lVert E \rVert,\lVert V \rVert))$ Lengauer–Tarjan `idom`; exact $\chi(G_{\text{int}}) = \omega(G_{\text{int}})$ chordal SSA coloring in $O(\lVert V \rVert+\lVert E \rVert)$ | `ControlFlowGraph`, `lengauer_tarjan_idom`, `compute_dominance_frontiers`, `chaitin_briggs_color`, `is_chordal_and_simplicial` |
| [02 Congruence Closure & Equality Saturation](./02-congruence-closure-and-equality-saturation/README.md) | E-graph $(\mathcal{C}, N, H, \equiv)$, Nelson–Oppen congruence closure $\equiv^*$ | $O(m \log m)$ congruence rebuilding; polynomial Bellman–Ford tree extraction vs. NP-hard shared-DAG extraction | `ENode`, `EGraph`, `nelson_oppen_congruence_closure` |
| [03 Polyhedral Farkas Scheduling & Tiling](./03-polyhedral-farkas-scheduling-and-tiling/README.md) | Iteration polytopes $\mathcal{D}_S$, dependence polyhedra $\mathcal{D}_e$, Farkas dual multipliers $\vec{\lambda} \ge \vec{0}$ | Exact dualization of $\forall (\vec{i},\vec{j})\in\mathcal{D}_e: \Theta_T(\vec{j})-\Theta_S(\vec{i}) \ge 1$ into finite rational LP; Pluto permutability criterion | `PolyhedralDomain`, `AffineDependence`, `verify_farkas_certificate`, `solve_lp_fraction`, `synthesize_affine_schedule`, `check_pluto_tilability` |

---

## Stage B — Historical Genesis & Intellectual Lineage

- **1974–1979 (Graph Dominance & Semidominators)**: Aho, Ullman, and Tarjan studied control-flow dominance in early optimizing compilers. Lengauer and Tarjan (*ACM TOPLAS* 1979) introduced semidominators and balanced path compression over DFS trees, reducing dominator-tree construction from $O(|V|\cdot |E|)$ iterative bitvector dataflow to $O(|E|\,\alpha(|E|, |V|))$.
- **1980 (Congruence Closure in Decision Procedures)**: Greg Nelson and Derek C. Oppen (*J. ACM* 1980) formalized congruence closure over directed acyclic term graphs in $O(m \log m)$ time for the quantifier-free theory of equality with uninterpreted functions ($\text{QF\_EUF}$).
- **1981 (Register Allocation via Graph Coloring)**: Gregory J. Chaitin et al. (*Computer Languages* 1981) reduced global register allocation in the IBM PL.8 compiler to $k$-coloring of variable interference graphs, proving NP-completeness for general graphs and introducing the degree-$< k$ `simplify` / potential-spill stack heuristic (refined by Briggs, Cooper, Kennedy & Torczon 1994).
- **1991 (Static Single Assignment Form)**: Ron Cytron, Jeanne Ferrante, Barry K. Rosen, Mark N. Wegman, and F. Kenneth Zadeck (*ACM TOPLAS* 1991) proved that minimal $\phi$-node placement is characterized exactly by the iterated dominance frontier $\operatorname{DF}^+(\operatorname{Defs}(v))$.
- **1992 (Polyhedral Affine Scheduling via Farkas Lemma)**: Paul Feautrier (*Int. J. Parallel Programming* 1992) showed that applying the Affine Farkas Lemma converts universally quantified affine causality constraints over polyhedral loop nests into finite linear programs for 1D and multidimensional lexicographic schedules.
- **2005–2006 (Chordality of SSA Interference Graphs)**: Brisk et al., Bouchez et al., and Sebastian Hack, Daniel Grund, and Gerhard Goos (*CC* 2006) proved that strict SSA live ranges are subtrees of the dominator tree, making SSA interference graphs chordal and polynomial-time colorable without coalescing.
- **2008 (Pluto Automatic Locality & Parallelism Tiling)**: Uday Bondhugula, Albert Hartono, J. Ramanujam, and P. Sadayappan (*PLDI* 2008) unified polyhedral communication minimization and rectangular cache tiling via non-negative dependence hyperplanes ($\phi(\vec{j}) - \phi(\vec{i}) \ge 0$).
- **2009–2023 (Equality Saturation, `egg`, and `egglog`)**: Ross Tate, Michael Stepp, Zachary Tatlock, and Sorin Lerner (*POPL* 2009) introduced Equality Saturation for compiler optimization; Max Willsey et al. (*POPL* 2021) discovered deferred congruence rebuilding (`egg`); Yihong Zhang et al. (*PLDI* 2023) unified E-graphs with Datalog and Worst-Case Optimal Joins (`egglog`).

---

## Stage C — Concrete Motivating Problem & Worked Numerical Traces

### Motivating Problem
Suppose an AI compiler backend compiles a loop kernel that repeatedly updates a 2D state array while computing algebraic address expressions inside branched control flow. It must:
1. Place minimal $\phi$-nodes on the CFG and allocate variables to $k$ hardware registers.
2. Simplify redundant algebraic indexing expressions like $(a \times 2) / 2$ without suffering phase-ordering traps.
3. Reschedule and tile the 2D stencil `A[i][j] = A[i-1][j] + A[i][j-1]` into parallel cache-blocked wavefronts.

### Worked Trace 1 — Lengauer–Tarjan Dominators, Iterated Dominance Frontiers & Chordal Coloring
Consider the 7-block CFG $G_{\text{cfg}}$ with `entry` $\to \{\text{B1}, \text{B2}\}$, $\text{B1} \to \text{B3}$, $\text{B2} \to \text{B3}$, $\text{B3} \to \{\text{B4}, \text{exit}\}$, $\text{B4} \to \{\text{B5}, \text{B3}\}$, $\text{B5} \to \text{B3}$:
1. **DFS Preorder & Semidominators**:
   - DFS order: `dfn(entry)=0, dfn(B1)=1, dfn(B3)=2, dfn(B4)=3, dfn(B5)=4, dfn(exit)=5, dfn(B2)=6`.
   - For `B3`: predecessors are `B1` (`dfn=1`), `B2` (`dfn=6 > 2`, whose ancestor path traces back to `entry` with `dfn=0`), `B4` (`dfn=3 > 2`), and `B5` (`dfn=4 > 2`). Minimum semidominator candidate gives $\operatorname{sdom}(\text{B3}) = \text{entry}$ and $\operatorname{idom}(\text{B3}) = \text{entry}$.
   - Complete immediate dominator map:
     $$\operatorname{idom}(\text{B1}) = \text{entry},\; \operatorname{idom}(\text{B2}) = \text{entry},\; \operatorname{idom}(\text{B3}) = \text{entry},\; \operatorname{idom}(\text{B4}) = \text{B3},\; \operatorname{idom}(\text{B5}) = \text{B4},\; \operatorname{idom}(\text{exit}) = \text{B3}.$$
2. **Dominance Frontiers ($\operatorname{DF}$) & Iterated Dominance Frontier ($\operatorname{DF}^+$)**:
   - Only `B3` has $\ge 2$ predecessors (`{B1, B2, B4, B5}`).
   - Runner from `B1` stops at `idom(B3) = entry`, inserting `B3` into $\operatorname{DF}(\text{B1})$.
   - Runner from `B2` inserts `B3` into $\operatorname{DF}(\text{B2})$.
   - Runner from `B5` climbs `B5 -> B4 -> B3 -> entry`, inserting `B3` into $\operatorname{DF}(\text{B5})$, $\operatorname{DF}(\text{B4})$, and $\operatorname{DF}(\text{B3})$.
   - If variable `x` is defined in $S = \{\text{B1}, \text{B5}\}$, then $\operatorname{DF}_1 = \operatorname{DF}(\text{B1}) \cup \operatorname{DF}(\text{B5}) = \{\text{B3}\}$ and $\operatorname{DF}_2 = \operatorname{DF}(S \cup \{\text{B3}\}) = \{\text{B3}\}$, so $\operatorname{DF}^+(S) = \{\text{B3}\}$: **exactly one $\phi$-node** is placed at loop header `B3`.
3. **Register Interference & Chordality**:
   - Live intervals on linear order $[0, 5]$: $v_1=[0,3], v_2=[1,4], v_3=[2,5]$ form a triangle $K_3$ with $\omega(K_3) = \chi(K_3) = 3$.
   - Maximum Cardinality Search produces PEO $[v_1, v_2, v_3]$; greedy coloring with $k=3$ colors $\{v_1 \mapsto 0, v_2 \mapsto 1, v_3 \mapsto 2\}$ with $0$ spills. With $k=2$ and spill costs $c = (10, 5, 1)$, Chaitin's rule spills $v_3$ ($\min c/\deg = 1/2 = 0.5$) and 2-colors $\{v_1, v_2\}$.

### Worked Trace 2 — Nelson–Oppen Congruence Closure & `egg` Deferred Rebuilding
Suppose we assert $f^3(a) = a$ and $f^5(a) = a$ and ask whether $f(a) = a$:
1. Intern subterms into e-classes: $c_0 = a,\; c_1 = f(c_0),\; c_2 = f(c_1),\; c_3 = f(c_2),\; c_4 = f(c_3),\; c_5 = f(c_4)$.
2. **Merge $(c_3, c_0)$ ($f^3(a) = a$)**:
   - `find(c_3) = c_0`. Re-canonicalizing parent $f(c_3) \in c_4$ yields `("f", (c_0,))`, which collides in the hashcons table $H$ with $f(c_0) \in c_1$!
   - Congruence merges $(c_4, c_1)$, which in turn re-canonicalizes $f(c_4) \in c_5$ to `("f", (c_1,))`, colliding with $f(c_1) \in c_2$ and merging $(c_5, c_2)$!
3. **Merge $(c_5, c_0)$ ($f^5(a) = a$)**:
   - Since $\operatorname{find}(c_5) = c_2$, this merges $(c_2, c_0)$ ($f^2(a) = a$).
   - Parent $f(c_2) \in c_3$ (already in $c_0$) now re-canonicalizes to `("f", (c_0,))`, colliding with $f(c_0) \in c_1$!
   - Congruence merges $(c_1, c_0)$, proving $f(a) = a$ in $O(m \log m)$ operations!

### Worked Trace 3 — Affine Farkas Scheduling & Pluto Tiling on a 2D Wavefront Stencil
Consider `S: A[i][j] = A[i-1][j] + A[i][j-1]` over $0 \le i, j \le 3$:
1. **Dependence Polyhedra**:
   - `north` ($e_1: (i, j) \to (i', j') = (i+1, j)$): defined by $r_1: i' - i - 1 \ge 0$, $r_2: i - i' + 1 \ge 0$, $r_3: j' - j \ge 0$, $r_4: j - j' \ge 0$, plus domain bounds $0 \le i \le 2,\; 0 \le j \le 3$.
   - `west` ($e_2: (i, j) \to (i', j') = (i, j+1)$): defined analogously with $j' - j - 1 \ge 0$.
2. **Exact Affine Farkas Certificate for $\Theta(i, j) = i + j$**:
   - Causality requires $\psi(i, j, i', j') = \Theta(i', j') - \Theta(i, j) - 1 = -i - j + i' + j' - 1 \ge 0$ for all $(i, j, i', j') \in \mathcal{D}_{e_1}$.
   - Choose Farkas multipliers $\lambda_0 = 0,\; \lambda_1 = 1,\; \lambda_3 = 1$ (all others $0$):
     $$\lambda_0 + \lambda_1(i' - i - 1) + \lambda_3(j' - j) = -i - j + i' + j' - 1 \equiv \psi(i, j, i', j').$$
   - By the Affine Farkas Lemma, $\Theta(i, j) = i + j$ is a valid 1D causal wavefront schedule!
3. **Pluto Tiling Check**:
   - Band $\Phi_1(i, j) = (i + j,\; j)$ has dependence differences $\Delta \Phi_1(e_1) = (1, 0) \ge \vec{0}$ and $\Delta \Phi_1(e_2) = (1, 1) \ge \vec{0}$. Since every component is $\ge 0$, rectangular $B \times B$ tiling $(\lfloor (i+j)/B \rfloor, \lfloor j/B \rfloor)$ is $100\%$ legal!
   - Band $\Phi_2(i, j) = (i + j,\; i - j)$ has $\Delta \Phi_2(e_2) = (1, -1)$ with negative second coordinate $-1 < 0$, which creates a tile-level dependence cycle between neighboring tiles and fails `check_pluto_tilability`.

---

## Stage D — Algorithmic Walkthrough: The Modern Optimizing Compiler Pipeline

```
  Source AST / Imperative IR
          │
          ▼
  [Phase 1: Control-Flow & SSA Construction (Sub-Branch 20.1)]
    1. Build CFG G = (V, E, entry) and DFS spanning tree T
    2. Compute semidominators sdom(w) and immediate dominators idom(w) via Lengauer-Tarjan
    3. Compute Dominance Frontiers DF(x) and Iterated Dominance Frontiers DF^+(Defs(v))
    4. Insert minimal φ-nodes and rename variables into strict SSA form
          │
          ▼
  [Phase 2: Equality Saturation & Algebraic Optimization (Sub-Branch 20.2)]
    1. Intern SSA expressions into hash-consed E-graph (e-nodes N, e-classes C)
    2. Loop until saturation or budget:
         a. Read Phase: E-match rewrite patterns l -> r across e-classes
         b. Write Phase: Add instantiated RHS e-nodes and enqueue merge(c_l, c_r)
         c. Deferred Rebuild: Restore congruence closure H[canon(n)] == find(c) in O(m log m)
    3. Extract lowest-cost expression tree (Bellman-Ford DP) or shared DAG (ILP)
          │
          ▼
  [Phase 3: Polyhedral Loop Transformation & Tiling (Sub-Branch 20.3)]
    1. Extract affine loop iteration domains D_S and data-dependence polyhedra D_e
    2. Apply Affine Farkas Lemma to dualize ∀(i,j) ∈ D_e into non-negative multipliers λ ≥ 0
    3. Solve rational LP/ILP for multidimensional Pluto schedule Φ(i) with ΔΦ_p ≥ 0
    4. Strip-mine and interchange permutable bands into cache-resident tiles
          │
          ▼
  [Phase 4: Register Allocation (Sub-Branch 20.1)]
    1. Build live-range interference graph G_int = (V_var, E_int)
    2. On strict SSA (chordal G_int): run Maximum Cardinality Search PEO -> exact χ(G) = ω(G) coloring
    3. Post-coalescing / general graphs: run Chaitin-Briggs simplify / potential-spill / select
```

---

## Stage E — Mathematical Foundations & Formal Definitions

| Symbol | Domain & Definition |
| :--- | :--- |
| $G_{\text{cfg}} = (V, E, r)$ | Directed control-flow graph with vertex set $V$, edge set $E \subseteq V \times V$, and entry $r \in V$. |
| $d \operatorname{dom} n,\, \operatorname{idom}(n)$ | Dominance relation ($d$ lies on every path $r \leadsto n$) and unique immediate strict dominator of $n \neq r$. |
| $\operatorname{DF}(x),\, \operatorname{DF}^+(S)$ | Dominance frontier $\{y \in V : \exists p \in \operatorname{Pred}(y),\, x \operatorname{dom} p \land \neg(x \operatorname{sdom} y)\}$ and least fixpoint closure $\operatorname{DF}^+(S)$. |
| $G_{\text{int}} = (V_{\text{var}}, E_{\text{int}})$ | Undirected register interference graph; chordal if every induced cycle of length $\ge 4$ has a chord. |
| $(\mathcal{C}, N, H, \operatorname{find})$ | E-graph with e-classes $\mathcal{C}$, e-nodes $N = \{(f, \vec{c})\}$, hashcons map $H: N_{\text{canon}} \to \mathcal{C}$, and Union-Find representative $\operatorname{find}$. |
| $\mathcal{D}_S = \{\vec{i} \in \mathbb{Z}^{d_S} : A_S \vec{i} + \vec{b}_S \ge \vec{0}\}$ | Polyhedral integer iteration domain of loop statement $S$. |
| $\mathcal{D}_e = \{(\vec{i}, \vec{j}) : D_e \binom{\vec{i}}{\vec{j}} + \vec{d}_{0,e} \ge \vec{0}\}$ | Polyhedral data-dependence relation for producer-consumer pair $e = (S \to T)$. |
| $\Theta_S(\vec{i}) = \vec{\theta}_S^T \vec{i} + t_S$ | Affine timestamp schedule mapping iteration $\vec{i} \in \mathcal{D}_S$ to rational/integer execution time. |

### Core Structural Definitions
1. **Semidominator (Lengauer–Tarjan 1979)**: Given DFS preorder numbering $\operatorname{dfn}: V \to \{0, \dots, |V|-1\}$, the semidominator of $w \neq r$ is
   $$\operatorname{sdom}(w) = \arg\min_{u \in V} \big\{\operatorname{dfn}(u) : \exists \text{ path } (u = v_0, v_1, \dots, v_k = w) \text{ with } \operatorname{dfn}(v_i) > \operatorname{dfn}(w)\;\forall\, 1 \le i \le k-1\big\}.$$
2. **Simplicial Vertex & Perfect Elimination Ordering (PEO)**: In an undirected graph $G = (V, E)$, a vertex $v$ is *simplicial* if its neighbors $N(v)$ induce a clique. An ordering $(v_1, \dots, v_n)$ is a PEO if each $v_i$ is simplicial in the induced subgraph $G[\{v_1, \dots, v_i\}]$.
3. **E-Graph Congruence Invariant**: For all e-nodes $n_1 = (f, (c_1, \dots, c_k))$ and $n_2 = (g, (d_1, \dots, d_m))$ in $N$:
   $$f = g \;\land\; k = m \;\land\; \forall j,\, \operatorname{find}(c_j) = \operatorname{find}(d_j) \implies \operatorname{find}(\operatorname{eclass}(n_1)) = \operatorname{find}(\operatorname{eclass}(n_2)).$$
4. **Polyhedral Causality & Full Permutability**: A multidimensional affine schedule $\Phi_S: \mathcal{D}_S \to \mathbb{Z}^k$ is *causal* if $\Phi_T(\vec{j}) \succ_{\text{lex}} \Phi_S(\vec{i})$ for all $e = (S \to T)$ and $(\vec{i}, \vec{j}) \in \mathcal{D}_e$, and *fully permutable* (tileable) if $\phi_{T,p}(\vec{j}) - \phi_{S,p}(\vec{i}) \ge 0$ for every coordinate $p \in \{1, \dots, k\}$.

---

## Stage F — Algorithm Construction & Correctness Invariants

### 1. Lengauer–Tarjan Dominator Tree & Iterated Dominance Frontier
- **Precondition**: Directed CFG $G_{\text{cfg}} = (V, E, r)$ with all vertices filtered to the reachable set from $r$.
- **Loop Invariant (Reverse DFS Sweep $i = |V|-1 \dots 1$)**: When processing vertex $w$ with $\operatorname{dfn}(w) = i$, every vertex $x$ with $\operatorname{dfn}(x) > i$ has already had its final semidominator $\operatorname{sdom}(x)$ computed and has been linked (`link(parent[x], x)`) into the auxiliary Union-Find forest; therefore `eval_node(v)` on any predecessor $v$ of $w$ returns the vertex $u$ on the forest path to $v$ minimizing $\operatorname{dfn}(\operatorname{sdom}(u))$.
- **Postcondition**: For each vertex $w \neq r$, letting $u$ denote the vertex returned by `eval(parent[w])` along its bucket tree-path, the first pass assigns $\operatorname{idom}(w) = \operatorname{sdom}(w)$ if $\operatorname{sdom}(u) = \operatorname{sdom}(w)$ else $\operatorname{idom}(w) = u$ (a proxy ancestor), and the forward pass $i = 1 \dots |V|-1$ resolves any deferred $\operatorname{idom}(w) \neq \operatorname{sdom}(w)$ via $\operatorname{idom}(w) \leftarrow \operatorname{idom}(\operatorname{idom}(w))$, yielding the exact dominator tree $T_{\text{dom}}$.

### 2. Deferred E-Graph Rebuilding (`egg`, Willsey et al. 2021)
- **Loop Invariant**: Between saturation epochs, `worklist` is empty and the Hashcons Invariant $H[\operatorname{canon}(n)] = \operatorname{find}(c)$ holds for every e-class $c$ and $n \in \text{nodes}[c]$. During the write phase, `merge(c1, c2)` unions equivalence classes and appends the merged root to `worklist`. Inside `rebuild()`, while `worklist` is non-empty, popping dirty classes, re-canonicalizing their parent e-nodes, and merging colliding hashcons entries monotonically coarsens $\equiv$ until `worklist` empties and full congruence closure is restored.

### 3. Feautrier–Farkas Affine Schedule Synthesis
- **Construction**: For each dependence polyhedron $\mathcal{D}_e = \{\vec{x} \in \mathbb{R}^{d_S + d_T} : D_e \vec{x} + \vec{d}_{0,e} \ge \vec{0}\}$, introduce non-negative multiplier variables $\lambda_{e,0} \ge 0$ and $\vec{\lambda}_e \in \mathbb{Q}_{\ge 0}^{m_e}$. Equate the coefficients of $\vec{i}, \vec{j}$ and the constant term in
  $$\Theta_T(\vec{j}) - \Theta_S(\vec{i}) - \delta_e \equiv \lambda_{e,0} + \vec{\lambda}_e^T \left(D_e \binom{\vec{i}}{\vec{j}} + \vec{d}_{0,e}\right),$$
  and solve the resulting rational Linear Program via two-phase Simplex with Bland's anti-cycling pivot rule.

---

## Stage G — Theorems, Explicit Assumptions & Step-by-Step Proofs

### Theorem 1 (Dominance Tree Existence & Lengauer–Tarjan Semidominator Identity)
**Statement**: *In any flowgraph $G_{\text{cfg}} = (V, E, r)$ where every $v \in V$ is reachable from $r$, the strict dominance relation $\operatorname{sdom}$ forms a tree rooted at $r$. Moreover, for any DFS tree $T$ with preorder numbers $\operatorname{dfn}(\cdot)$ and any vertex $w \neq r$, let $u$ minimize $\operatorname{dfn}(\operatorname{sdom}(u))$ among all proper descendants of $\operatorname{sdom}(w)$ that are ancestors of $w$ in $T$ (including $w$). Then:*
$$\operatorname{idom}(w) = \begin{cases} \operatorname{sdom}(w) & \text{if } \operatorname{sdom}(u) = \operatorname{sdom}(w), \\ \operatorname{idom}(u) & \text{if } \operatorname{dfn}(\operatorname{sdom}(u)) < \operatorname{dfn}(\operatorname{sdom}(w)). \end{cases}$$

**Step-by-Step Proof**:
1. *Tree Structure of Dominance*: Suppose $d_1 \operatorname{sdom} w$ and $d_2 \operatorname{sdom} w$ with $d_1 \neq d_2$. On any simple path $P$ from $r$ to $w$, both $d_1$ and $d_2$ must appear. Without loss of generality let $d_1$ appear before $d_2$ on $P$. If some path $Q$ from $r$ to $d_2$ avoided $d_1$, concatenating $Q$ with the suffix of $P$ from $d_2$ to $w$ would yield a path from $r$ to $w$ avoiding $d_1$, contradicting $d_1 \operatorname{sdom} w$. Hence $d_1 \operatorname{sdom} d_2$, proving the dominators of $w$ are totally ordered and form a unique tree $T_{\text{dom}}$ rooted at $r$.
2. *Semidominator Ancestor Property*: By the definition of $\operatorname{sdom}(w)$, the tree parent $p = \operatorname{parent}_T(w)$ is a trivial length-1 semidominator path $(p, w)$, so $\operatorname{dfn}(\operatorname{sdom}(w)) \le \operatorname{dfn}(p) < \operatorname{dfn}(w)$. On the witness path $\operatorname{sdom}(w) = v_0 \to v_1 \to \dots \to v_k = w$ with $\operatorname{dfn}(v_i) > \operatorname{dfn}(w)$ for $0 < i < k$, the DFS white-path theorem guarantees that because $v_0$ has $\operatorname{dfn}(v_0) < \operatorname{dfn}(w)$ and reaches $w$ through vertices discovered after $w$, $w$ must lie in the DFS subtree of $v_0$; thus $\operatorname{sdom}(w)$ is a proper $T$-ancestor of $w$, and $\operatorname{idom}(w)$ is a $T$-ancestor of $\operatorname{sdom}(w)$.
3. *Case 1 ($\operatorname{sdom}(u) = \operatorname{sdom}(w)$)*: Suppose for contradiction that $\operatorname{sdom}(w)$ did not dominate $w$. Then there exists a path $P: r \leadsto w$ avoiding $\operatorname{sdom}(w)$. Let $x$ be the last vertex on $P$ with $\operatorname{dfn}(x) < \operatorname{dfn}(\operatorname{sdom}(w))$, and let $y$ be the first vertex on $P$ after $x$ lying on the $T$-tree path from $\operatorname{sdom}(w)$ to $w$ (so $\operatorname{dfn}(\operatorname{sdom}(w)) < \operatorname{dfn}(y) \le \operatorname{dfn}(w)$). The subpath of $P$ from $x$ to $y$ uses only vertices with DFS number $> \operatorname{dfn}(y)$, which implies $\operatorname{dfn}(\operatorname{sdom}(y)) \le \operatorname{dfn}(x) < \operatorname{dfn}(\operatorname{sdom}(w))$, contradicting $\operatorname{sdom}(u) = \operatorname{sdom}(w)$! Thus $\operatorname{sdom}(w)$ dominates $w$, and since no vertex strictly between $\operatorname{sdom}(w)$ and $w$ can dominate $w$ (the semidominator path bypasses them), $\operatorname{idom}(w) = \operatorname{sdom}(w)$.
4. *Case 2 ($\operatorname{dfn}(\operatorname{sdom}(u)) < \operatorname{dfn}(\operatorname{sdom}(w))$)*: Here the semidominator path for $u$ bypasses $\operatorname{sdom}(w)$, so no vertex below $\operatorname{sdom}(u)$ dominates $w$. Conversely, every dominator of $u$ is an ancestor of $\operatorname{sdom}(u)$ and therefore dominates every semidominator path into the subtree between $\operatorname{sdom}(w)$ and $w$, establishing $\operatorname{idom}(w) = \operatorname{idom}(u)$. $\blacksquare$

### Theorem 2 (Cytron et al. Iterated Dominance Frontier $\phi$-Placement Theorem, 1991)
**Statement**: *For any variable $v$ with initial assignment blocks $S = \operatorname{Defs}(v) \subseteq V$, the minimal set of join blocks requiring $\phi$-assignments so that every path from $r$ to any block $b$ contains a unique most-recent dominating definition of $v$ is the Iterated Dominance Frontier $\operatorname{DF}^+(S)$.*

**Step-by-Step Proof**:
1. Let $J(S)$ denote the set of join blocks $z \in V$ where two non-null paths $P_1: d_1 \leadsto p_1 \to z$ and $P_2: d_2 \leadsto p_2 \to z$ from distinct definitions $d_1 \neq d_2 \in S$ first meet at $z$.
2. We prove $J(S) = \operatorname{DF}^+(S)$. First, suppose $d \in S$ defines $v$ and $z \in \operatorname{DF}(d)$. By definition, $d$ dominates some predecessor $p_1$ of $z$ (giving a path $d \leadsto p_1 \to z$), yet $\neg(d \operatorname{sdom} z)$, so there exists a path from $r$ (containing the entry initialization of $v$) to some predecessor $p_2 \to z$ avoiding $d$; thus two distinct definitions converge at $z$, requiring a $\phi$-node at $z$. By induction on fixpoint iterations, $\operatorname{DF}^+(S) \subseteq J(S)$.
3. Conversely, suppose paths from distinct definitions $d_1, d_2 \in S \cup J(S)$ first converge at $z$ via predecessors $p_1, p_2 \in \operatorname{Pred}(z)$. Consider the lowest ancestor $a_1$ of $p_1$ in $T_{\text{dom}}$ that lies in $S \cup J(S)$ and dominates $p_1$ without strictly dominating $z$. Because $a_1 \operatorname{dom} p_1$ and $\neg(a_1 \operatorname{sdom} z)$, we have $z \in \operatorname{DF}(a_1)$. By structural induction up the dominator tree, $a_1 \in S \cup \operatorname{DF}^+(S)$, which forces $z \in \operatorname{DF}(S \cup \operatorname{DF}^+(S)) = \operatorname{DF}^+(S)$. Thus $J(S) = \operatorname{DF}^+(S)$. $\blacksquare$

### Theorem 3 (Chordality of Strict-SSA Interference Graphs, Hack et al. 2006)
**Statement**: *In any strict SSA program (every variable $v$ has a unique definition block $d_v$ that dominates every use of $v$), the live-range interference graph $G_{\text{int}} = (V_{\text{var}}, E_{\text{int}})$ is chordal. Consequently, $\chi(G_{\text{int}}) = \omega(G_{\text{int}})$, and optimal register coloring (without spilling or move coalescing) is computable in linear time $O(|V_{\text{var}}| + |E_{\text{int}}|)$.*

**Step-by-Step Proof**:
1. *Live Ranges as Dominator-Tree Subtrees*: Let $L(v) \subseteq V$ be the set of CFG blocks where SSA variable $v$ is live. If $b \in L(v)$, there is a $v$-definition-free path from $b$ to some block $u$ using $v$. By the strict SSA invariant, $d_v \operatorname{dom} u$, which implies $d_v \operatorname{dom} b$ (otherwise a path $r \leadsto b \leadsto u$ would reach $u$ without passing through $d_v$). Furthermore, for any block $a$ on the dominator-tree path $d_v \leadsto b$ ($d_v \operatorname{dom} a \operatorname{dom} b$), every path $r \leadsto b$ must traverse $a$ after its last visit to $d_v$, so $v$ is already defined and not redefined along $a \leadsto b \leadsto u$, proving $a \in L(v)$. Hence $L(v)$ induces a connected rooted subtree of $T_{\text{dom}}$ with root $d_v$.
2. *Gavril's Subtree Intersection Theorem (1974)*: Two SSA variables $u, v$ interfere iff their live subtrees $L(u)$ and $L(v)$ intersect (specifically, iff $d_u \in L(v)$ or $d_v \in L(u)$). By Gavril's theorem, the intersection graph of a family of subtrees of a tree is always **chordal** (contains no induced cycle $C_k$ for $k \ge 4$).
3. *Perfect Elimination Ordering & $\chi = \omega$*: Order variables by postorder (bottom-up) traversal of their definition roots $d_v$ in $T_{\text{dom}}$. When $v$ is eliminated, every remaining neighbor $u$ of $v$ has $d_u$ an ancestor of $d_v$ and $d_v \in L(u)$; therefore all such neighbors share the vertex $d_v$ in $T_{\text{dom}}$, forming a clique! Coloring in reverse PEO uses at most $\max_v (|N_{\text{higher}}(v)| + 1) \le \omega(G_{\text{int}})$ colors, and since $\chi(G) \ge \omega(G)$ always holds, $\chi(G_{\text{int}}) = \omega(G_{\text{int}})$. $\blacksquare$

### Theorem 4 (Nelson–Oppen Congruence Closure & `egg` Deferred Rebuilding, 1980 / 2021)
**Statement**: *Given a term DAG / E-graph with $m$ total child edges and a batch of equality merges $\mathcal{E}$, deferred congruence rebuilding (`rebuild()`) terminates in $O(m \log m)$ amortized time and produces the unique least congruence relation $\equiv^*$ containing $\mathcal{E}$.*

**Step-by-Step Proof**:
1. *Lattice Uniqueness*: The set of equivalence relations on e-nodes $N$ ordered by refinement ($\equiv_1 \sqsubseteq \equiv_2 \iff \equiv_1 \subseteq \equiv_2$) is a finite complete lattice. Because the intersection of any family of congruence relations containing $\mathcal{E}$ is again a congruence relation containing $\mathcal{E}$, a unique least congruence closure $\equiv^*$ exists.
2. *Soundness & Completeness of `rebuild()`*: Every merge performed during `rebuild()` equates two e-classes containing e-nodes $n_1 = (f, \vec{c}_1)$ and $n_2 = (f, \vec{c}_2)$ whose canonical child tuples match under $\operatorname{find}$, so by induction $\equiv_{\text{alg}} \subseteq \equiv^*$. Upon termination (`worklist == []`), every e-node $n \in N$ is indexed in $H$ under its current canonical key $\operatorname{canon}(n)$, so no two congruent e-nodes remain in distinct e-classes; thus $\equiv_{\text{alg}}$ is a congruence containing $\mathcal{E}$, giving $\equiv^* \subseteq \equiv_{\text{alg}}$.
3. *$O(m \log m)$ Amortized Complexity via Heavy-Light Parent Merging*: When two e-classes $c_1, c_2$ merge, Union-Find merges the smaller parent list into the larger parent list. Each parent edge $(n, p)$ (of which there are at most $m$ total) belongs to a class whose size at least doubles whenever its parent list is scanned and re-canonicalized. Hence each parent edge is re-canonicalized at most $\lfloor \log_2 m \rfloor$ times across the entire sequence of merges, taking $O(m \log m)$ hashcons operations and $O(m\,\alpha(m))$ Union-Find steps. $\blacksquare$

### Theorem 5 (Affine Farkas Lemma & Feautrier Polyhedral Scheduling, 1992)
**Statement**: *Let $\mathcal{P} = \{\vec{x} \in \mathbb{R}^n : A \vec{x} + \vec{b} \ge \vec{0}\}$ be a non-empty polyhedron ($A \in \mathbb{R}^{m \times n}, \vec{b} \in \mathbb{R}^m$). An affine function $\psi(\vec{x}) = \vec{c}^T \vec{x} + c_0$ satisfies $\psi(\vec{x}) \ge 0$ for all $\vec{x} \in \mathcal{P}$ if and only if there exist $\lambda_0 \ge 0$ and $\vec{\lambda} \in \mathbb{R}_{\ge 0}^m$ such that:*
$$\vec{c} = A^T \vec{\lambda} \quad\text{and}\quad c_0 = \lambda_0 + \vec{b}^T \vec{\lambda}.$$

**Step-by-Step Proof**:
1. *Sufficiency ($\Leftarrow$)*: If $\vec{c} = A^T \vec{\lambda}$ and $c_0 = \lambda_0 + \vec{b}^T \vec{\lambda}$ with $\lambda_0 \ge 0, \vec{\lambda} \ge \vec{0}$, then for every $\vec{x} \in \mathcal{P}$:
   $$\psi(\vec{x}) = \vec{c}^T \vec{x} + c_0 = \vec{\lambda}^T A \vec{x} + \lambda_0 + \vec{\lambda}^T \vec{b} = \lambda_0 + \sum_{r=1}^m \lambda_r (A_r \vec{x} + b_r) \ge 0$$
   because each factor $\lambda_r \ge 0$ and $A_r \vec{x} + b_r \ge 0$.
2. *Necessity ($\Rightarrow$)*: Suppose $\vec{c}^T \vec{x} + c_0 \ge 0$ for all $\vec{x} \in \mathcal{P}$. Because $\mathcal{P} \neq \emptyset$, the primal linear program
   $$v^* = \min_{\vec{x} \in \mathbb{R}^n} \big\{\vec{c}^T \vec{x} \;\big|\; A \vec{x} \ge -\vec{b}\big\}$$
   is both feasible and bounded below by $-c_0$, so it attains a finite optimal value $v^* \ge -c_0$.
3. By the **Strong Duality Theorem of Linear Programming**, the dual linear program
   $$\max_{\vec{\lambda} \in \mathbb{R}^m} \big\{-\vec{b}^T \vec{\lambda} \;\big|\; A^T \vec{\lambda} = \vec{c},\; \vec{\lambda} \ge \vec{0}\big\}$$
   is also feasible and attains an optimal dual solution $\vec{\lambda}^* \ge \vec{0}$ with $-\vec{b}^T \vec{\lambda}^* = v^* \ge -c_0$.
4. Define $\lambda_0 = c_0 + v^* = c_0 - \vec{b}^T \vec{\lambda}^* \ge 0$. Then $A^T \vec{\lambda}^* = \vec{c}$ and $c_0 = \lambda_0 + \vec{b}^T \vec{\lambda}^*$, completing the equivalence. $\blacksquare$

### Theorem 6 (Pluto Permutability & Rectangular Tiling Theorem, Bondhugula et al. 2008)
**Statement**: *A band of $k$ independent affine hyperplanes $\Phi_S(\vec{i}) = (\phi_{S,1}(\vec{i}), \dots, \phi_{S,k}(\vec{i}))$ can be legally strip-mined and interchanged into rectangular $B_1 \times \dots \times B_k$ tiles for all integers $B_p \ge 1$ if and only if for every dependence $e = (S \to T)$ and every $(\vec{i}, \vec{j}) \in \mathcal{D}_e$:*
$$\forall p \in \{1, \dots, k\}:\quad \phi_{T,p}(\vec{j}) - \phi_{S,p}(\vec{i}) \ge 0, \qquad\text{and}\qquad \Phi_T(\vec{j}) \succ_{\text{lex}} \Phi_S(\vec{i}).$$

**Step-by-Step Proof**:
1. Under rectangular tiling, iteration $\vec{i}$ maps to the $2k$-tuple $(\vec{t}_S(\vec{i}),\, \vec{\ell}_S(\vec{i}))$ where $t_{S,p}(\vec{i}) = \lfloor \phi_{S,p}(\vec{i}) / B_p \rfloor$ is the tile coordinate and $\ell_{S,p}(\vec{i}) = \phi_{S,p}(\vec{i}) \bmod B_p$ is the point coordinate inside the tile.
2. *Sufficiency*: Assume $\phi_{T,p}(\vec{j}) \ge \phi_{S,p}(\vec{i})$ for all $p \in \{1, \dots, k\}$. Because the floor function $x \mapsto \lfloor x / B_p \rfloor$ is monotonically non-decreasing for $B_p \ge 1$, we have $t_{T,p}(\vec{j}) \ge t_{S,p}(\vec{i})$ for every $p \in \{1, \dots, k\}$!
   - If $t_{T,p}(\vec{j}) > t_{S,p}(\vec{i})$ for some $p$, let $p^*$ be the first such index; then $t_{T,r}(\vec{j}) = t_{S,r}(\vec{i})$ for all $r < p^*$ and $t_{T,p^*}(\vec{j}) > t_{S,p^*}(\vec{i})$, so $\vec{t}_T(\vec{j}) \succ_{\text{lex}} \vec{t}_S(\vec{i})$ (the consumer tile executes strictly after the producer tile).
   - If $\vec{t}_T(\vec{j}) = \vec{t}_S(\vec{i})$ (both iterations lie inside the *same* tile), then for every $p$, $\ell_{T,p}(\vec{j}) - \ell_{S,p}(\vec{i}) = \phi_{T,p}(\vec{j}) - \phi_{S,p}(\vec{i})$, which is lexicographically positive by assumption $\Phi_T(\vec{j}) \succ_{\text{lex}} \Phi_S(\vec{i})$.
3. *Necessity*: Conversely, suppose for some $(\vec{i}, \vec{j}) \in \mathcal{D}_e$ we have $\Phi_T(\vec{j}) \succ_{\text{lex}} \Phi_S(\vec{i})$ yet $\phi_{T,q}(\vec{j}) < \phi_{S,q}(\vec{i})$ at some coordinate $q > 1$ while $\phi_{T,1}(\vec{j}) > \phi_{S,1}(\vec{i})$. Choose tile size $B_1 > \max(\phi_{T,1}(\vec{j}), \phi_{S,1}(\vec{i}))$ (assuming shifted $\phi_1 \ge 0$) and $B_q = 1$: then $t_{T,1}(\vec{j}) = 0 = t_{S,1}(\vec{i})$, while $t_{T,q}(\vec{j}) = \phi_{T,q}(\vec{j}) < \phi_{S,q}(\vec{i}) = t_{S,q}(\vec{i})$, forcing the consumer tile to execute *before* the producer tile! $\blacksquare$

---

## Stage H — Complexity Derivations (Asymptotic & Non-Asymptotic)

| Algorithm / Operation | Non-Asymptotic Operation Count | Memory / Space | Key Trade-off & Exactness |
| :--- | :--- | :--- | :--- |
| **Lengauer–Tarjan Dominators** | $\le 4\lvert E \rvert + \lvert V \rvert\,\alpha(\lvert E \rvert, \lvert V \rvert)$ pointer/eval ops | $7\lvert V \rvert$ integer arrays | Almost-linear exact `idom`; beats $O(\lvert V \rvert\cdot\lvert E \rvert)$ bitsets on large irreducible CFGs |
| **Iterated Dominance Frontier ($\operatorname{DF}^+$)** | $\sum_{x \in V} \lvert \operatorname{Pred}(x) \rvert + \lvert \mathcal{V}_{\text{var}} \rvert \cdot \lvert \operatorname{DF} \rvert$ | $O(\lvert V \rvert + \lvert \operatorname{DF} \rvert)$ | Linear in output size; worst-case $O(\lvert V \rvert^2)$ on nested diamond ladders |
| **Chordal SSA PEO Coloring (MCS)** | $2(\lvert V_{\text{var}} \rvert + \lvert E_{\text{int}} \rvert)$ bucket steps | $O(\lvert V_{\text{var}} \rvert + \lvert E_{\text{int}} \rvert)$ | Exact optimal $\chi = \omega$ on strict SSA prior to move coalescing |
| **Chaitin–Briggs Register Allocation** | $O(\lvert V_{\text{var}} \rvert^2 + \lvert E_{\text{int}} \rvert)$ per coalesce/spill round | $O(\lvert V_{\text{var}} \rvert + \lvert E_{\text{int}} \rvert)$ | Handles non-chordal coalesced graphs; heuristic for NP-complete $k$-coloring |
| **Nelson–Oppen / `egg` Rebuilding** | $\le m \log_2 m$ parent re-canonicalizations | $O(\lvert N \rvert + \lvert \mathcal{C} \rvert)$ hashcons | Deferred rebuilding amortizes $B$ rewrites into 1 pass per epoch |
| **Feautrier Farkas LP Schedule** | Simplex / IPM over $\sum_e (m_e + 1)$ dual vars | $O(N_{\text{rows}} \cdot N_{\text{cols}})$ rational tableau | Exact poly-time over $\mathbb{Q}$; integer ILP schedule is NP-complete in dimension $d$ |

### Concrete Non-Asymptotic Sizing Comparison
Consider a function with $|V| = 2{,}000$ basic blocks, $|E| = 3{,}500$ CFG edges, and $|V_{\text{var}}| = 5{,}000$ SSA variables:
- **Iterative Bitvector Dominators**: Each bitvector has $2{,}000 / 64 \approx 32$ 64-bit words. Across $15$ dataflow passes, intersection costs $15 \times 3{,}500 \times 32 \approx 1.68 \times 10^6$ word operations.
- **Lengauer–Tarjan**: Performs 1 DFS ($5{,}500$ visits) + 1 reverse sweep ($3{,}500$ `eval_node` calls with $\alpha(3500, 2000) \le 2$), totaling $\approx 1.6 \times 10^4$ operations—a **$100\times$ reduction**!
- **E-Graph Deferred vs. Eager Rebuilding**: On an E-graph with $m = 10{,}000$ edges and $B = 500$ matches in one saturation epoch, eager per-merge upward closure can cascade through shared parent chains $500 \times 10{,}000 = 5 \times 10^6$ times, whereas deferred `rebuild()` scans dirty parents once at epoch end in $\le 10{,}000 \log_2(10{,}000) \approx 1.33 \times 10^5$ hashcons lookups.

---

## Stage I — Counterexamples, Tightness & Structural Failure Cases

1. **Coalescing Breaks SSA Chordality ($C_4$ Counterexample)**: In strict SSA, live ranges are dominator-tree subtrees (chordal). However, if the register allocator greedily coalesces move-related variables (`x_phi = x_1` across a loop back-edge) *before* coloring, two subtrees are fused into a single vertex whose combined neighborhood can form an induced 4-cycle $C_4$ (`c4_graph` in `compilers_and_polyhedral.py`), where $\omega(C_4) = 2 = \chi(C_4)$ yet no simplicial vertex exists (every vertex in $C_4$ has two non-adjacent neighbors)!
2. **Cyclic E-Graphs Break Naive Recursive AST Extraction**: Applying commutativity (`a + b -> b + a`) or associativity creates directed cycles inside E-classes (e.g., class $c$ contains `("add", c, zero)`). A naive memoized top-down DFS extractor enters an infinite loop; bottom-up Bellman–Ford relaxation over strictly positive operator costs converges in $\le |\mathcal{C}|$ iterations because cycles only increase tree cost.
3. **Tree Cost vs. Shared-DAG Cost Divergence in E-Graphs**: For expression `x = g(h(a)); y = x + x`, tree cost counts `g(h(a))` twice ($2 \cdot \operatorname{cost}(g) + 2 \cdot \operatorname{cost}(h) + \operatorname{cost}(+)$), potentially preferring an expensive unshared rewrite over a shared subexpression. Exact shared-DAG extraction is NP-hard via Set Cover reduction.
4. **Lexicographically Positive Schedule That Fails Rectangular Tiling**: For the 2D stencil with dependence vectors $(1, 0)$ and $(0, 1)$, the schedule $\Phi(i, j) = (i + j,\; i - j)$ is strictly lexicographically positive on both dependences ($\Delta \Phi = (1, 1) \succ_{\text{lex}} \vec{0}$ and $(1, -1) \succ_{\text{lex}} \vec{0}$), so sequential execution in $\Phi$-order is valid. Yet rectangular $2 \times 2$ tiling fails because $\Delta \phi_2(0, 1) = -1 < 0$ creates bidirectional dependencies between adjacent tiles!
5. **Real vs. Integer Polyhedral Hull Gap**: If a dependence polyhedron $\mathcal{D}_e$ contains no integer lattice points ($\mathcal{D}_e \cap \mathbb{Z}^d = \emptyset$) due to stride parity (e.g., `A[2*i] = A[2*j + 1]`), no actual runtime dependence exists, yet its rational relaxation $\mathcal{D}_{e,\mathbb{R}}$ may be non-empty and force unnecessary serialization unless integer GCD / Omega / ISL emptiness checks are run first.

---

## Stage J — Companion Pure Python Implementation Walkthrough

The companion module [`compilers_and_polyhedral.py`](./compilers_and_polyhedral.py) implements every algorithm from scratch using only the Python standard library (`fractions.Fraction`, `dataclasses`, `typing`):

- **Part 1 — SSA & Register Allocation**:
  - `ControlFlowGraph(entry, succs)`: Directed CFG representation with `.nodes`, `.preds()`, and `.reachable_nodes()`.
  - `lengauer_tarjan_idom(cfg)`: Full Lengauer–Tarjan algorithm with DFS preorder numbering, balanced `link`/`eval_node`/`compress`, and semidominator bucket resolution.
  - `dominator_tree_children(idom)`, `compute_dominance_frontiers(cfg, idom)`, and `iterated_dominance_frontier(df, defining_blocks)`: Cytron et al. (1991) minimal $\phi$-placement engine.
  - `LiveInterval`, `build_interference_graph(intervals)`, `verify_coloring(graph, colors)`: Liveness intersection and coloring verification.
  - `chaitin_briggs_color(graph, k, spill_cost)`: Chaitin–Briggs degree-$<k$ simplify, minimum $c(v)/\deg(v)$ optimistic potential-spill selection, and stack pop coloring.
  - `is_chordal_and_simplicial(graph)` and `greedy_color_peo(graph, peo)`: Tarjan–Yannakakis Maximum Cardinality Search (MCS) chordality checker and exact $\chi = \omega$ PEO register allocator.
- **Part 2 — Congruence Closure & Equality Saturation**:
  - `ENode(op, children)` and `EGraph()`: Hash-consed equivalence graph with Union-Find, parent tracking, deferred `rebuild()`, pattern `ematch()`, equality saturation loop `saturate()`, and Bellman–Ford `extract_min_cost()`.
  - `nelson_oppen_congruence_closure(equalities, disequalities)`: Quantifier-free $\text{QF\_EUF}$ decision procedure returning `(is_sat, egraph, witness)`.
- **Part 3 — Polyhedral Compilation & Affine Farkas Scheduling**:
  - `LinearInequality`, `PolyhedralDomain`, `AffineDependence`: Exact `Fraction` representations of iteration and dependence polyhedra with integer point enumerators.
  - `verify_farkas_certificate(dep, target_coeffs, target_const, lambda_0, lambdas)`: Exact algebraic verifier of the Affine Farkas identity.
  - `solve_lp_fraction(num_vars, equalities, inequalities, objective)`: Exact rational Two-Phase Simplex solver with Bland's anti-cycling rule.
  - `synthesize_affine_schedule(...)` and `synthesize_multidim_schedule(...)`: Automatic Feautrier LP schedule and Farkas multiplier synthesizers.
  - `check_pluto_tilability(...)` and `tile_band_schedule(...)`: Pluto hyperplane permutability verifier and rectangular tile code execution generator.

Run the full verification suite directly:
```bash
python3 -B 03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/compilers_and_polyhedral.py
```

---

## Stage K — Industrial & Scientific Grounding

### Documented Engineering Systems
- **LLVM & GCC Core Backends**: Both LLVM (`lib/IR/Dominators.cpp`, `PromoteMemoryToRegister.cpp`, `RegAllocGreedy.cpp`) and GCC (`dominance.cc`, `tree-into-ssa.cc`) rely on Lengauer–Tarjan / Semi-NCA dominator trees and Cytron et al. iterated dominance frontiers for SSA construction.
- **MLIR (Multi-Level Intermediate Representation) & Polyhedral Tensor Compilers**: LLVM/MLIR's `Affine` dialect, **Polly** (LLVM Polyhedral Loop Optimizer), **PLuTo**, **Halide**, **Apache TVM**, **XLA**, and **Triton** use polyhedral iteration domains, Farkas scheduling, and rectangular/wavefront tiling to fuse and tile matrix-multiplication and attention kernels onto GPU SRAM and TPU systolic arrays.
- **`egg` & `egglog` in Production Synthesizers**: The `egg` and `egglog` equality-saturation engines power **Herbie** (floating-point accuracy rewriter), **Cranelift / Wasmtime** (WebAssembly JIT mid-end verified isle rules), **TASO / Tensat** (deep learning computation graph substitution), and **Ruler** (automated SIMD/circuit synthesis).

### Relevant Engineering Roles & Required Skills
- **Compiler & ML Systems Engineer** (NVIDIA, Google XLA/MLIR, Modular, Meta PyTorch 2 Inductor, Apple GPU Compilers): Requires mastery of SSA dominance, register pressure/spilling trade-offs, E-graph rewrite systems, and polyhedral loop tiling.
- **Automated Reasoning & Verification Engineer** (AWS Zelkova, Microsoft Z3, Synopsys EDA): Combines Nelson–Oppen congruence closure with DPLL(T) and equality saturation for equivalence checking.

---

## Stage L — Cross-Multiverse Connections & Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from Graph Traversal (`00.3`), Linear Programming (`01.05`), and Reductions (`01.07`) when optimizing compilers must transform arbitrary control-flow and term graphs without losing semantic equivalence—converting cyclic term rewriting (`e-graphs`), affine loop-nest scheduling (`polyhedra`), and SSA interference coloring into exact algebraic and polyhedral algorithms.
2. **What Is Genuinely Algorithmic**: Lengauer–Tarjan semidominator trees ($O(m \alpha(m, n))$), Cytron et al. iterated dominance frontier $\operatorname{DF}^+(S)$ SSA construction, chordality of strict-SSA interference graphs ($k$-coloring in linear time vs. general NP-completeness), Nelson–Oppen $O(m \log m)$ congruence closure with `egg` deferred rebuilding, Bellman–Ford vs. Set-Cover NP-hardness of cyclic E-graph extraction, and Affine Farkas Lemma / Feautrier / Pluto loop scheduling & tiling.
3. **Required Mathematical Foundations**: DFS spanning trees and dominance posets (`00.3`), Disjoint-Set Union-Find (`00.2`), LP Strong Duality and Farkas's Lemma (`01.05`), chordal graphs and Set-Cover reductions (`01.07`), and lattice/integer hulls (`02.04`).
4. **Topics Belonging to a Separate Discipline**: Hardware ISA microarchitecture (pipeline hazards, branch predictors, cache-associativity circuits), lexical parsing grammar design (LL/LR parser generators), runtime garbage collectors, and ABI/linker OS engineering belong to Computer Architecture and Systems Compilers rather than TDA.
5. **Cross-Branch Knowledge Transfer**:
   - *Upstream Prerequisites*: [`00-prerequisites/data-structures`](../../../00-prerequisites/data-structures/README.md) (Union-Find with path compression drives Lengauer–Tarjan `eval/link` and congruence closure); [`00-prerequisites/graph-foundations`](../../../00-prerequisites/graph-foundations/README.md) (DFS white-path theorem and topological sorting); [`01-core-tda/linear-programming`](../../../01-core-tda/linear-programming/README.md) (LP duality and Farkas's Lemma power Feautrier scheduling); [`01-core-tda/reductions-and-complexity`](../../../01-core-tda/reductions-and-complexity/README.md) ($k$-coloring NP-completeness and Set Cover $\le_p$ E-graph DAG extraction).
   - *Sibling Stage 02 & Stage 03 Bridges*: [`02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies`](../../../02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/README.md) (integer hulls tighten dependence polyhedra); [`03-beyond-tda/branches/06-formal-verification-and-program-logics`](../06-formal-verification-and-program-logics/README.md) (Nelson–Oppen congruence closure in SMT); [`03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins`](../16-database-theory-and-worst-case-optimal-joins/README.md) (`egglog` `[zhang2023better]` compiles E-graph pattern matching into Generic Join WCOJ!).
6. **What a Student Should Learn**: Compute Lengauer–Tarjan dominators and $\operatorname{DF}^+$ SSA placement, prove chordality of strict-SSA interference graphs, derive `egg`'s amortized congruence-rebuilding bound and DAG extraction hardness, synthesize affine schedules via Farkas multipliers, and verify implementations in [`compilers_and_polyhedral.py`](./compilers_and_polyhedral.py).

---

## Stages M & N — Level 5 Doctoral Preparation & Level 6 Frontier Challenges

- **Level 5 Doctoral Research Pathway** (see [`04-research-frontier/phd-pathways/README.md`](../../../04-research-frontier/phd-pathways/README.md)):
  - *Relational E-Matching via Worst-Case Optimal Joins*: Replicate Zhang et al. (*PLDI* 2023, `egglog`), proving how conjunctive multi-pattern E-matching reduces to cyclic relational joins where AGM and Generic Join improve asymptotic matching time over top-down backtracking.
  - *SSA Spilling vs. Coalescing Decomposition*: Formalize Hack et al.'s decoupling of register allocation into optimal Belady/ILP spilling (lowering max clique size $\omega(G_{\text{int}}) \le k$) followed by chordal PEO coloring and SSA-tree deconstruction coalescing.
- **Level 6 Frontier Open Problems** (see [`04-research-frontier/open-problems/README.md`](../../../04-research-frontier/open-problems/README.md)):
  1. **Parameterized Complexity & Approximation of Shared-DAG E-Graph Extraction**: While tree extraction is in $\mathbf{P}$ and general DAG extraction is NP-hard (inapproximable within $(1-o(1))\ln n$ via Set Cover), what structural parameters of compiler E-graphs (bounded treewidth of the e-class dependency graph, bounded sharing arity) admit fixed-parameter tractable (FPT) or constant-factor bicriteria extraction algorithms?
  2. **Unified Polyhedral–E-Graph Tensor Co-Optimization**: E-graphs excel at algebraic tensor identity rewriting without loop-bound awareness, whereas polyhedral schedulers optimize affine loop nests for a fixed statement AST. Constructing a decidable, tractable joint domain combining parametric presburger polyhedra with congruence-closed E-classes remains an active frontier in ML compiler research.

---

## Stage O — Authoritative Verified Bibliography

1. **Nelson, G., & Oppen, D. C. (1980)**. *Fast Decision Procedures Based on Congruence Closure*. Journal of the ACM, 27(2):356–364. DOI: `10.1145/322186.322198` (`[nelson1980fast]`).
2. **Chaitin, G. J., Auslander, M. A., Chandra, A. K., Cocke, J., Hopkins, M. E., & Markstein, P. W. (1981)**. *Register Allocation via Coloring*. Computer Languages, 6(1):47–57. DOI: `10.1016/0096-0551(81)90048-5` (`[chaitin1981register]`).
3. **Cytron, R., Ferrante, J., Rosen, B. K., Wegman, M. N., & Zadeck, F. K. (1991)**. *Efficiently Computing Static Single Assignment Form and the Control Dependence Graph*. ACM Transactions on Programming Languages and Systems (TOPLAS), 13(4):451–490. DOI: `10.1145/115372.115320` (`[cytron1991efficiently]`).
4. **Feautrier, P. (1992)**. *Some Efficient Solutions to the Affine Scheduling Problem. Part I. One-Dimensional Time*. International Journal of Parallel Programming, 21(5):313–347. DOI: `10.1007/BF01407835` (`[feautrier1992some]`).
5. **Aho, A. V., Lam, M. S., Sethi, R., & Ullman, J. D. (2006)**. *Compilers: Principles, Techniques, and Tools* (2nd ed., "Dragon Book"). Addison-Wesley (`[aho2006compilers]`).
6. **Bondhugula, U., Hartono, A., Ramanujam, J., & Sadayappan, P. (2008)**. *A Practical Automatic Polyhedral Parallelizer and Locality Optimizer*. In Proceedings of ACM SIGPLAN PLDI 2008, pp. 101–113. DOI: `10.1145/1375581.1375595` (`[bondhugula2008practical]`).
7. **Tate, R., Stepp, M., Tatlock, Z., & Lerner, S. (2009)**. *Equality Saturation: A New Approach to Optimization*. In Proceedings of ACM SIGPLAN-SIGACT POPL 2009, pp. 264–276. DOI: `10.1145/1480881.1480915` (`[tate2009equality]`).
8. **Willsey, M., Nandi, C., Wang, Y. R., Flatt, O., Tatlock, Z., & Panchekha, P. (2021)**. *egg: Fast and Extensible Equality Saturation*. Proceedings of the ACM on Programming Languages (PACMPL / POPL 2021), 5(POPL):1–29. DOI: `10.1145/3434304` (`[willsey2021egg]`).
9. **Zhang, Y., Wang, Y. R., Flatt, O., Cao, D., Zucker, P., Rosenthal, E., Tatlock, Z., & Willsey, M. (2023)**. *Better Together: Unifying Datalog and Equality Saturation*. Proceedings of the ACM on Programming Languages (PACMPL / PLDI 2023), 7(PLDI):468–492. DOI: `10.1145/3591239` (`[zhang2023better]`).

---

## Stage P — Mastery Verification Checklist

- [ ] Compute DFS preorder numbers, semidominators $\operatorname{sdom}(w)$, immediate dominators $\operatorname{idom}(w)$, and iterated dominance frontiers $\operatorname{DF}^+(S)$ on a looped CFG with diamonds.
- [ ] Prove that strict SSA live ranges are subtrees of $T_{\text{dom}}$, deduce chordality of $G_{\text{int}}$, and construct a post-coalescing $C_4$ counterexample.
- [ ] Prove the $O(m \log m)$ amortized bound of Nelson–Oppen congruence closure and `egg` deferred rebuilding via heavy-light parent-list merging.
- [ ] Prove why minimum-cost tree extraction from a cyclic E-graph is polynomial (Bellman–Ford) while minimum-cost shared-DAG extraction is NP-hard (Set Cover reduction).
- [ ] Derive the Affine Farkas Lemma from LP Strong Duality and synthesize an exact Farkas multiplier certificate $\vec{\lambda} \ge \vec{0}$ for 2D wavefront scheduling $\Theta(i, j) = i + j$.
- [ ] Verify Pluto's non-negative hyperplane condition $\phi_p(\vec{j}) - \phi_p(\vec{i}) \ge 0$ for rectangular cache tiling and execute all 15 verification exercises in [`exercises/solutions.md`](./exercises/solutions.md).
