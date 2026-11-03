# Reductions and Complexity — Exercise Set (`problems.md`)

**Module**: `01.07` — Reductions and Computational Complexity  
**Scale**: Internal 6-tier pedagogical scale (`Level 0` through `Level 5`, no Level 6).  
**Instructions**: Solve each problem in your physical notebook before revealing the progressive `<details>` hints or consulting [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces

### Exercise 1: 2-SAT Implication Graph and SCC Assignment Trace
- **Difficulty**: `Level 0`
- **Learning Objectives**: Build the 2-SAT directed implication graph, compute its Strongly Connected Components, check the satisfiability criterion, and extract a valid assignment via topological ordering of the condensation DAG.
- **Statement**:
  Consider the 2-CNF formula over $n = 4$ variables with $m = 6$ clauses:
  $$\Phi = (x_1 \lor x_2) \land (\neg x_1 \lor x_3) \land (\neg x_2 \lor \neg x_3) \land (x_2 \lor x_4) \land (\neg x_4 \lor \neg x_1) \land (x_1 \lor \neg x_3)$$
  1. Construct the 8-vertex directed implication graph $G_\Phi$.
  2. Identify all Strongly Connected Components (SCCs).
  3. Verify whether $\Phi$ is satisfiable. If so, determine a satisfying truth assignment by inspecting the topological ordering of the condensation DAG.

<details>
<summary><strong>Hint 1</strong></summary>
Each clause $(a \lor b)$ yields two directed edges: $\neg a \to b$ and $\neg b \to a$. Keep in mind that $\neg(\neg x) = x$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Check if any variable $x_i$ has a directed cycle connecting $x_i$ and $\neg x_i$. If not, process SCCs from sinks to sources, assigning True to literals in downstream components.
</details>

---

### Exercise 2: Polynomial-Time Certificate Verification
- **Difficulty**: `Level 0`
- **Learning Objectives**: Formulate the mathematical definition of a certificate and verifier for problems in $\mathbf{NP}$, and analyze verification time bounds.
- **Statement**:
  For each of the following decision problems, formally specify: (i) the polynomial-size certificate string $u$, (ii) the deterministic polynomial-time verification algorithm $V(x, u)$, and (iii) the exact asymptotic worst-case verification time in terms of instance size:
  1. **Subset Sum**: Multiset $S \subset \mathbb{Z}^+$, target $W$.
  2. **Hamiltonian Cycle**: Undirected graph $G = (V, E)$.
  3. **3-Dimensional Matching (3DM)**: Disjoint sets $X, Y, Z$ of size $n$, set of triples $T \subseteq X \times Y \times Z$.

<details>
<summary><strong>Hint 1</strong></summary>
A certificate should be concise (polynomial in bit length of the input) and sufficient to confirm a YES answer deterministically.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
For 3DM, a valid certificate is a subset of triples $M \subseteq T$ of cardinality $n$. What properties must the verifier check on $M$?
</details>

---

## Level 1 — Elementary Modeling & Valid Reductions

### Exercise 3: The Direction Fallacy and Trivial Reductions
- **Difficulty**: `Level 1`
- **Learning Objectives**: Distinguish between valid and invalid reduction directions; understand why reducing from $\mathbf{P}$ to an NP-complete problem does not prove NP-completeness.
- **Statement**:
  Suppose a researcher proposes a polynomial-time reduction from 2-SAT to 3-SAT ($f: \text{2-SAT} \to \text{3-SAT}$) by converting each clause $(u \lor v)$ to $(u \lor v \lor v)$.
  1. Prove that $f$ is a valid Karp reduction: $\Phi \in \text{2-SAT} \iff f(\Phi) \in \text{3-SAT}$.
  2. Does this prove that 3-SAT is in $\mathbf{P}$? Why or why not?
  3. Does this prove that 2-SAT is NP-complete? Why or why not?
  4. Formally state what would happen if a valid reduction $g: \text{3-SAT} \to \text{2-SAT}$ were discovered.

<details>
<summary><strong>Hint 1</strong></summary>
Remember that $A \le_P B$ means $B$ is at least as hard as $A$. If $A \in \mathbf{P}$, what does $A \le_P B$ imply about $B$?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If 3-SAT $\le_P$ 2-SAT, we could solve any 3-SAT instance by translating it to 2-SAT in poly-time and solving it in linear time.
</details>

---

### Exercise 4: Exact-3-SAT from General SAT via Clause Splitting
- **Difficulty**: `Level 1`
- **Learning Objectives**: Master clause-splitting gadgets with auxiliary variables to normalize clause lengths without changing satisfiability.
- **Statement**:
  In **Exact-3-SAT** (E3-SAT), every clause must contain *exactly* 3 distinct literals. Show that general SAT (where clauses have arbitrary lengths $k \ge 1$) reduces in polynomial time to E3-SAT. Specifically, show how to transform:
  1. A clause of length 1: $(l_1)$.
  2. A clause of length 2: $(l_1 \lor l_2)$.
  3. A clause of length $k \ge 4$: $(l_1 \lor l_2 \lor \dots \lor l_k)$.

<details>
<summary><strong>Hint 1</strong></summary>
Introduce fresh auxiliary variables that appear only within the transformed clauses of that single original clause.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
For a single literal $(l_1)$, introduce two fresh auxiliary variables $y_1, y_2$ and consider the 4 combinations of signs for $y_1, y_2$.
</details>

---

### Exercise 5: Half-Clique from Clique
- **Difficulty**: `Level 1`
- **Learning Objectives**: Transform a problem with an arbitrary threshold $k$ into one with a fixed proportional threshold $n/2$ via graph padding.
- **Statement**:
  The **Half-Clique** problem asks: given an undirected graph $G = (V, E)$ with $|V| = n$ (where $n$ is even), does $G$ contain a clique of size exactly $n/2$?
  Prove that Half-Clique is NP-complete by a polynomial-time reduction from **Clique**.

<details>
<summary><strong>Hint 1</strong></summary>
Compare $k$ with $n/2$. If $k < n/2$, how can you increase $n$ without adding larger cliques? If $k > n/2$, how can you add vertices connected to everything?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Padding with isolated vertices increases $|V|$ by $2(n/2 - k)$ without changing the maximum clique size.
</details>

---

## Level 2 — Canonical Graph Reductions

### Exercise 6: Dominating Set from Vertex Cover
- **Difficulty**: `Level 2`
- **Learning Objectives**: Construct edge-to-vertex domination gadgets to reduce Vertex Cover to Dominating Set.
- **Statement**:
  A **Dominating Set** in an undirected graph $G = (V, E)$ is a subset $D \subseteq V$ such that every vertex $u \in V \setminus D$ is adjacent to at least one vertex in $D$.
  Prove that the decision problem Dominating Set is NP-complete by reducing from **Vertex Cover**.

<details>
<summary><strong>Hint 1</strong></summary>
In Vertex Cover, vertices cover edges. In Dominating Set, vertices cover adjacent vertices. Turn edges into vertices.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
For each edge $e = (u, v) \in E$, add an auxiliary vertex $w_e$ connected to both $u$ and $v$. If $w_e$ is not in $D$, one of its neighbors $u$ or $v$ must be in $D$.
</details>

---

### Exercise 7: Feedback Vertex Set from Vertex Cover
- **Difficulty**: `Level 2`
- **Learning Objectives**: Encode edge-covering constraints into cycle-breaking constraints.
- **Statement**:
  In an undirected graph $G = (V, E)$, a **Feedback Vertex Set (FVS)** is a subset of vertices $S \subseteq V$ whose removal leaves the graph acyclic (a forest).
  Prove that undirected FVS is NP-complete by reducing from **Vertex Cover**.

<details>
<summary><strong>Hint 1</strong></summary>
Replace each edge of the Vertex Cover instance with a small cycle such that breaking the cycle forces picking one of the original endpoints.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
For each edge $(u, v) \in E$, replace it with a cycle of length 3 by adding an auxiliary node $w_{uv}$, or duplicate the edge $(u, v)$ to form a 2-cycle.
</details>

---

### Exercise 8: Set Splitting (Hypergraph 2-Coloring) from 3-SAT
- **Difficulty**: `Level 2`
- **Learning Objectives**: Map boolean truth assignments to a 2-partition of a ground set where no given set is monochromatic.
- **Statement**:
  In **Set Splitting**, we are given a finite set $S$ and a collection of subsets $C = \{S_1, S_2, \dots, S_m\}$ with $S_j \subseteq S$. The question is whether there exists a partition of $S$ into two disjoint subsets $S = A \cup B$ ($A \cap B = \emptyset$) such that no $S_j$ is entirely contained within $A$ and no $S_j$ is entirely contained within $B$.
  Prove that Set Splitting is NP-complete by reducing from **3-SAT**.

<details>
<summary><strong>Hint 1</strong></summary>
Think of $A$ and $B$ as colors (True and False). You need a special element to anchor the truth value of True vs False.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Include a global anchor element $T$. For each variable $x_i$, add the set $\{x_i, \neg x_i\}$. For each clause $(l_1 \lor l_2 \lor l_3)$, add the set $\{l_1, l_2, l_3, T\}$.
</details>

---

## Level 3 — Paths, Cycles, and Non-Trivial Gadgets

### Exercise 9: Directed Hamiltonian Path to Undirected Hamiltonian Path
- **Difficulty**: `Level 3`
- **Learning Objectives**: Convert directed orientation constraints into undirected adjacency constraints via a 3-vertex node gadget ($v_{in}, v_{mid}, v_{out}$).
- **Statement**:
  Show that **Directed Hamiltonian Path** reduces in polynomial time to **Undirected Hamiltonian Path**.
  1. Describe the precise vertex gadget replacing each directed node $v \in V$.
  2. Describe how directed edges $(u \to v)$ are translated into undirected edges.
  3. Prove that any directed Hamiltonian path in $G$ corresponds to an undirected Hamiltonian path in $G'$, and vice versa.

<details>
<summary><strong>Hint 1</strong></summary>
If you simply replace directed edges with undirected edges, a path could enter a node and exit via another incoming edge, violating the direction.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Replace each vertex $v$ with a chain of 3 vertices: $v_{\text{in}} - v_{\text{mid}} - v_{\text{out}}$.
</details>

---

### Exercise 10: Longest Simple Path on Unweighted Graphs
- **Difficulty**: `Level 3`
- **Learning Objectives**: Demonstrate the computational contrast between Shortest Path (in $\mathbf{P}$) and Longest Simple Path (NP-complete).
- **Statement**:
  Given an undirected unweighted graph $G = (V, E)$, two vertices $s, t \in V$, and an integer $L$, does there exist a *simple* path from $s$ to $t$ of length at least $L$?
  1. Prove that Longest Simple Path is NP-complete by reducing from Hamiltonian Path.
  2. Why does the standard dynamic programming algorithm for shortest paths (Bellman-Ford / DAG DP) completely fail for longest simple paths in graphs with cycles?

<details>
<summary><strong>Hint 1</strong></summary>
A Hamiltonian Path from $s$ to $t$ visits all $n$ vertices and has length $n - 1$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Bellman-Ford relies on the subproblem optimality property: prefixes of shortest paths are shortest paths. Are prefixes of longest simple paths simple?
</details>

---

### Exercise 11: Monotone 3-SAT (No Mixed Clauses)
- **Difficulty**: `Level 3`
- **Learning Objectives**: Eliminate mixed polarity within clauses while preserving NP-completeness.
- **Statement**:
  In **Monotone 3-SAT**, every clause must either consist entirely of positive literals (e.g., $(x \lor y \lor z)$) or entirely of negative literals (e.g., $(\neg x \lor \neg y \lor \neg z)$). No clause may contain both positive and negative literals.
  Prove that Monotone 3-SAT is NP-complete by reducing from standard 3-SAT.

<details>
<summary><strong>Hint 1</strong></summary>
For any mixed clause, say $(p_1 \lor p_2 \lor \neg n_1)$, introduce auxiliary variables to decouple the positive and negative parts.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Notice $(a \lor b \lor \neg c)$ is equivalent to $(a \lor b \lor y) \land (\neg y \lor \neg c \lor \neg c)$ for a fresh variable $y$.
</details>

---

### Exercise 12: Max-Degree-3 Vertex Cover
- **Difficulty**: `Level 3`
- **Learning Objectives**: Restrict graph degree without losing NP-completeness using degree-reduction gadgets.
- **Statement**:
  Prove that Vertex Cover remains NP-complete even when restricted to graphs where every vertex has maximum degree at most 3 ($\Delta(G) \le 3$).
  Reduce from general Vertex Cover by replacing high-degree vertices with cycle or tree gadgets.

<details>
<summary><strong>Hint 1</strong></summary>
If vertex $v$ has degree $d > 3$, replace $v$ with a gadget of $d$ vertices of degree $\le 3$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Replace $v$ with an even cycle of length $2d$, or a cycle of length $d$. How many vertices in the cycle must be selected to cover the cycle edges and allow external edges to be covered?
</details>

---

## Level 4 — Structural Complexity & Number Problems

### Exercise 13: Weak vs Strong NP-Hardness: Subset Sum vs 3-Partition
- **Difficulty**: `Level 4`
- **Learning Objectives**: Understand the role of input encoding (unary vs binary) in distinguishing weakly from strongly NP-complete problems.
- **Statement**:
  1. Recall that Subset Sum is solvable in $O(n W)$ time via dynamic programming. Explain rigorously why this does not prove $\mathbf{P} = \mathbf{NP}$.
  2. Prove that if Subset Sum were strongly NP-complete, then $\mathbf{P} = \mathbf{NP}$.
  3. In **3-Partition**, we are given $3m$ integers whose sum is $mB$, and each integer is strictly between $B/4$ and $B/2$. We ask whether they can be partitioned into $m$ triplets each summing to $B$. Given that 3-Partition is strongly NP-complete, what does this imply about the existence of a pseudo-polynomial dynamic program for 3-Partition?

<details>
<summary><strong>Hint 1</strong></summary>
Consider the number of bits required to encode $W$. How does $W$ relate to $2^{|x|}$?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Strong NP-completeness means the problem remains NP-complete even when numbers are encoded in unary ($1^W$). If an algorithm runs in $O(n W)$, what is its running time when numbers are in unary?
</details>

---

### Exercise 14: Minimal Unsatisfiable Subformulas and co-NP
- **Difficulty**: `Level 4`
- **Learning Objectives**: Work with languages in $\mathbf{co\text{-}NP}$ and analyze certificates of unsatisfiability.
- **Statement**:
  Let $\text{TAUTOLOGY} = \{ \phi : \phi \text{ is a boolean formula that evaluates to True under all assignments} \}$.
  1. Prove that $\text{TAUTOLOGY} \in \mathbf{co\text{-}NP}$.
  2. Prove that $\text{TAUTOLOGY}$ is $\mathbf{co\text{-}NP}$-complete under Karp reductions.
  3. Suppose someone discovers a polynomial-time Karp reduction from $\text{TAUTOLOGY}$ to 3-SAT. What would be the consequence for the relationship between $\mathbf{NP}$ and $\mathbf{co\text{-}NP}$?

<details>
<summary><strong>Hint 1</strong></summary>
Consider the complement of TAUTOLOGY: what is a concise certificate that a formula is NOT a tautology?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If a $\mathbf{co\text{-}NP}$-complete problem reduces to an $\mathbf{NP}$ problem, then every problem in $\mathbf{co\text{-}NP}$ reduces to $\mathbf{NP}$.
</details>

---

### Exercise 15: Exact Cover by 3-Sets (X3C) to 3-Dimensional Matching
- **Difficulty**: `Level 4`
- **Learning Objectives**: Reduce from an unstructured set partition problem to a 3-partite geometric matching problem.
- **Statement**:
  In **X3C**, we are given a ground set $X$ with $|X| = 3q$ and a collection of 3-element subsets $\mathcal{C} = \{S_1, \dots, S_m\}$. The question is whether there exists a subcollection of $q$ sets that covers each element of $X$ exactly once.
  Prove that 3-Dimensional Matching (3DM) is NP-complete by reducing from X3C.

<details>
<summary><strong>Hint 1</strong></summary>
In 3DM, each triple has one element from $A$, one from $B$, and one from $C$. In X3C, all 3 elements of a set come from the same universe $X$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Partition the triples so that elements of $X$ fill one coordinate, and construct auxiliary coordinate sets to absorb elements from non-selected subsets.
</details>

---

## Level 5 — Advanced Foundations & Complexity Barriers

### Exercise 16: Ladner's Theorem and the Existence of NP-Intermediate Problems
- **Difficulty**: `Level 5`
- **Learning Objectives**: Understand the structural topology of $\mathbf{NP} \setminus (\mathbf{P} \cup \text{NPC})$ under delayed diagonalization.
- **Statement**:
  Ladner's Theorem (1975) states that if $\mathbf{P} \neq \mathbf{NP}$, then there exists a language $L \in \mathbf{NP}$ such that $L \notin \mathbf{P}$ and $L$ is not NP-complete.
  1. Explain why this theorem implies that the dichotomy theorem (every problem in $\mathbf{NP}$ is either in $\mathbf{P}$ or NP-complete) fails for general languages.
  2. Outline the core idea of **delayed diagonalization** used in Ladner's construction: how is a sparse version of SAT constructed to evade all polynomial-time Turing machines while simultaneously remaining too sparse to reduce SAT to it?
  3. Why does Schaefer's Dichotomy Theorem for boolean constraint satisfaction problems (CSPs) not contradict Ladner's Theorem?

<details>
<summary><strong>Hint 1</strong></summary>
Ladner's language artificially slows down SAT by padding it with super-polynomial sequences of zeros whenever a TM fails to decide it.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Schaefer's Dichotomy applies only to generalized CSPs where relations are drawn from a fixed constraint language, not to all arbitrary languages in $\mathbf{NP}$.
</details>

---

### Exercise 17: The Relativization Barrier (Baker–Gill–Solovay)
- **Difficulty**: `Level 5`
- **Learning Objectives**: Grasp the mathematical limitation of diagonalization techniques in proving $\mathbf{P} \neq \mathbf{NP}$.
- **Statement**:
  1. Define what an **Oracle Turing Machine** $M^A$ is.
  2. State the Baker–Gill–Solovay Theorem (1975).
  3. Prove the existence of an oracle $A$ such that $\mathbf{P}^A = \mathbf{NP}^A$.
  4. Explain why this theorem proves that any technique that "relativizes" (holds true in the presence of an arbitrary oracle) can never resolve whether $\mathbf{P} = \mathbf{NP}$.

<details>
<summary><strong>Hint 1</strong></summary>
For an oracle where $\mathbf{P}^A = \mathbf{NP}^A$, choose a language that is so powerful that a deterministic machine with access to it can solve exponential-time search problems.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Consider a PSPACE-complete language $A = \text{TQBF}$. What is $\mathbf{P}^{\text{TQBF}}$ and $\mathbf{NP}^{\text{TQBF}}$?
</details>

---

### Exercise 18: Fine-Grained Lower Bounds from the Exponential Time Hypothesis
- **Difficulty**: `Level 5`
- **Learning Objectives**: Derive tight conditional lower bounds for Clique and Dominating Set under ETH.
- **Statement**:
  The **Exponential Time Hypothesis (ETH)** conjectures that 3-SAT cannot be solved in time $2^{o(n)}$, where $n$ is the number of variables.
  1. In the textbook reduction from 3-SAT to Independent Set, if $\Phi$ has $n$ variables and $m$ clauses, how many vertices $N$ does the resulting graph have?
  2. Use this reduction to prove that under ETH, Independent Set (and Clique) cannot be solved in time $2^{o(N)}$ on an $N$-vertex graph.
  3. Explain why this conditional lower bound is much stronger than merely stating that Independent Set is NP-complete.

<details>
<summary><strong>Hint 1</strong></summary>
In the reduction, each clause produces 3 vertices, so $N = 3m$. What is the relationship between $m$ and $n$ for hard 3-SAT instances by the Sparsification Lemma?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
By the Sparsification Lemma (Impagliazzo-Paturi-Zane), 3-SAT can be reduced to instances where $m = O(n)$.
</details>
