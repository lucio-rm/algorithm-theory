# Compilers, Polyhedral Scheduling & Equality Saturation — Pedagogical Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/20-compilers-and-polyhedral-optimization`  
**Problem Set**: [`problems.md`](problems.md)

---

## Hints for Exercise 1: Control-Flow Dominance, Dominator Trees, and Minimal $\phi$-Placement
- **Tier 1 (Conceptual Clue)**: A block $d$ dominates $n$ if removing $d$ disconnects `entry` from $n$. Notice that `B1` and `B2` both branch from `entry` and reconverge at `B3`.
- **Tier 2 (Structural Clue)**: For every join node $y$ with $|\operatorname{Pred}(y)| \ge 2$ (here only `B3`), walk a runner $p$ up the `idom` tree from each predecessor of $y$ until $p = \operatorname{idom}(y)$, adding $y$ to $\operatorname{DF}(p)$ along the way.
- **Tier 3 (Analytical Clue)**: Because `B4` and `B5` have $\operatorname{idom}(\text{B5}) = \text{B4}$ and $\operatorname{idom}(\text{B4}) = \text{B3}$ while $\operatorname{idom}(\text{B3}) = \text{entry}$, climbing from `B5` visits `B5`, `B4`, and `B3` before reaching `entry`, putting `B3` into $\operatorname{DF}(\text{B5})$, $\operatorname{DF}(\text{B4})$, and $\operatorname{DF}(\text{B3})$.

---

## Hints for Exercise 2: Interval Interference Graphs and Proper Register Coloring
- **Tier 1 (Conceptual Clue)**: Two closed intervals $[s_1, e_1]$ and $[s_2, e_2]$ overlap iff $\max(s_1, s_2) \le \min(e_1, e_2)$.
- **Tier 2 (Structural Clue)**: Check program point $t = 2$: intervals $I_a = [0,4]$, $I_b = [1,3]$, and $I_c = [2,6]$ all contain $t = 2$, forming a $3$-clique $\{a, b, c\}$.
- **Tier 3 (Analytical Clue)**: Since $\{a, b, c\}$ is a triangle, $\omega(G_{\text{int}}) \ge 3$. Interval graphs are chordal ($\chi = \omega$), and coloring $a \mapsto 0, b \mapsto 1, c \mapsto 2, d \mapsto 0, e \mapsto 1$ uses $3$ colors.

---

## Hints for Exercise 3: Chaitin–Briggs Graph-Coloring Register Allocator & Spill Cost Heuristic
- **Tier 1 (Conceptual Clue)**: Any vertex with current degree $< k$ can always be colored last after its neighbors are colored, because its neighbors use at most $k - 1$ distinct colors.
- **Tier 2 (Structural Clue)**: After removing $v_4$ ($\deg(v_4) = 1 < 3$), the remaining subgraph is $K_4 = \{v_0, v_1, v_2, v_3\}$ where every vertex has degree $3 \ge k$.
- **Tier 3 (Analytical Clue)**: Compute $c(v)/\deg(v)$ on $K_4$: $20/3, 12/3=4, 9/3=3, 3/3=1$. Vertex $v_3$ achieves the minimum ratio $1.0$ and is pushed as a potential spill, reducing $\{v_0, v_1, v_2\}$ to a $K_3$ with degrees $2 < 3$.

---

## Hints for Exercise 4: Nelson–Oppen Congruence Closure on Uninterpreted Functions
- **Tier 1 (Conceptual Clue)**: If $f^3(a) = a$ and $f^5(a) = a$, apply $f^2$ to $f^3(a) = a$ to obtain $f^5(a) = f^2(a)$, which combines with $f^5(a) = a$ to yield $f^2(a) = a$.
- **Tier 2 (Structural Clue)**: Once $f^2(a) = a$, applying $f$ gives $f^3(a) = f(a)$, and since $f^3(a) = a$, we get $f(a) = a$.
- **Tier 3 (Analytical Clue)**: In the E-graph, once `find(f(a)) == find(a)`, the binary e-node $g(f(a), b)$ canonicalizes to `("g", (find(a), find(b)))`, colliding with $g(a, b)$ and violating the disequality $g(f(a), b) \neq g(a, b)$.

---

## Hints for Exercise 5: Chordality of Strict-SSA Interference Graphs vs. Non-Chordal Coalescing
- **Tier 1 (Conceptual Clue)**: In strict SSA, every use of $v$ is dominated by its unique definition block $d_v$, so $v$ cannot be live at any block not dominated by $d_v$.
- **Tier 2 (Structural Clue)**: By Gavril (1974), intersection graphs of subtrees of a tree are chordal. Every chordal graph has a simplicial vertex whose neighborhood is a clique.
- **Tier 3 (Analytical Clue)**: In the 4-cycle $C_4$ ($a-b-c-d-a$), every vertex has two neighbors that are diagonally opposite and non-adjacent, so no vertex is simplicial and `is_chordal_and_simplicial` returns `False`.

---

## Hints for Exercise 6: Equality Saturation & Deferred Rebuilding Solving the Phase-Ordering Dilemma
- **Tier 1 (Conceptual Clue)**: Destructive rewriting overwrites the AST node `(a * 2)` with `(a << 1)`, preventing `(a * 2) / 2` from matching `(?x * ?y) / ?z`.
- **Tier 2 (Structural Clue)**: An E-graph adds `(a << 1)` to the e-class of `(a * 2)` without removing `(a * 2)`, so the parent `div` e-class still matches `R_2` in the same iteration.
- **Tier 3 (Analytical Clue)**: Iteration 2 rewrites `2 / 2 -> 1`, and Iteration 3 rewrites `a * 1 -> a`, merging the root e-class with `"a"` of cost $1.0$.

---

## Hints for Exercise 7: Polyhedral Iteration Domains and Exact Dependence Polyhedra
- **Tier 1 (Conceptual Clue)**: Each loop bound $0 \le i \le N-1$ translates into two affine inequalities: $i \ge 0$ and $-i + (N-1) \ge 0$.
- **Tier 2 (Structural Clue)**: An exact equality $i' = i + 1$ is represented by two inequalities: $i' - i - 1 \ge 0$ and $-i' + i + 1 \ge 0$.
- **Tier 3 (Analytical Clue)**: For $N \times N$ grid points, `north` has $(N-1)N$ valid pairs ($0 \le i \le N-2, 0 \le j \le N-1$) and `west` has $N(N-1)$ valid pairs, totaling $2N(N-1) = 24$ for $N=4$.

---

## Hints for Exercise 8: Lengauer–Tarjan Semidominators on Irreducible Control-Flow Graphs
- **Tier 1 (Conceptual Clue)**: Because `entry` has direct edges to both $B_1$ and $B_2$, there is a path $\text{entry} \to B_2$ avoiding $B_1$ and a path $\text{entry} \to B_1$ avoiding $B_2$.
- **Tier 2 (Structural Clue)**: In DFS tree $\text{entry} \to B_1 \to B_2$, the non-tree edge $(\text{entry}, B_2)$ gives $\operatorname{sdom}(B_2) = \text{entry}$, while the back-edge $(B_2, B_1)$ visits $B_2$ ($\operatorname{dfn}(B_2) > \operatorname{dfn}(B_1)$) whose semidominator is `entry`.
- **Tier 3 (Analytical Clue)**: By Theorem 1, both $B_1$ and $B_2$ receive $\operatorname{idom}(B_1) = \operatorname{idom}(B_2) = \text{entry}$, and each lies in the dominance frontier of the other ($\operatorname{DF}(B_1) = \{B_2\}, \operatorname{DF}(B_2) = \{B_1\}$).

---

## Hints for Exercise 9: Affine Farkas Lemma Proof & Exact Multiplier Synthesis
- **Tier 1 (Conceptual Clue)**: Write the condition $\forall \vec{x} \in \mathcal{P}, \vec{c}^T \vec{x} + c_0 \ge 0$ as the minimization LP $\min_{\vec{x}} \{\vec{c}^T \vec{x} : A\vec{x} \ge -\vec{b}\} \ge -c_0$.
- **Tier 2 (Structural Clue)**: Apply LP Strong Duality to replace the primal minimum with the dual maximum $\max_{\vec{\lambda} \ge \vec{0}} \{-\vec{b}^T \vec{\lambda} : A^T \vec{\lambda} = \vec{c}\}$.
- **Tier 3 (Analytical Clue)**: Equating powers of $i, j, i', j'$ in $\theta_i(i'-i) + \theta_j(j'-j) - 1 = \lambda_0 + \vec{\lambda}^T(D_e \vec{x} + \vec{d}_0)$ yields a sparse linear system solved exactly over $\mathbb{Q}$ by `synthesize_affine_schedule`.

---

## Hints for Exercise 10: Feautrier Multidimensional Lexicographic Scheduling
- **Tier 1 (Conceptual Clue)**: When an outer loop carries a dependence from the end of row $i$ ($(i, N-1)$) to the start of row $i+1$ ($(i+1, 0)$), 1D timestamps must jump by at least $N$ per row.
- **Tier 2 (Structural Clue)**: In Feautrier's multidimensional algorithm, level 1 seeks $\Theta^{(1)}(\vec{j}) - \Theta^{(1)}(\vec{i}) \ge \delta_e$ with $\delta_e \in \{0, 1\}$, maximizing $\sum \delta_e$.
- **Tier 3 (Analytical Clue)**: Choosing $\Theta^{(1)}(i, j) = i$ gives $\Delta \Theta^{(1)}(e_2) = (i+1) - i = 1$ (strictly satisfied, so $e_2$ is removed!) and $\Delta \Theta^{(1)}(e_1) = i - i = 0$. Level 2 then schedules $e_1$ with $\Theta^{(2)}(i, j) = j$.

---

## Hints for Exercise 11: Pluto Hyperplane Permutability and Rectangular Cache Tiling
- **Tier 1 (Conceptual Clue)**: Floor division $x \mapsto \lfloor x / B \rfloor$ preserves order ($a \ge b \implies \lfloor a/B \rfloor \ge \lfloor b/B \rfloor$), so $\Delta \phi_p \ge 0$ guarantees $\Delta t_p \ge 0$ across all tile coordinates.
- **Tier 2 (Structural Clue)**: Under $\Phi_2(i, j) = (i+j, i-j)$ with tile size $B = 2$, inspect iterations $(0, 1)$ ($\Phi_2 = (1, -1)$, tile $(0, -1)$) and $(0, 2)$ ($\Phi_2 = (2, -2)$, tile $(1, -1)$) vs. $(1, 1)$ ($\Phi_2 = (2, 0)$, tile $(1, 0)$).
- **Tier 3 (Analytical Clue)**: Because `west` has $\Delta \Phi_2 = (1, -1)$, within the same outer tile $t_1 = \lfloor (i+j)/2 \rfloor$, a step along $j$ can *decrease* $t_2 = \lfloor (i-j)/2 \rfloor$, violating lexicographic tile order.

---

## Hints for Exercise 12: Cyclic E-Graphs and Bellman–Ford Tree Cost Extraction
- **Tier 1 (Conceptual Clue)**: Once `a + 0` merges into the same e-class $c_a$ as `a`, the e-node `("add", (c_a, c_0))` sits inside $c_a$ and has $c_a$ as its own child.
- **Tier 2 (Structural Clue)**: Any shortest-path tree in an E-graph with positive operator costs is acyclic because traversing a cycle adds $\operatorname{cost}(\text{add}) + \operatorname{cost}(0) > 0$ to an already-computed value of $c_a$.
- **Tier 3 (Analytical Clue)**: Bottom-up Bellman–Ford initializes $d(c) = \infty$ and relaxes $d(c) \leftarrow \min(d(c), \operatorname{cost}(f) + \sum d(c_i))$ for $|\mathcal{C}|$ rounds, converging in $1$ round for leaf `"a"`.

---

## Hints for Exercise 13: NP-Hardness of Minimum Shared-DAG Extraction from E-Graphs
- **Tier 1 (Conceptual Clue)**: In a shared DAG, if multiple parent e-classes select the same child e-class/e-node, its cost is paid only *once* instead of once per parent reference.
- **Tier 2 (Structural Clue)**: Encode each Set Cover element $u_i \in U$ as an e-class $C_i$ whose alternative e-nodes correspond to the sets $S_j \ni u_i$, each pointing to a shared e-class $D_j$ of cost $1$.
- **Tier 3 (Analytical Clue)**: Selecting at least one e-node in each $C_i$ activates a subset of $\{D_1, \dots, D_m\}$ whose union covers $U$, making minimum shared-DAG cost equal to the minimum Set Cover size plus constant root cost.

---

## Hints for Exercise 14: Relational E-Matching via Worst-Case Optimal Joins (`egglog`)
- **Tier 1 (Conceptual Clue)**: A binary operator `edge(a, b)` inside e-class $c$ is a tuple $(c, a, b)$ in a 3-column relational table $R_{\text{edge}}$.
- **Tier 2 (Structural Clue)**: Matching a triangle pattern `edge(?a, ?b), edge(?b, ?c), edge(?c, ?a)` is equivalent to the relational natural join $R_1(\alpha, \beta) \bowtie R_2(\beta, \gamma) \bowtie R_3(\gamma, \alpha)$.
- **Tier 3 (Analytical Clue)**: Instead of nested-loop backtracking over $(\alpha, \beta)$ then $(\beta, \gamma)$, Generic Join intersects key sets: $\alpha \in \pi_1(R_{12}) \cap \pi_2(R_{31})$, then for each surviving $\alpha$, $\beta \in R_{12}[\alpha] \cap \pi_1(R_{23})$, eliminating dead branches in $O(1)$ intersection steps.

---

## Hints for Exercise 15: Joint Polyhedral–E-Graph Co-Optimization & Integer-Hull Farkas Barriers
- **Tier 1 (Conceptual Clue)**: The linear Diophantine equation $a_1 x_1 + a_2 x_2 = c$ has an integer solution $(x_1, x_2) \in \mathbb{Z}^2$ if and only if $\gcd(a_1, a_2)$ divides $c$.
- **Tier 2 (Structural Clue)**: For `A[2*i]` vs `A[2*j + 1]`, the subscript equality is $2i - 2j = 1$. Here $\gcd(2, -2) = 2 \nmid 1$, so no integer point exists, even though $(i, j) = (1/2, 0) \in \mathbb{Q}^2$ satisfies the rational polyhedron!
- **Tier 3 (Analytical Clue)**: Filtering dependence edges with the GCD divisibility test deletes the phantom dependence, allowing `synthesize_affine_schedule` to assign $\Theta(i) = 0$ (full $O(1)$ parallelism) instead of $\Theta(i) = O(i)$.
