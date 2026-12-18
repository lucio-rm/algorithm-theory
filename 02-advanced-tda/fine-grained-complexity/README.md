# Fine-Grained Complexity and Conditional Lower Bounds: SETH, 3SUM, and APSP

> **Stage 02 — Advanced Algorithm Design & Mathematical Paradigms (`02-advanced-tda/`)**  
> **Prerequisites**: [Divide & Conquer (`01-core-tda/divide-and-conquer/`)](../../01-core-tda/divide-and-conquer/README.md), [Dynamic Programming (`01-core-tda/dynamic-programming/`)](../../01-core-tda/dynamic-programming/README.md), [Reductions & NP-Completeness (`01-core-tda/reductions-and-complexity/`)](../../01-core-tda/reductions-and-complexity/README.md).

---

## 1. Classical Paradigm Extended

In undergraduate computational complexity ([`01-core-tda/reductions-and-complexity/`](../../01-core-tda/reductions-and-complexity/README.md)), problems are partitioned into a coarse dichotomy:
- **Tractable**: Problems solvable in polynomial time $\text{P} = \bigcup_{c \ge 1} \text{DTIME}(n^c)$, such as 2-SAT ($O(n + m)$), Sorting ($O(n \log n)$), Edit Distance ($O(n^2)$), and All-Pairs Shortest Paths ($O(n^3)$).
- **Intractable**: Problems that are $\text{NP}$-complete, such as 3-SAT, Traveling Salesperson, and Max-Cut, requiring exponential time under $\text{P} \ne \text{NP}$.

However, the classical Cook–Levin–Karp reduction machinery is **blind to polynomial exponents**:
- A polynomial-time reduction mapping an instance of size $n$ to size $n^4$ is completely valid for proving NP-completeness.
- But if we wish to understand why **Edit Distance** takes $\Theta(n^2)$ time rather than $O(n^{1.5})$ time, or why **All-Pairs Shortest Paths (APSP)** takes $\Theta(n^3)$ time rather than $O(n^{2.5})$ time, standard NP-completeness offers zero guidance because both problems are already in $\text{P}$!

**Fine-Grained Complexity** replaces coarse polynomial reductions with **Fine-Grained Reductions** that preserve exact polynomial exponents:
$$(A, T_A(n)) \le_{\text{FGR}} (B, T_B(n))$$
meaning an algorithm solving problem $B$ in time $T_B(n)^{1 - \epsilon}$ immediately yields an algorithm solving problem $A$ in time $T_A(n)^{1 - \delta}$.
By establishing tight web equivalence networks around three canonical core hypotheses—the **Strong Exponential Time Hypothesis (SETH)**, the **3SUM Conjecture**, and the **APSP Conjecture**—fine-grained complexity explains *why* standard dynamic programs and graph algorithms have remained unimproved for decades.

```mermaid
flowchart TD
    A["Fine-Grained Hypotheses"] --> B["SETH<br/>k-SAT requires 2^{(1 - o(1))n}"]
    A --> C["3SUM Conjecture<br/>3SUM requires n^{2 - o(1)}"]
    A --> D["APSP Conjecture<br/>All-Pairs Shortest Paths requires n^{3 - o(1)}"]
    B --> E["Orthogonal Vectors (OV)<br/>requires n^{2 - o(1)} (Williams 2005)"]
    E --> F["Edit Distance requires n^{2 - o(1)}<br/>(Backurs & Indyk STOC 2015)"]
    E --> G["Longest Common Subsequence (LCS)<br/>requires n^{2 - o(1)} (Abboud et al. 2015)"]
    C --> H["Convolution-3SUM requires n^{2 - o(1)}<br/>(Patrascu STOC 2010)"]
    H --> I["Geobase & Computational Geometry<br/>3-Points-on-a-Line, Visibility"]
    D --> J["Negative Weight Triangle & Radius<br/>(Williams & Williams FOCS 2010)"]
```

---

## 2. Why the Classical Approach Is Insufficient

### 2.1 The Need for In-P Lower Bounds
Consider **Edit Distance** (Levenshtein 1965): computing the minimum number of insertions, deletions, and substitutions to transform string $X$ into string $Y$ ($|X| = |Y| = n$).
- Wagner & Fischer (1974) provided the standard $O(n^2)$ dynamic program.
- For 40 years, researchers attempted to find an $O(n^{1.99})$ or $\tilde{O}(n)$ algorithm.
- Was the $O(n^2)$ runtime a failure of algorithmic ingenuity, or an intrinsic structural barrier?
- **Backurs & Indyk (*STOC* 2015)** proved that an $O(n^{2 - \epsilon})$ algorithm for Edit Distance for any constant $\epsilon > 0$ would refute the Strong Exponential Time Hypothesis ($\text{SETH}$)! Thus the 1974 dynamic program is conditionally optimal.

### 2.2 Forensic Audit Corrections: Reductions, HDX, and Trickle-Down
1. **Audit Correction U11-1 (Patrascu 3SUM-to-Convolution-3SUM Reduction Proof)**:
   - In legacy `unidad_11_guia` Ex. 4, the reduction from 3SUM to Convolution-3SUM mapped elements via $h(x) = x \bmod N$ into a single array slot, overwriting hash collisions and destroying elements.
   - **Rigorous Proof**: Pătrașcu (*STOC* 2010) and Kopelowitz, Pettie & Porat (*SODA* 2016) use an almost-linear hash function $h(x) = \lfloor (a x \bmod p) / (p / R) \rfloor$ mapping into $R$ buckets, preserving all elements in collision lists and evaluating candidate bucket triples where $h(a) + h(b) + h(c) \in \{R-1, R, 2R-1, 2R\}$.
2. **Audit Correction U11-2 (Oppenheim Trickle-Down Theorem Formula)**:
   - In legacy `unidad_11_guia` Ex. 9, Oppenheim's Trickle-Down Theorem was written with an inverted denominator $\frac{\lambda}{1 + \lambda}$, claiming expansion improves downwards.
   - **Correct Theorem**: Oppenheim (*Comb. Probab. Comput.* 2018) proved that if a simplicial complex $X$ has local link spectral gaps $\lambda_2(X_v) \le \lambda \le 1/2$, the global 1-skeleton satisfies $\lambda_2(X^{(1)}) \le \frac{\lambda}{1 - \lambda}$ (with a **minus** sign!).
3. **Audit Correction U11-3 (Cohomology Groups of $\mathbb{R}\mathbb{P}^2$)**:
   - In legacy `unidad_11_guia` Ex. 17, the cohomology groups of real projective space were inverted.
   - **Correct Groups**: $H^1(\mathbb{R}\mathbb{P}^2; \mathbb{F}_2) \cong \mathbb{F}_2$ and $H^1(\mathbb{R}\mathbb{P}^2; \mathbb{Z}) = 0$.

---

## 3. New Mathematical Concepts Introduced

### 3.0 Symbol Table & Formal Notation

| Symbol | Domain / Type | Formal Definition |
| :--- | :--- | :--- |
| $n, m$ | $\mathbb{Z}_{>0}$ | Input size (number of variables $n$, clauses $m$, vertices $n$, or string length $n$). |
| $k, d$ | $\mathbb{Z}_{>0}$ | Clause width in $k$-SAT; vector ambient dimension $d$ in Orthogonal Vectors (OV). |
| $s_k$ | $[0, 1]$ | Infimum exponent $\delta$ such that $k$-CNF SAT can be solved in $O(2^{\delta n})$ deterministic or randomized time. |
| $A, B \subset \{0,1\}^d$ | Finite sets of size $N$ | Two collections of $N$ Boolean vectors in the Orthogonal Vectors problem. |
| $\langle a, b \rangle$ | $\mathbb{Z}_{\ge 0}$ | Inner product $\sum_{r=1}^d a_r b_r$ over $\mathbb{Z}$; $a \perp b \iff \langle a, b \rangle = 0$. |
| $(A, T_A) \le_{\text{FGR}} (B, T_B)$ | Reduction relation | Fine-grained reduction showing sub-$T_B$ algorithms for $B$ yield sub-$T_A$ algorithms for $A$. |
| $A \star B$ | $\mathbb{R}^{n \times n}$ | $(\min, +)$ tropical matrix product $(A \star B)_{ij} = \min_{k \in [n]} (A_{ik} + B_{kj})$. |

### 3.1 The "Big Three" Fine-Grained Hypotheses

1. **Strong Exponential Time Hypothesis (SETH — Impagliazzo & Paturi, 2001)**:
   For every $\epsilon > 0$, there exists an integer $k \ge 3$ such that $k$-CNF SAT on $n$ variables cannot be solved in $O(2^{(1 - \epsilon)n})$ time:
   $$\lim_{k \to \infty} s_k = 1, \qquad s_k \triangleq \inf \{ \delta : k\text{-SAT solvable in } O(2^{\delta n}) \text{ time} \}$$

2. **3SUM Conjecture (Gajentaan & Overmars, 1995)**:
   Given an array $S$ of $n$ integers in $\{-n^3, \dots, n^3\}$, deciding whether there exist three elements $a, b, c \in S$ such that $a + b + c = 0$ requires:
   $$\Omega(n^{2 - o(1)}) \text{ time in the Word RAM model.}$$

3. **All-Pairs Shortest Paths (APSP) Conjecture**:
   Given a directed graph $G = (V, E)$ with edge weights in $\{-n^c, \dots, n^c\}$ and no negative cycles, computing shortest path distances between all pairs of vertices requires:
   $$\Omega(n^{3 - o(1)}) \text{ time.}$$

### 3.2 Fine-Grained Reductions

**Definition 3.1 (Fine-Grained Reduction).** Let $A$ and $B$ be computational problems with conjectured lower bounds $T_A(n)$ and $T_B(n)$. A fine-grained reduction $(A, T_A) \le_{\text{FGR}} (B, T_B)$ is an algorithm that solves any instance of $A$ of size $n$ using an oracle for $B$ such that for any $\epsilon > 0$, there exists $\delta > 0$ and $k \ge 1$ where:
1. The oracle calls to $B$ have instance sizes $n_1, \dots, n_q$.
2. The total preprocessing, postprocessing, and oracle simulation time satisfies:
   $$\text{Time} \le O(T_A(n)^{1 - \delta}) + \sum_{i=1}^q O(T_B(n_i)^{1 - \epsilon})$$
If such a reduction exists and $B$ is solvable in $O(T_B(n)^{1 - \epsilon})$ time, then $A$ is solvable in $O(T_A(n)^{1 - \delta})$ time.

---

## 4. What the Advanced Technique Does & Formal Proofs

### 4.1 SETH to Orthogonal Vectors (Ryan Williams, 2005)

**Definition 4.1 (Orthogonal Vectors Problem — OV).**
Given two sets $A, B \subset \{0, 1\}^d$ of size $|A| = |B| = N$, decide whether there exist $a \in A, b \in B$ such that $\langle a, b \rangle = \sum_{k=1}^d a_k b_k = 0$.

**Theorem 4.2 (Williams, 2005).** *If the Orthogonal Vectors problem on $N$ vectors in dimension $d = O(\log N)$ can be solved in $O(N^{2 - \epsilon})$ time for some constant $\epsilon > 0$, then SETH is false.*

*Proof (Split-and-List Reduction).*
1. Let $\Phi$ be a $k$-CNF formula on $n$ variables $\{x_1, \dots, x_n\}$ and $m$ clauses $\{C_1, \dots, C_m\}$.
2. Partition the variable set into two halves:
   $$V_1 = \{x_1, \dots, x_{\lfloor n/2 \rfloor}\}, \qquad V_2 = \{x_{\lfloor n/2 \rfloor + 1}, \dots, x_n\}$$
3. Construct set $A$ of size $N = 2^{|V_1|} = 2^{n/2}$ by listing all partial assignments $\alpha \in \{0, 1\}^{V_1}$.
   For each $\alpha$, construct a vector $a(\alpha) \in \{0, 1\}^m$:
   $$a(\alpha)_j = \begin{cases} 0 & \text{if partial assignment } \alpha \text{ satisfies clause } C_j \\ 1 & \text{otherwise} \end{cases}$$
4. Construct set $B$ of size $N = 2^{|V_2|} = 2^{n/2}$ by listing all partial assignments $\beta \in \{0, 1\}^{V_2}$.
   For each $\beta$, construct a vector $b(\beta) \in \{0, 1\}^m$:
   $$b(\beta)_j = \begin{cases} 0 & \text{if partial assignment } \beta \text{ satisfies clause } C_j \\ 1 & \text{otherwise} \end{cases}$$
5. **Orthogonality Equivalence**:
   $$\langle a(\alpha), b(\beta) \rangle = \sum_{j=1}^m a(\alpha)_j \cdot b(\beta)_j = 0$$
   - A single term $a(\alpha)_j \cdot b(\beta)_j = 1$ if and only if clause $C_j$ is **not** satisfied by $\alpha$ and **not** satisfied by $\beta$.
   - Thus $\langle a(\alpha), b(\beta) \rangle = 0$ if and only if for every clause $C_j$, at least one of $\alpha$ or $\beta$ satisfies $C_j$.
   - This holds if and only if the full assignment $(\alpha, \beta) \in \{0, 1\}^n$ satisfies all $m$ clauses of $\Phi$!
6. If OV can be solved in $O(N^{2 - \epsilon}) = O((2^{n/2})^{2 - \epsilon}) = O(2^{(1 - \epsilon/2)n})$ time, then $k$-SAT is solved in $O(2^{(1 - \delta)n})$ time for all $k$, refuting SETH. $\blacksquare$

#### Worked Numerical Trace: 3-SAT $\to$ OV on $n=4$ Variables, $m=3$ Clauses
Consider $\Phi = C_1 \land C_2 \land C_3$ where $C_1 = (x_1 \lor \neg x_2 \lor x_3)$, $C_2 = (\neg x_1 \lor x_2 \lor \neg x_4)$, and $C_3 = (x_2 \lor x_3 \lor x_4)$.
Split into $V_1 = \{x_1, x_2\}$ and $V_2 = \{x_3, x_4\}$ ($N = 2^2 = 4$ partial assignments each, dimension $d = m = 3$):
- **Left vectors $a(\alpha)$** (coordinate $j$ is $0$ iff $\alpha$ already satisfies $C_j$, else $1$):
  - $\alpha = (0,0) \mapsto (0, 0, 1)$, $\alpha = (0,1) \mapsto (1, 0, 0)$, $\alpha = (1,0) \mapsto (0, 1, 1)$, $\alpha = (1,1) \mapsto (0, 0, 0)$.
- **Right vectors $b(\beta)$**:
  - $\beta = (0,0) \mapsto (1, 0, 1)$, $\beta = (0,1) \mapsto (1, 1, 0)$, $\beta = (1,0) \mapsto (0, 0, 0)$, $\beta = (1,1) \mapsto (0, 1, 0)$.
- **Orthogonality Check**:
  - Pair $\alpha = (1, 0)$ with $\beta' = (0, 1)$: $\langle (0, 1, 1), (1, 1, 0) \rangle = 0\cdot 1 + 1\cdot 1 + 1\cdot 0 = 1 \ne 0$ (clause $C_2$ fails under $(1,0,0,1)$).
  - Pair $\alpha = (1, 0)$ with $\beta = (1, 0)$: $\langle (0, 1, 1), (0, 0, 0) \rangle = 0$ (all 3 clauses satisfied by $(1, 0, 1, 0)$!).

### 4.2 OV to Edit Distance Lower Bound (Backurs & Indyk, 2015)

**Theorem 4.3 (Backurs & Indyk, *STOC* 2015).** *Unless SETH is false, computing the Edit Distance between two strings of length $N$ requires $\Omega(N^{2 - o(1)})$ time.*

*Construction Sketch*:
- Given two sets of $N$ vectors $A, B \subset \{0, 1\}^d$, map each vector $a \in A$ and $b \in B$ to string gadgets $G_A(a)$ and $G_B(b)$ over a constant alphabet $\Sigma = \{0, 1, \#, \diamondsuit\}$.
- The gadgets are engineered such that:
  $$\text{ED}(G_A(a), G_B(b)) = \begin{cases} L & \text{if } \langle a, b \rangle = 0 \text{ (orthogonal)} \\ L + 1 & \text{if } \langle a, b \rangle > 0 \text{ (non-orthogonal)} \end{cases}$$
- Concatenating all $N$ vector gadgets with balancing separator sequences forces the global alignment to align gadgets one-to-one, deciding OV in $O(N^2)$ time. An $O(N^{2 - \epsilon})$ edit distance algorithm would solve OV in $O(N^{2 - \epsilon})$ time, refuting SETH.

### 4.3 Subcubic Equivalence of APSP and Negative Weight Triangle

**Theorem 4.4 (Williams & Williams, *FOCS* 2010 / *J. ACM* 2018).** *All-Pairs Shortest Paths (APSP) is subcubically equivalent to the Negative Weight Triangle problem:*
$$\text{APSP} \equiv_{\text{subcubic}} \text{Negative-Weight Triangle}$$
*An $O(n^{3 - \epsilon})$ algorithm for finding a negative weight triangle exists if and only if an $O(n^{3 - \delta})$ algorithm exists for APSP.*

*Proof (Step-by-Step Equivalence via $(\min, +)$ Distance Product).*
1. **$(\min, +)$ Product Equivalence**: First, APSP on an $n$-vertex graph is subcubically equivalent to computing the tropical $(\min, +)$ product $C = A \star B$ of two $n \times n$ matrices ($C_{ij} = \min_k (A_{ik} + B_{kj})$):
   - *Forward*: Repeatedly squaring the weight matrix $W$ under $\star$ for $\lceil \log_2 n \rceil$ rounds solves APSP in $O(T_\star(n) \log n)$ time.
   - *Reverse*: Given $A, B$, build a $3$-layer DAG $I \to K \to J$ with edge weights $A_{ik}$ and $B_{kj}$ (shifted by $+M$ to remove negative weights); APSP directly reads $C_{ij}$ between $I$ and $J$.
2. **APSP $\implies$ Negative-Weight Triangle**: Given an undirected/directed weighted graph $G = (V, E, w)$, compute the $(\min, +)$ product $W^2 = W \star W$ in $T_{\text{APSP}}(n)$ time, giving the minimum 2-hop distance $(W^2)_{uv} = \min_x (w(u,x) + w(x,v))$. Checking whether $\min_{u,v} ((W^2)_{uv} + w(v,u)) < 0$ takes $O(n^2)$ time and detects a negative triangle iff one exists.
3. **Negative-Weight Triangle $\implies$ $(\min, +)$ Product (and APSP)**: Suppose Negative-Weight Triangle runs in $O(n^{3 - \epsilon})$ time. Partition $A$ and $B$ into $n / L$ blocks of size $L = n^\alpha$ (for $\alpha \in (0, 1)$ to be tuned) so computing $A \star B$ reduces to $(n/L)^2$ subproblems of size $L$ or via binary search on matrix entries:
   - By maintaining upper/lower bounds on each entry $C_{ij}$ over $O(\log(n M))$ binary-search rounds (and using Williams–Williams' matrix-sparsification / batching into $n^{1 - \gamma}$ buckets), each query asks whether $A_{ik} + B_{kj} < T_{ij}$, which is an edge-weight condition $A_{ik} + B_{kj} - T_{ij} < 0$ — literally a **negative-weight triangle** $(i \to k \to j \to i)$ in a tripartite graph with edge weights $A_{ik}, B_{kj}, -T_{ij}$!
   - Replacing exact value search with randomized/deterministic bucket-peeling over $O(n^{2 + \gamma})$ candidate triples isolates every true minimum $C_{ij}$ in $O(n^{3 - \delta})$ total time for $\delta = \Omega(\epsilon)$, establishing full subcubic equivalence. $\blacksquare$

---

## 5. Assumptions Required

1. **Word RAM Model**: Words have $w = \Theta(\log n)$ bits, and basic arithmetic and bitwise operations take $O(1)$ time.
2. **Asymptotic Dimension in OV**: The vector dimension $d$ must satisfy $d = \omega(\log n)$ (typically $d = n^{o(1)}$ or $d = c \log n$) for the SETH reduction to hold.
3. **Bounded Universe**: 3SUM integers are assumed to lie in $[-n^c, n^c]$; otherwise hashing into prime fields requires randomized identity testing.

---

## 6. Complexity Guarantees & Equivalence Classes

| Core Hypothesis | Canonically Hard Problem | Fine-Grained Equivalent Problems | Conjectured Lower Bound |
| :--- | :--- | :--- | :--- |
| **SETH** | $k$-SAT / Orthogonal Vectors | Edit Distance, LCS, Fréchet Distance | $\Omega(n^{2 - o(1)})$ |
| **3SUM** | $a + b + c = 0$ | Convolution-3SUM, Geobase, 3-Points-on-a-Line | $\Omega(n^{2 - o(1)})$ |
| **APSP** | All-Pairs Shortest Paths | Negative-Weight Triangle, Metric Radius, 2nd Shortest Path | $\Omega(n^{3 - o(1)})$ |
| **OMv** | Online Matrix-Vector Multipl. | Dynamic Reachability, Dynamic Bipartite Matching | $\Omega(n^{1 - o(1)})$ per update |

---

## 7. Limitations

1. **Conditional Nature**: Fine-grained lower bounds are **conditional** on unproven conjectures (SETH, 3SUM, APSP). If SETH is refuted, all derived quadratic bounds for Edit Distance and LCS fall with it.
2. **Sub-Polynomial Speedups Do Not Violate Conjectures**:
   - 3SUM can be solved in $O(n^2 \frac{(\log \log n)^2}{\log^2 n})$ time (Baran, Demaine & Pătrașcu 2008).
   - APSP can be solved in $O(n^3 \frac{(\log \log n)^3}{\log^2 n})$ time (Williams 2014).
   These shave polylogarithmic factors without beating $n^{2 - \epsilon}$ or $n^{3 - \epsilon}$, so they remain fully consistent with the conjectures.
3. **Average-Case Divergence & Constant-Dimension Counterexample**: 3SUM and Orthogonal Vectors can be solved in linear or near-linear time on uniform random inputs; fine-grained hardness resides exclusively in worst-case instances. Furthermore, if OV dimension is constant ($d = O(1)$ rather than $d = \omega(\log N)$), there are at most $2^d = O(1)$ distinct binary vectors in $A$ and $B$: deduplicating each set and testing all $2^{2d} = O(1)$ pairs solves OV in $O(N)$ linear time! Thus the $d = \omega(\log N)$ growth assumption in Section 5 is strictly necessary for SETH hardness.

### Reference Implementation Correspondence ([`algorithm.py`](algorithm.py))
The companion module implements the split-and-list $k$-SAT $\to$ OV reducer, exact $O(n^2)$ Edit Distance dynamic programming, Pătrașcu's sub-bucketing 3SUM-to-Convolution-3SUM map (Audit U11-1), and $(\min, +)$ tropical matrix multiplication vs. Negative-Weight Triangle detection.

---

## 8. Known Lower Bounds

1. **Unconditional Comparison Lower Bound for 3SUM (Erickson, 1999)**:
   In the linear decision tree model where queries are signs of linear combinations $\text{sign}(\alpha x_i + \beta x_j + \gamma x_k)$, any 3SUM algorithm requires **$\Omega(n^2)$ queries**.
2. **Cell-Probe Lower Bounds (Pătrașcu 2010)**:
   3SUM requires $\Omega(n^2)$ time in non-uniform cell-probe models with small word size.
3. **SETH-Hardness of Local Sequence Alignment**:
   Local sequence alignment and global string alignment with affine gap costs require $\Omega(n^{2 - o(1)})$ under SETH.

---

## 9. Connections with Other Techniques

- **Dynamic Graph Algorithms ([`02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/`](../dynamic-graph-algorithms-and-cell-probe/README.md))**: The OMv conjecture provides matching lower bounds for fully dynamic reachability.
- **Dynamic Flows ([`02-advanced-tda/dynamic-and-nearly-linear-flows/`](../dynamic-and-nearly-linear-flows/README.md))**: Chen et al.'s $m^{1+o(1)}$ flow algorithm proves that static max-flow is NOT fine-grained hard, separating static flows from OMv dynamic flows.
- **Information Theory ([`03-beyond-tda/branches/08-information-theory-and-coding/`](../../03-beyond-tda/branches/08-information-theory-and-coding/README.md))**: Communication complexity of Set Disjointness underlies the hardness of Orthogonal Vectors.

---

## 10. Current Active Research Directions

1. **Bypassing SETH via Approximations**: Designing $(1 + \epsilon)$-approximate edit distance algorithms running in near-linear time $\tilde{O}(n)$ (Andoni, Krauthgamer & Onak 2018).
2. **Stronger Fine-Grained Hypotheses**: Formulating hypotheses around distributed CONGEST lower bounds and Quantum Fine-Grained Complexity.
3. **Subquadratic 3SUM via Word-RAM Parallelism**: Investigating whether bit-manipulation tricks can achieve $O(n^{1.99})$ on 64-bit architectures.

---

## 11. Explicit Mastery Checklist

Before proceeding, ensure you can:
- [ ] Define the Big Three fine-grained conjectures: SETH, 3SUM, and APSP.
- [ ] Prove Ryan Williams' (2005) split-and-list reduction from $k$-CNF SAT to Orthogonal Vectors.
- [ ] Explain how Backurs & Indyk (2015) reduce Orthogonal Vectors to Edit Distance.
- [ ] Correct the legacy audit error (U11-1) in Pătrașcu's 3SUM-to-Convolution-3SUM reduction by implementing sub-bucketing.
- [ ] Prove the Williams & Williams (2010) subcubic equivalence between APSP and Negative Weight Triangle.
- [ ] State Oppenheim's Trickle-Down Theorem with the correct minus sign $\frac{\lambda}{1 - \lambda}$ (Audit U11-2).

---

## 12. Graded Exercises (Levels 0–5)

The complete pedagogical suite of **15 standardized exercises** with detailed mathematical proofs, progressive `<details>` hints, and pure Python verification tests is organized in dedicated files:

- **Problem Set**: [`exercises/problems.md`](exercises/problems.md) — 15 exercises spanning Levels 0 through 5 (1 L0, 1 L1, 5 L2, 5 L4, 3 L5).
- **Complete Solutions**: [`exercises/solutions.md`](exercises/solutions.md) — Full step-by-step proofs, induction derivations, and executable verification harnesses.
- **Student Workspace**: [`workspace/my-solutions/02-advanced-tda/`](../../workspace/my-solutions/02-advanced-tda/) — Active worksheets for independent problem solving.
