# Compilers, Polyhedral Scheduling & Equality Saturation — Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/20-compilers-and-polyhedral-optimization`  
**Companion Implementation**: [`../compilers_and_polyhedral.py`](../compilers_and_polyhedral.py)  
**Distribution**: 15 progressive problems across Levels 0–6 (`#problem-1` through `#problem-15`).  
**Instructions**: Attempt each problem independently before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces

<a id="problem-1"></a>
### Exercise 1: Control-Flow Dominance, Dominator Trees, and Minimal $\phi$-Placement
- **Difficulty**: `Level 0`
- **Problem Focus**: Trace immediate dominators, dominance frontiers, and iterated dominance frontiers on a Concrete Control Flow Graph (CFG) with branches and a natural loop.
- **Statement**:
  Consider the 7-block CFG $G_{\text{cfg}} = (V, E, \text{entry})$ with edges:
  $$\text{entry} \to \{\text{B1}, \text{B2}\},\quad \text{B1} \to \{\text{B3}\},\quad \text{B2} \to \{\text{B3}\},\quad \text{B3} \to \{\text{B4}, \text{exit}\},\quad \text{B4} \to \{\text{B5}, \text{B3}\},\quad \text{B5} \to \{\text{B3}\}.$$
  1. Prove from first principles that the strict dominance relation $\operatorname{sdom}$ forms a tree rooted at $\text{entry}$, and compute $\operatorname{idom}(v)$ for every $v \in V$.
  2. Using Cytron et al.'s runner algorithm, compute the dominance frontier $\operatorname{DF}(x)$ for every block $x \in V$.
  3. Suppose variable `x` is assigned in $S_x = \{\text{B1}, \text{B5}\}$ and variable `y` is assigned in $S_y = \{\text{B4}\}$. Compute the iterated dominance frontiers $\operatorname{DF}^+(S_x)$ and $\operatorname{DF}^+(S_y)$ where $\phi$-nodes must be placed.
  4. Verify your trace in Python using `ControlFlowGraph`, `lengauer_tarjan_idom`, `compute_dominance_frontiers`, and `iterated_dominance_frontier`.

<a id="problem-2"></a>
### Exercise 2: Interval Interference Graphs and Proper Register Coloring
- **Difficulty**: `Level 0`
- **Problem Focus**: Construct a register interference graph from overlapping live intervals and determine its clique and chromatic numbers.
- **Statement**:
  Suppose five SSA temporary variables have live program-point intervals:
  $$I_a = [0, 4],\quad I_b = [1, 3],\quad I_c = [2, 6],\quad I_d = [5, 8],\quad I_e = [6, 9].$$
  1. Construct the adjacency sets of the interference graph $G_{\text{int}} = (V_{\text{var}}, E_{\text{int}})$ where $(u, v) \in E_{\text{int}} \iff I_u \cap I_v \neq \emptyset$.
  2. Find the maximum clique size $\omega(G_{\text{int}})$ and exhibit a minimum proper coloring proving $\chi(G_{\text{int}}) = \omega(G_{\text{int}}) = 3$.
  3. Verify the interference graph, chordality, and $3$-coloring in Python using `LiveInterval`, `build_interference_graph`, and `chaitin_briggs_color`.

---

## Level 1 — Standard Baseline Implementation

<a id="problem-3"></a>
### Exercise 3: Chaitin–Briggs Graph-Coloring Register Allocator & Spill Cost Heuristic
- **Difficulty**: `Level 1`
- **Problem Focus**: Trace Chaitin–Briggs `simplify` / `potential_spill` / `select` phases when register pressure exceeds hardware budget $k$.
- **Statement**:
  Consider an interference graph consisting of a $4$-clique $\{v_0, v_1, v_2, v_3\}$ plus an attached pendant vertex $v_4$ adjacent only to $v_0$, with spill costs $c(v_0)=20,\; c(v_1)=12,\; c(v_2)=9,\; c(v_3)=3,\; c(v_4)=10$ and register budget $k = 3$.
  1. Trace the `simplify` step: explain why $v_4$ ($\deg(v_4) = 1 < 3$) is immediately pushed onto the stack without spilling, leaving the $4$-clique $\{v_0, v_1, v_2, v_3\}$ where every vertex has degree $3 \ge k$.
  2. Evaluate Chaitin's spill metric $c(v)/\deg(v)$ on $\{v_0, v_1, v_2, v_3\}$, identify the potential spill victim $v_3$, and explain why removing $v_3$ reduces all remaining degrees to $2 < k$.
  3. Trace the `select` (pop) phase and verify in Python that $\{v_0, v_1, v_2, v_4\}$ receive valid colors in $\{0, 1, 2\}$ while only $v_3$ is actually spilled.

<a id="problem-4"></a>
### Exercise 4: Nelson–Oppen Congruence Closure on Uninterpreted Functions
- **Difficulty**: `Level 1`
- **Problem Focus**: Trace congruence propagation over cyclic unary and binary function equations.
- **Statement**:
  Consider the quantifier-free $\text{QF\_EUF}$ formula:
  $$\Phi \;\equiv\; \big(f(f(f(a))) = a\big) \;\land\; \big(f(f(f(f(f(a))))) = a\big) \;\land\; \big(g(f(a), b) \neq g(a, b)\big).$$
  1. Prove algebraically using greatest common divisors of periods ($\gcd(3, 5) = 1$) why $f^3(a) = a \land f^5(a) = a \models f(a) = a$.
  2. Trace the exact sequence of hashcons collisions and e-class merges triggered when asserting $f^3(a) = a$ followed by $f^5(a) = a$, and deduce $g(f(a), b) = g(a, b)$ (proving $\Phi$ is unsatisfiable).
  3. Verify unsatisfiability in Python using `nelson_oppen_congruence_closure`.

---

## Level 2 — Core Algorithmic Design

<a id="problem-5"></a>
### Exercise 5: Chordality of Strict-SSA Interference Graphs vs. Non-Chordal Coalescing
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that strict SSA interference graphs are chordal and demonstrate how aggressive register move-coalescing creates an induced $C_4$ without a simplicial vertex.
- **Statement**:
  1. Prove that in strict SSA form, the set of basic blocks $L(v)$ where variable $v$ is live forms a connected rooted subtree of the dominator tree $T_{\text{dom}}$ rooted at $v$'s unique definition block $d_v$.
  2. Invoke Gavril's theorem (1974) to prove that $G_{\text{int}}$ is chordal, and explain how Tarjan–Yannakakis Maximum Cardinality Search (MCS) finds a Perfect Elimination Ordering (PEO) in $O(|V_{\text{var}}| + |E_{\text{int}}|)$ time.
  3. Construct an explicit 4-variable post-coalescing interference graph isomorphic to the 4-cycle $C_4$, prove that $C_4$ has no simplicial vertex, and verify in Python using `is_chordal_and_simplicial` and `greedy_color_peo` that $K_3$-tree graphs pass while $C_4$ is rejected.

<a id="problem-6"></a>
### Exercise 6: Equality Saturation & Deferred Rebuilding Solving the Phase-Ordering Dilemma
- **Difficulty**: `Level 2`
- **Problem Focus**: Demonstrate how an E-graph discovers the optimal rewrite of `(a * 2) / 2 -> a` while retaining the strength-reduced alternative `(a << 1) / 2`.
- **Statement**:
  Consider the initial expression $e_0 = (a \times 2) / 2$ under operator costs $\operatorname{cost}(\text{mul}) = 4$, $\operatorname{cost}(\text{div}) = 5$, $\operatorname{cost}(\text{shl}) = 1$, $\operatorname{cost}(\text{var/const}) = 1$, and rewrite rules:
  $$R_1: (?x \times 2) \to (?x \ll 1), \quad R_2: \frac{?x \times ?y}{?z} \to ?x \times \frac{?y}{?z}, \quad R_3: \frac{?y}{?y} \to 1, \quad R_4: (?x \times 1) \to ?x.$$
  1. Show why a greedy destructive rewriter that applies the locally profitable strength-reduction rule $R_1$ first gets trapped at $(a \ll 1) / 2$ of cost $1 + 1 + 1 + 5 = 8$.
  2. Trace Equality Saturation over 3 iterations in an `EGraph`, showing how $R_1$ and $R_2$ coexist in the root e-class until $R_3$ and $R_4$ merge the root e-class with $a$ (cost $1$).
  3. Verify the saturation fixpoint and minimum-cost tree extraction in Python using `EGraph`.

<a id="problem-7"></a>
### Exercise 7: Polyhedral Iteration Domains and Exact Dependence Polyhedra
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate affine inequalities for loop iteration domains and producer-consumer data-dependence polyhedra.
- **Statement**:
  Consider the 2D wavefront loop nest:
  ```
  for i = 0 to N-1:
      for j = 0 to N-1:
          S: A[i][j] = A[i-1][j] + A[i][j-1]
  ```
  1. Write the system of $4$ affine inequalities $A_S \binom{i}{j} + \vec{b}_S \ge \vec{0}$ defining the iteration domain $\mathcal{D}_S \subseteq \mathbb{Z}^2$ for $N = 4$.
  2. Formulate the $8$-inequality dependence polyhedra $\mathcal{D}_{\text{north}}, \mathcal{D}_{\text{west}} \subseteq \mathbb{Z}^4$ over $(i, j, i', j')$ for the flow dependences $(i, j) \to (i+1, j)$ and $(i, j) \to (i, j+1)$.
  3. Prove that the total number of integer dependence pairs in $\mathcal{D}_{\text{north}} \cup \mathcal{D}_{\text{west}}$ for general $N \ge 1$ is exactly $2N(N - 1)$, and verify for $N = 4$ ($24$ pairs) in Python using `PolyhedralDomain` and `AffineDependence`.

<a id="problem-8"></a>
### Exercise 8: Lengauer–Tarjan Semidominators on Irreducible Control-Flow Graphs
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that Lengauer–Tarjan correctly computes immediate dominators even on *irreducible* CFGs containing multiple-entry loops.
- **Statement**:
  An *irreducible* CFG contains a strongly connected loop with two distinct entry blocks $B_1, B_2$ from `entry` ($\text{entry} \to \{B_1, B_2\}$, $B_1 \to B_2$, $B_2 \to B_1$).
  1. Prove that neither $B_1$ nor $B_2$ dominates the other, and that $\operatorname{idom}(B_1) = \operatorname{idom}(B_2) = \text{entry}$.
  2. Trace the Lengauer–Tarjan semidominator computation on this irreducible loop when DFS visits $\text{entry} \to B_1 \to B_2$, showing how edge $(B_2, B_1)$ and edge $(\text{entry}, B_2)$ set $\operatorname{sdom}(B_2) = \text{entry}$.
  3. Verify `lengauer_tarjan_idom` and `compute_dominance_frontiers` on an irreducible 5-block CFG in Python.

---

## Level 3 — Intermediate Synthesis

<a id="problem-9"></a>
### Exercise 9: Affine Farkas Lemma Proof & Exact Multiplier Synthesis
- **Difficulty**: `Level 3`
- **Problem Focus**: Derive the Affine Farkas Lemma from LP Strong Duality and compute exact rational Farkas multipliers $\vec{\lambda} \ge \vec{0}$ for 1D loop scheduling.
- **Statement**:
  1. Prove the Affine Farkas Lemma (Theorem 5): for non-empty $\mathcal{P} = \{\vec{x} \in \mathbb{R}^n : A\vec{x} + \vec{b} \ge \vec{0}\}$, $\vec{c}^T \vec{x} + c_0 \ge 0$ on $\mathcal{P}$ iff $\exists \lambda_0 \ge 0, \vec{\lambda} \ge \vec{0}$ with $\vec{c} = A^T\vec{\lambda}$ and $c_0 = \lambda_0 + \vec{b}^T\vec{\lambda}$.
  2. Apply the lemma to the 2D wavefront dependences $\mathcal{D}_{\text{north}}$ and $\mathcal{D}_{\text{west}}$ to set up the linear system in $(\theta_i, \theta_j, t_S, \vec{\lambda}^{\text{north}}, \vec{\lambda}^{\text{west}})$ minimizing schedule latency coefficients $\theta_i + \theta_j$.
  3. Solve the LP in exact `Fraction` arithmetic using `synthesize_affine_schedule` and `verify_farkas_certificate`, verifying that $\Theta(i, j) = i + j$ is discovered with exact non-negative dual certificates.

---

## Level 4 — Advanced Reductions & Approximation Algorithms

<a id="problem-10"></a>
### Exercise 10: Feautrier Multidimensional Lexicographic Scheduling
- **Difficulty**: `Level 4`
- **Problem Focus**: Construct multidimensional affine schedules $\Theta_S(\vec{i}) \in \mathbb{Q}^k$ when no 1D affine schedule can satisfy all dependences simultaneously.
- **Statement**:
  Consider a loop nest over $0 \le i \le N-1,\; 0 \le j \le N-1$ where outer-loop iterations carry $O(N)$ inner sequential steps:
  - Dependence $e_1$ (intra-row): $(i, j) \to (i, j+1)$ for $0 \le j \le N-2$.
  - Dependence $e_2$ (cross-row end-to-start): $(i, N-1) \to (i+1, 0)$ for $0 \le i \le N-2$.
  1. Prove why any valid 1D affine schedule $\Theta(i, j) = \theta_i i + \theta_j j$ must satisfy $\theta_j \ge 1$ and $\theta_i - (N-1)\theta_j \ge 1$, requiring $\theta_i \ge N$ (which depends on the runtime parameter $N$!).
  2. Prove that a 2D parameter-independent lexicographic schedule $\Theta(i, j) = (i, j)$ satisfies $e_2$ strictly at level $1$ ($\Delta \Theta_1(e_2) = 1 > 0$) and satisfies $e_1$ weakly at level $1$ ($\Delta \Theta_1(e_1) = 0$) and strictly at level $2$ ($\Delta \Theta_2(e_1) = 1 > 0$).
  3. Verify `synthesize_multidim_schedule` in Python on a 2-level dependence system.

<a id="problem-11"></a>
### Exercise 11: Pluto Hyperplane Permutability and Rectangular Cache Tiling
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove the Bondhugula et al. (2008) non-negative dependence condition for rectangular loop tiling and contrast valid vs. invalid skewings.
- **Statement**:
  1. Prove Theorem 6: a $k$-dimensional band $\Phi(\vec{i}) = (\phi_1(\vec{i}), \dots, \phi_k(\vec{i}))$ is legally rectangularly tileable for all tile sizes $B_1, \dots, B_k \ge 1$ iff $\phi_p(\vec{j}) - \phi_p(\vec{i}) \ge 0$ for all $p \in [k]$ and $\Phi(\vec{j}) \succ_{\text{lex}} \Phi(\vec{i})$.
  2. On the 2D wavefront stencil over $0 \le i, j \le 3$, prove that $\Phi_1(i, j) = (i + j, j)$ is rectangularly tileable while $\Phi_2(i, j) = (i + j, i - j)$ fails rectangular tiling, exhibiting an explicit pair of $2 \times 2$ tiles under $\Phi_2$ with a cyclic inter-tile dependence!
  3. Verify both bands in Python using `check_pluto_tilability` and `tile_band_schedule`.

<a id="problem-12"></a>
### Exercise 12: Cyclic E-Graphs and Bellman–Ford Tree Cost Extraction
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze why algebraic rules like commutativity and identity create cycles in an E-graph and prove polynomial-time convergence of Bellman–Ford tree extraction.
- **Statement**:
  Suppose an E-graph saturates the rules `?x + 0 -> ?x`, `?x -> ?x + 0`, and `?x + ?y -> ?y + ?x` on initial expression `a + 0`.
  1. Show that e-class $c_a = \operatorname{find}(a)$ contains both the leaf e-node `("a", ())` and the self-referential cyclic e-node `("add", (c_a, c_0))`.
  2. Prove that for any non-negative operator cost function $\operatorname{cost}(f) \ge 0$, running $| \mathcal{C} |$ passes of bottom-up Bellman–Ford relaxation
     $$d^{(t+1)}(c) = \min_{n = (f, \vec{c}) \in c} \left(\operatorname{cost}(f) + \sum_{j=1}^k d^{(t)}(c_j)\right)$$
     converges to the exact minimum finite tree cost $d^*(c)$ and never selects a cyclic derivation when $\operatorname{cost}(f) > 0$.
  3. Verify cyclic E-graph saturation and `extract_min_cost()` in Python.

---

## Level 5 — Doctoral Research Preparation

<a id="problem-13"></a>
### Exercise 13: NP-Hardness of Minimum Shared-DAG Extraction from E-Graphs
- **Difficulty**: `Level 5`
- **Problem Focus**: Prove that extracting a minimum-cost *shared DAG* (counting each distinct selected e-node once) from an E-graph is NP-hard via reduction from Set Cover, and formulate the exact 0-1 Integer Linear Program.
- **Statement**:
  1. Given a Set Cover instance with universe $U = \{u_1, \dots, u_n\}$ and family $\mathcal{F} = \{S_1, \dots, S_m\}$ of subsets of $U$, construct in polynomial time an E-graph $(\mathcal{C}, N)$ with root e-class $c_{\text{root}}$ such that $U$ has a set cover of size $\le k$ iff $c_{\text{root}}$ admits a valid extracted shared DAG of cost $\le k$.
  2. Formulate the exact 0-1 ILP for acyclic shared-DAG extraction using binary selection variables $x_n \in \{0, 1\}$ for $n \in N$, class activation variables $y_c \in \{0, 1\}$, and topological level variables $\ell_c \in [0, |\mathcal{C}|]$.
  3. Implement a Python solver that compares tree extraction cost vs. exact shared-DAG extraction cost on an E-graph with common subexpression sharing `f(g(a), g(a))`.

<a id="problem-14"></a>
### Exercise 14: Relational E-Matching via Worst-Case Optimal Joins (`egglog`)
- **Difficulty**: `Level 5`
- **Problem Focus**: Connect Branch 20 (`egglog`, Zhang et al. 2023) to Branch 16 (Worst-Case Optimal Joins), showing how cyclic multi-pattern E-matching reduces to relational triangle/conjunctive queries.
- **Statement**:
  Consider searching an E-graph for a cyclic pattern $P(\alpha, \beta, \gamma) = \text{op}(\text{edge}(\alpha, \beta),\, \text{edge}(\beta, \gamma),\, \text{edge}(\gamma, \alpha))$ where `edge` has $M$ e-nodes inside the E-graph.
  1. Show that top-down backtracking E-matching enumerates all pairs of `edge` e-nodes $(\alpha, \beta)$ and $(\beta, \gamma)$ before checking $(\gamma, \alpha)$, taking $\Theta(M^2)$ time on sparse high-degree star graphs where the output has $0$ triangles.
  2. Map the E-graph into a ternary/binary relational table $R_{\text{edge}}(c_{\text{eclass}}, c_1, c_2)$ and prove via the AGM bound (Atserias–Grohe–Marx 2013) that a Worst-Case Optimal Join (Generic Join) intersects prefix domains in $O(M^{3/2})$ worst-case time (and $O(M)$ on acyclic stars).
  3. Implement and benchmark top-down backtracking E-matching against prefix-index Generic Join E-matching in Python on a crown/star E-graph, asserting that Generic Join examines strictly fewer candidate bindings.

---

## Level 6 — Frontier Research Challenge

<a id="problem-15"></a>
### Exercise 15: Joint Polyhedral–E-Graph Co-Optimization & Integer-Hull Farkas Barriers
- **Difficulty**: `Level 6`
- **Problem Focus**: Investigate the frontier tension between rational Affine Farkas scheduling and non-convex integer lattice parity holes, and prototype a hybrid polyhedral-E-graph kernel optimizer.
- **Statement**:
  1. **The Rational-vs-Integer Farkas Barrier**: Consider two statements `S: A[2*i] = ...` and `T: ... = A[2*j + 1]` over $0 \le i, j \le N$. Prove that the integer dependence set $\mathcal{D}_e \cap \mathbb{Z}^2 = \{(i, j) \in \mathbb{Z}^2 : 2i - 2j - 1 = 0\}$ is **empty** ($\emptyset$), yet its rational relaxation $\mathcal{D}_{e, \mathbb{Q}} = \{(i, j) \in \mathbb{Q}^2 : 2i - 2j - 1 = 0,\; 0 \le i, j \le N\}$ is **non-empty**! Explain how applying the rational Affine Farkas Lemma without integer-hull / GCD tightening creates false phantom dependencies.
  2. **Joint Polyhedral–E-Graph Frontier**: Formulate how representing loop-schedule transformations (loop fusion, skewing, and reduction associativity) as E-graph rewrite rules guarded by polyhedral Farkas feasibility oracles bridges phase ordering between algebraic tensor rewrites and loop tiling.
  3. Write a Python verification routine that detects parity-empty integer dependence polyhedra via extended GCD (Bézout test) before running `synthesize_affine_schedule`, unlocking $O(1)$-depth parallel schedules where un-tightened rational Farkas requires $\Theta(N)$ latency.
