# Fine-Grained Complexity (SETH, 3SUM, APSP) — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/fine-grained-complexity`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: 3SUM Brute-Force vs. Hash-Table vs. 2-Pointer Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Trace $O(n^3)$ naive, $O(n^2)$ hash-table, and $O(n^2)$ sorted 2-pointer algorithm on an array of 8 integers.
- **Audit Criteria**: Verify duplicate avoidance and zero-sum triplets.
- **Statement**:
  Let $S = [-15, -10, -5, 0, 5, 10, 15, 20]$ be an array of $n = 8$ distinct integers.
  1. **(a)** Describe the three standard 3SUM algorithms: (1) brute-force checking of all $\binom{n}{3}$ triples in $O(n^3)$ time, (2) hash-table lookup for $-(S[i] + S[j])$ in $O(n^2)$ average time and $O(n)$ space, and (3) sorting followed by the two-pointer scan for each fixed $S[i]$ in $O(n^2)$ time and $O(1)$ auxiliary space.
  2. **(b)** Trace the two-pointer algorithm step-by-step on the sorted array $S$. Show the pointers `left` and `right` and the sum evaluations for each fixed outer index $i$.
  3. **(c)** List all unique zero-sum triplets $(a, b, c)$ with $a \le b \le c$ such that $a + b + c = 0$, and prove that the two-pointer method never skips a valid pair for a fixed $S[i]$.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
When $S[i] + S[\text{left}] + S[\text{right}] < 0$, any other element before $\text{right}$ produces an even smaller sum, so `left` must advance (`left += 1`). Symmetrically, if the sum exceeds 0, `right` must decrement (`right -= 1`).
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Williams' Split-and-List Reduction: $k$-SAT to Orthogonal Vectors
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement baseline algorithmic speedup bypassing $2^n$ on small instances via Orthogonal Vectors.
- **Audit Criteria**: Bisection and partial truth assignment caching verified.
- **Statement**:
  Let $\Phi$ be a $k$-CNF formula with $n$ boolean variables $x_1, \dots, x_n$ and $m$ clauses $C_1, \dots, C_m$. The Orthogonal Vectors (OV) problem asks whether two sets of binary vectors $A, B \subseteq \{0, 1\}^d$ with $|A| = |B| = N$ contain an orthogonal pair $\langle u, v \rangle = \sum_{j=1}^d u_j v_j = 0$.
  1. **(a)** Describe Ryan Williams' split-and-list reduction: partition variables into $V_1 = \{x_1, \dots, x_{\lfloor n/2 \rfloor}\}$ and $V_2 = \{x_{\lfloor n/2 \rfloor + 1}, \dots, x_n\}$. Define the sets of partial assignments $A = \{0, 1\}^{\lfloor n/2 \rfloor}$ and $B = \{0, 1\}^{\lceil n/2 \rceil}$.
  2. **(b)** For each assignment $\alpha \in A$ and $\beta \in B$, construct a vector $u(\alpha), v(\beta) \in \{0, 1\}^m$ where coordinate $j \in \{1, \dots, m\}$ is $0$ if the partial assignment satisfies clause $C_j$, and $1$ if it fails to satisfy $C_j$. Prove that $\langle u(\alpha), v(\beta) \rangle = 0 \iff$ the full assignment $(\alpha, \beta)$ satisfies $\Phi$.
  3. **(c)** For $n = 30$ variables and $m = 120$ clauses, compute the size $N = |A| = |B|$ and vector dimension $d$. Deduce that an $O(N^{2 - \epsilon})$ algorithm for OV would solve $k$-SAT in $O(2^{(1 - \epsilon/2)n})$ time, refuting SETH.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
The inner product $\sum_{j=1}^m u(\alpha)_j v(\beta)_j = 0$ iff for every clause $j$, at least one of $u(\alpha)_j$ or $v(\beta)_j$ is 0. Since $0$ means "satisfied by this half", every clause is satisfied by $\alpha$ or $\beta$ or both.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Strong Exponential Time Hypothesis (SETH) & Sparsification
- **Difficulty**: `Level 2`
- **Problem Focus**: State SETH and prove that SETH implies no algorithm solves $k$-SAT in $O(2^{n(1 - \epsilon)})$ time for all $k$.
- **Audit Criteria**: Sparsification Lemma of Impagliazzo-Paturi-Zane (2001) verified.
- **Statement**:
  Let $s_k = \inf \{ \delta > 0 : k\text{-SAT can be solved in } O(2^{\delta n}) \text{ time} \}$.
  1. **(a)** Formally state the **Exponential Time Hypothesis (ETH)** ($s_3 > 0$) and the **Strong Exponential Time Hypothesis (SETH)** ($\lim_{k \to \infty} s_k = 1$). Explain why ETH allows algorithms running in $2^{o(n)}$ time for 3-SAT, whereas SETH rules out $(2 - \epsilon)^n$ time for $k$-SAT for any constant $\epsilon > 0$.
  2. **(b)** State the **Impagliazzo-Paturi-Zane (2001) Sparsification Lemma**: for any $\epsilon > 0$ and $k \ge 3$, any $k$-CNF formula $\Phi$ on $n$ variables can be expressed as an equivalent disjunction $\bigvee_{i=1}^M \Psi_i$, where $M \le 2^{\epsilon n}$ and each $\Psi_i$ has at most $c(k, \epsilon) n$ clauses.
  3. **(c)** Explain why the Sparsification Lemma is essential for fine-grained hardness reductions from SETH, allowing researchers to assume without loss of generality that the number of clauses is linear in $n$ ($m = O(n)$).

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Without sparsification, a formula could have $m = O(n^k)$ clauses, making the vector dimension $d$ in the OV reduction polynomial in $n$ rather than logarithmic in $N = 2^{n/2}$.
</details>

---

### Exercise 4: Orthogonal Vectors (OV) Reduction from SETH
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that SETH implies Orthogonal Vectors on $n$ vectors of dimension $d = O(\log n)$ requires $n^{2 - o(1)}$ time.
- **Audit Criteria**: Split $n$ variables into two sets of $n/2$, construct $2^{n/2}$ vectors verified.
- **Statement**:
  In the Moderate-Dimension Orthogonal Vectors problem ($\text{OV}_{N, d}$), we are given $A, B \subseteq \{0, 1\}^d$ with $|A| = |B| = N$ and $d = c \log N$.
  1. **(a)** Formulate the hypothesis $\text{OVH}$: for every $\epsilon > 0$, $\text{OV}_{N, d}$ cannot be solved in $O(N^{2 - \epsilon} \text{poly}(d))$ time.
  2. **(b)** Prove that $\text{SETH} \implies \text{OVH}$. Specifically, show that an $O(N^{2 - \epsilon})$ algorithm for OV would solve $k$-SAT in $O(2^{(1 - \epsilon/2)n})$ time, violating SETH for sufficiently large $k$.
  3. **(c)** Discuss why $\text{OVH}$ is a weaker (more plausible) assumption than $\text{SETH}$, noting that $\text{OVH}$ could remain true even if SETH were refuted.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Setting $N = 2^{n/2}$, an OV algorithm with runtime $N^{2 - \epsilon} = (2^{n/2})^{2 - \epsilon} = 2^{n(1 - \epsilon/2)}$ breaks the brute-force $2^n$ barrier for all $k$ simultaneously.
</details>

---

### Exercise 5: APSP vs. Min-Plus Matrix Multiplication Equivalence
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that All-Pairs Shortest Paths is subcubic-equivalent to (min, +) matrix multiplication in $O(n^3)$ time.
- **Audit Criteria**: Block matrix multiplication and transitive closure reductions verified.
- **Statement**:
  Let $A, B \in (\mathbb{R} \cup \{\infty\})^{n \times n}$. The $(\min, +)$ matrix product (distance product) is defined by $(A \star B)_{ij} = \min_{1 \le k \le n} (A_{ik} + B_{kj})$.
  1. **(a)** Prove that $(\min, +)$ matrix multiplication can be used to solve APSP: show how repeated squaring $D^{(2k)} = D^{(k)} \star D^{(k)}$ computes APSP in $O(T_{\text{MinPlus}}(n) \log n)$ time.
  2. **(b)** Conversely, show that if APSP can be solved in $T_{\text{APSP}}(n)$ time, then $(\min, +)$ matrix product of two $n \times n$ matrices can be computed in $O(T_{\text{APSP}}(3n))$ time using a 3-layer directed graph.
  3. **(c)** State the **APSP Conjecture**: on an edge-weighted graph with weights in $\{1, \dots, \text{poly}(n)\}$, APSP cannot be solved in $O(n^{3 - \epsilon})$ time for any $\epsilon > 0$.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Construct a 3-layer directed graph with vertices $U, V, W$ of size $n$ each. Edge weights from $u_i$ to $v_k$ are $A_{ik}$, and from $v_k$ to $w_j$ are $B_{kj}$. The shortest path from $u_i$ to $w_j$ has length $\min_k (A_{ik} + B_{kj}) = (A \star B)_{ij}$.
</details>

---

### Exercise 6: 3SUM-Hardness: 3-Points on a Line & Convolution 3SUM
- **Difficulty**: `Level 2`
- **Problem Focus**: Reduce 3SUM to testing whether 3 points from a set of $n$ points in the plane lie on a common line.
- **Audit Criteria**: Parabolic lifting $(x, x^3)$ and slope equality verified.
- **Statement**:
  The 3SUM problem asks whether an array $S$ of $n$ integers contains $a, b, c$ such that $a + b + c = 0$.
  1. **(a)** Formulate the geometric **3-Points-on-a-Line** problem: given $n$ points in $\mathbb{R}^2$, decide if any three are collinear.
  2. **(b)** Show the reduction from 3SUM to 3-Points-on-a-Line: map each $x \in S$ to point $P(x) = (x, x^3)$ on the cubic curve $y = x^3$. Prove that points $(a, a^3), (b, b^3), (c, c^3)$ with distinct $a, b, c$ are collinear if and only if $a + b + c = 0$.
  3. **(c)** Define the **Convolution-3SUM** problem: given array $A[1 \dots n]$, decide if there exist indices $i, j$ such that $A[i] + A[j] = A[i + j]$. Explain Pătrașcu's (2010) reduction proving subquadratic equivalence between 3SUM and Convolution-3SUM.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
The slope between $(a, a^3)$ and $(b, b^3)$ is $\frac{b^3 - a^3}{b - a} = a^2 + ab + b^2$. Setting this equal to the slope between $(b, b^3)$ and $(c, c^3)$ ($b^2 + bc + c^2$) gives $a^2 + ab = bc + c^2 \implies a^2 - c^2 + b(a - c) = 0 \implies (a - c)(a + b + c) = 0$. Since $a \ne c$, $a + b + c = 0$.
</details>

---

### Exercise 7: Freivalds' Technique for Min-Plus Verification
- **Difficulty**: `Level 2`
- **Problem Focus**: Analyze randomized verification of matrix multiplication $C = A \cdot B$ in $O(n^2)$ time vs. Min-Plus verification hardness.
- **Audit Criteria**: Random vector test $r \in \{0, 1\}^n$ and error probability $\le 1/2$ analyzed.
- **Statement**:
  Freivalds (1977) introduced a randomized algorithm to verify standard matrix multiplication $C = A \cdot B$ in $O(n^2)$ time: sample $r \in \{0, 1\}^n$ uniformly at random, compute $A (B r) - C r$, and accept iff the result is 0.
  1. **(a)** Prove that if $C \ne A \cdot B$, Freivalds' algorithm detects the error with probability at least $1/2$.
  2. **(b)** Why does Freivalds' algorithm fundamentally fail for Min-Plus matrix multiplication $C = A \star B$? (Identify why the $(\min, +)$ semiring lacks subtraction and additive inverses).
  3. **(c)** State the **Min-Plus Verification Conjecture**: verifying whether $C = A \star B$ requires $n^{3 - o(1)}$ time, and explain its role in proving subcubic equivalences for Negative-Weight Triangle detection.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Freivalds' trick relies on associativity and distributivity of multiplication over addition, allowing $A(Br) - Cr = (AB - C)r$. In the $(\min, +)$ semiring, there is no inverse operation corresponding to subtraction to cancel terms, preventing linear projection verification.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Backurs-Indyk (STOC 2015) Edit Distance SETH Hardness
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that Edit Distance (Levenshtein) cannot be solved in $O(n^{2 - \epsilon})$ time unless SETH fails.
- **Audit Criteria**: Gadget design: coordinate vectors, pattern matching, and alignment penalties analyzed.
- **Statement**:
  Backurs and Indyk (STOC 2015) resolved the decades-old complexity of Edit Distance, proving that an $O(n^{2 - \epsilon})$ algorithm for strings of length $n$ refutes SETH.
  1. **(a)** Define Edit Distance between two strings $x, y \in \Sigma^*$ as the minimum number of insertions, deletions, and substitutions to transform $x$ into $y$.
  2. **(b)** Describe the reduction from Orthogonal Vectors: for vector sets $A, B \subseteq \{0, 1\}^d$ of size $N$, construct strings $X$ and $Y$ composed of vector gadgets separated by alignment delimiters.
  3. **(c)** Prove that if an orthogonal pair $(u, v) \in A \times B$ exists, their vector gadgets match with zero substitution penalty, reducing the global edit distance below a threshold $\tau$. Conclude that an $O(n^{2 - \epsilon})$ edit distance algorithm implies an $O(N^{2 - \epsilon'})$ OV algorithm, refuting SETH.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Each vector $u \in A$ is encoded as a string gadget $g(u)$. Delimiters force the optimal alignment to pair gadget $g(u)$ with gadget $g(v)$. The alignment cost of $g(u)$ and $g(v)$ is strictly smaller when $u$ and $v$ are orthogonal ($\langle u, v \rangle = 0$).
</details>

---

### Exercise 9: Longest Common Subsequence (LCS) Subquadratic Hardness
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that LCS on two strings of length $n$ requires $n^{2 - o(1)}$ time under SETH (Abboud et al. 2015).
- **Audit Criteria**: Orthogonal vectors gadget encoding into binary alphabets verified.
- **Statement**:
  Abboud, Backurs, and Vassilevska Williams (FOCS 2015) and Bringmann & Künnemann (FOCS 2015) established quadratic hardness for the classic Longest Common Subsequence (LCS) problem.
  1. **(a)** State the LCS problem on strings $x, y$ over alphabet $\Sigma$, and recall the standard dynamic programming algorithm running in $O(n^2)$ time.
  2. **(b)** Formulate the gadget reduction from Orthogonal Vectors to LCS over a small fixed alphabet $\Sigma = \{0, 1, 2, 3\}$.
  3. **(c)** Prove that an $O(n^{2 - \epsilon})$ algorithm for LCS would refute SETH, explaining why decades of attempts to find an $O(n^{1.99})$ algorithm were mathematically doomed.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
The LCS of two vector gadget sequences attains its maximum possible length if and only if there exists a pair of orthogonal vectors that can align coordinate-by-coordinate without mismatch.
</details>

---

### Exercise 10: Dynamic Graph Connectivity Fine-Grained Lower Bounds
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that decremental reachability or dynamic shortest paths requires $\Omega(n^{1 - o(1)})$ amortized update time under OV.
- **Audit Criteria**: Bipartite graph reduction from online vector-matrix multiplication analyzed.
- **Statement**:
  Henzinger et al. (STOC 2015) proved conditional lower bounds for dynamic graph algorithms based on the Online Matrix-Vector Multiplication ($\text{OMv}$) and Orthogonal Vectors conjectures.
  1. **(a)** Describe the reduction from $\text{OV}$ to dynamic bipartite reachability under edge deletions.
  2. **(b)** Show that maintaining dynamic reachability or shortest paths with $t_u = O(n^{1 - \epsilon})$ update time and $t_q = O(n^{1 - \epsilon})$ query time allows solving $\text{OV}$ in $O(n^{2 - \epsilon})$ time.
  3. **(c)** Conclude that dynamic reachability cannot admit sub-linear update and query times simultaneously under standard fine-grained hypotheses.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Vectors in $A$ form one side of a bipartite graph; vectors in $B$ form the other side. Querying whether vector $u \in A$ is orthogonal to vector $v \in B$ corresponds to checking if there is no coordinate $k$ where both have 1, which translates to a path obstruction.
</details>

---

### Exercise 11: 3SUM Subquadratic Algorithms in Bounded Word RAM (Gronlund-Pettie)
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze Grønlund & Pettie (FOCS 2014) $O(n^2 (\log \log n / \log n)^{1/2})$ algorithm for 3SUM.
- **Audit Criteria**: Sorting small blocks and 4-point decision trees analyzed.
- **Statement**:
  For twenty years, 3SUM was believed to require $\Omega(n^2)$ time. In 2014, Grønlund and Pettie broke the $n^2$ barrier in the Word RAM model, achieving $O(n^2 (\log \log n / \log n)^{1/2})$ time, and Freund (2017) improved it to $O(n^2 \frac{\log \log n}{\log n})$.
  1. **(a)** Explain the block partition strategy: partition sorted array $A$ into $n/g$ blocks of size $g$.
  2. **(b)** Show how to pre-sort differences between elements of different blocks using Fredman's decision tree theorem, performing only $O(n^2 / g)$ comparisons.
  3. **(c)** Balance the decision tree depth against Word RAM table lookups to derive the subquadratic runtime $o(n^2)$.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Fredman (1976) proved that the sorting permutation of $X + Y$ for sets of size $g$ can be determined in only $O(g^2)$ comparisons because the number of possible orderings of $X + Y$ is at most $2^{O(g^2)}$, far smaller than $(g^2)!$.
</details>

---

### Exercise 12: SETH to Fréchet Distance Hardness (Bringmann 2014)
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that computing the continuous Fréchet distance between two polygonal curves in 2D requires $n^{2 - o(1)}$ time under SETH.
- **Audit Criteria**: Traversing labyrinth gadgets and leash constraints audited.
- **Statement**:
  Karl Bringmann (FOCS 2014) proved that the continuous Fréchet distance between two polygonal curves of $n$ vertices in $\mathbb{R}^2$ requires $n^{2 - o(1)}$ time under SETH.
  1. **(a)** Define the continuous Fréchet distance $\delta_F(P, Q) = \inf_{\alpha, \beta} \max_{t \in [0, 1]} \|P(\alpha(t)) - Q(\beta(t))\|_2$ where $\alpha, \beta$ are continuous reparametrizations of $[0, 1]$.
  2. **(b)** Describe Bringmann's labyrinth gadget: curves $P$ and $Q$ navigate a series of parallel corridors where the "leash" length $\le 1$ can only be maintained if the chosen path avoids obstacles corresponding to non-orthogonal vector pairs.
  3. **(c)** Prove that determining whether $\delta_F(P, Q) \le 1$ in $O(n^{2 - \epsilon})$ time implies an $O(N^{2 - \epsilon})$ algorithm for Orthogonal Vectors, refuting SETH.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
The two curves must traverse the labyrinth simultaneously. If two vector gadgets correspond to an orthogonal pair, a "shortcut" opens that allows the leash to stay under length 1; otherwise, one curve is trapped, forcing the leash to stretch beyond 1.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: The Non-Equivalence of SETH, 3SUM, and APSP
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate whether any of the three core hypotheses (SETH, 3SUM, APSP) implies another or if they are structurally orthogonal.
- **Audit Criteria**: Barrier theorems and conditional lower bound landscapes analyzed.
- **Statement**:
  The fine-grained complexity web is structured around three "pillars": SETH ($2^n$), 3SUM ($n^2$), and APSP ($n^3$).
  1. **(a)** Formulate why these three hypotheses appear mutually independent: discuss why no reduction is known from 3SUM to SETH, from SETH to 3SUM, or between APSP and either of the other two.
  2. **(b)** Review Carmosino et al.'s (ICALP 2016) barrier: explain why standard deterministic reductions between these problems are unlikely due to nondeterministic complexity class separations.
  3. **(c)** Detail the "Fine-Grained Web": list problems whose hardness is known to depend specifically on SETH (e.g., Edit Distance, LCS, Fréchet), on 3SUM (e.g., Collinear Points, GeomBase), and on APSP (e.g., Radius, Betweenness Centrality, Negative Triangle).

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
3SUM operates on additive arithmetic in $\mathbb{Z}$; SETH operates on boolean logic and clause satisfaction; APSP operates on the $(\min, +)$ tropical semiring on graph metrics. These different mathematical structures provide distinct barriers.
</details>

---

### Exercise 14: Subcubic APSP via Williams' Circuit Complexity Speedup
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze Ryan Williams' (STOC 2014) deterministic $O(n^3 / 2^{\Omega(\sqrt{\log n})})$ algorithm for APSP.
- **Audit Criteria**: Reduction to polynomial evaluation on low-depth circuit gates audited.
- **Statement**:
  For decades, the fastest known algorithms for APSP ran in $O(n^3 / \log^2 n)$ time. In 2014, Ryan Williams proved that APSP can be solved in $O(n^3 / 2^{c \sqrt{\log n}})$ time, breaking through every $\text{polylog}(n)$ barrier.
  1. **(a)** Formulate Williams' reduction from $(\min, +)$ matrix multiplication to evaluating boolean circuits: show that computing $(A \star B)_{ij} = \min_k (A_{ik} + B_{kj})$ can be formulated as determining the least significant bit that differs in a comparison circuit.
  2. **(b)** Show how the comparison circuit is converted into an algebraic polynomial over $\mathbb{F}_2$ using the Razborov-Smolensky low-degree polynomial approximations.
  3. **(c)** Explain how the polynomial is evaluated on all $n^2$ pairs simultaneously in subcubic time using fast rectangular matrix multiplication, deriving the speedup factor $2^{\Omega(\sqrt{\log n})}$.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Williams showed that designing faster algorithms for a problem is equivalent to proving circuit lower bounds for the problem's verifier circuit. A fast algorithm for computing polynomials over $\mathbb{F}_2$ yields faster $(\min, +)$ matrix products.
</details>

---

### Exercise 15: Quantum Fine-Grained Complexity: Quantum OV & Quantum 3SUM
- **Difficulty**: `Level 5`
- **Problem Focus**: Examine quantum lower bounds: can Grover search solve OV in $O(n)$ or 3SUM in $O(n^{1.5})$?
- **Audit Criteria**: Ambainis polynomial method and quantum query adversary bounds analyzed.
- **Statement**:
  In quantum fine-grained complexity, classical hardness barriers are reassessed in the bounded-error quantum polynomial-time (BQP) query model.
  1. **(a)** Using Grover search, show that Orthogonal Vectors on $N$ vectors can be solved in $O(N \sqrt{d})$ quantum time, reducing the exponent from $2$ to $1$.
  2. **(b)** For 3SUM on $n$ numbers, show how combining Grover search with classical hash tables solves 3SUM in $O(n^{1.5})$ quantum queries.
  3. **(c)** State the Quantum 3SUM Conjecture: prove using Ambainis's quantum adversary method or polynomial method that any quantum algorithm for 3SUM requires $\Omega(n)$ quantum queries, and explain why $\Omega(n^{1.5})$ is widely conjectured to be the true quantum lower bound.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
For OV, Grover search over the $N$ candidate vectors in $B$ for a vector orthogonal to a fixed $u \in A$ takes $O(\sqrt{N} \cdot d)$ time. Repeating over all $u \in A$ (or nested Grover) solves OV in $O(N \sqrt{d})$ time. For 3SUM, store all $S[i]$ in a classical hash table, then use Grover search over all $\binom{n}{2}$ pairs to find if $-(S[j] + S[k])$ is in the table in $O(\sqrt{n^2}) = O(n)$ or $O(n^{1.5})$ depending on query model.
</details>

---
