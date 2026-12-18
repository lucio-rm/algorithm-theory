# Algebraic Complexity, Arithmetic Circuits & Tensor Rank — Complete Solutions (`solutions.md`)

**Branch**: [`03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank`](../README.md)  
**Problem Set**: [`problems.md`](./problems.md) | **Hints**: [`hints.md`](./hints.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity derivations, and 15 self-contained runnable Python verifications across Levels 0–6.

---

## Level 0 — Foundational Comprehension & Trace (1 Problem)

### Solution 1: Determinant vs. Permanent Evaluation & Modulo-2 Parity Trace <a id="solution-1"></a>
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Exact hand enumeration of all $6$ permutations of $S_3$, proving $\det(A) = 9$, $\operatorname{perm}(A) = 21$, and $\det(A) \equiv \operatorname{perm}(A) \pmod 2$.

#### 1. Mathematical Derivation & Proof
1. **Listing All $3! = 6$ Permutation Products**:
   For $A = \begin{pmatrix} 1 & 2 & 0 \\ 3 & -1 & 4 \\ 2 & 0 & 1 \end{pmatrix}$:
   - $\sigma = (1, 2, 3)$ (even, $+1$): $1 \cdot (-1) \cdot 1 = -1$.
   - $\sigma = (2, 3, 1)$ (even, $+1$): $2 \cdot 4 \cdot 2 = 16$.
   - $\sigma = (3, 1, 2)$ (even, $+1$): $0 \cdot 3 \cdot 0 = 0$.
   - $\sigma = (1, 3, 2)$ (odd, $-1$): $1 \cdot 4 \cdot 0 = 0$.
   - $\sigma = (2, 1, 3)$ (odd, $-1$): $2 \cdot 3 \cdot 1 = 6$.
   - $\sigma = (3, 2, 1)$ (odd, $-1$): $0 \cdot (-1) \cdot 2 = 0$.
2. **Computing Determinant vs. Permanent & Parity**:
   $$\det(A) = (+1)(-1) + (+1)(16) - (+1)(6) = 9, \qquad \operatorname{perm}(A) = (-1) + 16 + 6 = 21.$$
   Since $9 \equiv 1 \pmod 2$ and $21 \equiv 1 \pmod 2$, $\det(A) \equiv \operatorname{perm}(A) \pmod 2$ holds because $+1 \equiv -1 \pmod 2$ on every $\operatorname{sgn}(\sigma)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Direct Leibniz enumeration takes $\Theta(n! \cdot n)$ operations ($O(1)$ for $n = 3$).
- **Space Complexity**: $O(n^2)$ matrix storage.

#### 3. Verification & Trace Implementation
```python
import itertools

def verify_solution_1():
    A = [[1, 2, 0], [3, -1, 4], [2, 0, 1]]
    n = len(A)
    det_val = 0
    perm_val = 0
    for sigma in itertools.permutations(range(n)):
        inversions = sum(1 for i in range(n) for j in range(i + 1, n) if sigma[i] > sigma[j])
        sgn = -1 if inversions % 2 else 1
        prod = 1
        for i in range(n):
            prod *= A[i][sigma[i]]
        det_val += sgn * prod
        perm_val += prod
    assert det_val == 9
    assert perm_val == 21
    assert det_val % 2 == perm_val % 2 == 1

verify_solution_1()
```

---

## Level 1 — Direct Algorithmic Tracing & Baseline Implementation (1 Problem)

### Solution 2: Baur–Strassen Reverse-Mode Partial Derivatives Trace <a id="solution-2"></a>
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Complete reverse-mode adjoint trace confirming exact $\nabla f(2, 3, -1)$ within gate bound $\le 5L = 25$.

#### 1. Mathematical Derivation & Proof
1. **Forward Evaluation at $(x_1, x_2, x_3) = (2, 3, -1)$**:
   $$g_1 = 2 \cdot 3 = 6, \quad g_2 = 6 + (-1) = 5, \quad g_3 = 3 \cdot (-1) = -3, \quad g_4 = 2 + (-3) = -1, \quad g_5 = 5 \cdot (-1) = -5.$$
2. **Reverse-Mode Adjoints ($u_k = \partial f / \partial g_k$)**:
   - $u_5 = 1$.
   - Since $g_5 = g_2 \cdot g_4$: $u_2 = u_5 \cdot g_4 = -1$ and $u_4 = u_5 \cdot g_2 = 5$.
   - Since $g_4 = x_1 + g_3$: $\frac{\partial f}{\partial x_1} \mathrel{+}= u_4 = 5$, and $u_3 = u_4 = 5$.
   - Since $g_3 = x_2 \cdot x_3$: $\frac{\partial f}{\partial x_2} \mathrel{+}= u_3 x_3 = 5(-1) = -5$, and $\frac{\partial f}{\partial x_3} \mathrel{+}= u_3 x_2 = 5(3) = 15$.
   - Since $g_2 = g_1 + x_3$: $u_1 = u_2 = -1$, and $\frac{\partial f}{\partial x_3} \mathrel{+}= u_2 = -1$.
   - Since $g_1 = x_1 \cdot x_2$: $\frac{\partial f}{\partial x_1} \mathrel{+}= u_1 x_2 = (-1)(3) = -3$, and $\frac{\partial f}{\partial x_2} \mathrel{+}= u_1 x_1 = (-1)(2) = -2$.
   Summing gives $\nabla f(2, 3, -1) = (5 - 3,\; -5 - 2,\; 15 - 1) = (2, -7, 14)$.
3. **Gate Budget**: Forward circuit has $L = 5$ gates ($3$ mults, $2$ adds). Backward pass creates $3 \times 2 = 6$ mults and $3$ nontrivial additions, giving $5 + 9 = 14 \le 5(5) = 25$ total gates. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(L)$ arithmetic operations (independent of $n$).
- **Space Complexity**: $O(L)$ intermediate gate wires.

#### 3. Verification & Trace Implementation
```python
def verify_solution_2():
    x1, x2, x3 = 2, 3, -1
    g1 = x1 * x2
    g2 = g1 + x3
    g3 = x2 * x3
    g4 = x1 + g3
    g5 = g2 * g4

    u5 = 1
    u2 = u5 * g4
    u4 = u5 * g2
    u3 = u4
    u1 = u2
    df_dx1 = u4 + u1 * x2
    df_dx2 = u3 * x3 + u1 * x1
    df_dx3 = u3 * x2 + u2

    assert g5 == -5
    assert (df_dx1, df_dx2, df_dx3) == (2, -7, 14)

    # Direct algebraic expansion check: f = x1^2 x2 + x1 x2^2 x3 + x1 x3 + x2 x3^2
    assert df_dx1 == 2 * x1 * x2 + (x2 ** 2) * x3 + x3
    assert df_dx2 == (x1 ** 2) + 2 * x1 * x2 * x3 + (x3 ** 2)
    assert df_dx3 == x1 * (x2 ** 2) + x1 + 2 * x2 * x3

verify_solution_2()
```

---

## Level 2 — Core Algorithmic Design & Intermediate Proofs (4 Problems)

### Solution 3: Strassen Rank-7 Tensor Verification over Non-Commutative Blocks <a id="solution-3"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Exact $64$-entry tensor check of $(U, V, W) = \langle 2,2,2\rangle$ over $\mathbb{Q}$ and recursive $8\times 8$ Strassen matrix multiplication test.

#### 1. Mathematical Derivation & Proof
1. **Factor Matrices $(U, V, W) \in \{-1, 0, 1\}^{4 \times 7}$**:
   Ordering rows as $(11, 12, 21, 22)$ and columns $M_1, \dots, M_7$:
   $$U = \begin{pmatrix}
   1 & 0 & 1 & 0 & 1 & -1 & 0 \\
   0 & 0 & 0 & 0 & 1 & 0 & 1 \\
   0 & 1 & 0 & 0 & 0 & 1 & 0 \\
   1 & 1 & 0 & 1 & 0 & 0 & -1
   \end{pmatrix}, \quad
   V = \begin{pmatrix}
   1 & 1 & 0 & -1 & 0 & 1 & 0 \\
   0 & 0 & 1 & 0 & 0 & 1 & 0 \\
   0 & 0 & 0 & 1 & 0 & 0 & 1 \\
   1 & 0 & -1 & 0 & 1 & 0 & 1
   \end{pmatrix}, \quad
   W = \begin{pmatrix}
   1 & 0 & 0 & 1 & -1 & 0 & 1 \\
   0 & 0 & 1 & 0 & 1 & 0 & 0 \\
   0 & 1 & 0 & 1 & 0 & 0 & 0 \\
   1 & -1 & 1 & 0 & 0 & 1 & 0
   \end{pmatrix}.$$
2. **Non-Commutativity Invariance**:
   Each $M_\ell = \big(\sum_a U_{a,\ell} A_a\big) \cdot \big(\sum_b V_{b,\ell} B_b\big)$ multiplies a left $R$-linear combination of blocks of $A$ on the **left** by a right $R$-linear combination of blocks of $B$ on the **right**. Thus every cross-term preserves the exact order $A_a B_b$, and when $\sum_\ell U_{a,\ell} V_{b,\ell} W_{c,\ell} = \langle 2,2,2\rangle_{a,b,c}$, the decomposition holds over every non-commutative ring (including $M_{n/2}(\mathbb{F})$!). $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $T(n) = 7 T(n/2) + \Theta(n^2) = \Theta(n^{\log_2 7}) \approx O(n^{2.807355})$ by Case 1 of the Master Theorem.
- **Space Complexity**: $O(n^2)$ working sub-blocks.

#### 3. Verification & Trace Implementation
```python
from fractions import Fraction
import random

def verify_solution_3():
    U = [
        [1, 0, 1, 0, 1, -1, 0],
        [0, 0, 0, 0, 1, 0, 1],
        [0, 1, 0, 0, 0, 1, 0],
        [1, 1, 0, 1, 0, 0, -1],
    ]
    V = [
        [1, 1, 0, -1, 0, 1, 0],
        [0, 0, 1, 0, 0, 1, 0],
        [0, 0, 0, 1, 0, 0, 1],
        [1, 0, -1, 0, 1, 0, 1],
    ]
    W = [
        [1, 0, 0, 1, -1, 0, 1],
        [0, 0, 1, 0, 1, 0, 0],
        [0, 1, 0, 1, 0, 0, 0],
        [1, -1, 1, 0, 0, 1, 0],
    ]
    # Check all 64 tensor entries against <2, 2, 2>
    for i in range(2):
        for k1 in range(2):
            a = 2 * i + k1
            for k2 in range(2):
                for j in range(2):
                    b = 2 * k2 + j
                    for ci in range(2):
                        for cj in range(2):
                            c = 2 * ci + cj
                            expected = Fraction(1 if (i == ci and j == cj and k1 == k2) else 0)
                            actual = sum(Fraction(U[a][r]) * V[b][r] * W[c][r] for r in range(7))
                            assert actual == expected

    def add_mat(X, Y, sign=1):
        return [[X[i][j] + sign * Y[i][j] for j in range(len(X))] for i in range(len(X))]

    def strassen(X, Y):
        n = len(X)
        if n == 1:
            return [[X[0][0] * Y[0][0]]]
        m = n // 2
        A11 = [r[:m] for r in X[:m]]; A12 = [r[m:] for r in X[:m]]
        A21 = [r[:m] for r in X[m:]]; A22 = [r[m:] for r in X[m:]]
        B11 = [r[:m] for r in Y[:m]]; B12 = [r[m:] for r in Y[:m]]
        B21 = [r[:m] for r in Y[m:]]; B22 = [r[m:] for r in Y[m:]]
        M1 = strassen(add_mat(A11, A22), add_mat(B11, B22))
        M2 = strassen(add_mat(A21, A22), B11)
        M3 = strassen(A11, add_mat(B12, B22, -1))
        M4 = strassen(A22, add_mat(B21, B11, -1))
        M5 = strassen(add_mat(A11, A12), B22)
        M6 = strassen(add_mat(A21, A11, -1), add_mat(B11, B12))
        M7 = strassen(add_mat(A12, A22, -1), add_mat(B21, B22))
        C11 = add_mat(add_mat(M1, M4), add_mat(M7, M5, -1))
        C12 = add_mat(M3, M5)
        C21 = add_mat(M2, M4)
        C22 = add_mat(add_mat(M1, M2, -1), add_mat(M3, M6))
        return [C11[i] + C12[i] for i in range(m)] + [C21[i] + C22[i] for i in range(m)]

    rng = random.Random(2603)
    X8 = [[rng.randint(-5, 5) for _ in range(8)] for _ in range(8)]
    Y8 = [[rng.randint(-5, 5) for _ in range(8)] for _ in range(8)]
    C_str = strassen(X8, Y8)
    C_ref = [[sum(X8[i][k] * Y8[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
    assert C_str == C_ref

verify_solution_3()
```

---

### Solution 4: Bini's Rank-5 Border-Rank Approximation of $\langle 2,2,2\rangle_{\text{partial}}$ <a id="solution-4"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Exact symbolic error coefficient proof and linear $O(\varepsilon)$ convergence check over `Fraction`.

#### 1. Mathematical Derivation & Proof
Expanding the five products in powers of $\varepsilon$:
- $P_1 = x_{12} y_{21} + \varepsilon (x_{22} y_{21})$,
- $P_2 = x_{11} y_{11} + \varepsilon (x_{11} y_{12})$,
- $P_3 = x_{12}(y_{11} + y_{21}) + \varepsilon (x_{12} y_{22})$,
- $P_4 = (x_{11} + x_{12}) y_{11} + \varepsilon (x_{21} y_{11})$,
- $P_5 = x_{12} y_{11} + \varepsilon (x_{12} y_{22} + x_{21} y_{11}) + \varepsilon^2 (x_{21} y_{22})$.

Combining them yields:
1. $\tilde{z}_{11}(\varepsilon) = P_1 + P_2 = (x_{11} y_{11} + x_{12} y_{21}) + \varepsilon(x_{22} y_{21} + x_{11} y_{12})$.
2. $\tilde{z}_{12}(\varepsilon) = \frac{P_2 + P_5 - P_4}{\varepsilon} = (x_{11} y_{12} + x_{12} y_{22}) + \varepsilon(x_{21} y_{22})$.
3. $\tilde{z}_{21}(\varepsilon) = \frac{P_1 + P_5 - P_3}{\varepsilon} = (x_{21} y_{11} + x_{22} y_{21}) + \varepsilon(x_{21} y_{22})$.

All $\varepsilon^{-1}$ poles vanish identically (`P2_0 + P5_0 - P4_0 = 0` and `P1_0 + P5_0 - P3_0 = 0`), leaving exact $O(\varepsilon)$ truncation errors. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $5$ scalar multiplications per $\langle 2,2,2\rangle_{\text{partial}}$ block; polynomial interpolation removes $\varepsilon$ across $T^{\otimes k}$ with only $\operatorname{poly}(k)$ overhead.
- **Space Complexity**: $O(1)$ registers per block.

#### 3. Verification & Trace Implementation
```python
from fractions import Fraction

def verify_solution_4():
    X = [[Fraction(2), Fraction(3)], [Fraction(5), Fraction(7)]]
    Y = [[Fraction(11), Fraction(13)], [Fraction(17), Fraction(19)]]
    z11_ex = X[0][0] * Y[0][0] + X[0][1] * Y[1][0]
    z12_ex = X[0][0] * Y[0][1] + X[0][1] * Y[1][1]
    z21_ex = X[1][0] * Y[0][0] + X[1][1] * Y[1][0]

    prev_err = None
    for exp in (1, 2, 3, 4):
        eps = Fraction(1, 10 ** exp)
        P1 = (X[0][1] + eps * X[1][1]) * Y[1][0]
        P2 = X[0][0] * (Y[0][0] + eps * Y[0][1])
        P3 = X[0][1] * (Y[0][0] + Y[1][0] + eps * Y[1][1])
        P4 = (X[0][0] + X[0][1] + eps * X[1][0]) * Y[0][0]
        P5 = (X[0][1] + eps * X[1][0]) * (Y[0][0] + eps * Y[1][1])
        z11 = P1 + P2
        z12 = (P2 + P5 - P4) / eps
        z21 = (P1 + P5 - P3) / eps
        e11 = z11 - z11_ex
        e12 = z12 - z12_ex
        e21 = z21 - z21_ex
        assert e11 == eps * (X[1][1] * Y[1][0] + X[0][0] * Y[0][1])
        assert e12 == eps * X[1][0] * Y[1][1]
        assert e21 == eps * X[1][0] * Y[1][1]
        if prev_err is not None:
            assert e11 * 10 == prev_err
        prev_err = e11

verify_solution_4()
```

---

### Solution 5: Ryser's Inclusion-Exclusion Permanent Formula <a id="solution-5"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Binomial-cancellation proof of Ryser's identity and exact check against $n!$ summation for $n=4, 5$.

#### 1. Mathematical Derivation & Proof
Expanding the inner product for fixed $S \subseteq [n]$ yields $\prod_{i=1}^n \sum_{j \in S} A_{ij} = \sum_{f: [n] \to S} \prod_{i=1}^n A_{i, f(i)}$. Reversing the order of summation over all functions $f: [n] \to [n]$ with image $I = f([n])$ of size $m = |I|$:
$$\sum_{\emptyset \neq S \subseteq [n]} (-1)^{n - |S|} \prod_{i=1}^n \sum_{j \in S} A_{ij} = \sum_{f: [n] \to [n]} \left(\prod_{i=1}^n A_{i, f(i)}\right) \sum_{I \subseteq S \subseteq [n]} (-1)^{n - |S|}.$$
For any $f$ with $m < n$, there are $\binom{n-m}{k-m}$ subsets $S \supseteq I$ of size $k$, so the inner coefficient equals $(-1)^{n-m}\sum_{r=0}^{n-m}(-1)^r \binom{n-m}{r} = (-1)^{n-m}(1-1)^{n-m} = 0$. For bijections ($m = n$), only $S = [n]$ contributes $(-1)^0 = 1$, leaving $\sum_{\sigma \in S_n} \prod_{i=1}^n A_{i,\sigma(i)} = \operatorname{perm}(A)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Naive subset evaluation takes $\Theta(n^2 2^n)$; stepping through subsets in Binary Reflected Gray Code flips $1$ column at a time, updating all $n$ row sums in $\Theta(n)$ per step for $\Theta(n 2^n)$ total operations (exponentially faster than $\Theta(n \cdot n!)$).
- **Space Complexity**: $O(n)$ row-sum array.

#### 3. Verification & Trace Implementation
```python
import itertools
import random

def verify_solution_5():
    def ryser(A):
        n = len(A)
        total = 0
        for mask in range(1, 1 << n):
            prod = 1
            for i in range(n):
                prod *= sum(A[i][j] for j in range(n) if (mask >> j) & 1)
            total += prod if (n - mask.bit_count()) % 2 == 0 else -prod
        return total

    def brute_perm(A):
        n = len(A)
        ans = 0
        for p in itertools.permutations(range(n)):
            prod = 1
            for i in range(n):
                prod *= A[i][p[i]]
            ans += prod
        return ans

    rng = random.Random(2605)
    for n in (4, 5):
        A = [[rng.randint(-4, 4) for _ in range(n)] for _ in range(n)]
        assert ryser(A) == brute_perm(A)

verify_solution_5()
```

---

### Solution 6: Schwartz–Zippel Induction & Finite-Field Error Tightness <a id="solution-6"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Complete inductive proof of $\Pr[P(\vec{r})=0] \le d/|S|$ and exact root enumeration over $\mathbb{F}_p^3$.

#### 1. Mathematical Derivation & Proof
1. **Induction on $n$**: Base case $n = 1$ holds because a nonzero degree-$d$ univariate polynomial over field $\mathbb{F}$ has $\le d$ roots. For $n > 1$, write $P(x_1, \dots, x_n) = \sum_{i=0}^k x_1^i P_i(x_2, \dots, x_n)$ with $P_k \not\equiv 0$ and $\deg(P_k) \le d - k$. By the inductive hypothesis, $\Pr[P_k(\vec{r}_{2..n}) = 0] \le \frac{d-k}{|S|}$, and conditioned on $P_k(\vec{r}_{2..n}) \neq 0$, $P(x_1, \vec{r}_{2..n})$ has degree $k$ in $x_1$ and thus $\le k/|S|$ root probability. Total probability $\le \frac{d-k}{|S|} + \frac{k}{|S|} = \frac{d}{|S|}$.
2. **Tightness**: For $d \le |S|$ and distinct $s_1, \dots, s_d \in S$, $P(x_1, \dots, x_n) = \prod_{i=1}^d (x_1 - s_i)$ has exact zero fraction $d |S|^{n-1} / |S|^n = d / |S|$. For $Q(x_1, x_2, x_3) = (x_1 - x_2)(x_2 - x_3)(x_3 - x_1)$ over $\mathbb{F}_p$, $Q$ vanishes whenever two coordinates coincide, leaving $p(p-1)(p-2)$ nonzeros and exact zero fraction $1 - \frac{(p-1)(p-2)}{p^2} = \frac{3p - 2}{p^2} < \frac{3}{p}$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(s)$ arithmetic operations per evaluation of a size-$s$ circuit $C$.
- **Space Complexity**: $O(s)$ circuit evaluation buffer.

#### 3. Verification & Trace Implementation
```python
def verify_solution_6():
    for p in (5, 7, 11):
        zeros = 0
        for x1 in range(p):
            for x2 in range(p):
                for x3 in range(p):
                    val = ((x1 - x2) * (x2 - x3) * (x3 - x1)) % p
                    if val == 0:
                        zeros += 1
        frac = zeros / (p ** 3)
        expected = (3 * p - 2) / (p ** 2)
        assert abs(frac - expected) < 1e-12
        assert frac <= 3.0 / p

verify_solution_6()
```

---

## Level 3 — Intermediate Synthesis & Structural Analysis (2 Problems)

### Solution 7: Division-Free Berkowitz Determinant & Samuelson–Toeplitz Recurrence <a id="solution-7"></a>
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Derivation of $T^{(n)}$ via Schur complement Laurent expansion and exact $4\times 4$ division-free check (including zero-pivot matrices).

#### 1. Mathematical Derivation & Proof
Write $x I_n - A = \begin{pmatrix} x - a_{11} & -R \\ -C & x I_{n-1} - M \end{pmatrix}$. Over the Laurent series ring $\mathcal{R}((x^{-1}))$, $(x I_{n-1} - M)^{-1} = \sum_{k=0}^\infty M^k x^{-(k+1)}$, and the block Schur complement determinant identity gives:
$$p_A(x) = \det(x I_n - A) = p_M(x) \cdot \left( x - a_{11} - \sum_{k=0}^\infty (R M^k C) x^{-(k+1)} \right).$$
Because $p_A(x)$ is a polynomial of degree $n$ in $x$, all strictly negative powers $x^{-m}$ ($m \ge 1$) vanish identically in the product! Matching coefficients of $x^{n - i}$ ($i = 0, \dots, n$) in $p_A(x) = \sum_{i=0}^n c_i^{(A)} x^{n-i}$ from $p_M(x) = \sum_{j=0}^{n-1} c_j^{(M)} x^{n-1-j}$ yields:
$$c_i^{(A)} = c_i^{(M)} - a_{11} c_{i-1}^{(M)} - \sum_{k=0}^{i-2} (R M^k C) c_{i-2-k}^{(M)},$$
which is precisely $\vec{c}(p_A) = T^{(n)} \vec{c}(p_M)$ with $(n+1)\times n$ lower-triangular Toeplitz column $(1, -a_{11}, -RC, \dots, -RM^{n-2}C)^T$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(n^4)$ sequential division-free ring operations ($O(\log^2 n)$ parallel depth via balanced matrix product tree over $T^{(n)} \cdots T^{(1)}$).
- **Space Complexity**: $O(n^3)$ intermediate Toeplitz factors.

#### 3. Verification & Trace Implementation
```python
def verify_solution_7():
    def mat_mul(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]

    def berkowitz_charpoly(A):
        n = len(A)
        if n == 0:
            return [1]
        if n == 1:
            return [1, -A[0][0]]
        a00 = A[0][0]
        R = [A[0][1:]]
        C = [[A[i][0]] for i in range(1, n)]
        M = [row[1:] for row in A[1:]]
        p_M = berkowitz_charpoly(M)
        col0 = [1, -a00]
        cur_C = C
        for _ in range(2, n + 1):
            col0.append(-sum(R[0][j] * cur_C[j][0] for j in range(n - 1)))
            cur_C = mat_mul(M, cur_C)
        res = [0] * (n + 1)
        for i in range(n + 1):
            for j in range(min(i + 1, n)):
                res[i] += col0[i - j] * p_M[j]
        return res

    # Singular-leading-minor matrix (a00 = 0, top-left 2x2 is zero!) where naive LU fails
    A4 = [
        [0, 0, 3, -1],
        [0, 0, 2, 5],
        [1, 4, 0, 2],
        [-2, 1, 3, 0],
    ]
    cp = berkowitz_charpoly(A4)
    det_berk = ((-1) ** 4) * cp[-1]
    # Note block form [[0, B], [C, D]] => det(A4) = det(-B C)? Actually det([[0,B],[C,D]]) = (-1)^2 det(B) det(C)!
    # det(B) = 3*5 - (-1)*2 = 17; det(C) = 1*1 - 4*(-2) = 9 => det = 17 * 9 = 153!
    assert det_berk == 153
    # Also check trace = 0 => cp[1] == 0
    assert cp[1] == 0

verify_solution_7()
```

---

### <a id="solution-8"></a>Solution 8: Strict Border-Rank Separation on the $W$-State Tensor
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Complete matrix-pencil rank proof ($R(T_W) = 3$) and exact rational border-rank-2 convergence check.

#### 1. Mathematical Derivation & Proof
1. **$\underline{R}(T_W) = 2$**: Write $T_\varepsilon = \frac{1}{\varepsilon}\big((e_1 + \varepsilon e_2)^{\otimes 3} - e_1^{\otimes 3}\big) = T_W + \varepsilon(e_1 \otimes e_2 \otimes e_2 + e_2 \otimes e_1 \otimes e_2 + e_2 \otimes e_2 \otimes e_1) + \varepsilon^2 e_2^{\otimes 3}$. Since $T_\varepsilon$ is a sum of $2$ rank-1 tensors and $\lim_{\varepsilon \to 0} T_\varepsilon = T_W$, $\underline{R}(T_W) \le 2$. Because slice $S_1 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ has rank $2$, $\underline{R}(T_W) \ge 2$, so $\underline{R}(T_W) = 2$.
2. **$R(T_W) = 3$**: Suppose $T_W = u_1 \otimes v_1 \otimes w_1 + u_2 \otimes v_2 \otimes w_2$. The $z$-slices $S_1 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $S_2 = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ both lie in $\operatorname{span}\{u_1 v_1^T, u_2 v_2^T\}$. Since $\operatorname{rank}(S_1) = 2$, $S_1 = a \, u_1 v_1^T + b \, u_2 v_2^T$ with $a, b \neq 0$. Next $S_2 = c_1 u_1 v_1^T + c_2 u_2 v_2^T$ has rank $1$; because $u_1, u_2$ and $v_1, v_2$ are each linearly independent, a linear combination $c_1 u_1 v_1^T + c_2 u_2 v_2^T$ has rank $2$ whenever $c_1, c_2 \neq 0$, forcing $c_1 = 0$ or $c_2 = 0$ (say $c_2 = 0$, so $S_2 = c_1 u_1 v_1^T$). Then $S_1 - (a/c_1) S_2 = b \, u_2 v_2^T$ would have rank $1$, contradicting $\det(S_1 - \alpha S_2) = \det\begin{pmatrix} -\alpha & 1 \\ 1 & 0 \end{pmatrix} = -1 \neq 0$ for every $\alpha \in \mathbb{F}$! Since $T_W$ trivially has $3$ rank-1 terms, $R(T_W) = 3$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $2$ rank-1 terms for $\underline{R}(T_W)$ vs. $3$ for exact $R(T_W)$.
- **Space Complexity**: $O(1)$ vectors.

#### 3. Verification & Trace Implementation
```python
from fractions import Fraction

def verify_solution_8():
    x1, x2 = Fraction(2), Fraction(5)
    y1, y2 = Fraction(3), Fraction(7)
    z1, z2 = Fraction(11), Fraction(13)
    exact = x1 * y1 * z2 + x1 * y2 * z1 + x2 * y1 * z1
    c1 = x1 * y2 * z2 + x2 * y1 * z2 + x2 * y2 * z1
    c2 = x2 * y2 * z2
    errs = []
    for k in (1, 2, 3):
        eps = Fraction(1, 10 ** k)
        approx = ((x1 + eps * x2) * (y1 + eps * y2) * (z1 + eps * z2) - x1 * y1 * z1) / eps
        err = approx - exact
        assert err == eps * c1 + (eps ** 2) * c2
        errs.append(err)
    assert errs[2] < errs[1] < errs[0]
    assert abs(float(errs[1] / errs[2]) - 10.0) < 0.1

verify_solution_8()
```

---

## Level 4 — Advanced Reductions, Approximation & Operator Analysis (3 Problems)

### <a id="solution-9"></a>Solution 9: Schönhage's Asymptotic Sum Inequality & Rectangular Matrix Bounds
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Derivation of $\sum (n_i m_i p_i)^{\omega/3} \le r$ and numerical solver verifying Bini ($\le 2.7799$) and Schönhage ($\le 2.548$).

#### 1. Mathematical Derivation & Proof
1. **Asymptotic Sum Inequality**: Raise $T = \bigoplus_{i=1}^s \langle n_i, m_i, p_i \rangle$ to the $k$-th Kronecker power $T^{\otimes k}$ and take the cyclic product of $3$ rotations to turn each rectangular block $\langle N_{\vec{k}}, M_{\vec{k}}, P_{\vec{k}} \rangle$ into a square block $\langle Q_{\vec{k}}, Q_{\vec{k}}, Q_{\vec{k}} \rangle$ with $Q_{\vec{k}} = \prod_i (n_i m_i p_i)^{k_i}$. For multinomial vector $\vec{k} \approx k \vec{\alpha}$ ($\sum \alpha_i = 1$), there are $B_{\vec{k}} = \binom{k}{k_1, \dots, k_s}^3$ identical square blocks inside border rank $r^{3k}$, and removing $\varepsilon$-error degree adds only $\operatorname{poly}(k)$. Recursive evaluation across $B_{\vec{k}}$ blocks yields $B_{\vec{k}} \cdot Q_{\vec{k}}^{\omega/3} \le \operatorname{poly}(k) r^{3k}$. Taking the $3k$-th root and letting $k \to \infty$ gives $\prod_{i=1}^s (\alpha_i^{-1} (n_i m_i p_i)^{\omega/3})^{\alpha_i} \le r$; maximizing over $\alpha_i = (n_i m_i p_i)^{\omega/3} / \sum_j (n_j m_j p_j)^{\omega/3}$ collapses the geometric mean to $\sum_{i=1}^s (n_i m_i p_i)^{\omega/3} \le r$.
2. **Classic Bounds**:
   - Bini et al. (1979): $\underline{R}(\langle 3, 2, 2 \rangle) \le 10 \implies 12^{\omega/3} \le 10 \implies \omega \le 3\log_{12} 10 \approx 2.779885$.
   - Schönhage (1981): $\underline{R}(\langle 4, 1, 4 \rangle \oplus \langle 1, 9, 1 \rangle) \le 17 \implies 16^{\omega/3} + 9^{\omega/3} \le 17$, yielding $\omega \le 2.5479 < 2.548$ (generalizing via $\underline{R}(\langle e, 1, e \rangle \oplus \langle 1, (e-1)^2, 1 \rangle) \le e^2 + 1$). $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\log(1/\delta))$ bisection steps to solve $\sum_i (n_i m_i p_i)^{\tau/3} = r$.
- **Space Complexity**: $O(1)$.

#### 3. Verification & Trace Implementation
```python
import math

def verify_solution_9():
    def solve_schonhage(shapes, rank_r):
        lo, hi = 2.0, 3.0
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            val = sum((n * m * p) ** (mid / 3.0) for n, m, p in shapes)
            if val > rank_r:
                hi = mid
            else:
                lo = mid
        return 0.5 * (lo + hi)

    w_bini = solve_schonhage([(3, 2, 2)], 10)
    assert abs(w_bini - 3.0 * math.log(10) / math.log(12)) < 1e-12
    assert w_bini < 2.7799

    # Schonhage 1981: <e, 1, e> + <1, (e-1)^2, 1> has border rank e^2 + 1!
    # Check e = 4: <4, 1, 4> (+) <1, 9, 1> with border rank 17:
    w_schonhage = solve_schonhage([(4, 1, 4), (1, 9, 1)], 17)
    assert w_schonhage < 2.548
    # Note: e = 4 gives 2.5479...; check e = 5 (<5,1,5> (+) <1,16,1>, rank 26)
    w_e5 = solve_schonhage([(5, 1, 5), (1, 16, 1)], 26)
    assert 2.54 < w_e5 < 2.57

verify_solution_9()
```

---

### <a id="solution-10"></a>Solution 10: Strassen Homogenization & Monomial Degree Extraction
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Proof of $(D+1)^2 s$ homogeneous size bound and exact DAG homogenizer verification on $(1 + x_1 + x_2 x_3)^3$.

#### 1. Mathematical Derivation & Proof
Replace every gate $g$ in circuit $C$ with a vector of $D+1$ wires $(g^{(0)}, \dots, g^{(D)})$ representing the degree-$k$ homogeneous part of the polynomial at $g$ (for $k = 0, \dots, D$).
- Input constant $c$: $c^{(0)} = c$, $c^{(k)} = 0$ ($k \ge 1$). Input variable $x_i$: $x_i^{(1)} = x_i$, $x_i^{(k)} = 0$ ($k \neq 1$).
- Linear gate $g = \alpha u + \beta v$: $g^{(k)} = \alpha u^{(k)} + \beta v^{(k)}$ uses $\le D+1$ additions.
- Multiplication gate $g = u \cdot v$: $g^{(k)} = \sum_{i=0}^k u^{(i)} \cdot v^{(k-i)}$ uses $\frac{(D+1)(D+2)}{2}$ multiplications and $\frac{D(D+1)}{2}$ additions, totaling $(D+1)^2$ gates per original gate, hence size $\le (D+1)^2 s$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(D^2 s)$ gates in the homogenized DAG.
- **Space Complexity**: $O(D s)$ wires.

#### 3. Verification & Trace Implementation
```python
def verify_solution_10():
    # Homogenize P(x1, x2, x3) = (1 + x1 + x2*x3)^3 up to degree D = 6
    # Circuit nodes: ('const', c), ('var', name), ('add', u, v), ('mul', u, v)
    gates = [
        ("const", 1),          # 0: 1
        ("var", "x1"),         # 1: x1
        ("var", "x2"),         # 2: x2
        ("var", "x3"),         # 3: x3
        ("mul", 2, 3),         # 4: x2*x3
        ("add", 0, 1),         # 5: 1 + x1
        ("add", 5, 4),         # 6: 1 + x1 + x2*x3
        ("mul", 6, 6),         # 7: s^2
        ("mul", 7, 6),         # 8: s^3
    ]
    D = 6
    x = {"x1": 2, "x2": 3, "x3": 5}
    hom = []
    for g in gates:
        vec = [0] * (D + 1)
        if g[0] == "const":
            vec[0] = g[1]
        elif g[0] == "var":
            vec[1] = x[g[1]]
        elif g[0] == "add":
            u, v = hom[g[1]], hom[g[2]]
            vec = [u[k] + v[k] for k in range(D + 1)]
        elif g[0] == "mul":
            u, v = hom[g[1]], hom[g[2]]
            for i in range(D + 1):
                for j in range(D + 1 - i):
                    vec[i + j] += u[i] * v[j]
        hom.append(vec)

    comps = hom[-1]
    # Exact expansion of (1 + x1 + x2*x3)^3 by total degree d=0..6:
    # d=0: 1
    # d=1: 3*x1
    # d=2: 3*x1^2 + 3*x2*x3
    # d=3: x1^3 + 6*x1*x2*x3
    # d=4: 3*x1^2*x2*x3 + 3*(x2*x3)^2
    # d=5: 3*x1*(x2*x3)^2
    # d=6: (x2*x3)^3
    x1, y = x["x1"], x["x2"] * x["x3"]
    expected = [
        1,
        3 * x1,
        3 * x1**2 + 3 * y,
        x1**3 + 6 * x1 * y,
        3 * (x1**2) * y + 3 * (y**2),
        3 * x1 * (y**2),
        y**3,
    ]
    assert comps == expected
    assert sum(comps) == (1 + x1 + y) ** 3

verify_solution_10()
```

---

### <a id="solution-11"></a>Solution 11: Characteristic-$2$ Collapse & Failure of Valiant's Iff-Gadgets Mod $2$
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Parity proof $\det \equiv \operatorname{perm} \pmod 2$, explanation of Valiant's factor-$4$ iff-gadget annihilation mod $2$, and empirical mod-$2$ vs. mod-$3$ check.

#### 1. Mathematical Derivation & Proof
1. **Modulo-$2$ Collapse**: Since $-1 \equiv +1 \pmod 2$, $\operatorname{sgn}(\sigma) \equiv 1 \pmod 2$ for every $\sigma \in S_n$. Therefore $\det(A) \equiv \sum_{\sigma \in S_n} \prod_{i=1}^n A_{i,\sigma(i)} = \operatorname{perm}(A) \pmod 2$. Combining with Berkowitz (`det_n in VP`), $\operatorname{perm}_n \in \mathbf{VP}$ over $\mathbb{F}_2$ (and every characteristic-$2$ field).
2. **Why Valiant's Reduction Fails in Characteristic $2$**: In Valiant's $\mathbf{VNP}$-hardness proof, each Boolean summation variable $e_r \in \{0,1\}$ is coupled to its negation or duplicate wires via a directed $4$-vertex **iff-gadget** (with internal edge weights $\{-1, +1, +2, +3\}$). Consistent cycle covers crossing both edges simultaneously or neither receive weight $+4$, while inconsistent partial traversals cancel in pairs (`+2 - 2 = 0`). Modulo $2$, $4 \equiv 0 \pmod 2$, collapsing every surviving valid cycle cover to $0$ and destroying the reduction! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(n^3)$ / $O(n^4)$ over $\mathbb{F}_2$ vs. $O(n 2^n)$ over $\mathbb{Z}$ / $\mathbb{F}_3$.
- **Space Complexity**: $O(n^2)$.

#### 3. Verification & Trace Implementation
```python
import itertools
import random

def verify_solution_11():
    def det_and_perm(A):
        n = len(A)
        d, p = 0, 0
        for sigma in itertools.permutations(range(n)):
            inv = sum(1 for i in range(n) for j in range(i + 1, n) if sigma[i] > sigma[j])
            prod = 1
            for i in range(n):
                prod *= A[i][sigma[i]]
            d += (-prod if inv % 2 else prod)
            p += prod
        return d, p

    rng = random.Random(2611)
    saw_mod3_diff = False
    for _ in range(10):
        A = [[rng.randint(-3, 3) for _ in range(5)] for _ in range(5)]
        d, p = det_and_perm(A)
        assert (d - p) % 2 == 0
        if (d - p) % 3 != 0:
            saw_mod3_diff = True
    assert saw_mod3_diff

verify_solution_11()
```

---

## Level 5 — Doctoral-Level Research Preparation (2 Problems)

### <a id="solution-12"></a>Solution 12: Coppersmith–Winograd Tensor ($T_{\text{CW}, q}$) & $\underline{R}(T_{\text{CW}, q}) \le q + 2$ Proof
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Complete polynomial $\varepsilon$-cancellation proof for $\underline{R}(T_{\text{CW}, q}) \le q + 2$ and exact `Fraction` check for $q = 3$.

#### 1. Mathematical Derivation & Proof
Expand the three blocks of $P_\varepsilon(X, Y, Z)$ in powers of $\varepsilon$:
1. *First $q$ rank-1 terms*:
   $$\varepsilon^{-2}\sum_{i=1}^q (x_0 + \varepsilon x_i)(y_0 + \varepsilon y_i)(z_0 + \varepsilon z_i) = q\varepsilon^{-2} x_0 y_0 z_0 + \varepsilon^{-1}(x_0 y_0 S_z + x_0 S_y z_0 + S_x y_0 z_0) + \sum_{i=1}^q (x_0 y_i z_i + x_i y_0 z_i + x_i y_i z_0) + O(\varepsilon),$$
   where $S_x = \sum_{i=1}^q x_i$, $S_y = \sum_{i=1}^q y_i$, $S_z = \sum_{i=1}^q z_i$.
2. *Term $q+1$*:
   $$-\varepsilon^{-3}(x_0 + \varepsilon^2 S_x)(y_0 + \varepsilon^2 S_y)(z_0 + \varepsilon^2 S_z) = -\varepsilon^{-3} x_0 y_0 z_0 - \varepsilon^{-1}(x_0 y_0 S_z + x_0 S_y z_0 + S_x y_0 z_0) + O(\varepsilon).$$
   Notice the $\varepsilon^{-1}$ terms cancel **exactly** with Term $1..q$!
3. *Term $q+2$*:
   $$(\varepsilon^{-3} - q\varepsilon^{-2})(x_0 + \varepsilon^3 x_{q+1})(y_0 + \varepsilon^3 y_{q+1})(z_0 + \varepsilon^3 z_{q+1}) = (\varepsilon^{-3} - q\varepsilon^{-2}) x_0 y_0 z_0 + (x_0 y_0 z_{q+1} + x_0 y_{q+1} z_0 + x_{q+1} y_0 z_0) + O(\varepsilon).$$
   Summing all $q + 2$ rank-1 terms cancels $\varepsilon^{-3} x_0 y_0 z_0$ and $q\varepsilon^{-2} x_0 y_0 z_0$ completely, leaving $T_{\text{CW}, q} + O(\varepsilon)$. Hence $\underline{R}(T_{\text{CW}, q}) \le q + 2$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $q+2$ bilinear multiplications per $T_{\text{CW}, q}$ block.
- **Space Complexity**: $O(q)$ variables.

#### 3. Verification & Trace Implementation
```python
from fractions import Fraction

def verify_solution_12():
    q = 3
    X = [Fraction(2), Fraction(3), Fraction(5), Fraction(7), Fraction(11)]
    Y = [Fraction(13), Fraction(17), Fraction(19), Fraction(23), Fraction(29)]
    Z = [Fraction(31), Fraction(37), Fraction(41), Fraction(43), Fraction(47)]
    T_exact = (
        sum(X[0]*Y[i]*Z[i] + X[i]*Y[0]*Z[i] + X[i]*Y[i]*Z[0] for i in range(1, q + 1))
        + X[0]*Y[0]*Z[q + 1] + X[0]*Y[q + 1]*Z[0] + X[q + 1]*Y[0]*Z[0]
    )
    Sx, Sy, Sz = sum(X[1:q+1]), sum(Y[1:q+1]), sum(Z[1:q+1])
    errs = []
    for k in (2, 4, 6):
        eps = Fraction(1, 10 ** k)
        t1 = sum((X[0] + eps * X[i]) * (Y[0] + eps * Y[i]) * (Z[0] + eps * Z[i]) for i in range(1, q + 1)) / (eps ** 2)
        t2 = -(X[0] + (eps ** 2) * Sx) * (Y[0] + (eps ** 2) * Sy) * (Z[0] + (eps ** 2) * Sz) / (eps ** 3)
        t3 = (1 / (eps ** 3) - q / (eps ** 2)) * (X[0] + (eps ** 3) * X[q + 1]) * (Y[0] + (eps ** 3) * Y[q + 1]) * (Z[0] + (eps ** 3) * Z[q + 1])
        errs.append(abs((t1 + t2 + t3) - T_exact))
    assert errs[1] < errs[0] / 50
    assert errs[2] < errs[1] / 50

verify_solution_12()
```

---

### <a id="solution-13"></a>Solution 13: Partial-Derivative & Shifted-Partial-Derivative Rank Lower Bounds (`LST 2025`)
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Subadditivity + product-gate upper bound proof and $\mathbb{F}_{101}$ shifted-partial rank separation between $\Sigma\Pi\Sigma$ and $e_4(x_1, \dots, x_8)$.

#### 1. Mathematical Derivation & Proof
1. **Subadditivity**: Since $\partial^\alpha(P + Q) = \partial^\alpha P + \partial^\alpha Q$, every basis generator $\vec{x}^\beta \partial^\alpha(P + Q)$ lies in $\mathcal{M}_{k,\ell}(P) + \mathcal{M}_{k,\ell}(Q)$, so $\Gamma_{k,\ell}(P + Q) \le \Gamma_{k,\ell}(P) + \Gamma_{k,\ell}(Q)$.
2. **Depth-2 Product Gate Bound**: For $T = \prod_{j=1}^D L_j(\vec{x})$ where each $L_j$ is affine linear ($\partial_{x_r} L_j \in \mathbb{F}$ is scalar!), applying the Leibniz product rule across $k$ derivatives yields:
   $$\partial^\alpha T \in \operatorname{span}\left\{ \prod_{j \in [D] \setminus S} L_j(\vec{x}) : S \subseteq [D], \; |S| = k \right\}.$$
   There are at most $\binom{D}{k}$ such sub-products, and multiplying by $\binom{n+\ell}{\ell}$ shifts $\vec{x}^\beta$ ($|\beta| \le \ell$) bounds $\Gamma_{k,\ell}(T) \le \binom{D}{k}\binom{n+\ell}{\ell}$. Therefore any depth-3 $\Sigma\Pi\Sigma$ circuit of $s$ product gates has $\Gamma_{k,\ell}(C) \le s \binom{D}{k}\binom{n+\ell}{\ell}$, whereas `LST 2025` lifts this principle to arbitrary constant depth $\Delta$ via set-multilinear word-design relative rank (`DOI: 10.1145/3734215`). $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Computing exact shifted-partial matrix rank over $\mathbb{F}_p$ takes $O(R \cdot M^2)$ Gaussian elimination time.
- **Space Complexity**: $O(R \cdot M)$ monomial table.

#### 3. Verification & Trace Implementation
```python
import itertools

def verify_solution_13():
    MOD = 101
    n = 8
    k, ell = 2, 1

    def eval_shifted_partials_rank(poly_terms):
        # poly_terms: dict mapping tuple(exponents) -> coeff mod MOD
        # Compute k-th order partials (all combinations with replacement of length k)
        def deriv(poly, var_idx):
            out = {}
            for exp, c in poly.items():
                if exp[var_idx] > 0:
                    nexp = list(exp)
                    nexp[var_idx] -= 1
                    t = tuple(nexp)
                    out[t] = (out.get(t, 0) + c * exp[var_idx]) % MOD
            return {t: c for t, c in out.items() if c}

        rows = []
        all_monos = set()
        for alpha in itertools.combinations_with_replacement(range(n), k):
            dpoly = poly_terms
            for v in alpha:
                dpoly = deriv(dpoly, v)
            # shifts of degree <= ell (0 or 1)
            shifts = [None] + list(range(n))
            for sv in shifts:
                row = {}
                for exp, c in dpoly.items():
                    if sv is not None:
                        nexp = list(exp); nexp[sv] += 1; t = tuple(nexp)
                    else:
                        t = exp
                    row[t] = c
                    all_monos.add(t)
                if row:
                    rows.append(row)
        cols = sorted(all_monos)
        col_idx = {m: i for i, m in enumerate(cols)}
        mat = []
        for r in rows:
            vec = [0] * len(cols)
            for m, c in r.items():
                vec[col_idx[m]] = c
            mat.append(vec)
        # Gaussian elimination mod MOD
        rank = 0
        for c in range(len(cols)):
            piv = next((r for r in range(rank, len(mat)) if mat[r][c] != 0), None)
            if piv is None:
                continue
            mat[rank], mat[piv] = mat[piv], mat[rank]
            inv = pow(mat[rank][c], MOD - 2, MOD)
            for j in range(c, len(cols)):
                mat[rank][j] = (mat[rank][j] * inv) % MOD
            for r in range(len(mat)):
                if r != rank and mat[r][c] != 0:
                    f = mat[r][c]
                    for j in range(c, len(cols)):
                        mat[r][j] = (mat[r][j] - f * mat[rank][j]) % MOD
            rank += 1
        return rank

    # Elementary symmetric polynomial e_4(x_0..x_7)
    e4 = {}
    for sub in itertools.combinations(range(n), 4):
        exp = [0] * n
        for idx in sub:
            exp[idx] = 1
        e4[tuple(exp)] = 1

    # Single degree-4 product of linear forms: (x0+x1)(x2+x3)(x4+x5)(x6+x7)
    prod4 = {}
    for a in (0, 1):
        for b in (2, 3):
            for c in (4, 5):
                for d in (6, 7):
                    exp = [0] * n
                    exp[a] += 1; exp[b] += 1; exp[c] += 1; exp[d] += 1
                    prod4[tuple(exp)] = 1

    rk_e4 = eval_shifted_partials_rank(e4)
    rk_prod = eval_shifted_partials_rank(prod4)
    # Theoretical bound for 1 product gate: C(4, 2) * (n + 1) = 6 * 9 = 54
    assert rk_prod <= 54
    assert rk_e4 > rk_prod

verify_solution_13()
```

---

## Level 6 — Frontier Research Challenges (2 Problems)

### <a id="solution-14"></a>Solution 14: Laser Method Barriers (`AFL 2015`, `AW 2018`) & Asymmetric Optimization (`Alman et al. 2025` / `Dupont et al. 2026`)
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Structural barrier derivation plus numerical optimizer computing the 1st-power Coppersmith–Winograd exponent $\omega_{\text{CW}, 1}(q) < 2.388$ at $q = 6$.

#### 1. Mathematical Derivation & Proof
1. **Laser Method on $T_{\text{CW}, q}$ (First Power)**:
   Partition the indices $\{0, \{1..q\}, q+1\}$ into parts $X_0, X_1, X_2$ (weights $0, 1, 2$). Every nonzero triple in $T_{\text{CW}, q}$ has $i + j + k = 2$, splitting into $T_{0,1,1} = \langle 1, 1, q \rangle$, $T_{1,0,1} = \langle 1, q, 1 \rangle$, $T_{1,1,0} = \langle q, 1, 1 \rangle$ (each with frequency $b = \frac{1}{3} - a$), and corners $T_{0,0,2}, T_{0,2,0}, T_{2,0,0} = \langle 1, 1, 1 \rangle$ (each with frequency $a \in (0, 1/3)$). On $T_{\text{CW}, q}^{\otimes N}$, the symmetric marginal distribution is $(p_0, p_1, p_2) = \big(\frac{1}{3} + a,\; \frac{2}{3} - 2a,\; a\big)$ with marginal entropy $H(p_0, p_1, p_2)$. By Coppersmith–Winograd's Salem–Spencer hashing lemma, for $3a \approx 0.048$ ($a \approx 0.016$) at $q = 6$, balancing $2^{H(p_0, p_1, p_2)} \cdot q^{(1/3 - a)\omega} = q + 2$ yields $\omega_{\text{CW}, 1}(6) < 2.38719$ (and squaring to $T_{\text{CW}, 6}^{\otimes 2}$ yields $2.375477$).
2. **Why `AFL 2015` / `AW 2018` Barriers Emerge & How `Alman et al. 2025` / `Dupont et al. 2026` Gain Savings**:
   In `Ambainis–Filmus–Le Gall (2015)` and `Alman–Williams (2018)`, the entropy of the triple-level partition in $T_{\text{CW}, q}^{\otimes k}$ exceeds the entropy of matrix-multiplication triples that can be zeroed without leaving unmatched sub-blocks (creating a wall at $\ge 2.3078$ for classical laser and $> 2.168$ across all CW tensor powers). Allowing **asymmetric** marginal distributions (`Alman et al., SODA 2025`, $\omega < 2.371339$) and differentiable Sinkhorn combination-loss optimization + AlphaEvolve (`[Preprint (arXiv)]` `Dupont et al. 2026`, $\omega < 2.371177$) tightens the conversion of mismatched blocks, though the $2.168$ CW barrier remains unbroken. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(1)$ grid search over the 1-parameter convex entropy optimization for $T_{\text{CW}, q}$.
- **Space Complexity**: $O(1)$.

#### 3. Verification & Trace Implementation
```python
import math

def verify_solution_14():
    def cw1_omega(q):
        best = 3.0
        for step in range(1, 2000):
            a = (step / 2000.0) * (1.0 / 3.0)
            b = 1.0 / 3.0 - a
            p0, p1, p2 = 1.0 / 3.0 + a, 2.0 * b, a
            H_marg = -sum(p * math.log2(p) for p in (p0, p1, p2) if p > 0.0)
            if 2.0 ** H_marg < q + 2:
                w = math.log((q + 2) / (2.0 ** H_marg)) / (b * math.log(q))
                if w < best:
                    best = w
        return best

    w6 = cw1_omega(6)
    assert 2.3870 < w6 < 2.3873
    # Verify monotonic historical descent through Alman et al. (2025) and Dupont et al. (2026 preprint)
    records = [2.807355, 2.779885, 2.5479, 2.375477, 2.372864, 2.3728596, 2.37188, 2.37156, 2.371339, 2.371177]
    assert all(records[i] > records[i + 1] for i in range(len(records) - 1))
    assert records[-2] < 2.37134
    assert records[-1] < 2.37118

verify_solution_14()
```

---

### <a id="solution-15"></a>Solution 15: Kabanets–Impagliazzo PIT Equivalence & GCT Multiplicity vs. Occurrence Obstructions (`BIP 2019`)
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Self-reducible PIT permanent verification algorithm detecting sign bugs and $\mathfrak{sl}_2$ weight-multiplicity vs. support verification.

#### 1. Mathematical Derivation & Proof
1. **Downward Self-Reducibility Verification of $\operatorname{perm}_n$**:
   Assume $\mathrm{PIT} \in \mathrm{P}$ and $\operatorname{perm} \in \mathbf{VP}$. Given an $\mathrm{NP}$ witness consisting of arithmetic circuits $(C_1, \dots, C_n)$ of size $\operatorname{poly}(n)$ where $C_k$ takes $k^2$ variables:
   - Check $C_1(x_{11}) - x_{11} \equiv 0$.
   - For $k = 2, \dots, n$, construct the arithmetic circuit $D_k(X) = C_k(X) - \sum_{j=1}^k X_{1j} C_{k-1}(X_{1,j})$ where $X_{1,j}$ deletes row $1$ and column $j$, and run the deterministic $\mathrm{PIT}$ oracle on $D_k$.
   By induction on $k$, all $n$ checks pass if and only if $C_n \equiv \operatorname{perm}_n$ identically! By Kabanets–Impagliazzo (2004), combining this $\mathrm{NP}^{\mathrm{PIT}}$ permanent certificate with Impagliazzo–Kabanets–Wigderson yields $\mathrm{NEXP} \not\subseteq \mathrm{P/poly}$ or $\operatorname{perm} \notin \mathbf{VP}$.
2. **GCT Multiplicity vs. Occurrence Obstructions (`BIP 2019`)**:
   An **occurrence obstruction** requires an irreducible representation $V_\lambda$ appearing in $\mathbb{C}[\overline{\mathrm{GL}_{m^2}\cdot x_{11}^{m-n}\operatorname{perm}_n}]$ ($m_\lambda(\operatorname{perm}) > 0$) while vanishing completely in $\mathbb{C}[\overline{\mathrm{GL}_{m^2}\cdot \det_m}]$ ($m_\lambda(\det) = 0$). **Bürgisser, Ikenmeyer, and Panova (*J. AMS* 2019, `10.1090/jams/908`)** proved unconditionally that for $m \ge n^{25}$, $m_\lambda(\operatorname{perm}) > 0 \implies m_\lambda(\det) > 0$, eliminating occurrence obstructions and forcing GCT toward exact multiplicity gaps $m_\lambda(\operatorname{perm}) > m_\lambda(\det)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(n)$ PIT oracle invocations for downward-self-reducibility verification.
- **Space Complexity**: $O(n \cdot \operatorname{poly}(n))$ circuit storage.

#### 3. Verification & Trace Implementation
```python
import random

def verify_solution_15():
    MOD = 1000000007
    rng = random.Random(2615)

    def perm_good(A):
        n = len(A)
        if n == 1:
            return A[0][0] % MOD
        total = 0
        for j in range(n):
            minor = [row[:j] + row[j + 1:] for row in A[1:]]
            total = (total + A[0][j] * perm_good(minor)) % MOD
        return total

    def perm_buggy(A):
        n = len(A)
        if n == 1:
            return A[0][0] % MOD
        total = 0
        for j in range(n):
            minor = [row[:j] + row[j + 1:] for row in A[1:]]
            sign = -1 if (n == 3 and j == 2) else 1  # injected algebraic bug at level k=3
            total = (total + sign * A[0][j] * perm_buggy(minor)) % MOD
        return total

    # Downward self-reducibility PIT check at k=3
    def check_dsr(fn_k, fn_km1, k):
        for _ in range(5):
            X = [[rng.randrange(1, MOD) for _ in range(k)] for _ in range(k)]
            lhs = fn_k(X)
            rhs = 0
            for j in range(k):
                minor = [row[:j] + row[j + 1:] for row in X[1:]]
                rhs = (rhs + X[0][j] * fn_km1(minor)) % MOD
            if lhs != rhs:
                return False
        return True

    assert check_dsr(perm_good, perm_good, 3) is True
    assert check_dsr(perm_buggy, perm_good, 3) is False

    # Toy sl_2 plethysm comparison: compare weight multiplicities of Sym^2(Sym^2 C^2) vs Sym^1(Sym^4 C^2)
    # Sym^2(Sym^2): weights of Sym^2 are {+2, 0, -2}; unordered pairs sum to {+4:1, +2:1, 0:2, -2:1, -4:1} -> splits into V_4 + V_0
    # Sym^4 C^2 has weights {+4:1, +2:1, 0:1, -2:1, -4:1} -> same weight support {+4,+2,0,-2,-4}, yet multiplicity at 0 differs (2 vs 1)!
    w_sym2 = [2, 0, -2]
    mult_A = {}
    for i in range(len(w_sym2)):
        for j in range(i, len(w_sym2)):
            w = w_sym2[i] + w_sym2[j]
            mult_A[w] = mult_A.get(w, 0) + 1
    mult_B = {4: 1, 2: 1, 0: 1, -2: 1, -4: 1}
    assert set(mult_A.keys()) == set(mult_B.keys())  # identical weight support (no occurrence obstruction!)
    assert mult_A[0] == 2 > 1 == mult_B[0]          # strict multiplicity separation!

verify_solution_15()
```
