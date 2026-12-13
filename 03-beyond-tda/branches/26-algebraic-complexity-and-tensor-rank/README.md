# Branch 26 — Algebraic Complexity, Arithmetic Circuits & Tensor Rank (`03-algcomp`)

> **Position in Curriculum**: Stage 03 (Beyond Core TDA) — Branch 26 (`03.26`)  
> **Primary Companion Module**: [`algebraic_complexity.py`](./algebraic_complexity.py)  
> **Interactive Lecture Deck**: [`26-algebraic-complexity-and-tensor-rank.html`](../../../slides/beyond-tda/26-algebraic-complexity-and-tensor-rank.html)  
> **Exercise Suite**: [`problems.md`](./exercises/problems.md) | [`hints.md`](./exercises/hints.md) | [`solutions.md`](./exercises/solutions.md)  
> **Sub-Branches**: [01 Arithmetic Circuits, VP & VNP](./01-arithmetic-circuits-vp-and-vnp/README.md) | [02 Tensor Rank, Border Rank & $\omega$](./02-tensor-rank-border-rank-and-omega/README.md) | [03 PIT, Algebraic Lower Bounds & GCT](./03-pit-algebraic-lower-bounds-and-gct/README.md)

---

## Stage A — Plain-Language Intuition: Computing Polynomials & Multiplying Tensors Below Naive Cost

Standard Boolean complexity asks how many AND/OR/NOT bit gates are needed to recognize a language. **Algebraic Complexity Theory** asks an intrinsically different structural question: *over a commutative ring or field $\mathbb{F}$, what is the minimum number of additions ($+$) and multiplications ($\times$) required to compute an explicit polynomial $f(x_1, \dots, x_n) \in \mathbb{F}[x_1, \dots, x_n]$ or a bilinear map such as matrix multiplication?*

This change of model immediately uncovers striking algorithmic phenomena invisible to Boolean Turing machines:

1. **Structural Non-Obvious Cancellation ($\omega < 3$)**: Naive $2 \times 2$ matrix multiplication uses $8$ scalar multiplications. **Strassen (1969)** discovered $7$ bilinear combinations whose unwanted cross-terms cancel symmetrically, reducing $n \times n$ matrix multiplication from $\Theta(n^3)$ to $O(n^{\log_2 7}) \approx O(n^{2.8074})$. **Bini et al. (1979)** went further: by allowing small formal perturbations $\varepsilon \to 0$ (**border rank**), exact rank barriers drop even lower, launching the **Laser Method** (Coppersmith–Winograd 1990) that today pushes $\omega < 2.371339$ (Alman et al., SODA 2025) and $\omega < 2.371177$ (`[Preprint (arXiv)]` Dupont et al., 2026).
2. **The Algebraic $\mathbf{P}$ vs. $\mathbf{NP}$ Divide ($\det_n$ vs. $\operatorname{perm}_n$)**: Two polynomials with nearly identical definitions behave worlds apart algebraically. The determinant $\det_n(X) = \sum_{\sigma \in S_n} \operatorname{sgn}(\sigma)\prod_{i=1}^n x_{i,\sigma(i)}$ cancels via alternating signs and lies in **$\mathbf{VP}$** (even division-free in $O(n^4)$ via Berkowitz's Toeplitz chain). Dropping the sign gives the permanent $\operatorname{perm}_n(X) = \sum_{\sigma \in S_n} \prod_{i=1}^n x_{i,\sigma(i)}$, which is **$\mathbf{VNP}$-complete** (Valiant 1979) and requires $\Theta(n 2^n)$ operations under Ryser's formula.
3. **Hardness vs. Randomness Equivalence ($\mathrm{PIT}$)**: Given an arithmetic circuit $C$, testing whether $C \equiv 0$ takes $O(s)$ randomized operations via **Schwartz–Zippel** evaluation, yet **Kabanets & Impagliazzo (2004)** proved that any deterministic polynomial-time algorithm for Polynomial Identity Testing ($\mathrm{PIT} \in \mathrm{P}$) forces a breakthrough circuit lower bound ($\mathrm{NEXP} \not\subseteq \mathrm{P/poly}$ or $\operatorname{perm} \notin \mathbf{VP}$).

### Curriculum Map of Branch 26 Sub-Branches

| Sub-Branch | Core Mathematical Object | Flagship Guarantee / Theorem | Companion Code Target |
| :--- | :--- | :--- | :--- |
| [01 Arithmetic Circuits, VP & VNP](./01-arithmetic-circuits-vp-and-vnp/README.md) | Arithmetic DAGs, $p$-projections, Berkowitz Toeplitz chain, Baur–Strassen Jacobian | $\det_n \in \mathbf{VP}$ (division-free); $\operatorname{perm}_n$ $\mathbf{VNP}$-complete; $\nabla f$ in $\le 5 L(f)$ | `berkowitz_det`, `ryser_perm`, `multilinear_circuit_eval` |
| [02 Tensor Rank, Border Rank & $\omega$](./02-tensor-rank-border-rank-and-omega/README.md) | 3-tensors $T \in U \otimes V \otimes W$, rank $R(T)$, border rank $\underline{R}(T)$, CW tensor | $\omega \le \log_2 7$; Schönhage Sum Inequality; Alman et al. (2025) $\omega < 2.371339$; Dupont et al. (2026) $\omega < 2.371177$ | `strassen_2x2_tensor`, `verify_tensor_decomposition`, `strassen_matmul`, `bini_border_rank_2x2_approx` |
| [03 PIT, Algebraic Lower Bounds & GCT](./03-pit-algebraic-lower-bounds-and-gct/README.md) | Hitting sets, shifted partial derivatives, orbit closures $\overline{\mathrm{GL}_{m^2}\cdot \det_m}$ | Schwartz–Zippel; Kabanets–Impagliazzo; LST (2025) depth-$d$ bounds; BIP (2019) no occurrence obstructions | `schwartz_zippel_pit`, `multilinear_circuit_eval` |

---

## Stage B — Historical Genesis & Intellectual Lineage

- **1969 (Breaking $n^3$)**: **Volker Strassen** (*Numer. Math.*) discovered $R(\langle 2,2,2\rangle) \le 7$, proving $\omega \le \log_2 7 \approx 2.807355$ and founding fast bilinear matrix multiplication.
- **1979 (Valiant's Algebraic Classes)**: **Leslie G. Valiant** (*STOC 1979* & *Theor. Comput. Sci. 1979*) defined $\mathbf{VP}$ and $\mathbf{VNP}$ via polynomial families and $p$-projections, proving $\operatorname{perm}_n$ is $\mathbf{VNP}$-complete over $\operatorname{char}(\mathbb{F}) \neq 2$.
- **1979–1981 (Border Rank & Schönhage Sum Inequality)**: **Dario Bini, Milvio Capovani, Grazia Lotti, and Francesco Romani (1979)** (*IPL*) introduced **border rank** $\underline{R}$ to obtain $\omega < 2.7799$ from $\underline{R}(\langle 3,2,2\rangle) \le 10$, and **Arnold Schönhage (1981)** (*SIAM J. Comput.*) proved the **Asymptotic Sum Inequality**, unlocking disjoint-block tensor optimization.
- **1979–1984 (PIT, Derivatives & Division-Free $\det$)**: **Zippel (1979)** and **Schwartz (1980)** established randomized $\mathrm{coRP}$ PIT; **Baur & Strassen (1983)** proved simultaneous gradient evaluation in $O(L(f))$ gates; **Valiant, Skyum, Berkowitz & Rackoff (1983)** compressed $\mathbf{VP}$ circuits to $O(\log^2 n)$ depth; **Berkowitz (1984)** placed $\det_n$ in division-free $\mathbf{VNC}^2 \subseteq \mathbf{VP}$.
- **1987–1990 (Asymptotic Spectra & Laser Method)**: **Strassen (1987)** (*Crelle*) formulated the asymptotic spectrum of tensors, and **Don Coppersmith & Shmuel Winograd (1990)** (*J. Symbolic Comput.*) introduced the **Laser Method** on the CW tensor, reaching $\omega < 2.3755$.
- **2001–2019 (GCT, Kabanets–Impagliazzo & Laser Barriers)**: **Mulmuley & Sohoni (2001)** initiated **Geometric Complexity Theory (GCT)**; **Kabanets & Impagliazzo (2004)** proved PIT derandomization $\iff$ superpolynomial circuit lower bounds; **Ambainis, Filmus & Le Gall (2015)** and **Alman & Vassilevska Williams (2018)** established strict Laser Method barriers ($\ge 2.3078$ and $> 2.168$); **Bürgisser, Ikenmeyer & Panova (*J. AMS* 2019)** ruled out GCT occurrence obstructions.
- **2021–2026 (Low-Depth Bounds & Modern $\omega$ Descent)**: **Limaye, Srinivasan & Tavenas (*FOCS 2021* / *J. ACM* 2025)** proved the first superpolynomial lower bounds against general constant-depth arithmetic circuits over $\operatorname{char}(\mathbb{F}) = 0$. **Alman, Duan, Vassilevska Williams, Xu, Xu & Zhou (*SODA 2025*)** achieved the peer-reviewed bound $\omega < 2.371339$, and **`[Preprint (arXiv)]` Dupont, Eisenberger, Kozlovskii, Mehrabian, Ruiz, See, Zhou, Alman, Vassilevska Williams & Balog (2026, `arXiv:2608.16884`)** reported $\omega < 2.371177$ via continuous optimization and AlphaEvolve.

---

## Stage C — Concrete Motivating Problem & Worked Numerical Traces

### Worked Trace 1 — Strassen's Rank-7 Bilinear Tensor on Concrete $2 \times 2$ Matrices
Let $A = \begin{pmatrix} 3 & -1 \\ 2 & 4 \end{pmatrix}$ and $B = \begin{pmatrix} 1 & 5 \\ -2 & 3 \end{pmatrix}$ over $\mathbb{Z}$. Exact matrix multiplication yields:
$$C = AB = \begin{pmatrix} 3(1) + (-1)(-2) & 3(5) + (-1)(3) \\ 2(1) + 4(-2) & 2(5) + 4(3) \end{pmatrix} = \begin{pmatrix} 5 & 12 \\ -6 & 22 \end{pmatrix}.$$
Strassen's $7$ scalar multiplications compute:
1. $M_1 = (a_{11} + a_{22})(b_{11} + b_{22}) = (3 + 4)(1 + 3) = 7 \cdot 4 = 28$.
2. $M_2 = (a_{21} + a_{22}) b_{11} = (2 + 4)(1) = 6$.
3. $M_3 = a_{11}(b_{12} - b_{22}) = 3(5 - 3) = 6$.
4. $M_4 = a_{22}(b_{21} - b_{11}) = 4(-2 - 1) = -12$.
5. $M_5 = (a_{11} + a_{12}) b_{22} = (3 - 1)(3) = 6$.
6. $M_6 = (a_{21} - a_{11})(b_{11} + b_{12}) = (2 - 3)(1 + 5) = -6$.
7. $M_7 = (a_{12} - a_{22})(b_{21} + b_{22}) = (-1 - 4)(-2 + 3) = -5$.

Reconstructing outputs from $M_1, \dots, M_7$ gives:
- $c_{11} = M_1 + M_4 - M_5 + M_7 = 28 + (-12) - 6 + (-5) = 5$,
- $c_{12} = M_3 + M_5 = 6 + 6 = 12$,
- $c_{21} = M_2 + M_4 = 6 + (-12) = -6$,
- $c_{22} = M_1 - M_2 + M_3 + M_6 = 28 - 6 + 6 + (-6) = 22$.

### Worked Trace 2 — Bini's Rank-5 Border-Rank Decomposition ($z_{22}$ Omitted)
Consider computing the three entries $(z_{11}, z_{12}, z_{21})$ of $Z = X Y$ for $2 \times 2$ matrices $X = \begin{pmatrix} 2 & 3 \\ 5 & 7 \end{pmatrix}$ and $Y = \begin{pmatrix} 11 & 13 \\ 17 & 19 \end{pmatrix}$. Exact values are $z_{11} = 2\cdot 11 + 3\cdot 17 = 73$, $z_{12} = 2\cdot 13 + 3\cdot 19 = 83$, and $z_{21} = 5\cdot 11 + 7\cdot 17 = 174$. Define the five $\varepsilon$-parameterized products (Bini et al. 1979):
$$\begin{aligned}
P_1 &= (x_{12} + \varepsilon x_{22}) y_{21}, & P_2 &= x_{11}(y_{11} + \varepsilon y_{12}), & P_3 &= x_{12}(y_{11} + y_{21} + \varepsilon y_{22}), \\
P_4 &= (x_{11} + x_{12} + \varepsilon x_{21}) y_{11}, & P_5 &= (x_{12} + \varepsilon x_{21})(y_{11} + \varepsilon y_{22}). & &
\end{aligned}$$
Evaluating at $\varepsilon = 1/1000$:
- $\tilde{z}_{11}(\varepsilon) = P_1 + P_2 = (x_{11}y_{11} + x_{12}y_{21}) + \varepsilon(x_{22}y_{21} + x_{11}y_{12}) = 73 + \frac{145}{1000} = 73.145$ (error $0.145 = O(\varepsilon)$).
- $\tilde{z}_{12}(\varepsilon) = \frac{P_2 + P_5 - P_4}{\varepsilon} = (x_{11}y_{12} + x_{12}y_{22}) + \varepsilon x_{21}y_{22} = 83 + \frac{95}{1000} = 83.095$ (error $0.095 = O(\varepsilon)$).
- $\tilde{z}_{21}(\varepsilon) = \frac{P_1 + P_5 - P_3}{\varepsilon} = (x_{21}y_{11} + x_{22}y_{21}) + \varepsilon x_{21}y_{22} = 174 + \frac{95}{1000} = 174.095$ (error $0.095 = O(\varepsilon)$).

While the exact tensor rank of $(z_{11}, z_{12}, z_{21})$ is $6$, its **border rank** is $\underline{R} = 5$!

### Worked Trace 3 — Division-Free Determinant (`VP`) vs. Ryser Permanent (`VNP`)
For $A = \begin{pmatrix} 1 & 2 & 0 \\ 3 & -1 & 4 \\ 2 & 0 & 1 \end{pmatrix}$:
- **Berkowitz Characteristic Polynomial ($p_A(x) = \det(x I - A)$)**: Partition $A = \begin{pmatrix} a_{11} & R \\ C & M \end{pmatrix}$ with $a_{11} = 1$, $R = (2, 0)$, $C = (3, 2)^T$, $M = \begin{pmatrix} -1 & 4 \\ 0 & 1 \end{pmatrix}$. Here $p_M(x) = x^2 - 1$ (`[1, 0, -1]`), $R C = 6$, and $M C = (-3 + 8, 2)^T = (5, 2)^T \implies R M C = 2(5) + 0(2) = 10$, so the Toeplitz first column is $(1, -a_{11}, -RC, -RMC)^T = (1, -1, -6, -10)^T$:
  $$p_A(x) = \begin{pmatrix} 1 & 0 & 0 \\ -1 & 1 & 0 \\ -6 & -1 & 1 \\ -10 & -6 & -1 \end{pmatrix} \begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix} = \begin{pmatrix} 1 \\ -1 \\ -7 \\ -9 \end{pmatrix} \implies \det(A) = (-1)^3 (-9) = 9.$$
- **Ryser Inclusion-Exclusion Permanent**: $\operatorname{perm}(A) = \sum_{\emptyset \neq S \subseteq \{1,2,3\}} (-1)^{3 - |S|} \prod_{i=1}^3 \sum_{j \in S} A_{ij} = 21$.

---

## Stage D — Algorithmic Walkthrough: Circuits, Tensor Powering & Laser Compression

```
 [A] VALIANT ALGEBRAIC COMPLEXITY & DIVISION-FREE DETERMINANT
 ────────────────────────────────────────────────────────────
   Arithmetic DAG C (size s, degree d) ──(VSBR 1983)──► O(log^2 d)-depth balanced circuit (size poly(s,d))
                                       ──(Baur-Strassen)──► Gradient (f, df/dx_1..df/dx_n) in <= 5*L(f) ops
   Matrix A (n x n) ──(Berkowitz Toeplitz Chain T_1 ... T_n)──► Iterated Matrix Product -> det_n in VP

 [B] FAST MATRIX MULTIPLICATION & LASER METHOD PIPELINE
 ──────────────────────────────────────────────────────
   Small Tensor T (border rank r <= R_bar)
         │
    Tensor Power T^{otimes k} + Asymptotic Sum Inequality (Schonhage 1981)
         ▼
    Laser Decomposition into Disjoint <n_i, m_i, p_i> Blocks (CW 1990 / Alman et al. 2025)
         ▼
    Solve sum_i (n_i m_i p_i)^{omega/3} <= r^{k}  ──► Recursive Block-Strassen Exponent omega
```

---

## Stage E — Mathematical Foundations & Formal Definitions

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathbb{F}[x_1, \dots, x_n]$ | Commutative polynomial ring in $n$ indeterminates over field $\mathbb{F}$. |
| $C$, $L(f)$ | Arithmetic circuit (rooted DAG over $\{+, \times\}$ with scalar-labeled wires and inputs $\{x_1, \dots, x_n\} \cup \mathbb{F}$); circuit complexity $L(f) = \min \{\lvert C \rvert : C \text{ computes } f\}$. |
| $\mathbf{VP}$ | Family $\{f_n\}_{n \ge 1}$ of polynomials with $n \le \operatorname{poly}(n)$, syntactic degree $\deg(f_n) \le \operatorname{poly}(n)$, and $L(f_n) \le \operatorname{poly}(n)$. |
| $\mathbf{VNP}$ | Family $\{f_n\}_{n \ge 1}$ expressible as $f_n(\vec{x}) = \sum_{\vec{e} \in \{0,1\}^{m(n)}} g_n(\vec{x}, \vec{e})$ where $\{g_n\} \in \mathbf{VP}$ and $m(n) \le \operatorname{poly}(n)$. |
| $f \le_p g$ | **$p$-projection**: $f_n(\vec{x}) = g_{m(n)}(\alpha_1, \dots, \alpha_N)$ where $m(n) \le \operatorname{poly}(n)$ and each $\alpha_j \in \{x_1, \dots, x_n\} \cup \mathbb{F}$. |
| $T \in U \otimes V \otimes W$ | 3-tensor $T = \sum_{i,j,k} T_{ijk}\, e_i \otimes e_j \otimes e_k$ representing a bilinear map $U^* \times V^* \to W$. |
| $R(T)$, $\underline{R}(T)$ | **Tensor rank** (min $r$ with $T = \sum_{\ell=1}^r u_\ell \otimes v_\ell \otimes w_\ell$); **border rank** (min $r$ such that $T = \lim_{\varepsilon \to 0} T_\varepsilon$ with $R(T_\varepsilon) \le r$, equivalently $\varepsilon^h T + O(\varepsilon^{h+1}) = \sum_{\ell=1}^r u_\ell(\varepsilon) \otimes v_\ell(\varepsilon) \otimes w_\ell(\varepsilon)$). |
| $\langle n, m, p \rangle$ | Matrix multiplication tensor $\sum_{i=1}^n \sum_{j=1}^m \sum_{k=1}^p x_{ij} \otimes y_{jk} \otimes z_{ik}$ for multiplying $(n \times m)$ by $(m \times p)$ matrices. |
| $\omega$ | Exponent of matrix multiplication: $\omega = \inf\{\tau \in \mathbb{R} : R(\langle n, n, n \rangle) = O(n^\tau)\}$. |
| $\mathcal{M}_{k,\ell}(f)$ | **Shifted partial-derivative space** $\operatorname{span}\big\{ \vec{x}^{\le \ell} \cdot \partial^\alpha f : \lvert \alpha \rvert = k \big\}$ used in low-depth lower bounds (`LST 2025`). |

---

## Stage F — Algorithm Construction & Correctness Invariants

1. **Strassen Block-Recursive Multiplication (`strassen_matmul`)**: Given $n \times n$ matrices ($n = 2^k$, padded cleanly otherwise), partition into $(n/2) \times (n/2)$ sub-blocks and evaluate $M_1, \dots, M_7$ recursively. *Invariant*: At every recursion depth, all $7$ sub-products are bilinear in $A$ and $B$ without assuming commutativity of ring elements—allowing Strassen's identity to recurse on block matrices!
2. **Berkowitz Division-Free Determinant (`berkowitz_det`)**: Decompose $A \in R^{n \times n}$ recursively into $(a_{11}, R, C, M)$, form the $(n+1) \times n$ lower-triangular Toeplitz matrix $T^{(n)}$ with $t_0 = 1, t_1 = -a_{11}, t_k = -R M^{k-2} C$ ($k \ge 2$), and output $(-1)^n (T^{(n)} \cdots T^{(1)})_n$. *Invariant*: Every entry is a sum-of-products of $M^k$ and $R, C$, using zero divisions over any commutative ring $R$.
3. **Ryser Inclusion-Exclusion Permanent (`ryser_perm`)**: Iterate over non-empty column subsets $S \subseteq \{1, \dots, n\}$ and accumulate $(-1)^{n - |S|} \prod_{i=1}^n \sum_{j \in S} A_{ij}$. *Invariant*: Any selection tuple $(j_1, \dots, j_n)$ omitting $k \ge 1$ columns vanishes via $\sum_{r=0}^k (-1)^r \binom{k}{r} = 0$, leaving only permutations ($k=0$).
4. **Schwartz–Zippel Randomized PIT (`schwartz_zippel_pit`)**: Pick uniform independent $r_1, \dots, r_n \in S$ with $|S| \ge \lceil d / \delta \rceil$ and return `True` ("identically zero") iff $C(\vec{r}) = 0$.

---

## Stage G — Theorems, Explicit Assumptions & Step-by-Step Proofs

### Theorem 1 (Baur–Strassen Simultaneous Gradient Theorem, 1983)
**Statement**: Let $C$ be an arithmetic circuit over field $\mathbb{F}$ computing $f(x_1, \dots, x_n) \in \mathbb{F}[x_1, \dots, x_n]$ using $L$ gates (counting binary additions/subtractions and multiplications). Then there exists an arithmetic circuit $C'$ computing $(f, \frac{\partial f}{\partial x_1}, \dots, \frac{\partial f}{\partial x_n})$ simultaneously with at most $5L$ gates (and at most $3L$ non-scalar multiplications).

**Step-by-Step Proof**:
1. *Topological ordering*: Order the internal gates of $C$ topologically as $g_1, g_2, \dots, g_L$ where $g_i$ takes inputs from earlier wires/variables and $g_L = f$. View each intermediate wire $g_k$ as a formal variable $y_k$ and define the partially evaluated polynomial $F_k(x_1, \dots, x_n, y_k, \dots, y_L)$ where gates $g_1, \dots, g_{k-1}$ are substituted in, and let $u_k = \frac{\partial f}{\partial g_k}$ be the reverse-mode adjoint of gate $g_k$ (computed in reverse topological order $k = L, L-1, \dots, 1$, starting at $u_L = 1$).
2. *Reverse-mode chain rule*: For any node $v$ (input $x_i$ or gate $g_k$) feeding outgoing gates $g_{j}$ via $g_j = \text{op}_j(a_j, b_j)$, the multivariable chain rule gives:
   $$\frac{\partial f}{\partial v} = \sum_{j : v \to g_j} \frac{\partial f}{\partial g_j} \cdot \frac{\partial g_j}{\partial v} = \sum_{j : v \to g_j} u_j \cdot \frac{\partial g_j}{\partial v}.$$
3. *Gate budget per reverse step*:
   - If $g_j = \alpha u \pm \beta v$ is an addition/linear gate, $\frac{\partial g_j}{\partial u} = \alpha$ and $\frac{\partial g_j}{\partial v} = \pm \beta$ require **0** extra non-scalar multiplications and add at most $2$ linear terms to the accumulators of $u$ and $v$.
   - If $g_j = u \times v$ is a multiplication gate, $\frac{\partial g_j}{\partial u} = v$ and $\frac{\partial g_j}{\partial v} = u$, so propagating $u_j$ adds $u_j \cdot v$ to $\nabla u$ and $u_j \cdot u$ to $\nabla v$ — exactly **$2$ new multiplications** and **$2$ new additions** (total $\le 4$ new gates per forward gate, plus the original gate $= 5L$, and $1 + 2 = 3$ multiplications).
4. Summing in reverse order $j = L, \dots, 1$ accumulates exact partial derivatives at every input $x_1, \dots, x_n$ in $\le 5L$ total gates. $\blacksquare$

*(Note: Applying Theorem 1 to $f(A, B, C) = \operatorname{tr}(ABC)$ yields Strassen's duality symmetries linking matrix multiplication to its transpose and trace gradients!)*

### Theorem 2 (Schönhage's Asymptotic Sum Inequality, 1981)
**Statement**: Suppose a direct sum of $s$ disjoint matrix multiplications $T = \bigoplus_{i=1}^s \langle n_i, m_i, p_i \rangle$ satisfies border rank $\underline{R}(T) \le r$ over field $\mathbb{F}$. Then the matrix multiplication exponent $\omega$ satisfies:
$$\sum_{i=1}^s (n_i m_i p_i)^{\omega / 3} \le r.$$

**Step-by-Step Proof**:
1. *Reduction to single square tensor via cyclic symmetrization and tensor powering*: First, if $\underline{R}(T) \le r$ via an $\varepsilon$-polynomial approximation of degree $h$ in $\varepsilon^{-1}$ (exact error polynomial $\varepsilon^h$), raise $T$ to its $k$-th Kronecker power $T^{\otimes k}$. Notice that $\underline{R}(T^{\otimes k}) \le r^k$ while the $\varepsilon$-error degree scales only linearly to $k h$, so extracting exact coefficients at $\varepsilon^{kh}$ adds only an $O(k h)$ polynomial factor in $k$ (which vanishes as $k \to \infty$ because $(k h)^{1/k} \to 1$!).
2. *Binomial distribution over $\bigoplus_{i=1}^s$*: Expanding $T^{\otimes k} = \left(\bigoplus_{i=1}^s \langle n_i, m_i, p_i \rangle\right)^{\otimes k}$ produces $\sum_{k_1 + \dots + k_s = k} \binom{k}{k_1, \dots, k_s}$ disjoint matrix multiplications, each of shape $\langle N_{\vec{k}}, M_{\vec{k}}, P_{\vec{k}} \rangle$ where $N_{\vec{k}} = \prod_i n_i^{k_i}$, $M_{\vec{k}} = \prod_i m_i^{k_i}$, $P_{\vec{k}} = \prod_i p_i^{k_i}$.
3. *Symmetrizing into square blocks via $3$-fold cyclic permutation*: Taking the tensor product of $3$ cyclically permuted copies $\langle N, M, P \rangle \otimes \langle M, P, N \rangle \otimes \langle P, N, M \rangle = \langle NMP, NMP, NMP \rangle$ converts every rectangular block into a **square** matrix product of side $Q_{\vec{k}} = N_{\vec{k}} M_{\vec{k}} P_{\vec{k}} = \prod_i (n_i m_i p_i)^{k_i}$ at cost $r^{3k}$ (with polynomial factor $\operatorname{poly}(k)$ for border-rank conversion).
4. *Choosing optimal multinomial frequencies*: Let $k_i = \lfloor k \cdot \alpha_i \rfloor$ with $\sum_i \alpha_i = 1$. After $k$-th powering and $3$-fold cyclic symmetrization, there are $B_{\vec{k}} = \binom{k}{k_1, \dots, k_s}^3$ identical disjoint square blocks $\langle Q_{\vec{k}}, Q_{\vec{k}}, Q_{\vec{k}} \rangle$ (where $Q_{\vec{k}} = \prod_i (n_i m_i p_i)^{k_i}$) inside a rank-$O(\operatorname{poly}(k) r^{3k})$ decomposition. Recursive block composition across $B_{\vec{k}}$ independent $\langle Q_{\vec{k}}, Q_{\vec{k}}, Q_{\vec{k}} \rangle$ products yields $B_{\vec{k}} \, Q_{\vec{k}}^{\omega} \le \operatorname{poly}(k) r^{3k}$ (since each square block has dimension $Q_{\vec{k}}$); taking $3k$-th roots as $k \to \infty$ gives:
   $$\prod_{i=1}^s \left(\alpha_i^{-1} (n_i m_i p_i)^{\omega / 3}\right)^{\alpha_i} \le r \implies \sum_{i=1}^s (n_i m_i p_i)^{\omega / 3} \le r$$
   upon setting the Lagrange-optimal frequencies $\alpha_i = \frac{(n_i m_i p_i)^{\omega/3}}{\sum_j (n_j m_j p_j)^{\omega/3}}$. $\blacksquare$

### Theorem 3 (Valiant's Algebraic Completeness Theorem & $\det_n \in \mathbf{VP}$, 1979 / Berkowitz 1984)
**Statement**: Over any field $\mathbb{F}$ with $\operatorname{char}(\mathbb{F}) \neq 2$: (a) $\det_n \in \mathbf{VP}$ (and is $\mathbf{VP}_{ws}$-complete), and (b) $\operatorname{perm}_n$ is $\mathbf{VNP}$-complete under $p$-projections.

**Proof Outline & Key Construction**:
1. *$\det_n \in \mathbf{VP}$ via Berkowitz*: For $A \in \mathbb{F}^{n \times n}$, the Samuelson–Berkowitz identity expresses $\chi_A(x) = \det(x I - A)$ recursively as $T^{(n)} \chi_{M}(x)$ where $M = A_{2..n, 2..n}$ and $T^{(n)}$ is an $(n+1)\times n$ Toeplitz matrix whose $k$-th subdiagonal entry is $-R M^{k-2} C$. Sequentially, computing powers $M^{k-2} C$ by matrix-vector products and chaining $T^{(n)} \cdots T^{(1)}$ takes $O(n^4)$ division-free arithmetic operations; in parallel, computing all matrix powers by repeated squaring and multiplying the Toeplitz chain via a binary tree achieves depth $O(\log^2 n)$ with $O(n^5 \log n)$ size (placing $\det_n \in \mathbf{VNC}^2 \subseteq \mathbf{VP}$).
2. *$\operatorname{perm}_n \in \mathbf{VNP}$*: Write $\operatorname{perm}_n(X) = \sum_{e \in \{0,1\}^{n^2}} g_n(X, e)$ where $g_n$ checks via degree-$O(n)$ multilinear indicator polynomials that each row and column of $e$ sums to $1$ and multiplies $\prod_{i,j} (1 - e_{ij} + e_{ij} x_{ij}) \in \mathbf{VP}$.
3. *$\mathbf{VNP}$-Hardness via Valiant's Parse-Tree & Cycle-Cover Gadgets*: Any $\{g_m\} \in \mathbf{VP}$ has circuit size $s = \operatorname{poly}(m)$ and degree $d = \operatorname{poly}(m)$; by VSBR depth reduction, $g_m$ has an equivalent polynomial-size circuit of depth $O(\log^2 m)$, and in Valiant's reduction every polynomial-size formula/weakly-skew witness (or circuit encoded via auxiliary summation variables over parse trees—noting that $\mathbf{VP} = \mathbf{VBP}$ remains an open question!) reduces to a weighted DAG $G_g$ whose $s \to t$ path sum equals $g_m(\vec{x}, \vec{e})$. Converting paths in a DAG into cycle covers of a directed graph with self-loops (weight $1$) gives $\operatorname{perm}(W) = g_m(\vec{x}, \vec{e})$. Finally, for each Boolean summation variable $e_r \in \{0,1\}$, inserting Valiant's 3-edge **iff-gadget** (requiring $\operatorname{char}(\mathbb{F}) \neq 2$ so $4 \neq 0$ or $-1 \neq 1$ cancels inconsistent cycle covers in pairs, multiplying valid cycle covers by $4$!) ensures $\sum_{e \in \{0,1\}^m} \operatorname{perm}(W(\vec{x}, e))$ equals $\operatorname{perm}(H(\vec{x}))$ up to a scalar power of $2$. $\blacksquare$

### Theorem 4 (Schwartz–Zippel Lemma & Kabanets–Impagliazzo Hardness Equivalence)
**Statement**:
1. (**Schwartz–Zippel, 1980**) Let $P \in \mathbb{F}[x_1, \dots, x_n]$ be a nonzero polynomial of total degree $d \ge 0$, and let $S \subseteq \mathbb{F}$ be a finite subset. If $r_1, \dots, r_n$ are sampled independently and uniformly from $S$, then:
   $$\Pr[P(r_1, \dots, r_n) = 0] \le \frac{d}{|S|}.$$
2. (**Kabanets–Impagliazzo, 2004**) If $\mathrm{PIT} \in \mathrm{P}$, then either $\mathrm{NEXP} \not\subseteq \mathrm{P/poly}$ or $\operatorname{perm}_n \notin \mathbf{VP}$ (and over $\mathbb{Z}$, no polynomial-size arithmetic circuits compute $\operatorname{perm}_n$).

**Step-by-Step Proof of Part 1 (Induction on $n$)**:
- *Base Case ($n = 1$)*: A nonzero univariate polynomial $P(x_1)$ of degree $d$ has at most $d$ roots in $\mathbb{F}$, so $\Pr_{r_1 \sim S}[P(r_1) = 0] \le \frac{d}{|S|}$.
- *Inductive Step ($n > 1$)*: Write $P(x_1, \dots, x_n) = \sum_{i=0}^k x_1^i \, P_i(x_2, \dots, x_n)$ where $k \le d$ is the largest power of $x_1$ such that $P_k \not\equiv 0$. Since $P_k$ has total degree $\le d - k$ in $n-1$ variables, the inductive hypothesis gives $\Pr[P_k(r_2, \dots, r_n) = 0] \le \frac{d - k}{|S|}$. Conditioned on $P_k(r_2, \dots, r_n) \neq 0$, $P(x_1, r_2, \dots, r_n)$ is a nonzero univariate polynomial in $x_1$ of degree $k$, so $\Pr[P(r_1, \dots, r_n) = 0 \mid P_k(\vec{r}') \neq 0] \le \frac{k}{|S|}$. By the Law of Total Probability:
  $$\Pr[P(\vec{r}) = 0] \le \Pr[P_k(\vec{r}') = 0] + \Pr[P(\vec{r}) = 0 \mid P_k(\vec{r}') \neq 0] \le \frac{d - k}{|S|} + \frac{k}{|S|} = \frac{d}{|S|}. \quad \blacksquare$$

---

## Stage H — Complexity Derivations

| Problem / Algorithm | Algebraic Size / Arithmetic Ops | Circuit Depth | Notes / Model |
| :--- | :--- | :--- | :--- |
| **Classical Matrix Multiply** | $\Theta(n^3)$ scalar mults | $O(\log n)$ | Standard $\sum_{k} A_{ik} B_{kj}$ |
| **Strassen (1969)** | $\Theta(n^{\log_2 7}) \approx O(n^{2.807355})$ | $O(\log^2 n)$ | Over any ring; rank $7$ |
| **Bini et al. (1979)** | $O(n^{2.7799})$ | $O(\log^2 n)$ | $\underline{R}(\langle 3,2,2\rangle) \le 10$ border rank |
| **Alman et al. (SODA 2025)** | $O(n^{2.371339})$ | — | Peer-reviewed asymmetric CW laser bound |
| **Dupont et al. (2026) `[Preprint (arXiv)]`** | $O(n^{2.371177})$ | — | `arXiv:2608.16884`, optimization + AlphaEvolve |
| **Berkowitz Determinant** | $O(n^4)$ seq. / $O(n^5 \log n)$ parallel | $O(\log^2 n)$ | Division-free; $\det_n \in \mathbf{VNC}^2 \subseteq \mathbf{VP}$ |
| **Ryser Permanent** | $\Theta(n 2^n)$ | — | $\operatorname{perm}_n$ is $\mathbf{VNP}$-complete ($\operatorname{char}\neq 2$) |
| **Schwartz–Zippel PIT** | $O(s)$ per random test | — | Error $\le d / \lvert S \rvert$ in $\mathrm{coRP}$ |

---

## Stage I — Counterexamples, Tightness & Structural Failure Cases

1. **Strict Border-Rank Gap ($\underline{R}(T) < R(T)$)**: The $W$-state tensor $T_W = x_1 y_1 z_2 + x_1 y_2 z_1 + x_2 y_1 z_1$ has exact tensor rank $R(T_W) = 3$, yet border rank $\underline{R}(T_W) = 2$ via:
   $$T_W = \lim_{\varepsilon \to 0} \frac{(x_1 + \varepsilon x_2)(y_1 + \varepsilon y_2)(z_1 + \varepsilon z_2) - x_1 y_1 z_1}{\varepsilon}.$$
   Thus the set $\{T : R(T) \le r\}$ is **not Zariski-closed**, necessitating algebraic geometry (secant varieties $\sigma_r$) rather than naive rank.
2. **Characteristic-2 Collapse ($\operatorname{perm}_n \equiv \det_n \pmod 2$)**: Over $\mathbb{F}_2$, $-1 = +1$, so $\operatorname{sgn}(\sigma) \equiv 1$ for all $\sigma \in S_n$. Thus $\operatorname{perm}_n(X) = \det_n(X) \in \mathbf{VP}$ over $\mathbb{F}_2$, proving why $\operatorname{char}(\mathbb{F}) \neq 2$ is essential for Valiant's $\mathbf{VNP}$-completeness theorem!
3. **Laser Method Barriers**: **Ambainis, Filmus & Le Gall (STOC 2015)** proved that the classical laser method on CW powers cannot beat $\omega \ge 2.3078$, and **Alman & Vassilevska Williams (FOCS 2018)** proved that *any* CW-power laser method hits an asymptotic barrier above $2.168$.
4. **GCT Occurrence-Obstruction Failure**: **Bürgisser, Ikenmeyer & Panova (*J. AMS* 2019)** proved that no $\mathrm{GL}_{m^2}$-occurrence obstructions separate permanent from determinant for $m \ge n^{25}$, closing the original occurrence-only GCT program.

---

## Stage J — Companion Pure Python Implementation Walkthrough

The companion module [`algebraic_complexity.py`](./algebraic_complexity.py) provides verified pure-Python 3 stdlib implementations:

- **`strassen_2x2_tensor()` & `verify_tensor_decomposition(U, V, W, target_tensor)`**: Exact $\mathbb{Q}$ (`Fraction`) verification of rank-7 $2\times 2$ matrix multiplication and arbitrary 3-tensor decompositions.
- **`strassen_matmul(A, B)`**: Arbitrary-size recursive Strassen matrix multiplication with zero-padding and exact ring-agnostic arithmetic.
- **`bini_border_rank_2x2_approx(X, Y, eps)`**: Evaluates Bini's 5-product border-rank approximation of $(z_{11}, z_{12}, z_{21})$ over exact `Fraction`, demonstrating $O(\varepsilon)$ error convergence as $\varepsilon \to 0$.
- **`berkowitz_det(A)` & `ryser_perm(A)`**: Division-free Berkowitz characteristic-polynomial determinant vs. exponential Ryser inclusion-exclusion permanent.
- **`multilinear_circuit_eval(circuit, assignment)` & `schwartz_zippel_pit(circuit, degree, field_size, trials, rng)`**: Arithmetic DAG evaluation and randomized PIT tester.

---

## Stage K — Industrial & Scientific Grounding

- **Documented Systems & Research Deployments**:
  - *Kernel Synthesis & Matrix-Multiply Discovery*: **Google DeepMind's AlphaTensor** (Fawzi et al., *Nature* 2022) and **AlphaEvolve** (Dupont et al. 2026 `[Preprint (arXiv)]`) search bilinear tensor-rank decompositions for small shapes (such as $4 \times 4$ modular tensors and CW combination optimizations) directly lowering arithmetic multiplication counts in GEMM/TPU kernels.
  - *Symbolic Algebra & Computer Algebra Systems (`FLINT`, `Singular`, `SymPy`)*: Division-free determinant algorithms (Berkowitz/Bird) prevent exponential fraction/denominator blowup in exact integer and polynomial-ring matrices, while randomized Schwartz–Zippel PIT verifies giant symbolic simplifications.
  - *Zero-Knowledge Cryptographic Polynomial Proofs (`zk-SNARKs`, `STARKs`, `Sum-Check`)*: Multilinear extensions, univariate/multivariate PIT (`FRI`, `KZG`), and matrix-product verification all rest on Schwartz–Zippel soundness bounds.
- **Relevant Engineering Roles & Required Skills**: Cryptographic Protocol Engineer (ZK/PIOP), Scientific Linear Algebra Kernel Architect, Computer Algebra Systems Engineer; requires bilinear tensor algebra, finite-field arithmetic, exact division-free linear algebra, and algebraic hardness reductions.
- **Reproducible Portfolio Project**: Benchmark division-free `berkowitz_det` against `ryser_perm` on structured $n \times n$ integer matrices ($n \le 12$), and sweep Bini's rank-5 border-rank scheme across $\varepsilon = 10^{-1} \dots 10^{-6}$ verifying exact $O(\varepsilon)$ truncation slope.

---

## Stage L — Cross-Multiverse Connections & Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from Divide-and-Conquer (`01.01`), Reductions (`01.07`), and Randomized Algorithms (`01.09`) when computation is restricted to exact polynomial/bilinear arithmetic over fields $(\mathbb{F}, +, \times)$—replacing bit-level Turing gates with arithmetic DAGs, 3-tensors, and Zariski orbit closures.
2. **What Is Genuinely Algorithmic**: Strassen rank-7 recursion, Bini border-rank $\varepsilon$-approximations, Schönhage's Asymptotic Sum Inequality, Coppersmith–Winograd Laser Method, Baur–Strassen simultaneous gradients, Berkowitz division-free determinant, Valiant $\mathbf{VP}/\mathbf{VNP}$ $p$-projections, Schwartz–Zippel PIT, Kabanets–Impagliazzo equivalence, and Limaye–Srinivasan–Tavenas shifted-partial-derivative lower bounds.
3. **Required Mathematical Foundations**: Linear algebra and eigenvalues (`00.1`), Divide-and-Conquer recurrences (`01.01`), randomized hashing/concentration (`01.09`), NP-completeness reductions (`01.07`), and basic multilinear algebra / polynomial rings (`03.07`).
4. **Topics Belonging to a Separate Discipline**: Hardware systolic-array / GPU Tensor-Core RTL design, IEEE-754 floating-point stability engineering, and pure commutative algebraic geometry (scheme cohomology / $\mathrm{GL}_n$ plethysm combinatorics unconnected to circuit lower bounds) belong to Computer Architecture, Numerical Stability Engineering, and Pure Mathematics rather than TDA.
5. **Cross-Branch Knowledge Transfer**:
   - *Core & Advanced TDA*: Extends Strassen D&C ([`01-core-tda/divide-and-conquer`](../../../01-core-tda/divide-and-conquer/README.md)), Schwartz–Zippel ([`01-core-tda/randomized-algorithms`](../../../01-core-tda/randomized-algorithms/README.md)), and subcubic APSP/Negative-Triangle $\omega$-matrix reductions ([`02-advanced-tda/fine-grained-complexity`](../../../02-advanced-tda/fine-grained-complexity/README.md)).
   - *Stage 03 Sister Branches*: Connects to polynomial rings & Gröbner bases ([`07-algebra-number-theory-and-cryptography`](../07-algebra-number-theory-and-cryptography/README.md)), Sum-check $\mathbf{IP} = \mathbf{PSPACE}$ and FRI/STARKs ([`10-proof-complexity-and-verifiable-computation`](../10-proof-complexity-and-verifiable-computation/README.md)), and randomized matrix sketching ([`15-randomized-numerical-linear-algebra`](../15-randomized-numerical-linear-algebra/README.md)).
   - *Stage 04 Frontier*: Directly anchors **Dossier 7** ($\omega = 2$ & Laser Barrier) and **Dossier 13** (PIT & $\mathbf{VP}$ vs. $\mathbf{VNP}$) in [`level-6-frontier-dossiers.md`](../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md).
6. **What a Student Should Learn**: Verify Strassen's rank-7 and Bini's rank-5 border-rank decompositions, prove Schwartz–Zippel, Baur–Strassen, and Schönhage's Asymptotic Sum Inequality, implement division-free Berkowitz determinant vs. Ryser permanent, diagnose Laser Method and GCT occurrence barriers, and validate [`algebraic_complexity.py`](./algebraic_complexity.py).

---

## Stages M & N — Level 5 Doctoral Preparation & Level 6 Frontier Challenges

- **Level 5 Doctoral Seminar Track** (see [`phd-pathways/README.md`](../../../04-research-frontier/phd-pathways/README.md), Assignments 8 & 13):
  1. Prove the complete **Limaye–Srinivasan–Tavenas (*J. ACM* 2025)** superpolynomial lower bound for constant-depth arithmetic circuits over $\mathbb{C}/\mathbb{Q}$ via set-multilinearization and word-design relative rank.
  2. Analyze **Kabanets–Impagliazzo (2004)** combined with **Agrawal–Vinay (2008) / Tavenas (2013)** depth-4 $\Sigma\Pi\Sigma\Pi$ chasms.
- **Level 6 Frontier Open Questions** (see **Dossier 7** & **Dossier 13** in [`level-6-frontier-dossiers.md`](../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md)):
  - *Matrix Multiplication Exponent $\omega = 2$*: Breaking past the Alman–Williams $2.168$ CW tensor-power laser barrier or proving $\omega = 2$ (or $\omega > 2$).
  - *Deterministic $\mathrm{PIT} \in \mathrm{P}$ & $\mathbf{VP} \neq \mathbf{VNP}$*: Constructing polynomial-size hitting sets for general arithmetic circuits or depth-4 $\Sigma\Pi\Sigma\Pi$ circuits, and finding viable multiplicity obstructions in GCT beyond occurrence obstructions.

---

## Stage O — Authoritative Verified Bibliography

1. **Strassen, V. (1969)**. *Gaussian Elimination is Not Optimal*. Numerische Mathematik, 13(4):354–356. DOI: `10.1007/BF02165411`.
2. **Valiant, L. G. (1979)**. *Completeness Classes in Algebra*. STOC 1979, pp. 249–261. DOI: `10.1145/800135.804419`.
3. **Valiant, L. G. (1979)**. *The Complexity of Computing the Permanent*. Theoretical Computer Science, 8(2):189–201. DOI: `10.1016/0304-3975(79)90044-6`.
4. **Bini, D., Capovani, M., Romani, F., & Lotti, G. (1979)**. *$O(n^{2.7799})$ Complexity for $n \times n$ Approximate Matrix Multiplication*. Information Processing Letters, 8(5):234–235. DOI: `10.1016/0020-0190(79)90113-3`.
5. **Schwartz, J. T. (1980)**. *Fast Probabilistic Algorithms for Verification of Polynomial Identities*. Journal of the ACM, 27(4):701–717. DOI: `10.1145/322217.322225`.
6. **Schönhage, A. (1981)**. *Partial and Total Matrix Multiplication*. SIAM Journal on Computing, 10(3):434–455. DOI: `10.1137/0210032`.
7. **Baur, W., & Strassen, V. (1983)**. *The Complexity of Partial Derivatives*. Theoretical Computer Science, 22(3):317–330. DOI: `10.1016/0304-3975(83)90082-9`.
8. **Valiant, L. G., Skyum, S., Berkowitz, S., & Rackoff, C. (1983)**. *Fast Parallel Computation of Polynomials Using Few Processors*. SIAM Journal on Computing, 12(4):641–644. DOI: `10.1137/0212043`.
9. **Berkowitz, S. J. (1984)**. *On Computing the Determinant in Small Parallel Time Using a Small Number of Processors*. Information Processing Letters, 18(3):147–150. DOI: `10.1016/0020-0190(84)90018-8`.
10. **Coppersmith, D., & Winograd, S. (1990)**. *Matrix Multiplication via Arithmetic Progressions*. Journal of Symbolic Computation, 9(3):251–280. DOI: `10.1016/S0747-7171(08)80013-2`.
11. **Mulmuley, K. D., & Sohoni, M. A. (2001)**. *Geometric Complexity Theory I: An Approach to the P vs. NP and Related Problems*. SIAM Journal on Computing, 31(2):496–526. DOI: `10.1137/S009753970038715X`.
12. **Kabanets, V., & Impagliazzo, R. (2004)**. *Derandomizing Polynomial Identity Testing Means Proving Circuit Lower Bounds*. Computational Complexity, 13(1–2):1–46. DOI: `10.1007/s00037-004-0182-6`.
13. **Ambainis, A., Filmus, Y., & Le Gall, F. (2015)**. *Fast Matrix Multiplication: Limitations of the Laser Method*. STOC 2015, pp. 585–593. DOI: `10.1145/2746539.2746554`.
14. **Bürgisser, P., Ikenmeyer, C., & Panova, G. (2019)**. *No Occurrence Obstructions in Geometric Complexity Theory*. Journal of the American Mathematical Society, 32(1):163–193. DOI: `10.1090/jams/908`.
15. **Limaye, N., Srinivasan, S., & Tavenas, S. (2025)**. *Superpolynomial Lower Bounds Against Low-Depth Algebraic Circuits*. Journal of the ACM, 72(4), Article 26. DOI: `10.1145/3734215` (prelim. FOCS 2021, DOI: `10.1109/FOCS52979.2021.00083`).
16. **Alman, J., Duan, R., Vassilevska Williams, V., Xu, Y., Xu, Z., & Zhou, R. (2025)**. *More Asymmetry Yields Faster Matrix Multiplication*. SODA 2025 ($\omega < 2.371339$). DOI: `10.1137/1.9781611978322.63` | arXiv: `2404.16349`.
17. **`[Preprint (arXiv)]` Dupont, E., Eisenberger, M., Kozlovskii, B., Mehrabian, A., Ruiz, F. J. R., See, A., Zhou, R., Alman, J., Vassilevska Williams, V., & Balog, M. (2026)**. *Improving the matrix multiplication exponent with modern optimization and AlphaEvolve* ($\omega < 2.371177$). arXiv: `2608.16884`.

---

## Stage P — Mastery Verification Checklist

- [ ] Trace Strassen's 7-product $2\times 2$ identity over arbitrary non-commutative blocks and prove $\omega \le \log_2 7$.
- [ ] Prove Baur–Strassen's simultaneous gradient theorem ($\le 5L$ gates) and explain why depth reduction (VSBR) places $\mathbf{VP}$ inside $O(\log^2 n)$ algebraic depth.
- [ ] Explain why $\det_n \in \mathbf{VP}$ (via Berkowitz division-free Toeplitz chains) while $\operatorname{perm}_n$ is $\mathbf{VNP}$-complete over $\operatorname{char}(\mathbb{F}) \neq 2$ (and collapses over $\mathbb{F}_2$).
- [ ] Distinguish tensor rank $R(T)$ from border rank $\underline{R}(T)$ via the $W$-tensor and Bini's rank-5 partial $2\times 2$ decomposition, and prove Schönhage's Asymptotic Sum Inequality.
- [ ] Prove the Schwartz–Zippel Lemma by induction on $n$, state the Kabanets–Impagliazzo equivalence, and summarize the Laser Method (`Ambainis–Filmus–Le Gall`, `Alman–Williams`) and GCT occurrence (`BIP 2019`) barriers vs. `LST 2025` depth-$d$ lower bounds.
- [ ] Complete all 15 graded exercises in [`problems.md`](./exercises/problems.md) and verify [`algebraic_complexity.py`](./algebraic_complexity.py).
