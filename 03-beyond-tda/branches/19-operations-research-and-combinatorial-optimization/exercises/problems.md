# Algorithmic Operations Research & Combinatorial Optimization — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization`  
**Companion Implementation**: `../combinatorial_optimization.py`  
**Distribution**: Exactly 7 problems across the 7-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 1, `Level 3`: 1, `Level 4`: 1, `Level 5`: 1, `Level 6`: 1).  
**Instructions**: Attempt each problem independently and record your derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Submodularity Verification & Diminishing Returns Invariant
- **Difficulty**: `Level 0`
- **Problem Focus**: Verify the diminishing returns property for submodular set functions: $\forall A \subseteq B \subseteq V \setminus \{e\}$, $f(A \cup \{e\}) - f(A) \ge f(B \cup \{e\}) - f(B)$.
- **Audit Criteria**: Set coverage function formulation, submodular inequality checking across all subset pairs, and marginal gain evaluations.
- **Statement**:
  Let ground set $V = \{0, 1, 2\}$ index sets $T_0 = \{0, 1\}, T_1 = \{1, 2\}, T_2 = \{2, 3\}$.
  Define the coverage function $f(S) = |\bigcup_{i \in S} T_i|$.
  1. Evaluate $f(S)$ for all $2^3 = 8$ subsets $S \subseteq V$.
  2. Prove analytically that $f$ satisfies the diminishing returns property.
  3. Execute algorithmic submodularity verification in Python.

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Standard Greedy Submodular Maximization under Cardinality Constraint
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the Nemhauser-Wolsey-Fisher (1978) greedy algorithm for $\max_{|S| \le k} f(S)$ and prove the $(1 - 1/e)$-approximation guarantee.
- **Audit Criteria**: Greedy element selection $e^* = \arg\max \Delta(e \mid S)$, inductive telescoping proof $f(S_k) \ge (1 - (1 - 1/k)^k) \text{OPT}$, and cardinality constraint termination.
- **Statement**:
  Given a monotone submodular function $f$ and cardinality bound $k$:
  1. State the greedy step: start with $S_0 = \emptyset$; at step $t$, pick $e_t = \arg\max_{e \in V \setminus S_{t-1}} \Delta(e \mid S_{t-1})$ and set $S_t = S_{t-1} \cup \{e_t\}$.
  2. Prove that $f(S_t) - f(S_{t-1}) \ge \frac{1}{k} (\text{OPT} - f(S_{t-1}))$.
  3. Conclude by induction that $f(S_k) \ge (1 - 1/e) \text{OPT}$.
  4. Write a Python function executing greedy maximization on a set coverage instance.

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Exercise 3: Lazy / Accelerated Greedy Submodular Maximization (Minoux 1978)
- **Difficulty**: `Level 2`
- **Problem Focus**: Implement the Accelerated Greedy algorithm using a max-heap of marginal gains, exploiting diminishing returns to prune redundant evaluations.
- **Audit Criteria**: Max-heap invariant, lazy re-evaluation, iteration timestamp matching, and oracle evaluation savings.
- **Statement**:
  1. Explain why diminishing returns guarantees that an element's marginal gain cannot increase: $\Delta(e \mid S_t) \le \Delta(e \mid S_{t-1})$.
  2. Describe Minoux's lazy greedy protocol: store upper bounds on marginal gains in a max-heap. When inspecting the root element, if its upper bound was computed on the current set $S_t$, it is guaranteed to be maximal without evaluating any other elements.
  3. Implement lazy greedy in Python and verify that it outputs the exact same solution set as standard greedy with substantially fewer oracle queries.

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Exercise 4: Lovász Extension and Continuous Submodular Relaxation
- **Difficulty Tier**: `Level 3`
- **Problem Focus**: Formulate the Lovász Extension $\hat{f}(x)$ for $x \in [0, 1]^n$, prove its convexity if and only if $f$ is submodular, and compute subgradients.
- **Audit Criteria**: Permutation sorting $x_{\pi_1} \ge \dots \ge x_{\pi_n}$, chain of nested sets $S_i$, linear interpolation formula $\hat{f}(x) = \sum (x_{\pi_i} - x_{\pi_{i+1}}) f(S_i)$, and subgradient vector $g_{\pi_i} = f(S_i) - f(S_{i-1})$.
- **Statement**:
  Let $f: 2^V \to \mathbb{R}$ with $f(\emptyset) = 0$.
  1. Define the Lovász Extension $\hat{f}: [0, 1]^n \to \mathbb{R}$.
  2. Prove that $\hat{f}(e_S) = f(S)$ for any indicator vector $e_S \in \{0, 1\}^n$.
  3. Prove that submodular function minimization $\min_{S \subseteq V} f(S)$ is exactly equivalent to the continuous convex program $\min_{x \in [0, 1]^n} \hat{f}(x)$.
  4. Compute $\hat{f}(x)$ and its subgradient in Python for a concrete test vector.

---

## Level 4 — Advanced Reductions & Approximation Algorithms (1 Problem)

### Exercise 5: The Multilinear Extension & Continuous Greedy on Matroids
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate the multilinear extension $F(x) = \mathbb{E}_{R \sim x}[f(R)]$ and the Continuous Greedy algorithm (Călinescu, Chekuri, Pál, Vondrák 2011) achieving $(1 - 1/e)$-approximation for submodular maximization over arbitrary matroid constraints.
- **Audit Criteria**: Product distribution $R \sim x$, directional derivative $\frac{\partial F}{\partial x_i} = F(x \vee e_i) - F(x \wedge (1 - e_i))$, continuous trajectory $x(t)$ in matroid polytope $P(\mathcal{M})$, and pipage / swap rounding.
- **Statement**:
  1. Define the multilinear extension $F(x) = \sum_{S \subseteq V} f(S) \prod_{i \in S} x_i \prod_{j \notin S} (1 - x_j)$.
  2. Describe the Continuous Greedy process integrating $dx/dt = v(t)$ where $v(t) = \arg\max_{v \in P(\mathcal{M})} \langle v, \nabla F(x(t)) \rangle$.
  3. Prove that at $t = 1$, $F(x(1)) \ge (1 - 1/e) \text{OPT}$.
  4. Verify the multilinear expectation formula for a 2-element set coverage instance.

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Exercise 6: Strongly Polynomial Submodular Function Minimization (SFM)
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze combinatorial strongly polynomial algorithms for Submodular Function Minimization (Schrijver 2000, Iwata-Fleischer-Fujishige 2001) via the base polytope $B(f)$ and Fujishige's min-norm point algorithm.
- **Audit Criteria**: Base polytope $B(f) = \{ x \in \mathbb{R}^n : x(V) = f(V), \forall S \subset V, x(S) \le f(S) \}$, Fujishige characterization $\min_{S} f(S) = \max_{x \in B(f)} x^-(V)$, and polynomial ring reduction.
- **Statement**:
  1. Define the submodular polyhedron $P(f)$ and base polytope $B(f)$.
  2. State Fujishige's theorem: the minimum of $f(S)$ can be computed by finding the unique point of minimum Euclidean norm in $B(f)$: $x^* = \arg\min_{x \in B(f)} \|x\|_2^2$.
  3. Formulate the strongly polynomial complexity bound $O(n^7 \log^2 n)$ of Iwata-Fleischer-Fujishige (2001).

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Exercise 7: Inapproximability Barriers & Unconstrained Submodular Maximization
- **Difficulty**: `Level 6`
- **Problem Focus**: Analyze Feige's (1998) $(1 - 1/e)$ inapproximability barrier for Max $k$-Coverage under $P \ne NP$, and the Buchbinder et al. (FOCS 2012) optimal $1/2$-approximation for unconstrained non-monotone submodular maximization.
- **Audit Criteria**: Reduction from Label Cover / Multi-Prover Interactive Proofs, hardness of $1 - 1/e + \varepsilon$, and double-greedy deterministic 1/2 algorithm.
- **Statement**:
  1. State Feige's Theorem: for any $\varepsilon > 0$, approximating Max $k$-Coverage within a factor of $(1 - 1/e + \varepsilon)$ is NP-hard.
  2. For non-monotone submodular functions (e.g. Max Cut), prove that no algorithm can achieve better than a $1/2$-approximation in polynomial time.
  3. Verify the theoretical threshold $1 - 1/e \approx 0.63212$ in Python.
