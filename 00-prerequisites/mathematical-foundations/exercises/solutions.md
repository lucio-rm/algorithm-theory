# Solutions: Mathematical Foundations & Proof Techniques (`solutions.md`)

**Module**: `00.1` — Stage 00: Prerequisites and Foundations  
**Problem Statements**: [`problems.md`](problems.md)

---

<a id="solution-1"></a>
### Solution 1: Quantifier Negation and Asymptotic Counterexamples

1. **Formal Quantifier Negation**:
   Applying De Morgan's quantifier laws ($\neg \forall \equiv \exists \neg$ and $\neg \exists \equiv \forall \neg$) step by step:
   $$
   \neg S : \quad \exists \varepsilon > 0, \; \forall N \in \mathbb{N}, \; \exists n \ge N : \; \left|\frac{f(n)}{g(n)} - L\right| \ge \varepsilon.
   $$

2. **Direct Quantifier Proof that $n^2 \notin O(n \log_2 n)$**:
   By definition, $f(n) \notin O(g(n))$ means:
   $$
   \forall c > 0, \; \forall n_0 \in \mathbb{N}, \; \exists n \ge n_0 : \; n^2 > c \cdot n \log_2 n.
   $$
   Fix arbitrary $c > 0$ and $n_0 \in \mathbb{N}$. For all $n \ge 16$, we have $\log_2 n \le \sqrt{n}$ (since at $n=16$, $\log_2 16 = 4 = \sqrt{16}$, and $\frac{d}{dn}\sqrt{n} = \frac{1}{2\sqrt{n}} > \frac{1}{n \ln 2} = \frac{d}{dn}\log_2 n$ for $n \ge 16$).
   Choose $n = \max\bigl(n_0, 16, \lfloor c^2 \rfloor + 1\bigr)$. Since $n > c^2 \ge 0$ and $n \ge 16$:
   $$
   \sqrt{n} > c \implies n = \sqrt{n} \cdot \sqrt{n} > c \cdot \sqrt{n} \ge c \cdot \log_2 n.
   $$
   Multiplying both sides by $n > 0$ yields $n^2 > c \cdot n \log_2 n$. Since $n \ge n_0$, this completes the proof. $\blacksquare$

```python
import math

def verify_quantifier_witness() -> None:
    for c in [0.5, 1.0, 4.0, 10.0, 25.0]:
        for n0 in [1, 10, 100]:
            n = max(n0, 16, math.floor(c * c) + 1)
            assert n >= n0
            assert math.log2(n) <= math.sqrt(n)
            assert n * n > c * n * math.log2(n)

if __name__ == "__main__":
    verify_quantifier_witness()
```

---

<a id="solution-2"></a>
### Solution 2: Master Theorem Classification Drill

1. $T_A(n) = 9 T_A(n/3) + n^2$:
   - Here $a = 9, b = 3 \implies c_{\text{crit}} = \log_3 9 = 2$.
   - Since $f(n) = n^2 = \Theta(n^{c_{\text{crit}}})$, **Case 2 ($k=0$)** applies:
     $$
     T_A(n) = \Theta(n^2 \log n).
     $$
2. $T_B(n) = 8 T_B(n/2) + n^2 \log^3 n$:
   - Here $a = 8, b = 2 \implies c_{\text{crit}} = \log_2 8 = 3$.
   - Since $f(n) = n^2 \log^3 n = O(n^{3 - \varepsilon})$ for any $\varepsilon \in (0, 1)$ (e.g., $\varepsilon = 0.5$, as $\log^3 n = o(n^{0.5})$), **Case 1** applies:
     $$
     T_B(n) = \Theta(n^3).
     $$
3. $T_C(n) = 5 T_C(n/2) + n^3$:
   - Here $a = 5, b = 2 \implies c_{\text{crit}} = \log_2 5 \approx 2.3219$.
   - Since $f(n) = n^3 = \Omega(n^{\log_2 5 + 0.6})$ and $a f(n/b) = 5 (n/2)^3 = \frac{5}{8} n^3 \le \delta f(n)$ for $\delta = \frac{5}{8} < 1$, **Case 3** applies:
     $$
     T_C(n) = \Theta(n^3).
     $$
4. $T_D(n) = 4 T_D(n/2) + n^2 \log^2 n$:
   - Here $a = 4, b = 2 \implies c_{\text{crit}} = \log_2 4 = 2$.
   - Since $f(n) = n^2 \log^2 n = \Theta(n^{c_{\text{crit}}} \log^k n)$ with $k = 2$, **Case 2 ($k=2$)** applies:
     $$
     T_D(n) = \Theta(n^2 \log^3 n). \quad \blacksquare
     $$

---

<a id="solution-3"></a>
### Solution 3: Contraposition and Graph Degree Parity

1. **Proof by Contraposition**:
   The contrapositive of "$n^3 + 5 \text{ is odd} \implies n \text{ is even}$" is:
   $$
   n \text{ is odd} \implies n^3 + 5 \text{ is even}.
   $$
   Suppose $n$ is odd. Then $n = 2k + 1$ for some $k \in \mathbb{Z}$. Computing $n^3 + 5$:
   $$
   n^3 + 5 = (2k+1)^3 + 5 = 8k^3 + 12k^2 + 6k + 6 = 2(4k^3 + 6k^2 + 3k + 3).
   $$
   Since $4k^3 + 6k^2 + 3k + 3 \in \mathbb{Z}$, $n^3 + 5$ is an integer multiple of $2$, hence even. By contraposition, the original implication holds.

2. **Equal Degrees in Any Simple Graph ($n \ge 2$)**:
   Suppose for contradiction that all $n$ vertices of $G = (V, E)$ have pairwise distinct degrees. Since $G$ is simple, the degree of each vertex satisfies $0 \le \deg(v) \le n-1$. Because there are $n$ vertices and $n$ possible integer values $\{0, 1, \dots, n-1\}$, the map $\deg : V \to \{0, 1, \dots, n-1\}$ must be a bijection.
   In particular, there must exist a vertex $u \in V$ with $\deg(u) = 0$ (isolated from all other vertices) **and** a vertex $w \in V$ with $\deg(w) = n-1$ (adjacent to every other vertex in $V \setminus \{w\}$, including $u$). This is a contradiction: edge $\{u, w\}$ cannot simultaneously exist and not exist. (Equivalently, the actual range of degrees is a subset of either $\{0, \dots, n-2\}$ or $\{1, \dots, n-1\}$, each of size $n-1$, so by the Pigeonhole Principle at least two of the $n$ vertices share a degree.) $\blacksquare$

---

<a id="solution-4"></a>
### Solution 4: Beating Strassen's Matrix Multiplication

We are given $T(n) = A \cdot T(n/4) + \Theta(n^2)$ and want $T(n) = o(n^{\log_2 7})$.
- Using the Master Theorem with $a = A$, $b = 4$, and $f(n) = \Theta(n^2)$:
  - The critical exponent is $c_{\text{crit}} = \log_4 A = \frac{\log_2 A}{\log_2 4} = \frac{\log_2 A}{2} = \log_2(\sqrt{A})$.
  - Since $\log_2 7 \approx 2.8074 > 2$, for any $A > 16$ we have $c_{\text{crit}} = \log_4 A > \log_4 16 = 2$, placing the recurrence in **Case 1** with complexity $T(n) = \Theta(n^{\log_4 A})$.
- To be asymptotically strictly faster than Strassen's $\Theta(n^{\log_2 7})$, we require:
  $$
  \log_4 A < \log_2 7 \iff \frac{\log_2 A}{2} < \log_2 7 \iff \log_2 A < 2 \log_2 7 = \log_2(7^2) = \log_2(49) \iff A < 49.
  $$
- Since $A$ must be an integer, the maximum possible value is **$A = 48$**, which yields $T(n) = \Theta(n^{\log_4 48}) \approx \Theta(n^{2.7925}) = o(n^{2.8074})$. $\blacksquare$

```python
import math

def verify_strassen_threshold() -> None:
    strassen_exp = math.log2(7)
    exp_48 = math.log(48, 4)
    exp_49 = math.log(49, 4)
    assert exp_48 < strassen_exp
    assert abs(exp_49 - strassen_exp) < 1e-12
    # Empirical recurrence crossover check for n = 4^k
    def rec(A: int, k: int) -> float:
        val = 1.0
        for level in range(1, k + 1):
            n = 4 ** level
            val = A * val + n * n
        return val
    def strassen(k: int) -> float:
        # n = 4^k = 2^(2k), so 2k recursive levels
        val = 1.0
        for level in range(1, 2 * k + 1):
            n = 2 ** level
            val = 7 * val + n * n
        return val
    assert rec(48, 12) < strassen(12)

if __name__ == "__main__":
    verify_strassen_threshold()
```

---

<a id="solution-5"></a>
### Solution 5: Inductive Strengthening in Substitution Proofs

1. **Master Theorem**: With $a = 4, b = 2$, $c_{\text{crit}} = \log_2 4 = 2$. Since $f(n) = n = O(n^{2 - 1})$, Case 1 applies and $T(n) = \Theta(n^2)$.
2. **Why Naive Induction Fails**: Suppose our inductive hypothesis is $T(k) \le c k^2$ for all $k < n$. Substituting into the recurrence gives:
   $$
   T(n) = 4 T(\lfloor n/2 \rfloor) + n \le 4 c (n/2)^2 + n = c n^2 + n.
   $$
   Because $c n^2 + n$ is strictly greater than the target $c n^2$ for every $n \ge 1$, the inductive step fails to close regardless of how large $c$ is chosen: the $+n$ residual work at the root is not absorbed.
3. **Inductive Strengthening**: We strengthen the hypothesis to $P(k) : T(k) \le c k^2 - d k$ for constants $c, d > 0$ to be chosen.
   - **Inductive Step ($n \ge 2$)**: Assuming $P(\lfloor n/2 \rfloor)$ holds:
     $$
     \begin{aligned}
     T(n) &= 4 T(\lfloor n/2 \rfloor) + n \\
     &\le 4 \bigl(c \lfloor n/2 \rfloor^2 - d \lfloor n/2 \rfloor\bigr) + n \\
     &\le 4 c \left(\frac{n}{2}\right)^2 - 4 d \left(\frac{n - 1}{2}\right) + n \\
     &= c n^2 - 2 d n + 2 d + n \\
     &= (c n^2 - d n) - \bigl((d - 1)n - 2d\bigr).
     \end{aligned}
     $$
     Choose $d = 2$. Then $(d-1)n - 2d = n - 4 \ge 0$ for all $n \ge 4$, so $T(n) \le c n^2 - 2n$ for all $n \ge 4$.
   - **Base Cases ($n = 1, 2, 3$)**:
     - $T(1) = 1 \le c(1)^2 - 2(1) \iff c \ge 3$.
     - $T(2) = 4 T(1) + 2 = 6 \le c(4) - 4 \iff 4c \ge 10 \iff c \ge 2.5$.
     - $T(3) = 4 T(1) + 3 = 7 \le c(9) - 6 \iff 9c \ge 13 \iff c \ge 13/9$.
   - Thus, choosing $c = 3$ and $d = 2$ proves $T(n) \le 3n^2 - 2n \le 3n^2$ for all $n \ge 1$. $\blacksquare$

```python
def verify_inductive_strengthening() -> None:
    T = {1: 1}
    for n in range(2, 513):
        T[n] = 4 * T[n // 2] + n
    c, d = 3, 2
    for n in range(1, 513):
        assert T[n] <= c * (n ** 2) - d * n, f"Bound failed at n={n}"

if __name__ == "__main__":
    verify_inductive_strengthening()
```

---

<a id="solution-6"></a>
### Solution 6: Loop Invariant for Binary Exponentiation

**Loop Invariant $\mathcal{I}$**: At the start of each iteration of the `while` loop, $\text{exp} \in \mathbb{Z}_{\ge 0}$ and:
$$
\text{result} \cdot \text{base}^{\text{exp}} = x^n.
$$

1. **Initialization**: Immediately before the first iteration, $\text{result} = 1$, $\text{base} = x$, and $\text{exp} = n \ge 0$. Thus $\text{result} \cdot \text{base}^{\text{exp}} = 1 \cdot x^n = x^n$, so $\mathcal{I}$ holds.
2. **Maintenance**: Suppose $\mathcal{I}$ holds at the start of an iteration with $\text{exp} > 0$. Let $\text{result}', \text{base}', \text{exp}'$ denote the values at the end of the iteration:
   - **Case A ($\text{exp} = 2k + 1$ is odd)**: The `if` branch executes $\text{result}' = \text{result} \cdot \text{base}$, followed by $\text{base}' = \text{base}^2$ and $\text{exp}' = \lfloor (2k+1)/2 \rfloor = k \ge 0$. Then:
     $$
     \text{result}' \cdot (\text{base}')^{\text{exp}'} = (\text{result} \cdot \text{base}) \cdot (\text{base}^2)^k = \text{result} \cdot \text{base}^{2k+1} = \text{result} \cdot \text{base}^{\text{exp}} = x^n.
     $$
   - **Case B ($\text{exp} = 2k$ is even)**: $\text{result}' = \text{result}$, $\text{base}' = \text{base}^2$, and $\text{exp}' = k \ge 0$. Then:
     $$
     \text{result}' \cdot (\text{base}')^{\text{exp}'} = \text{result} \cdot (\text{base}^2)^k = \text{result} \cdot \text{base}^{2k} = \text{result} \cdot \text{base}^{\text{exp}} = x^n.
     $$
   In both cases, $\mathcal{I}$ is preserved.
3. **Termination & Complexity**: Since $\text{exp} > 0$ implies $\lfloor \text{exp}/2 \rfloor < \text{exp}$, $\text{exp}$ is a strictly decreasing non-negative integer and must reach $0$ in at most $\lfloor \log_2 n \rfloor + 1 = O(\log n)$ iterations. When the loop terminates, $\text{exp} = 0$, and $\mathcal{I}$ gives:
   $$
   \text{result} = \text{result} \cdot \text{base}^0 = x^n. \quad \blacksquare
   $$

```python
def fast_power_verified(x: int, n: int) -> int:
    result = 1
    base = x
    exp = n
    target = x ** n
    steps = 0
    while exp > 0:
        assert exp >= 0 and result * (base ** exp) == target
        if exp % 2 == 1:
            result *= base
        base *= base
        exp //= 2
        steps += 1
    assert exp == 0 and result == target
    assert steps <= (n.bit_length() if n > 0 else 0)
    return result

if __name__ == "__main__":
    for x in [2, 3, -5, 7]:
        for n in [0, 1, 2, 5, 13, 31]:
            assert fast_power_verified(x, n) == x ** n
```

---

<a id="solution-7"></a>
### Solution 7: Structural Induction on Binary Trees and Recurrence Height Bounds

**Proof by Structural Induction on Full Binary Trees $T$**:
- **Base Case**: $T$ consists of a single leaf $r$. Then $i(T) = 0$, $I(T) = 0$ (empty sum), and $E(T) = \text{depth}(r) = 0$. Indeed, $E(T) = 0 = 0 + 2(0) = I(T) + 2 i(T)$.
- **Inductive Step**: Suppose $T = \text{Node}(r, L, R)$ where $L$ and $R$ are non-empty full binary trees satisfying the inductive hypothesis:
  $$
  E(L) = I(L) + 2 i(L) \quad \text{and} \quad E(R) = I(R) + 2 i(R).
  $$
  Every node $u$ in $L$ or $R$ has depth in $T$ equal to $\text{depth}_T(u) = \text{depth}_{L \text{ or } R}(u) + 1$, while the root $r$ is an internal node of $T$ with $\text{depth}_T(r) = 0$.
  - Since the leaves of $T$ are the disjoint union of the leaves of $L$ and $R$:
    $$
    E(T) = \sum_{w \in \text{Leaves}(L)} (\text{depth}_L(w) + 1) + \sum_{w \in \text{Leaves}(R)} (\text{depth}_R(w) + 1) = E(L) + \ell(L) + E(R) + \ell(R).
    $$
  - Since the internal nodes of $T$ are $\{r\} \cup \text{Internal}(L) \cup \text{Internal}(R)$ and $\text{depth}_T(r) = 0$:
    $$
    I(T) = 0 + \sum_{u \in \text{Internal}(L)} (\text{depth}_L(u) + 1) + \sum_{u \in \text{Internal}(R)} (\text{depth}_R(u) + 1) = I(L) + i(L) + I(R) + i(R).
    $$
  - By Theorem 3.1, $\ell(L) = i(L) + 1$ and $\ell(R) = i(R) + 1$, and $i(T) = i(L) + i(R) + 1$. Substituting the inductive hypothesis into $E(T)$:
    $$
    \begin{aligned}
    E(T) &= \bigl(I(L) + 2i(L)\bigr) + \bigl(i(L) + 1\bigr) + \bigl(I(R) + 2i(R)\bigr) + \bigl(i(R) + 1\bigr) \\
    &= \bigl(I(L) + i(L) + I(R) + i(R)\bigr) + 2\bigl(i(L) + i(R) + 1\bigr) \\
    &= I(T) + 2 \cdot i(T). \quad \blacksquare
    \end{aligned}
    $$

```python
def all_full_trees(internal_count: int):
    if internal_count == 0:
        yield None
        return
    for left_i in range(internal_count):
        right_i = internal_count - 1 - left_i
        for L in all_full_trees(left_i):
            for R in all_full_trees(right_i):
                yield (L, R)

def tree_stats(tree, depth: int = 0) -> tuple[int, int, int, int]:
    if tree is None:
        return (0, 1, 0, depth)  # internal, leaves, I(T), E(T)
    L, R = tree
    iL, lL, IL, EL = tree_stats(L, depth + 1)
    iR, lR, IR, ER = tree_stats(R, depth + 1)
    return (1 + iL + iR, lL + lR, depth + IL + IR, EL + ER)

if __name__ == "__main__":
    for k in range(0, 6):
        for tree in all_full_trees(k):
            i_cnt, l_cnt, I_val, E_val = tree_stats(tree)
            assert i_cnt == k
            assert l_cnt == i_cnt + 1
            assert E_val == I_val + 2 * i_cnt
```

---

<a id="solution-8"></a>
### Solution 8: Amortized Analysis of a Two-Stack Queue and Multi-Pop Stack

1. **Multi-Pop Stack**:
   Define $\Phi(D_i) = s_i$, the number of elements in the stack after operation $i$. Clearly $\Phi(D_0) = 0$ and $\Phi(D_i) \ge 0$ for all $i$.
   - **`push(x)`**: $c_i = 1$, $\Delta \Phi = (s_{i-1} + 1) - s_{i-1} = 1$, so $\hat{c}_i = 1 + 1 = 2 = O(1)$.
   - **`multipop(k)`**: Let $k' = \min(k, s_{i-1})$ be the number of elements popped. Then $c_i = k'$ and $\Delta \Phi = (s_{i-1} - k') - s_{i-1} = -k'$, so $\hat{c}_i = k' - k' = 0 = O(1)$.
   Thus, any $m$ operations have total actual cost $\sum_{i=1}^m c_i \le \sum_{i=1}^m \hat{c}_i \le 2m = O(m)$.

2. **Two-Stack Queue**:
   Define $\Phi(S_{\text{in}}, S_{\text{out}}) = 2 |S_{\text{in}}|$. Initially both stacks are empty, so $\Phi(D_0) = 0$, and $\Phi \ge 0$ always holds.
   - **`enqueue(x)`**: Pushes $x$ onto $S_{\text{in}}$. Actual cost $c_i = 1$, and $\Delta \Phi = 2(|S_{\text{in}}| + 1) - 2|S_{\text{in}}| = 2$. Thus:
     $$
     \hat{c}_{\text{enqueue}} = 1 + 2 = 3 = O(1).
     $$
   - **`dequeue()` when $S_{\text{out}}$ is non-empty**: Pops from $S_{\text{out}}$ without modifying $S_{\text{in}}$. Actual cost $c_i = 1$ and $\Delta \Phi = 0$, so:
     $$
     \hat{c}_{\text{dequeue}} = 1 + 0 = 1 = O(1).
     $$
   - **`dequeue()` when $S_{\text{out}}$ is empty and $|S_{\text{in}}| = k \ge 1$**: Pops $k$ items from $S_{\text{in}}$ and pushes them onto $S_{\text{out}}$ (cost $2k$), then pops $1$ item from $S_{\text{out}}$ (cost $1$), so $c_i = 2k + 1$. After this operation, $S_{\text{in}}$ is empty ($|S_{\text{in}}'| = 0$), so $\Delta \Phi = 0 - 2k = -2k$. Thus:
     $$
     \hat{c}_{\text{dequeue}} = (2k + 1) - 2k = 1 = O(1). \quad \blacksquare
     $$

```python
def verify_two_stack_queue_potential() -> None:
    s_in: list[int] = []
    s_out: list[int] = []
    phi = 0
    total_actual = 0
    total_amortized = 0
    ops = [("enq", i) for i in range(15)] + [("deq", 0)] * 5 + [("enq", 99), ("deq", 0)] * 4
    for op, val in ops:
        if op == "enq":
            s_in.append(val)
            actual = 1
        else:
            actual = 0
            if not s_out:
                while s_in:
                    s_out.append(s_in.pop())
                    actual += 2
            s_out.pop()
            actual += 1
        new_phi = 2 * len(s_in)
        amortized = actual + (new_phi - phi)
        assert new_phi >= 0
        assert amortized <= 3
        total_actual += actual
        total_amortized += amortized
        phi = new_phi
    assert total_actual <= total_amortized

if __name__ == "__main__":
    verify_two_stack_queue_potential()
```

---

<a id="solution-9"></a>
### Solution 9: Logarithmic Gaps and Change-of-Variables Recurrences

1. **$T_1(n) = 2 T_1(n/2) + \frac{n}{\log_2 n}$**:
   Unrolling the recursion tree for $n = 2^L$ (so $L = \log_2 n$):
   At depth $j \in \{0, \dots, L-1\}$, there are $2^j$ nodes each of size $n/2^j = 2^{L-j}$, doing work $\frac{n/2^j}{\log_2(n/2^j)} = \frac{n/2^j}{L-j}$. Summing over levels $j = 0, \dots, L-1$ and substituting $i = L - j$:
   $$
   T_1(n) = \Theta(n) + \sum_{j=0}^{L-1} 2^j \frac{n / 2^j}{L - j} = \Theta(n) + n \sum_{i=1}^L \frac{1}{i} = \Theta(n) + n H_{\log_2 n} = \Theta(n \log \log n).
   $$

2. **$T_2(n) = 2 T_2(n/2) + \frac{n}{\log_2^2 n}$**:
   By the same level-by-level sum with $i = L - j$:
   $$
   T_2(n) = \Theta(n) + n \sum_{i=1}^L \frac{1}{i^2}.
   $$
   Since the Basel series converges ($1 \le \sum_{i=1}^L \frac{1}{i^2} < \frac{\pi^2}{6} = \Theta(1)$), we obtain:
   $$
   T_2(n) = \Theta(n).
   $$

3. **$T_3(n) = 2 T_3(\sqrt{n}) + \log_2 n$**:
   Substitute $m = \log_2 n$ (so $n = 2^m$ and $\sqrt{n} = 2^{m/2}$) and define $S(m) = T_3(2^m)$. Then:
   $$
   S(m) = 2 S(m/2) + m.
   $$
   By Case 2 of the Master Theorem on $S(m)$ ($a = 2, b = 2, f(m) = m$), we have $S(m) = \Theta(m \log m)$. Substituting back $m = \log_2 n$ yields:
   $$
   T_3(n) = \Theta(\log n \cdot \log \log n). \quad \blacksquare
   $$

---

<a id="solution-10"></a>
### Solution 10: Indicator Random Variables — Hat-Check and Coupon Collector

1. **Fixed Points of a Random Permutation**:
   Let $X_i = \mathbb{I}\{\pi(i) = i\}$ for $i \in \{1, \dots, n\}$, so $X = \sum_{i=1}^n X_i$.
   - Since $\pi(i)$ is uniformly distributed over $\{1, \dots, n\}$, $\mathbb{E}[X_i] = \Pr[\pi(i) = i] = \frac{1}{n}$. By Linearity of Expectation:
     $$
     \mathbb{E}[X] = \sum_{i=1}^n \frac{1}{n} = 1.
     $$
   - For the variance, note that $X_i^2 = X_i$ (indicator variable), and for $i \ne j$, $\mathbb{E}[X_i X_j] = \Pr[\pi(i)=i \land \pi(j)=j] = \frac{(n-2)!}{n!} = \frac{1}{n(n-1)}$. There are $n(n-1)$ ordered pairs $(i, j)$ with $i \ne j$. Hence:
     $$
     \mathbb{E}[X^2] = \sum_{i=1}^n \mathbb{E}[X_i] + \sum_{i \ne j} \mathbb{E}[X_i X_j] = n \cdot \frac{1}{n} + n(n-1) \cdot \frac{1}{n(n-1)} = 1 + 1 = 2.
     $$
     Therefore, $\text{Var}(X) = \mathbb{E}[X^2] - (\mathbb{E}[X])^2 = 2 - 1^2 = 1$.

2. **Coupon Collector Waiting Time**:
   Decompose $T = \sum_{k=1}^n T_k$, where $T_k$ is the number of boxes purchased after collecting $k-1$ distinct coupons until the $k$-th distinct coupon is obtained.
   When $k-1$ coupons have been seen, $n - (k - 1)$ coupons remain unseen out of $n$ equally likely coupons, so each new box succeeds independently with probability $p_k = \frac{n - k + 1}{n}$. Thus $T_k \sim \text{Geometric}(p_k)$, which has expectation $\mathbb{E}[T_k] = \frac{1}{p_k} = \frac{n}{n - k + 1}$.
   By Linearity of Expectation (setting $j = n - k + 1$):
   $$
   \mathbb{E}[T] = \sum_{k=1}^n \frac{n}{n - k + 1} = n \sum_{j=1}^n \frac{1}{j} = n H_n = n \ln n + \Theta(n). \quad \blacksquare
   $$

```python
import itertools

def verify_hat_check_and_coupon_collector() -> None:
    # Exact permutation verification for hat-check (n=6)
    n = 6
    counts = []
    for perm in itertools.permutations(range(n)):
        counts.append(sum(1 for i, v in enumerate(perm) if i == v))
    ex = sum(counts) / len(counts)
    ex2 = sum(c * c for c in counts) / len(counts)
    var = ex2 - ex * ex
    assert abs(ex - 1.0) < 1e-12
    assert abs(var - 1.0) < 1e-12

    # Exact Markov chain recurrence E[state k] = 1 + (k/m)*E[k] + ((m-k)/m)*E[k+1]
    for m in [5, 10, 20]:
        E = [0.0] * (m + 1)
        for k in range(m - 1, -1, -1):
            E[k] = E[k + 1] + m / (m - k)
        harmonic = m * sum(1.0 / j for j in range(1, m + 1))
        assert abs(E[0] - harmonic) < 1e-10

if __name__ == "__main__":
    verify_hat_check_and_coupon_collector()
```

---

<a id="solution-11"></a>
### Solution 11: Amortized Dynamic Table Expansion and Contraction without Thrashing

1. **Thrashing Counterexample**:
   Suppose we double at $n = C$ and halve immediately when $n = C/2$ on deletion.
   - Start with $m/2$ insertions (where $m/2 = 2^k$) so that $n = C = 2^k$.
   - Now perform $m/2$ alternating operations around the boundary:
     - `insert`: $n$ reaches $C$, triggering a doubling to $2C$ and copying $2^k$ elements (cost $\Theta(m)$), leaving $n = 2^k + 1$ out of $2C = 2^{k+1}$.
     - `delete`, `delete`: $n$ drops to $2^k = (2C)/2$, triggering a halving back to $C = 2^k$ and copying $2^k$ elements (cost $\Theta(m)$).
     - `insert`: $n$ reaches $2^k = C$, triggering another doubling of cost $\Theta(m)$.
   Each constant-length cycle of insertions/deletions triggers two $\Theta(m)$ full-array copies. Over $m/2$ operations, the total cost is $\Theta(m^2)$, or $\Theta(m)$ per operation.

2. **Hysteresis Fix ($1/4$ Contraction Threshold)**:
   With $\Phi(n, C) = 2n - C$ for $\alpha \ge 1/2$ and $\Phi(n, C) = C/2 - n$ for $\alpha < 1/2$:
   - **Non-negativity**: If $\alpha = n/C \ge 1/2$, then $2n \ge C \implies 2n - C \ge 0$. If $\alpha < 1/2$, then $n < C/2 \implies C/2 - n > 0$. At $\alpha = 1/2$, both formulas give $\Phi = 0$.
   - **`insert` (size $n \to n+1$)**:
     - *If $\alpha_{i-1} < 1/2$*: No resize ($c_i = 1$). Either $\alpha_i < 1/2$ ($\Delta \Phi = -1 \implies \hat{c}_i = 0$) or $\alpha_i = 1/2$ ($\Phi_{i-1} = 1, \Phi_i = 0 \implies \hat{c}_i = 0$).
     - *If $1/2 \le \alpha_{i-1} < 1$*: No resize ($c_i = 1$), $\Delta \Phi = 2(n+1) - C - (2n - C) = 2 \implies \hat{c}_i = 3$.
     - *If $\alpha_{i-1} = 1$ ($n = C$, doubling triggered)*: Before resize, $\Phi_{i-1} = 2C - C = C$. After copying $C$ items and inserting $1$ new item into capacity $C' = 2C$, we have $c_i = C + 1$, $n' = C + 1$, and $\Phi_i = 2(C+1) - 2C = 2$. Thus:
       $$
       \hat{c}_i = (C + 1) + (2 - C) = 3 = O(1).
       $$
   - **`delete` (size $n \to n-1$)**:
     - *If $\alpha_{i-1} > 1/2$*: No resize ($c_i = 1$), $\Delta \Phi = -2 \implies \hat{c}_i = -1 \le 2$.
     - *If $1/4 < \alpha_{i-1} \le 1/2$*: No resize ($c_i = 1$), $\Delta \Phi = 1 \implies \hat{c}_i = 2$.
     - *If $\alpha_{i-1} = 1/4$ ($n = C/4$, halving triggered)*: Before resize, $\Phi_{i-1} = C/2 - C/4 = C/4$. After deleting $1$ item and copying the remaining $n' = C/4 - 1$ items into capacity $C' = C/2$, we have $c_i = C/4$ and $\Phi_i = C'/2 - n' = C/4 - (C/4 - 1) = 1$. Thus:
       $$
       \hat{c}_i = \frac{C}{4} + \left(1 - \frac{C}{4}\right) = 1 = O(1). \quad \blacksquare
       $$

```python
def verify_dynamic_table_hysteresis() -> None:
    def phi(n: int, cap: int) -> float:
        return (2 * n - cap) if (2 * n >= cap) else (cap / 2 - n)

    n, cap = 0, 1
    prev_phi = 0.0
    ops = ["ins"] * 32 + ["del"] * 24 + ["ins", "del"] * 20
    for op in ops:
        if op == "ins":
            if n == cap:
                actual = cap + 1
                cap *= 2
                n += 1
            else:
                actual = 1
                n += 1
        else:
            if n > 0:
                if cap > 1 and 4 * (n - 1) <= cap and 4 * n == cap:
                    # Half when dropping below 1/4 or hitting 1/4 on delete
                    actual = n
                    cap //= 2
                    n -= 1
                else:
                    actual = 1
                    n -= 1
                    if cap > 1 and 4 * n == cap:
                        actual += n
                        cap //= 2
            else:
                actual = 1
        cur_phi = phi(n, cap)
        amortized = actual + (cur_phi - prev_phi)
        assert cur_phi >= 0.0
        assert amortized <= 3.0 + 1e-9, f"Amortized {amortized} exceeded 3"
        prev_phi = cur_phi

if __name__ == "__main__":
    verify_dynamic_table_hysteresis()
```

---

<a id="solution-12"></a>
### Solution 12: Akra-Bazzi Method and Unbalanced Quicksort Partitions

1. **Akra-Bazzi on $T(x) = 3 T(x/3) + 4 T(x/4) + x^2 \log_2 x$**:
   - The critical exponent $p$ solves $3(1/3)^p + 4(1/4)^p = 1$. By inspection:
     - At $p = 1$: $3(1/3) + 4(1/4) = 1 + 1 = 2$.
     - At $p = 2$: $3(1/9) + 4(1/16) = \frac{1}{3} + \frac{1}{4} = \frac{7}{12} < 1$.
     Thus $p \in (1, 2)$ (numerically $p \approx 1.5605$).
   - By Akra-Bazzi, with $g(u) = u^2 \log_2 u$:
     $$
     T(x) = \Theta\left(x^p \left(1 + \int_1^x u^{1 - p} \log_2 u \, du\right)\right).
     $$
     Since $2 - p > 0$, integration by parts shows $\int_1^x u^{1-p} \log_2 u \, du = \Theta(x^{2-p} \log x)$. Multiplying by $x^p$ gives:
     $$
     T(x) = \Theta\bigl(x^p \cdot x^{2-p} \log x\bigr) = \Theta(x^2 \log x).
     $$

2. **Unbalanced Quicksort $T(n) = T(\alpha n) + T((1-\alpha)n) + cn$**:
   - **Minimum leaf depth** (following $\alpha n$ branch repeatedly): $\alpha^d n = 1 \implies d_{\min} = \frac{\log_2 n}{\log_2(1/\alpha)} = -\frac{\log_2 n}{\log_2 \alpha}$.
   - **Maximum leaf depth** (following $(1-\alpha)n$ branch repeatedly): $d_{\max} = \frac{\log_2 n}{\log_2(1/(1-\alpha))} = -\frac{\log_2 n}{\log_2(1-\alpha)}$.
   - **Akra-Bazzi Exponent**: $\alpha^p + (1-\alpha)^p = 1$ has the unique solution $p = 1$, so $T(n) = \Theta\bigl(n(1 + \int_1^n \frac{cu}{u^2}\,du)\bigr) = \Theta(n \log n)$.
   - **Entropy Constant**: Substituting $T(n) \sim A n \log_2 n$ into the recurrence:
     $$
     \begin{aligned}
     A n \log_2 n &= A \alpha n \log_2(\alpha n) + A(1-\alpha)n \log_2((1-\alpha)n) + cn \\
     &= A n \log_2 n + A n \bigl(\alpha \log_2 \alpha + (1-\alpha)\log_2(1-\alpha)\bigr) + cn \\
     &= A n \log_2 n - A n H_2(\alpha) + cn.
     \end{aligned}
     $$
     Cancelling $A n \log_2 n$ yields $A = \frac{c}{H_2(\alpha)}$, so $T(n) \sim \frac{c}{H_2(\alpha)} n \log_2 n$. As $\alpha \to 1/2$, $H_2(1/2) = 1$ minimizes the constant; as $\alpha \to 0$, $H_2(\alpha) \to 0$ and the constant blows up! $\blacksquare$

```python
import math

def verify_akra_bazzi() -> None:
    # Solve 3*(1/3)^p + 4*(1/4)^p = 1 via bisection
    lo, hi = 1.0, 2.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        val = 3.0 * (1.0 / 3.0) ** mid + 4.0 * (1.0 / 4.0) ** mid
        if val > 1.0:
            lo = mid
        else:
            hi = mid
    p = 0.5 * (lo + hi)
    assert 1.560 < p < 1.561
    assert abs(3.0 * (1.0 / 3.0) ** p + 4.0 * (1.0 / 4.0) ** p - 1.0) < 1e-12

    # Unbalanced quicksort constant c / H2(alpha)
    alpha = 0.1
    H2 = -(alpha * math.log2(alpha) + (1 - alpha) * math.log2(1 - alpha))
    assert H2 < 0.5
    memo = {0: 0.0, 1: 0.0}
    def T_unbal(n: int) -> float:
        if n in memo:
            return memo[n]
        a_sz = max(1, int(round(alpha * n)))
        b_sz = n - a_sz
        if b_sz == n:
            return 0.0
        memo[n] = T_unbal(a_sz) + T_unbal(b_sz) + n
        return memo[n]
    ratio = T_unbal(4096) / (4096 * math.log2(4096))
    assert abs(ratio - 1.0 / H2) < 0.3

if __name__ == "__main__":
    verify_akra_bazzi()
```

---

<a id="solution-13"></a>
### Solution 13: Probability Amplification via Multiplicative Chernoff Bounds

1. **Formulation**:
   Let $X_i = \mathbb{I}\{\text{run } i \text{ of } \mathcal{A}(x) \text{ equals } f(x)\}$ for $i = 1, \dots, k$, and let $X = \sum_{i=1}^k X_i$. Each $X_i \in \{0, 1\}$ is an independent Bernoulli trial with success probability $p = \Pr[X_i = 1] \ge \frac{1}{2} + \varepsilon$, so $\mu = \mathbb{E}[X] = kp \ge \frac{k}{2} + \varepsilon k$.
   The majority vote $\hat{y}$ errs only if at most $k/2$ runs succeed, i.e., $\{ \hat{y} \ne f(x) \} = \{ X \le k/2 \}$.

2. **Concentration Bound**:
   Since $\mu \ge \frac{k}{2} + \varepsilon k$, the event $X \le \frac{k}{2}$ implies:
   $$
   X - \mu \le \frac{k}{2} - \left(\frac{k}{2} + \varepsilon k\right) = -\varepsilon k.
   $$
   Applying the one-sided Hoeffding inequality $\Pr[X - \mu \le -t] \le \exp\left(-\frac{2t^2}{k}\right)$ with $t = \varepsilon k$:
   $$
   \Pr[\hat{y} \ne f(x)] \le \Pr[X - \mu \le -\varepsilon k] \le \exp\left(-\frac{2(\varepsilon k)^2}{k}\right) = \exp(-2\varepsilon^2 k).
   $$
   Setting $k \ge \frac{\ln(1/\delta)}{2\varepsilon^2}$ (and a fortiori $k = \lceil \frac{2\ln(1/\delta)}{\varepsilon^2} \rceil$, which also satisfies the multiplicative Chernoff bound $\exp(-\delta_{\text{rel}}^2 \mu / 2) \le \exp(-\varepsilon^2 k / 2) \le \delta$) gives:
   $$
   \Pr[\hat{y} \ne f(x)] \le \delta.
   $$
   For $\delta = n^{-c}$, choosing $k = \Theta\left(\frac{c \log n}{\varepsilon^2}\right) = \Theta(\log n)$ repetitions boosts the success probability to $1 - n^{-c}$. $\blacksquare$

```python
import math

def verify_majority_amplification() -> None:
    for eps, delta in [(0.1, 0.05), (0.15, 0.01)]:
        k = math.ceil(math.log(1.0 / delta) / (2.0 * eps * eps))
        if k % 2 == 0:
            k += 1
        p = 0.5 + eps
        # Exact binomial probability P(X <= k // 2)
        err_prob = sum(
            math.comb(k, j) * (p ** j) * ((1.0 - p) ** (k - j))
            for j in range(k // 2 + 1)
        )
        assert err_prob <= math.exp(-2.0 * eps * eps * k) <= delta

if __name__ == "__main__":
    verify_majority_amplification()
```

---

<a id="solution-14"></a>
### Solution 14: Positive Semidefinite Matrices and the Graph Laplacian Quadratic Form

1. **Quadratic Form Identity**:
   Since $L = D - A$ with $d_i = \sum_{j=1}^n w_{ij}$ and $w_{ij} = w_{ji}$:
   $$
   \begin{aligned}
   x^\top L x &= x^\top D x - x^\top A x = \sum_{i=1}^n d_i x_i^2 - \sum_{i=1}^n \sum_{j=1}^n w_{ij} x_i x_j \\
   &= \frac{1}{2}\left(\sum_{i=1}^n \sum_{j=1}^n w_{ij} x_i^2 + \sum_{j=1}^n \sum_{i=1}^n w_{ij} x_j^2 - 2\sum_{i=1}^n \sum_{j=1}^n w_{ij} x_i x_j\right) \\
   &= \frac{1}{2} \sum_{i=1}^n \sum_{j=1}^n w_{ij}(x_i - x_j)^2 = \sum_{\{i, j\} \in E} w_{ij}(x_i - x_j)^2.
   \end{aligned}
   $$

2. **PSD Property and Zero Eigenvector**:
   Since $w_{ij} \ge 0$ and $(x_i - x_j)^2 \ge 0$, we have $x^\top L x \ge 0$ for all $x \in \mathbb{R}^n$, so $L \succeq 0$. Evaluating on $\mathbf{1} = (1, \dots, 1)^\top$ gives $(L\mathbf{1})_i = d_i(1) - \sum_j w_{ij}(1) = 0$, so $\lambda_1(L) = 0$.

3. **Multiplicity of $0$ Equals $c(G)$**:
   Since $L \succeq 0$ has orthonormal eigenvectors, $Lx = 0 \iff x^\top L x = 0$. By part (1):
   $$
   x^\top L x = \sum_{\{i, j\} \in E} w_{ij}(x_i - x_j)^2 = 0.
   $$
   Because each edge $\{i, j\} \in E$ has strictly positive weight $w_{ij} > 0$, a sum of non-negative terms vanishes if and only if every term vanishes: $x_i = x_j$ for every edge $\{i, j\} \in E$. By induction on path length, $x$ is constant on each connected component $C_1, \dots, C_{c(G)}$ of $G$.
   Therefore, $\ker(L) = \text{span}\bigl\{\mathbb{I}_{C_1}, \dots, \mathbb{I}_{C_{c(G)}}\bigr\}$, where $\mathbb{I}_{C_r} \in \mathbb{R}^n$ is the indicator vector of component $C_r$. Since the components are pairwise disjoint, these $c(G)$ non-zero vectors are mutually orthogonal and hence linearly independent, proving $\dim \ker(L) = c(G)$. $\blacksquare$

```python
def verify_laplacian_properties() -> None:
    # Two disconnected weighted components: {0,1,2} and {3,4}
    n = 5
    edges = [(0, 1, 2.5), (1, 2, 1.5), (0, 2, 3.0), (3, 4, 4.0)]
    L = [[0.0] * n for _ in range(n)]
    for u, v, w in edges:
        L[u][u] += w
        L[v][v] += w
        L[u][v] -= w
        L[v][u] -= w

    x = [1.2, -0.5, 3.1, 2.0, -1.0]
    quad_form = sum(x[i] * L[i][j] * x[j] for i in range(n) for j in range(n))
    edge_sum = sum(w * (x[u] - x[v]) ** 2 for u, v, w in edges)
    assert abs(quad_form - edge_sum) < 1e-12
    assert quad_form >= 0.0

    # Indicator vectors of components are in ker(L)
    c1 = [1.0, 1.0, 1.0, 0.0, 0.0]
    c2 = [0.0, 0.0, 0.0, 1.0, 1.0]
    for vec in (c1, c2):
        res = [sum(L[i][j] * vec[j] for j in range(n)) for i in range(n)]
        assert all(abs(v) < 1e-12 for v in res)

    # Gaussian elimination rank check: dim(ker(L)) == 2 connected components
    A = [row[:] for row in L]
    rank = 0
    for col in range(n):
        piv = max(range(rank, n), key=lambda r: abs(A[r][col]))
        if abs(A[piv][col]) < 1e-10:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        for r in range(rank + 1, n):
            fac = A[r][col] / A[rank][col]
            for c in range(col, n):
                A[r][c] -= fac * A[rank][c]
        rank += 1
    assert n - rank == 2

if __name__ == "__main__":
    verify_laplacian_properties()
```

---

<a id="solution-15"></a>
### Solution 15: Max-Load Balls-into-Bins Concentration Bound

1. **Single-Bin Tail Bound**:
   For a fixed bin $i$, the event $\{L_i \ge k\}$ requires that there exists at least one subset $S \subseteq \{1, \dots, n\}$ of size $|S| = k$ such that all $k$ balls in $S$ land in bin $i$. For any fixed $k$-subset $S$, the probability that all balls in $S$ land in bin $i$ is $(1/n)^k$. Taking a union bound over all $\binom{n}{k}$ subsets $S$:
   $$
   \Pr[L_i \ge k] \le \binom{n}{k} \left(\frac{1}{n}\right)^k = \frac{n(n-1)\cdots(n-k+1)}{k! \cdot n^k} \le \frac{1}{k!}.
   $$
   Since $e^k = \sum_{m=0}^\infty \frac{k^m}{m!} \ge \frac{k^k}{k!}$, we have $\frac{1}{k!} \le \left(\frac{e}{k}\right)^k$.

2. **High-Probability Bound on Maximum Load $M$**:
   By the Union Bound over all $n$ bins:
   $$
   \Pr[M \ge k] = \Pr\left[\bigcup_{i=1}^n \{L_i \ge k\}\right] \le \sum_{i=1}^n \Pr[L_i \ge k] \le n \left(\frac{e}{k}\right)^k.
   $$
   Set $k = \frac{3 \ln n}{\ln \ln n}$. Taking the natural logarithm of the upper bound:
   $$
   \begin{aligned}
   \ln\left(n \left(\frac{e}{k}\right)^k\right) &= \ln n - k(\ln k - 1) \\
   &= \ln n - \frac{3 \ln n}{\ln \ln n} \bigl(\ln(3 \ln n) - \ln \ln \ln n - 1\bigr) \\
   &= \ln n \left(1 - 3 \frac{\ln \ln n + \ln 3 - \ln \ln \ln n - 1}{\ln \ln n}\right) \\
   &= \ln n \bigl(-2 + o(1)\bigr) \le -\ln n \quad \text{for all sufficiently large } n.
   \end{aligned}
   $$
   Exponentiating both sides gives $\Pr\left[M \ge \frac{3 \ln n}{\ln \ln n}\right] \le e^{-\ln n} = \frac{1}{n}$. $\blacksquare$

```python
import math

def verify_balls_into_bins_tail() -> None:
    for n in [100, 1000, 10000]:
        k = math.ceil(3.0 * math.log(n) / math.log(math.log(n)))
        exact_comb_prob = math.comb(n, k) * ((1.0 / n) ** k)
        inv_fact = 1.0 / math.factorial(k)
        stirling_upper = (math.e / k) ** k
        assert exact_comb_prob <= inv_fact <= stirling_upper
        assert n * stirling_upper <= 1.0 / n

if __name__ == "__main__":
    verify_balls_into_bins_tail()
```
