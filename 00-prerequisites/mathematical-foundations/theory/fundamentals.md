# Mathematical Foundations & Proof Techniques (`theory/fundamentals.md`)

**Module**: `00.1` — Stage 00: Prerequisites and Foundations  
**Reference Code**: [`python/math_and_recurrences.py`](../python/math_and_recurrences.py)  
**Exercise Set**: [`exercises/problems.md`](../exercises/problems.md) | [`exercises/solutions.md`](../exercises/solutions.md)

---

## 1. Motivation: Why Formal Proofs and Asymptotic Rigor Matter

In experimental programming, testing an implementation on twenty random inputs often feels convincing. In algorithm design, empirical testing without formal proof is fundamentally insufficient:

1. **Adversarial Worst Cases**: A greedy heuristic for Maximum Independent Set or 0/1 Knapsack may succeed on 95% of small uniform inputs while failing catastrophically on structured instances.
2. **Asymptotic Phase Transitions**: An $O(n^2)$ algorithm with a tiny constant factor beats an $O(n \log n)$ algorithm for $n = 20$, yet becomes unusable at $n = 10^7$.
3. **Subtle Boundary Conditions**: Off-by-one errors in binary search or missing hypotheses in recurrence theorems (such as the regularity condition in Case 3 of the Master Theorem) lead to infinite loops or false complexity claims.

This chapter establishes the mathematical vocabulary and proof techniques used in every subsequent chapter of `theory-of-algorithms`.

---

## 2. Propositional & Predicate Logic

### 2.1 Logical Connectives and Implication

Let $P$ and $Q$ be propositions (statements that are unambiguously either $\text{True}$ or $\text{False}$).
- **Conjunction**: $P \land Q$ ("$P$ and $Q$").
- **Disjunction**: $P \lor Q$ ("$P$ or $Q$", inclusive).
- **Negation**: $\neg P$ ("not $P$").
- **Implication**: $P \implies Q$ ("if $P$, then $Q$"), logically equivalent to $\neg P \lor Q$.
  - Here $P$ is a **sufficient condition** for $Q$, and $Q$ is a **necessary condition** for $P$.
  - **Converse**: $Q \implies P$ (not equivalent to $P \implies Q$).
  - **Inverse**: $\neg P \implies \neg Q$ (equivalent to the converse).
  - **Contrapositive**: $\neg Q \implies \neg P$ (**logically equivalent** to $P \implies Q$).
- **Biconditional Equivalence**: $P \iff Q$ ("$P$ if and only if $Q$"), defined as $(P \implies Q) \land (Q \implies P)$.

> [!WARNING]
> **Confusing an Implication with Its Converse**: In NP-completeness reductions (`01.07`), proving $x \in A \iff f(x) \in B$ requires proving **both** directions: $x \in A \implies f(x) \in B$ (completeness) and $f(x) \in B \implies x \in A$ (soundness, often proved via its contrapositive $x \notin A \implies f(x) \notin B$). Proving only one direction invalidates the entire reduction.

### 2.2 Quantifiers and Negation Rules (De Morgan for Quantifiers)

Given a domain of discourse $\mathcal{U}$ and a predicate $P(x)$:
- **Universal quantifier**: $\forall x \in \mathcal{U}, P(x)$ asserts that $P(x)$ holds for every element of $\mathcal{U}$.
- **Existential quantifier**: $\exists x \in \mathcal{U}, P(x)$ asserts that $P(x)$ holds for at least one element of $\mathcal{U}$.

Negating a quantified statement flips every quantifier and negates the inner predicate:

$$
\neg \bigl(\forall x \in \mathcal{U}, \, \exists y \in \mathcal{U} : P(x, y)\bigr) \iff \exists x \in \mathcal{U}, \, \forall y \in \mathcal{U} : \neg P(x, y)
$$

This rule is essential when proving that a function is **not** $O(g(n))$:
- Definition of $f(n) \in O(g(n))$: $\exists c > 0, \exists n_0 \in \mathbb{N}, \forall n \ge n_0 : f(n) \le c \cdot g(n)$.
- Negation $f(n) \notin O(g(n))$: $\forall c > 0, \forall n_0 \in \mathbb{N}, \exists n \ge n_0 : f(n) > c \cdot g(n)$.

---

## 3. Core Proof Techniques

### 3.1 Direct Proof, Contraposition, and Contradiction

1. **Direct Proof of $P \implies Q$**: Assume $P$ holds, and deduce $Q$ through a chain of valid logical implications $P \implies R_1 \implies \dots \implies Q$.
2. **Proof by Contraposition of $P \implies Q$**: Assume $\neg Q$ holds, and deduce $\neg P$. Since $(\neg Q \implies \neg P) \iff (P \implies Q)$, this establishes the theorem.
   - *Example (Pigeonhole Principle Form)*: Prove that if $n$ items are distributed into $m$ buckets and $n > km$, then at least one bucket contains at least $k+1$ items.
   - *Contrapositive*: Suppose every bucket contains at most $k$ items. Then the total number of items is $\sum_{i=1}^m b_i \le m \cdot k = km$, contradicting $n > km$.
3. **Proof by Contradiction (Reductio ad Absurdum)**: To prove a proposition $S$, assume $\neg S$ and derive a logical contradiction $C \land \neg C$. For an implication $P \implies Q$, its negation is $\neg(P \implies Q) \iff P \land \neg Q$: we assume **both** the hypothesis $P$ and the negated conclusion $\neg Q$, and derive a contradiction.

### 3.2 Mathematical Induction: Weak, Strong, and Structural

#### Weak Induction
To prove $\forall n \ge n_0, P(n)$:
1. **Base Case**: Prove $P(n_0)$.
2. **Inductive Step**: Fix an arbitrary $k \ge n_0$, assume the **Inductive Hypothesis (IH)** $P(k)$, and prove $P(k+1)$.

#### Strong (Complete) Induction
When proving $P(k+1)$ requires appealing to $P(j)$ for strictly smaller indices $j \in \{n_0, \dots, k\}$ (as in divide-and-conquer recurrences where a problem of size $n$ splits into subproblems of size $\lfloor n/2 \rfloor$ and $\lceil n/2 \rceil$):
1. **Base Case(s)**: Verify $P(n_0)$ (and any additional initial values needed so the inductive step's indices stay $\ge n_0$).
2. **Inductive Step**: Fix $k \ge n_0$, assume $\forall j \in \{n_0, \dots, k\}, P(j)$, and prove $P(k+1)$.

#### Structural Induction
Defined over recursively constructed discrete structures (such as rooted binary trees $\mathcal{T}$):
1. **Base Case**: Prove $P(\text{EmptyTree})$ or $P(\text{SingleLeaf})$.
2. **Inductive Step**: Assume $P(L)$ and $P(R)$ hold for two subtrees $L, R$, and prove $P(\text{Node}(v, L, R))$ for the tree formed by joining $L$ and $R$ under a root $v$.

**Theorem 3.1 (Full Binary Tree Leaf-Internal Node Identity)**. *In any non-empty full binary tree $T$ (where every node has either $0$ or $2$ children), the number of leaves $\ell(T)$ and the number of internal nodes $i(T)$ satisfy $\ell(T) = i(T) + 1$.*

*Proof by Structural Induction*:
- **Base Case**: $T$ consists of a single root node with $0$ children. Then $\ell(T) = 1$ and $i(T) = 0$, so $\ell(T) = 0 + 1 = i(T) + 1$.
- **Inductive Step**: Suppose $T = \text{Node}(r, L, R)$ where $L$ and $R$ are non-empty full binary trees. By the structural inductive hypothesis, $\ell(L) = i(L) + 1$ and $\ell(R) = i(R) + 1$. Since the leaves of $T$ are the disjoint union of the leaves of $L$ and $R$, and the internal nodes of $T$ are the internal nodes of $L$, the internal nodes of $R$, plus the root $r$:
  $$
  \ell(T) = \ell(L) + \ell(R) = (i(L) + 1) + (i(R) + 1) = (i(L) + i(R) + 1) + 1 = i(T) + 1. \quad \blacksquare
  $$

---

## 4. Algorithmic Proof Frameworks

### 4.1 Loop Invariants (Iterative Correctness)

To prove that a `while` or `for` loop computes a desired specification, we formulate a predicate $\mathcal{I}$ called a **Loop Invariant** and establish three properties (analogous to mathematical induction):

1. **Initialization**: $\mathcal{I}$ is true immediately before the first iteration of the loop.
2. **Maintenance**: If $\mathcal{I}$ is true before an iteration and the loop guard condition $G$ holds, then $\mathcal{I}$ remains true at the end of that iteration.
3. **Termination**: First prove that the loop terminates in finitely many steps (using a strictly decreasing non-negative integer **variant / potential function**). Then show that when the loop terminates (so $\neg G$ holds), the conjunction $\mathcal{I} \land \neg G$ implies the postcondition (correctness of the output).

### 4.2 Exchange Arguments (Greedy Optimality Preview)

Used extensively in `00.3` (Minimum Spanning Trees) and `01.02` (Greedy Algorithms):
1. Let $G = (g_1, g_2, \dots, g_k)$ be the solution constructed by the greedy algorithm, and let $O = (o_1, o_2, \dots, o_m)$ be a hypothetical optimal solution that agrees with $G$ on as many initial choices as possible (up to index $r-1$).
2. Show that at the first point of disagreement $r$, we can swap $o_r$ out of $O$ and insert $g_r$ to obtain a modified solution $O'$ that remains **feasible** and has objective value **at least as good** as $O$.
3. Since $O'$ is also optimal and agrees with $G$ on one more step ($r$ steps instead of $r-1$), induction proves that $G$ achieves the optimal value.

### 4.3 Amortized Analysis: Aggregate, Accounting, and Potential Methods

Worst-case per-operation analysis can be overly pessimistic when expensive operations occur only after many cheap operations have built up "structural credit." Given a sequence of $m$ operations on a data structure starting from an initial state $D_0$, let $c_i$ be the actual cost of the $i$-th operation and $D_i$ be the state after operation $i$.

**Definition 4.1 (Potential Method — Sleator & Tarjan, 1985)**. Choose a **potential function** $\Phi : \{D_i\} \to \mathbb{R}$ mapping each data-structure state to a real number such that:
$$
\Phi(D_0) = 0 \quad \text{and} \quad \Phi(D_i) \ge 0 \quad \forall i \ge 1.
$$
Define the **amortized cost** $\hat{c}_i$ of the $i$-th operation as:
$$
\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1}).
$$
Summing over $m$ operations yields a telescoping series:
$$
\sum_{i=1}^m \hat{c}_i = \sum_{i=1}^m c_i + \Phi(D_m) - \Phi(D_0) \implies \sum_{i=1}^m c_i = \sum_{i=1}^m \hat{c}_i - \Phi(D_m) \le \sum_{i=1}^m \hat{c}_i.
$$
Thus, if $\hat{c}_i \le B$ for every operation, the total actual cost of any $m$ operations is at most $mB$, proving an $O(B)$ amortized cost per operation.

#### Worked Example: Binary Counter Increment
Consider a $k$-bit binary counter initialized to $0$. Incrementing the counter flips trailing $1$s to $0$ and the lowest $0$ to $1$. If the counter has $t_i$ trailing $1$s before the $i$-th increment, the actual bit-flip cost is $c_i = t_i + 1$.
- Define $\Phi(D_i)$ to be the total number of $1$-bits in the counter after operation $i$. Clearly $\Phi(D_0) = 0$ and $\Phi(D_i) \ge 0$.
- The $i$-th increment turns $t_i$ ones into zeros and at most one zero into a one, so $\Phi(D_i) - \Phi(D_{i-1}) \le 1 - t_i$.
- Therefore, $\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1}) \le (t_i + 1) + (1 - t_i) = 2 = O(1)$.
- Consequently, $m$ increments starting from $0$ cost at most $2m$ total bit flips, even though a single worst-case increment costs $\Theta(k)$.

<details>
<summary><strong>Self-Assessment Checkpoint 4.1: Potential Function Validity</strong></summary>

**Question**: Suppose a student defines a potential function $\Phi(D_i) = -n_i$ (where $n_i$ is the number of elements in a data structure) and shows that $\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1}) \le 1$ for all operations. Does this prove that $\sum_{i=1}^m c_i = O(m)$?

**Answer**: **No!** Because $\Phi(D_m) - \Phi(D_0) = -n_m < 0$, the identity $\sum_{i=1}^m c_i = \sum_{i=1}^m \hat{c}_i - (\Phi(D_m) - \Phi(D_0))$ becomes $\sum_{i=1}^m c_i \le m + n_m$, which does not bound the actual cost by $\sum \hat{c}_i$ unless $\Phi(D_m) \ge \Phi(D_0)$ is guaranteed. Non-negativity $\Phi(D_i) \ge \Phi(D_0)$ is essential!
</details>

---

## 5. Asymptotic Notation ($O, \Omega, \Theta, o, \omega$)

Let $f, g : \mathbb{N} \to \mathbb{R}_{\ge 0}$ be complexity functions.

| Notation | Intuitive Meaning | Formal Quantifier Definition | Limit Criterion (when $\lim_{n\to\infty} \frac{f(n)}{g(n)} = L$ exists) |
| :---: | :--- | :--- | :---: |
| $f(n) \in O(g(n))$ | Asymptotic upper bound ($f \preceq g$) | $\exists c > 0, \exists n_0 \in \mathbb{N}, \forall n \ge n_0 : 0 \le f(n) \le c \cdot g(n)$ | $0 \le L < \infty$ |
| $f(n) \in \Omega(g(n))$ | Asymptotic lower bound ($f \succeq g$) | $\exists c > 0, \exists n_0 \in \mathbb{N}, \forall n \ge n_0 : 0 \le c \cdot g(n) \le f(n)$ | $0 < L \le \infty$ |
| $f(n) \in \Theta(g(n))$ | Asymptotically tight bound ($f \asymp g$) | $f(n) \in O(g(n))$ and $f(n) \in \Omega(g(n))$ | $0 < L < \infty$ |
| $f(n) \in o(g(n))$ | Strictly smaller growth ($f \prec g$) | $\forall c > 0, \exists n_0 \in \mathbb{N}, \forall n \ge n_0 : 0 \le f(n) < c \cdot g(n)$ | $L = 0$ |
| $f(n) \in \omega(g(n))$ | Strictly larger growth ($f \succ g$) | $\forall c > 0, \exists n_0 \in \mathbb{N}, \forall n \ge n_0 : 0 \le c \cdot g(n) < f(n)$ | $L = \infty$ |

### 5.1 Key Asymptotic Hierarchy and Identities

For any constants $\varepsilon > 0$, $k > 0$, and $b > 1$:
$$
1 \prec \log \log n \prec \log n \prec \log^k n \prec n^\varepsilon \prec n \prec n \log n \prec n^2 \prec b^n \prec n! \prec n^n.
$$

- **Stirling's Approximation**: $n! = \sqrt{2\pi n}\left(\frac{n}{e}\right)^n \left(1 + \Theta\left(\frac{1}{n}\right)\right)$, which implies:
  $$
  \log_2(n!) = n \log_2 n - n \log_2 e + \frac{1}{2}\log_2(2\pi n) + O\left(\frac{1}{n}\right) = \Theta(n \log n).
  $$
- **Harmonic Numbers**: $H_n = \sum_{k=1}^n \frac{1}{k} = \ln n + \gamma + \Theta\left(\frac{1}{n}\right) = \Theta(\log n)$, where $\gamma \approx 0.57721566$ is the Euler-Mascheroni constant.

> [!CAUTION]
> **Three Classic Asymptotic Fallacies**:
> 1. **Exponentiation does NOT preserve $\Theta$**: $2n = \Theta(n)$, yet $2^{2n} = 4^n = \omega(2^n)$, so $2^{2n} \notin O(2^n)$.
> 2. **Asymptotic Comparability Is Not Total**: Two functions need not satisfy either $f = O(g)$ or $f = \Omega(g)$. For instance, $f(n) = n^{1 + \sin(n\pi/2)}$ oscillates between $1$ and $n^2$, so it is incomparable with $g(n) = n$.
> 3. **Summing $n$ terms of $O(i)$ is not $O(n)$**: The $O$-constant must be uniform across all terms before summing: $\sum_{i=1}^n \Theta(i) = \Theta(n^2)$.

---

## 6. Recurrence Relations

### 6.1 The Substitution Method (and Inductive Strengthening)

In the substitution method, we guess the asymptotic form of $T(n)$ and prove the bound by strong induction on $n$, solving for the explicit constant $c > 0$.

#### Why Naive Substitution Fails Without Subtracting a Lower-Order Term
Suppose $T(n) = 2T(\lfloor n/2 \rfloor) + n$. We rightly guess $T(n) = O(n)$. Wait—actually $T(n) = \Theta(n \log n)$, not $O(n)$! What if the recurrence is:
$$
T(n) = 2T(\lfloor n/2 \rfloor) + 1 \quad (T(1) = 1).
$$
Here the true solution is $T(n) = O(n)$. Suppose we try to prove $T(n) \le c n$ by strong induction:
$$
T(n) \le 2(c \lfloor n/2 \rfloor) + 1 \le cn + 1.
$$
Since $cn + 1 > cn$, the inductive step **fails**! The fix is **inductive strengthening**: subtract a lower-order term and prove $T(n) \le cn - d$ for constants $c, d > 0$:
$$
T(n) \le 2\bigl(c\lfloor n/2 \rfloor - d\bigr) + 1 \le cn - 2d + 1 \le cn - d \quad \text{whenever } d \ge 1.
$$
Choosing $d = 1$ and $c = 2$ satisfies the base case $T(1) = 1 \le 2(1) - 1 = 1$.

### 6.2 Recursion Tree Method

A recursion tree visualizes the work done at each depth level $j$ of the recursion:
- At depth $j$, there are $a^j$ nodes, each of problem size $n / b^j$.
- Each node at depth $j$ performs $f(n / b^j)$ non-recursive work, so level $j$ contributes $a^j f(n / b^j)$.
- The tree reaches base cases of size $\Theta(1)$ at depth $L = \log_b n$, where there are $a^{\log_b n} = n^{\log_b a}$ leaves.
- Summing across all levels gives:
  $$
  T(n) = \Theta\bigl(n^{\log_b a}\bigr) + \sum_{j=0}^{\log_b n - 1} a^j f\left(\frac{n}{b^j}\right).
  $$

### 6.3 The Master Theorem (Theorem & Proof)

**Theorem 6.1 (Master Theorem — Bentley, Haken & Saxe, 1980; CLRS)**. *Let $a \ge 1$ and $b > 1$ be constants, let $f(n)$ be an asymptotically non-negative function, and let $T(n)$ be defined on the non-negative integers by the recurrence*
$$
T(n) = a T(n/b) + f(n).
$$
*Define the **critical exponent** $c_{\text{crit}} = \log_b a$ (so $n^{c_{\text{crit}}} = n^{\log_b a}$ measures the leaf proliferation rate). Then $T(n)$ has the following asymptotic bounds:*

1. **Case 1 (Leaf-Dominated / Polynomially Smaller $f(n)$)**: If $f(n) = O\bigl(n^{\log_b a - \varepsilon}\bigr)$ for some constant $\varepsilon > 0$, then:
   $$
   T(n) = \Theta\bigl(n^{\log_b a}\bigr).
   $$
2. **Case 2 (Balanced Across Levels)**: If $f(n) = \Theta\bigl(n^{\log_b a} \log^k n\bigr)$ for some constant $k \ge 0$, then:
   $$
   T(n) = \Theta\bigl(n^{\log_b a} \log^{k+1} n\bigr).
   $$
   *(Most commonly $k = 0$: if $f(n) = \Theta(n^{\log_b a})$, then $T(n) = \Theta(n^{\log_b a} \log n)$.)*
3. **Case 3 (Root-Dominated / Polynomially Larger $f(n)$)**: If $f(n) = \Omega\bigl(n^{\log_b a + \varepsilon}\bigr)$ for some constant $\varepsilon > 0$, **and** $f(n)$ satisfies the **regularity condition** $\exists \delta < 1, \exists n_0 : a f(n/b) \le \delta f(n)$ for all $n \ge n_0$, then:
   $$
   T(n) = \Theta(f(n)).
   $$

*Proof (Over Exact Powers $n = b^L$)*:
Unrolling the recurrence $L = \log_b n$ times yields:
$$
T(n) = \Theta\bigl(n^{\log_b a}\bigr) + \sum_{j=0}^{L-1} a^j f\left(\frac{n}{b^j}\right).
$$
Let $S(n) = \sum_{j=0}^{L-1} a^j f(n/b^j)$.
- **In Case 1**, $f(n/b^j) \le c (n/b^j)^{\log_b a - \varepsilon}$, so:
  $$
  S(n) \le c \sum_{j=0}^{L-1} a^j \left(\frac{n}{b^j}\right)^{\log_b a} \left(\frac{b^j}{n}\right)^\varepsilon = c n^{\log_b a} n^{-\varepsilon} \sum_{j=0}^{L-1} (b^\varepsilon)^j = c n^{\log_b a - \varepsilon} \frac{(b^\varepsilon)^{\log_b n} - 1}{b^\varepsilon - 1} = O\bigl(n^{\log_b a}\bigr).
  $$
  Combining with the $\Theta(n^{\log_b a})$ leaf work yields $T(n) = \Theta(n^{\log_b a})$.
- **In Case 2** with $k=0$, $f(n/b^j) = \Theta\bigl((n/b^j)^{\log_b a}\bigr) = \Theta(n^{\log_b a} / a^j)$. Each of the $L = \log_b n$ levels contributes $\Theta(n^{\log_b a})$, so $S(n) = \Theta(n^{\log_b a} \log n)$. For general $k \ge 0$, $\sum_{j=0}^{L-1} (L-j)^k = \Theta(L^{k+1}) = \Theta(\log^{k+1} n)$, giving $T(n) = \Theta(n^{\log_b a} \log^{k+1} n)$.
- **In Case 3**, iterating the regularity condition $a f(n/b) \le \delta f(n)$ $j$ times gives $a^j f(n/b^j) \le \delta^j f(n)$. Thus:
  $$
  f(n) \le S(n) \le f(n) \sum_{j=0}^{L-1} \delta^j < \frac{1}{1-\delta} f(n) = O(f(n)).
  $$
  Since $f(n) = \Omega(n^{\log_b a + \varepsilon})$, the root term dominates the leaves, so $T(n) = \Theta(f(n))$. $\blacksquare$

### 6.4 When the Master Theorem Does Not Apply & Akra-Bazzi

The Master Theorem fails in three situations:
1. **Non-constant $a$ or $b$**, or $b \le 1$.
2. **Logarithmic Gaps between Cases**: e.g., $T(n) = 2T(n/2) + \frac{n}{\log n}$. Here $f(n) = n / \log n$ is smaller than $n^{\log_2 2} = n$, but only by a logarithmic factor $\frac{1}{\log n}$ rather than a polynomial factor $n^{-\varepsilon}$. Summing the recursion tree gives $\sum_{j=0}^{\log_2 n - 1} \frac{n}{\log_2 n - j} = n H_{\log_2 n} = \Theta(n \log \log n)$.
3. **Unequal Subproblem Sizes**: e.g., $T(n) = T(n/3) + T(2n/3) + \Theta(n)$.

**Theorem 6.2 (Akra-Bazzi Theorem — Akra & Bazzi, 1998)**. *Given $T(x) = g(x) + \sum_{i=1}^k a_i T(b_i x + h_i(x))$ where $a_i > 0$, $b_i \in (0, 1)$, $|h_i(x)| = O(x / \log^2 x)$, and $g(x)$ satisfies the polynomial-growth condition (there exist constants $c_1, c_2 > 0$ such that $c_1 g(x) \le g(u) \le c_2 g(x)$ whenever $x/2 \le u \le 2x$, ruling out exponential terms such as $g(x)=2^x$), let $p \in \mathbb{R}$ be the unique real solution to*
$$
\sum_{i=1}^k a_i b_i^p = 1.
$$
*Then:*
$$
T(x) = \Theta\left(x^p \left(1 + \int_1^x \frac{g(u)}{u^{p+1}} \, du\right)\right).
$$
For $T(n) = T(n/3) + T(2n/3) + n$, solving $(1/3)^p + (2/3)^p = 1$ gives $p = 1$, and $T(n) = \Theta\bigl(n (1 + \int_1^n \frac{u}{u^2}\,du)\bigr) = \Theta(n \log n)$.

<details>
<summary><strong>Self-Assessment Checkpoint 6.1: Classifying Recurrences</strong></summary>

**Question**: Classify and solve the following three recurrences:
1. $T_1(n) = 4T_1(n/2) + n^2 \log n$
2. $T_2(n) = 3T_2(n/4) + n \log n$
3. $T_3(n) = 2T_3(n/2) + n (2 - \cos n)$

**Answer**:
1. $a=4, b=2 \implies n^{\log_b a} = n^2$. Since $f(n) = n^2 \log^1 n$, this is **Case 2 with $k=1$**: $T_1(n) = \Theta(n^2 \log^2 n)$.
2. $a=3, b=4 \implies n^{\log_4 3} \approx n^{0.792}$. Since $f(n) = n \log n = \Omega(n^{\log_4 3 + 0.2})$ and $3(n/4)\log(n/4) \le \frac{3}{4} n \log n$ satisfies regularity with $\delta = 3/4 < 1$, this is **Case 3**: $T_2(n) = \Theta(n \log n)$.
3. $a=2, b=2 \implies n^{\log_2 2} = n$. Since $n \le f(n) = n(2-\cos n) \le 3n$, we have $f(n) = \Theta(n) = \Theta(n^{\log_2 2} \log^0 n)$, which satisfies **Case 2 directly** (Case 2 requires no regularity condition; regularity applies only to Case 3), yielding $T_3(n) = \Theta(n \log n)$. *(By contrast, $T(n) = 2T(n/2) + n^2(2 - \cos n)$ would test Case 3 regularity because $n^2(2-\cos n) = \Omega(n^{1+\varepsilon})$.)*
</details>

---

## 7. Discrete Probability for Algorithms

Randomized algorithms (`01.09`), hashing (`00.2`), and streaming (`02.08`) rely on discrete probability over finite or countable sample spaces $(\Omega, \Pr)$.

### 7.1 Indicator Random Variables and Linearity of Expectation

Given an event $A \subseteq \Omega$, its **indicator random variable** $\mathbb{I}\{A\} : \Omega \to \{0, 1\}$ is defined by:
$$
\mathbb{I}\{A\}(\omega) = \begin{cases} 1 & \text{if } \omega \in A, \\ 0 & \text{if } \omega \notin A. \end{cases}
$$

**Lemma 7.1 (Fundamental Bridge)**. $\mathbb{E}[\mathbb{I}\{A\}] = 1 \cdot \Pr[A] + 0 \cdot \Pr[\neg A] = \Pr[A]$.

**Theorem 7.2 (Linearity of Expectation)**. *For any finite collection of random variables $X_1, \dots, X_n$ defined on $\Omega$ and constants $c_1, \dots, c_n \in \mathbb{R}$, **regardless of whether the $X_i$ are independent**:*
$$
\mathbb{E}\left[\sum_{i=1}^n c_i X_i\right] = \sum_{i=1}^n c_i \mathbb{E}[X_i].
$$

#### Worked Example: Expected Number of Inversions in a Random Permutation
Let $\pi$ be a uniformly random permutation of $\{1, \dots, n\}$. A pair of indices $1 \le i < j \le n$ forms an **inversion** if $\pi(i) > \pi(j)$. Let $X_{i,j} = \mathbb{I}\{\pi(i) > \pi(j)\}$.
- Although $X_{1,2}$ and $X_{2,3}$ are **not** independent, for any fixed pair $(i, j)$ both relative orders $\pi(i) < \pi(j)$ and $\pi(i) > \pi(j)$ are equally likely, so $\mathbb{E}[X_{i,j}] = \Pr[\pi(i) > \pi(j)] = \frac{1}{2}$.
- By Linearity of Expectation over all $\binom{n}{2}$ pairs:
  $$
  \mathbb{E}[X] = \sum_{1 \le i < j \le n} \mathbb{E}[X_{i,j}] = \binom{n}{2} \cdot \frac{1}{2} = \frac{n(n-1)}{4}.
  $$

### 7.2 Concentration Inequalities: Markov, Chebyshev, and Chernoff-Hoeffding

Knowing the expectation $\mu = \mathbb{E}[X]$ is Step 1; proving that $X$ stays close to $\mu$ with high probability ($1 - 1/\text{poly}(n)$) is Step 2.

| Inequality | Assumptions on $X$ | Tail Bound | Typical Algorithmic Use |
| :--- | :--- | :--- | :--- |
| **Markov's Inequality** | $X \ge 0$ (non-negative) | $\Pr[X \ge t] \le \frac{\mathbb{E}[X]}{t}$ for $t > 0$ | Converting expected running time (Las Vegas) into high-probability bounds via restarts; 1st moment method. |
| **Chebyshev's Inequality** | Finite mean $\mu$ and variance $\sigma^2 = \text{Var}(X)$, $t > 0$ | $\Pr\bigl[\lvert X - \mu \rvert \ge t\bigr] \le \frac{\text{Var}(X)}{t^2}$ | 2nd moment method; pairwise-independent hashing and $F_2$ frequency sketches (`02.08`). |
| **Multiplicative Chernoff Bound** | $X = \sum_{i=1}^n X_i$ with **independent** $X_i \in [0, 1]$, $\mu = \mathbb{E}[X]$ | $\Pr[X \ge (1+\delta)\mu] \le \left(\frac{e^\delta}{(1+\delta)^{1+\delta}}\right)^\mu \le e^{-\frac{\delta^2 \mu}{2+\delta}}$ for $\delta > 0$<br>$\Pr[X \le (1-\delta)\mu] \le e^{-\frac{\delta^2 \mu}{2}}$ for $\delta \in (0, 1)$ | Amplifying Monte Carlo success probability to $1 - n^{-c}$ in $O(\log n)$ trials; randomized rounding (`01.08`, `01.09`). |
| **Hoeffding's Inequality** | Independent $X_i \in [a_i, b_i]$, $X = \sum_{i=1}^n X_i$, $t > 0$ | $\Pr\bigl[\lvert X - \mu \rvert \ge t\bigr] \le 2\exp\left(-\frac{2t^2}{\sum_{i=1}^n (b_i - a_i)^2}\right)$ | Sub-Gaussian concentration of bounded martingale/sum deviations. |

---

## 8. Linear Algebra Foundations for Advanced Algorithms

Modern algorithm design—including Spectral Graph Theory (`03.04`), Semidefinite Programming (`02.03`), and Interior-Point Flows (`02.05`)—relies heavily on the geometry of symmetric matrices.

### 8.1 Inner Products, $\ell_p$ Norms, and Cauchy-Schwarz

For $x, y \in \mathbb{R}^n$:
- **Standard Inner Product**: $\langle x, y \rangle = x^\top y = \sum_{i=1}^n x_i y_i$.
- **$\ell_p$ Norm** ($p \ge 1$): $\|x\|_p = \left(\sum_{i=1}^n |x_i|^p\right)^{1/p}$, with $\|x\|_\infty = \max_i |x_i|$.
- **Cauchy-Schwarz Inequality**: $|\langle x, y \rangle| \le \|x\|_2 \|y\|_2$.
- **Norm Equivalence**: $\|x\|_\infty \le \|x\|_2 \le \|x\|_1 \le \sqrt{n}\|x\|_2 \le n\|x\|_\infty$.

### 8.2 Symmetric Matrices, Spectral Theorem, and Positive Semidefiniteness

**Theorem 8.1 (Real Spectral Theorem)**. *Every real symmetric matrix $A \in \mathbb{R}^{n \times n}$ ($A = A^\top$) has $n$ real eigenvalues $\lambda_1 \le \lambda_2 \le \dots \le \lambda_n$ and an orthonormal basis of eigenvectors $v_1, \dots, v_n \in \mathbb{R}^n$ such that:*
$$
A = Q \Lambda Q^\top = \sum_{i=1}^n \lambda_i v_i v_i^\top, \quad \text{where } Q^\top Q = I_n \text{ and } \Lambda = \text{diag}(\lambda_1, \dots, \lambda_n).
$$

**Definition 8.2 (Positive Semidefinite Matrix — $A \succeq 0$)**. A symmetric matrix $A \in \mathbb{R}^{n \times n}$ is **Positive Semidefinite (PSD)** if any of the following four equivalent conditions holds:
1. **Quadratic Form**: $\forall x \in \mathbb{R}^n, \; x^\top A x \ge 0$.
2. **Non-Negative Spectrum**: Every eigenvalue of $A$ satisfies $\lambda_i(A) \ge 0$.
3. **Cholesky / Gram Decomposition**: There exists a matrix $V \in \mathbb{R}^{d \times n}$ (with columns $u_1, \dots, u_n \in \mathbb{R}^d$) such that $A = V^\top V$, i.e., $A_{ij} = \langle u_i, u_j \rangle$.
4. **Non-Negative Principal Minors**: Every principal submatrix of $A$ has determinant $\ge 0$.

> [!NOTE]
> **Why Equivalence (3) Powers Semidefinite Programming (`02.03`)**: In the Goemans-Williamson Max-Cut algorithm, replacing discrete spins $x_i \in \{-1, +1\}$ (where $X_{ij} = x_i x_j$) with a PSD matrix constraint $X \succeq 0, X_{ii} = 1$ is equivalent by Condition (3) to optimizing over unit vectors $u_1, \dots, u_n \in \mathbb{S}^{n-1}$ with $X_{ij} = \langle u_i, u_j \rangle$!

**Theorem 8.3 (Courant-Fischer Variational Principle)**. *For any real symmetric matrix $A \in \mathbb{R}^{n \times n}$ with eigenvalues $\lambda_1 \le \dots \le \lambda_n$, the **Rayleigh quotient** $R_A(x) = \frac{x^\top A x}{x^\top x}$ satisfies:*
$$
\lambda_1 = \min_{x \ne 0} \frac{x^\top A x}{x^\top x}, \quad \lambda_n = \max_{x \ne 0} \frac{x^\top A x}{x^\top x}, \quad \text{and} \quad \lambda_k = \min_{\substack{U \subseteq \mathbb{R}^n \\ \dim(U) = k}} \max_{x \in U \setminus \{0\}} \frac{x^\top A x}{x^\top x}.
$$
This variational characterization is the cornerstone of spectral graph partitioning via the Graph Laplacian $L = D - A$ (`03.04`).
