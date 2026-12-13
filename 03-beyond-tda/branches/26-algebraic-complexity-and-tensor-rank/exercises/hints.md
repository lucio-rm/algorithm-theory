# Algebraic Complexity, Arithmetic Circuits & Tensor Rank — Pedagogical Hints (`hints.md`)

**Branch**: [`03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank`](../README.md)  
**Problem Set**: [`problems.md`](./problems.md) | **Solutions**: [`solutions.md`](./solutions.md)

---

## Hint 1: Determinant vs. Permanent Evaluation & Modulo-2 Parity Trace <a id="hint-1"></a>
- **Tier 1 (Conceptual)**: Both $\det(A)$ and $\operatorname{perm}(A)$ sum the exact same $6$ permutation products $\prod_{i=1}^3 A_{i,\sigma(i)}$; the only difference is the sign $\operatorname{sgn}(\sigma) \in \{+1, -1\}$.
- **Tier 2 (Structural)**: Over $\mathbb{Z}$, $+1 \equiv -1 \pmod 2$, so every term's parity is identical in $\det(A)$ and $\operatorname{perm}(A)$.
- **Tier 3 (Analytical)**: Evaluate the $3$ even permutations ($+1$: $(1,2,3), (2,3,1), (3,1,2)$) and $3$ odd permutations ($-1$: $(1,3,2), (2,1,3), (3,2,1)$). Note that row 1 has $A_{13}=0$ and row 3 has $A_{32}=0$, leaving only $2$ nonzero permutation products!
- **Links**: [Problem 1](./problems.md#problem-1) | [Solution 1](./solutions.md#solution-1)

---

## Hint 2: Baur–Strassen Reverse-Mode Partial Derivatives Trace <a id="hint-2"></a>
- **Tier 1 (Conceptual)**: Propagate adjoints $u_k = \partial f / \partial g_k$ backward from $g_5$ to $x_1, x_2, x_3$ using the chain rule.
- **Tier 2 (Structural)**: $u_5 = 1$, so $u_2 = g_4$ and $u_4 = g_2$. Next, $g_4 = x_1 + g_3$ gives $\partial f / \partial x_1$ contribution $u_4$ and $u_3 = u_4$.
- **Tier 3 (Analytical)**: Sum all incoming adjoint contributions at $x_1$ (from $g_1$ and $g_4$), $x_2$ (from $g_1$ and $g_3$), and $x_3$ (from $g_2$ and $g_3$). Count gates carefully: each multiplication adds $2$ mults + $2$ adds, and additions add $\le 2$ adds.
- **Links**: [Problem 2](./problems.md#problem-2) | [Solution 2](./solutions.md#solution-2)

---

## Hint 3: Strassen Rank-7 Tensor Verification over Non-Commutative Blocks <a id="hint-3"></a>
- **Tier 1 (Conceptual)**: Encode each Strassen product $M_\ell = (\sum U_{a,\ell} A_a)(\sum V_{b,\ell} B_b)$ and output contribution $C_c = \sum_\ell W_{c,\ell} M_\ell$.
- **Tier 2 (Structural)**: $\langle 2,2,2\rangle$ has $8$ nonzero entries out of $64$: $T_{a,b,c} = 1$ iff $(a,b,c)$ corresponds to $A_{ik} B_{kj} \to C_{ij}$.
- **Tier 3 (Analytical)**: Because every factor in $U_{a,\ell} A_a$ lives strictly on the left of $\times$ and every factor in $V_{b,\ell} B_b$ lives strictly on the right, block multiplication $A_{ik} B_{kj}$ preserves order even when blocks do not commute!
- **Links**: [Problem 3](./problems.md#problem-3) | [Solution 3](./solutions.md#solution-3)

---

## Hint 4: Bini's Rank-5 Border-Rank Approximation of $\langle 2,2,2\rangle_{\text{partial}}$ <a id="hint-4"></a>
- **Tier 1 (Conceptual)**: Expand every $P_k$ as a quadratic polynomial in $\varepsilon$ and verify that the $\varepsilon^0$ terms cancel inside $(P_2 + P_5 - P_4)$ and $(P_1 + P_5 - P_3)$.
- **Tier 2 (Structural)**: Notice $P_4^{(0)} = (x_{11} + x_{12})y_{11} = P_2^{(0)} + P_5^{(0)}$ and $P_3^{(0)} = x_{12}(y_{11} + y_{21}) = P_1^{(0)} + P_5^{(0)}$.
- **Tier 3 (Analytical)**: Dividing by $\varepsilon$ elevates the $\varepsilon^1$ coefficients to $\varepsilon^0$ exact targets $(x_{11}y_{12} + x_{12}y_{22})$ and $(x_{21}y_{11} + x_{22}y_{21})$, leaving only $\varepsilon^1 \cdot x_{21}y_{22}$ errors!
- **Links**: [Problem 4](./problems.md#problem-4) | [Solution 4](./solutions.md#solution-4)

---

## Hint 5: Ryser's Inclusion-Exclusion Permanent Formula <a id="hint-5"></a>
- **Tier 1 (Conceptual)**: Expand $\prod_{i=1}^n \sum_{j \in S} A_{ij}$ as a sum over all functions $f: [n] \to S$.
- **Tier 2 (Structural)**: Group terms by the image $I = f([n])$ of size $m = |I|$. How many subsets $S \supseteq I$ of size $k$ exist? Exactly $\binom{n - m}{k - m}$.
- **Tier 3 (Analytical)**: Apply the binomial identity $\sum_{r=0}^{n-m} (-1)^r \binom{n-m}{r} = (1-1)^{n-m} = 0$ for $m < n$, leaving only $m = n$ ($f \in S_n$). Gray codes flip one column at a time, updating all $n$ row sums in $O(n)$ ops per subset!
- **Links**: [Problem 5](./problems.md#problem-5) | [Solution 5](./solutions.md#solution-5)

---

## Hint 6: Schwartz–Zippel Induction & Finite-Field Error Tightness <a id="hint-6"></a>
- **Tier 1 (Conceptual)**: Write $P$ as a univariate polynomial in $x_1$ whose coefficients are polynomials in $(x_2, \dots, x_n)$.
- **Tier 2 (Structural)**: Let $k = \deg_{x_1}(P)$ be the highest degree of $x_1$ with nonzero coefficient $P_k(x_2, \dots, x_n)$. Note $\deg(P_k) \le d - k$.
- **Tier 3 (Analytical)**: Combine the inductive failure probability $\le (d-k)/|S|$ for $P_k(\vec{r}') = 0$ with the univariate root bound $\le k/|S|$ when $P_k(\vec{r}') \neq 0$. For tightness, consider $\prod_{i=1}^d (x_1 - s_i)$ for distinct $s_1, \dots, s_d \in S$!
- **Links**: [Problem 6](./problems.md#problem-6) | [Solution 6](./solutions.md#solution-6)

---

## Hint 7: Division-Free Berkowitz Determinant & Samuelson–Toeplitz Recurrence <a id="hint-7"></a>
- **Tier 1 (Conceptual)**: Apply the $2\times 2$ block Schur determinant identity $\det\begin{pmatrix} x - a_{11} & -R \\ -C & xI - M \end{pmatrix} = \det(xI - M)\big(x - a_{11} - R(xI - M)^{-1} C\big)$.
- **Tier 2 (Structural)**: Expand $(x I - M)^{-1} = \sum_{k=0}^\infty M^k x^{-(k+1)}$ formally in powers of $x^{-1}$.
- **Tier 3 (Analytical)**: Because $\det(xI - A)$ is a *polynomial* in $x$ (no negative powers of $x$!), multiplying $\big(x - a_{11} - \sum_{k=0}^\infty (R M^k C) x^{-(k+1)}\big)$ by $p_M(x)$ automatically truncates at the constant term $x^0$, which is precisely matrix multiplication by the lower-triangular Toeplitz matrix $T^{(n)}$!
- **Links**: [Problem 7](./problems.md#problem-7) | [Solution 7](./solutions.md#solution-7)

---

## Hint 8: Strict Border-Rank Separation on the $W$-State Tensor <a id="hint-8"></a>
- **Tier 1 (Conceptual)**: Any rank-2 decomposition of $T_W$ restricts its two $z$-slices $S_1, S_2$ into a 2-dimensional subspace spanned by two rank-1 matrices $u_1 v_1^T, u_2 v_2^T$.
- **Tier 2 (Structural)**: Since $S_1 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ has rank 2, both $(u_1, u_2)$ and $(v_1, v_2)$ must be bases of $\mathbb{F}^2$.
- **Tier 3 (Analytical)**: Express $S_2 = c_1 u_1 v_1^T + c_2 u_2 v_2^T$ in those bases: since $\operatorname{rank}(S_2) = 1$, one scalar vanishes (say $c_2 = 0$), so $S_1 - \alpha S_2$ must have rank $1$ for some $\alpha$—contradicting $\det(S_1 - \alpha S_2) = -1 \neq 0$!
- **Links**: [Problem 8](./problems.md#problem-8) | [Solution 8](./solutions.md#solution-8)

---

## Hint 9: Schönhage's Asymptotic Sum Inequality & Rectangular Matrix Bounds <a id="hint-9"></a>
- **Tier 1 (Conceptual)**: Raise the direct sum $T = \bigoplus_{i=1}^s \langle n_i, m_i, p_i \rangle$ to its $k$-th tensor power and cyclic-symmetrize $3$ copies to convert rectangular blocks into square blocks.
- **Tier 2 (Structural)**: Choose the multinomial frequency $\alpha_i \propto (n_i m_i p_i)^{\omega/3}$ maximizing the identical-block contribution $\binom{k}{k_1,\dots,k_s}^3 Q_{\vec{k}}^{\omega/3}$.
- **Tier 3 (Analytical)**: For Bini $\underline{R}(\langle 3,2,2\rangle) \le 10$, solve $(3\cdot 2\cdot 2)^{\tau/3} = 10 \implies \tau = 3\log_{12} 10$. For Schönhage 1981 $\underline{R}(\langle 4,1,4\rangle \oplus \langle 1,9,1\rangle) \le 17$, solve $16^{\tau/3} + 9^{\tau/3} = 17$ via bisection (generalizing $\langle e,1,e\rangle \oplus \langle 1,(e-1)^2,1\rangle$ of border rank $e^2+1$)!
- **Links**: [Problem 9](./problems.md#problem-9) | [Solution 9](./solutions.md#solution-9)

---

## Hint 10: Strassen Homogenization & Monomial Degree Extraction <a id="hint-10"></a>
- **Tier 1 (Conceptual)**: Maintain a tuple of $D+1$ wires `(deg 0, deg 1, ..., deg D)` at every gate of the original circuit.
- **Tier 2 (Structural)**: Additions act component-wise in $O(D)$ gates; multiplications convolve $(u * v)_k = \sum_{i=0}^k u_i v_{k-i}$ for $0 \le k \le D$ using $\le (D+1)^2$ gates.
- **Tier 3 (Analytical)**: Note that a circuit can have syntactic degree $100$ yet semantic degree $2$ if high-degree terms cancel (`(x^50 + y) - x^50`); homogenizing up to syntactic degree $D_{\text{syn}}$ or truncating at target degree $D$ preserves exact components $\le D$.
- **Links**: [Problem 10](./problems.md#problem-10) | [Solution 10](./solutions.md#solution-10)

---

## Hint 11: Characteristic-$2$ Collapse & Failure of Valiant's Iff-Gadgets Mod $2$ <a id="hint-11"></a>
- **Tier 1 (Conceptual)**: Over $\mathbb{F}_2$, $+1 = -1$, so $\operatorname{sgn}(\sigma)$ disappears from the Leibniz determinant formula.
- **Tier 2 (Structural)**: Valiant's reduction from $\mathbf{VNP}$ to $\operatorname{perm}$ encodes Boolean choice variables $e_r \in \{0,1\}$ using cycle-cover iff-gadgets connecting two edges.
- **Tier 3 (Analytical)**: In Valiant's classic iff-gadget, valid consistent cycle covers multiply the permanent by $+4$ (or $-2$), while invalid ones pair up and cancel (`+1 + (-1) = 0`). Modulo $2$, $+4 \equiv 0 \pmod 2$, annihilating the entire permanent!
- **Links**: [Problem 11](./problems.md#problem-11) | [Solution 11](./solutions.md#solution-11)

---

## Hint 12: Coppersmith–Winograd Tensor ($T_{\text{CW}, q}$) & $\underline{R}(T_{\text{CW}, q}) \le q + 2$ Proof <a id="hint-12"></a>
- **Tier 1 (Conceptual)**: Expand $(x_0 + \varepsilon x_i)(y_0 + \varepsilon y_i)(z_0 + \varepsilon z_i)$ in powers of $\varepsilon$ and observe that $\varepsilon^2$ gives the exact inner $q$-sum $\sum_i (x_0 y_i z_i + x_i y_0 z_i + x_i y_i z_0)$.
- **Tier 2 (Structural)**: Subtracting $\varepsilon^{-3}(x_0 + \varepsilon^2 S_x)(y_0 + \varepsilon^2 S_y)(z_0 + \varepsilon^2 S_z)$ introduces $-x_0 y_0 S_z \varepsilon^{-1} \dots$ which cancels the $\varepsilon^{-1}$ terms from the $q$ terms divided by $\varepsilon^2$!
- **Tier 3 (Analytical)**: Adding $(\varepsilon^{-3} - q\varepsilon^{-2})(x_0 + \varepsilon^3 x_{q+1})(y_0 + \varepsilon^3 y_{q+1})(z_0 + \varepsilon^3 z_{q+1})$ simultaneously cancels the $\varepsilon^{-3}$ and $\varepsilon^{-2}$ terms of $x_0 y_0 z_0$ AND contributes $x_0 y_0 z_{q+1} + x_0 y_{q+1} z_0 + x_{q+1} y_0 z_0$ at $\varepsilon^0$!
- **Links**: [Problem 12](./problems.md#problem-12) | [Solution 12](./solutions.md#solution-12)

---

## Hint 13: Partial-Derivative & Shifted-Partial-Derivative Rank Lower Bounds (`LST 2025`) <a id="hint-13"></a>
- **Tier 1 (Conceptual)**: Because differentiation $\partial^\alpha$ and multiplication by $\vec{x}^\beta$ are linear maps on polynomials, $\mathcal{M}_{k,\ell}(P+Q) \subseteq \mathcal{M}_{k,\ell}(P) + \mathcal{M}_{k,\ell}(Q)$.
- **Tier 2 (Structural)**: For $T = \prod_{j=1}^D L_j$, the product rule implies every $k$-th order partial derivative $\partial^\alpha T$ is a linear combination of products of $D - k$ factors $\prod_{j \notin S} L_j$ with $|S| = k$.
- **Tier 3 (Analytical)**: There are $\binom{D}{k}$ subsets $S$ and $\binom{n + \ell}{\ell}$ shifting monomials $\vec{x}^\beta$ ($|\beta| \le \ell$), bounding $\Gamma_{k,\ell}(T) \le \binom{D}{k}\binom{n+\ell}{\ell}$, whereas `IMM` / symmetric polynomials span nearly full shift space!
- **Links**: [Problem 13](./problems.md#problem-13) | [Solution 13](./solutions.md#solution-13)

---

## Hint 14: Laser Method Barriers (`AFL 2015`, `AW 2018`) & Asymmetric Optimization (`Alman et al. 2025` / `Dupont et al. 2026`) <a id="hint-14"></a>
- **Tier 1 (Conceptual)**: Partition $T_{\text{CW}, q}$ into index weights $0, 1, 2$ (where $0 \leftrightarrow 0$, $1 \leftrightarrow \{1..q\}$, $2 \leftrightarrow q+1$) so every triple $(i, j, k)$ in $T_{\text{CW}, q}$ satisfies $i + j + k = 2$.
- **Tier 2 (Structural)**: On $T_{\text{CW}, q}^{\otimes 1}$, symmetric level-1 laser method splits probability $(p_0, p_1, p_2)$ on the outer partition and reduces to finding the optimal balance between $1 \times 1 \times q$ blocks and $1 \times 1 \times 1$ blocks via Schönhage's inequality!
- **Tier 3 (Analytical)**: For $k$-th powers ($k=1$: $q=6$ gives $\approx 2.38719$), `AW18` showed symmetric/generic CW-power decompositions waste entropy in unmatched sub-blocks, bounding CW powers above $2.168$; `Alman et al. 2025` ($\omega < 2.371339$) and `[Preprint (arXiv)]` `Dupont et al. 2026` ($\omega < 2.371177$) gain improvements via asymmetric marginal entropy distributions across the 3 tensor modes.
- **Links**: [Problem 14](./problems.md#problem-14) | [Solution 14](./solutions.md#solution-14)

---

## Hint 15: Kabanets–Impagliazzo PIT Equivalence & GCT Multiplicity vs. Occurrence Obstructions (`BIP 2019`) <a id="hint-15"></a>
- **Tier 1 (Conceptual)**: Use Laplace expansion $\operatorname{perm}_k(X) = \sum_{j=1}^k X_{1j} \operatorname{perm}_{k-1}(X_{1,j})$ to link circuits of size $k-1$ and $k$ via a single polynomial identity.
- **Tier 2 (Structural)**: An $\mathrm{NP}$ verifier guesses $(C_1, \dots, C_n)$, checks $C_1(x) = x$, and calls the deterministic $\mathrm{PIT}$ oracle $n-1$ times to certify $C_k(X) - \sum_{j=1}^k X_{1j} C_{k-1}(X_{1,j}) \equiv 0$.
- **Tier 3 (Analytical)**: Under BIP (2019), occurrence obstructions ask for $m_\lambda(\operatorname{perm}) > 0$ and $m_\lambda(\det) = 0$; BIP proved that for $m \ge n^{25}$, $m_\lambda(\det) > 0$ whenever $m_\lambda(\operatorname{perm}) > 0$ (even in small toy $\mathfrak{sl}_2$ representations, support coincides while exact multiplicities can differ!).
- **Links**: [Problem 15](./problems.md#problem-15) | [Solution 15](./solutions.md#solution-15)
