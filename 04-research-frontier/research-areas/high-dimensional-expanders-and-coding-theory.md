# Research Frontier 3: High-Dimensional Expanders and Coding Theory (`high-dimensional-expanders-and-coding-theory.md`)

**Stage**: `04 — Research Frontier & PhD Preparation`  
**Area**: High-Dimensional Expanders (HDX), Matroid Basis Walks, Locally Testable Codes ($c^3$-LTCs), and Good Quantum LDPC Codes  
**Verification Cutoff Date**: November 3, 2026

---

## 1. What Problem Is Being Studied?

One-dimensional expander graphs—sparse graphs $G = (V, E)$ with strong spectral gap $1 - \lambda_2(G) = \Omega(1)$ and edge expansion $h(G) = \Omega(1)$—revolutionized theoretical computer science over the past 50 years (pseudorandomness, error-correcting codes, metric embeddings, and PCPs). **High-Dimensional Expanders (HDX)** generalize expansion from graphs ($1$-dimensional simplicial complexes) to **$d$-dimensional simplicial and cubical complexes** $X = (X(0), X(1), \dots, X(d))$, where $X(k)$ is the set of $(k+1)$-element faces.

Four landmark algorithmic and coding-theoretic problems drive this frontier:

1. **Local-to-Global Spectral Expansion and Rapid Mixing on Simplicial Complexes**: Given a pure $d$-dimensional weighted simplicial complex $X$, define the **up-down** and **down-up random walks** $P_k^{\uparrow\downarrow}, P_k^{\downarrow\uparrow}$ on the $k$-faces $X(k)$ (for example, transitioning from a basis $B \in X(r-1)$ of a rank-$r$ matroid $\mathcal{M}$ to $B \setminus \{e\} \in X(r-2)$ and then to $B \setminus \{e\} \cup \{f\} \in X(r-1)$). When does **local spectral expansion** of the links $X_\sigma$ of faces $\sigma$ imply **global spectral expansion** of the complex and rapid $O(r \log n)$ mixing of Markov chains on combinatorial objects such as matroid bases?
2. **Locally Testable Codes with Constant Rate, Constant Distance, and Constant Locality ($c^3$-LTCs)**: A linear code $C \subseteq \mathbb{F}_2^N$ has **rate** $R = \frac{\dim(C)}{N}$, **relative distance** $\delta = \min_{c \in C \setminus \{0\}} \frac{\|c\|_0}{N}$, and **$(q, \kappa)$-local testability** if there is a randomized tester that reads at most $q$ bits of a word $w \in \mathbb{F}_2^N$, accepts all $c \in C$ with probability $1$, and rejects any $w \notin C$ with probability at least $\kappa \cdot \text{dist}(w, C) / N$. For 30 years after the PCP Theorem (Arora, Lund, Motwani, Sudan & Szegedy 1998), the Goldreich-Sudan conjecture asked: *Do there exist $c^3$-LTCs achieving $R = \Omega(1)$, $\delta = \Omega(1)$, and $q = O(1)$ simultaneously as $N \to \infty$?*
3. **Asymptotically Good Quantum LDPC Codes (The Quantum Tanner Code Conjecture)**: A **Calderbank-Shor-Steane (CSS) Quantum Low-Density Parity-Check (qLDPC) code** of length $N$ is defined by a 3-term chain complex of $\mathbb{F}_2$-vector spaces:
   $$C_2 \xrightarrow{\partial_2} C_1 \xrightarrow{\partial_1} C_0 \quad \text{with} \quad \partial_1 \circ \partial_2 = 0,$$
    Equivalently, two classical parity-check matrices $H_X = \partial_1$ and $H_Z = \partial_2^\top$ satisfying the **commutativity (orthogonality) condition** $H_X H_Z^\top = 0$, where every row and column of $H_X, H_Z$ has constant Hamming weight $w = O(1)$. The code dimension is $K = \dim(\ker \partial_1 / \text{im } \partial_2) = \dim H_1(C_\bullet; \mathbb{F}_2)$ and its distance is $D = \min\{\|v\|_0 : v \in (\ker H_X \setminus \text{rowspace}(H_Z)) \cup (\ker H_Z \setminus \text{rowspace}(H_X))\}$. For over 20 years, the best constructions could not surpass $D = \tilde{O}(\sqrt{N} \text{ polylog } N)$ at constant rate. *Do there exist qLDPC codes with constant locality $w = O(1)$, linear dimension $K = \Theta(N)$, and linear distance $D = \Theta(N)$?*
4. **Explicit Lossless Vertex Expanders**: Construct explicit constant-degree bipartite graphs $G = (L \cup R, E)$ with left-degree $D$ such that every small subset $S \subseteq L$ has neighborhood $|N(S)| \ge (1 - \epsilon) D |S|$ (where $(1-\epsilon)D > D/2$, the threshold needed for linear-time unique-neighbor decoding of expander codes). Until 2025, spectral methods could not break the Kahale $D/2$ eigenvalue barrier for explicit constant-degree graphs without unbalanced degrees.

---

## 2. Why Is It Difficult?

- **The Kahale $D/2$ Spectral Barrier for Vertex Expansion**: For any $D$-regular graph, Alon-Boppana states $\lambda_2 \ge 2\sqrt{D-1} - o(1)$, and Kahale (1995) proved that even in a Ramanujan graph ($\lambda_2 \le 2\sqrt{D-1}$), eigenvalues alone can only certify vertex expansion up to $D/2$. Achieving lossless expansion $(1 - \epsilon)D$ requires higher-order intersection structure beyond 1-dimensional graph eigenvalues.
- **The Commutativity Trap in Quantum LDPC Codes ($H_X H_Z^\top = 0$)**: For classical LDPC codes (Gallager 1962; Sipser & Spielman 1996), a random sparse bipartite graph has constant rate and linear distance because there is no dual orthogonality constraint. In a CSS quantum code, every $X$-stabilizer (row of $H_X$) must intersect every $Z$-stabilizer (row of $H_Z$) in an **even** number of qubits ($H_X H_Z^\top = 0 \pmod 2$). On standard 2D geometric surfaces (like Kitaev's Toric Code on $\mathbb{T}^2$ or $\mathbb{R}\mathbb{P}^2$), Euclidean/homological locality forces systolic trade-offs $K D^2 = O(N^2)$ or $D = O(\sqrt{N})$ (the Bravyi-Poulin-Terhal bound for geometrically local codes).
  > [!IMPORTANT]
  > **Topological Coefficient Caution ($\mathbb{F}_2$ vs. $\mathbb{Z}$ Cohomology)**: When analyzing homological codes on non-orientable surfaces like the real projective plane $\mathbb{R}\mathbb{P}^2$, remember the Universal Coefficient Theorem: the fundamental group is $\pi_1(\mathbb{R}\mathbb{P}^2) \cong \mathbb{Z}_2$, so with $\mathbb{F}_2$ coefficients $H^1(\mathbb{R}\mathbb{P}^2; \mathbb{F}_2) \cong \text{Hom}(\mathbb{Z}_2, \mathbb{F}_2) \cong \mathbb{F}_2$ (storing 1 logical qubit!), whereas with integer coefficients $H^1(\mathbb{R}\mathbb{P}^2; \mathbb{Z}) = \text{Hom}(\mathbb{Z}_2, \mathbb{Z}) = 0$ (torsion vanishes in $H^1(-;\mathbb{Z})$ and shifts to $H^2(\mathbb{R}\mathbb{P}^2; \mathbb{Z}) \cong \mathbb{Z}_2$). Never swap $\mathbb{F}_2$ and $\mathbb{Z}$ cohomology!
- **Propagation of Local Spectral Errors Across Dimensions**: When lifting spectral expansion from links $X_v$ to the global 1-skeleton $X^{(1)}$, the spectral bound degrades at each dimension step. If the link expansion $\lambda$ is not sufficiently small ($\lambda < \frac{1}{d}$), the global bound blows up to $1$.

---

## 3. Which Classical Paradigms Are Insufficient?

| Classical Paradigm | Limitation | Why It Fails on HDX / qLDPC / Matroid Walks |
| :--- | :--- | :--- |
| **1D Expander Codes (Sipser-Spielman 1996)** | Classical LDPC only ($C_1 \to C_0$) | Lacks a second boundary map $\partial_2$ with $\partial_1 \partial_2 = 0$; cannot enforce small-set coboundary expansion needed for local testability ($c^3$-LTC) or quantum $Z$-distance. |
| **Hypergraph Product Codes (Tillich-Zémor 2014)** | $K = \Theta(N)$, but $D = \Theta(\sqrt{N})$ | Taking the Cartesian tensor product of two 1D classical expander codes creates canonical non-trivial cycles of weight $O(\sqrt{N})$ along a single factor fiber. |
| **Canonical Paths / Coupling for Matroid Walks (Jerrum-Sinclair)** | Exponentially many paths or requires $O(n^3)$ conductance | Constructing non-congested canonical paths on the basis exchange graph of an arbitrary matroid failed for 30 years until spectral independence / log-concavity bypassed combinatorial path routing. |

---

## 4. What New Techniques Are Being Developed?

### 4.1 Oppenheim's Trickle-Down Theorem (Local-to-Global Spectral Expansion, 2018)
For a weighted pure $d$-dimensional simplicial complex $X$, the **link** of a vertex $v \in X(0)$ is the $(d-1)$-dimensional complex $X_v = \{\tau \setminus \{v\} : \tau \in X, v \in \tau\}$. How can we certify that the global 1-skeleton $X^{(1)}$ is a spectral expander just by checking local links $X_v$?

**Oppenheim (2018)** proved the **Trickle-Down Theorem**: if $X^{(1)}$ is connected and for every vertex $v \in X(0)$, the second largest eigenvalue of the normalized walk on the 1-skeleton of the link $X_v$ satisfies $\lambda_2(X_v) \le \lambda \le \frac{1}{2}$, then the global 1-skeleton $X^{(1)}$ satisfies:
$$\lambda_2\left(X^{(1)}\right) \le \frac{\lambda}{1 - \lambda}.$$

> [!WARNING]
> **Mathematical Sign Integrity (Minus, Not Plus!)**: Notice the denominator is **$1 - \lambda$** (so $\frac{\lambda}{1 - \lambda} > \lambda$ for $\lambda \in (0, 1/2]$), NOT $1 + \lambda$. Why? As we step *up* in global scale from local links $X_v$ to the global 1-skeleton $X^{(1)}$, spectral expansion gets slightly *worse* (the eigenvalue bound increases from $\lambda$ to $\frac{\lambda}{1-\lambda}$). Iterating this across $d$ dimensions, if all $(d-1)$-links have $\lambda_2 \le \frac{\lambda}{1 + (d-1)\lambda}$, then the global 1-skeleton has $\lambda_2(X^{(1)}) \le \frac{\lambda}{1 - (d-1)\lambda}$!

### 4.2 Log-Concave (Lorentzian) Polynomials and Matroid Basis Walks (Anari, Liu, Oveis Gharan & Vinzant, STOC 2019)
Let $\mathcal{M} = ([n], \mathcal{B})$ be a matroid of rank $r$. Its generating polynomial is $g_{\mathcal{M}}(x_1, \dots, x_n) = \sum_{B \in \mathcal{B}} \prod_{i \in B} x_i$.
- **Anari, Liu, Oveis Gharan & Vinzant (STOC 2019)** (concurrently developed as **Lorentzian polynomials** by Brändén & Huh, *Annals of Math.* 2020) proved that $\log g_{\mathcal{M}}(x)$ is **concave** over the positive orthant $\mathbb{R}_{>0}^n$.
- Consequently, the Hessian $\nabla^2 \log g_{\mathcal{M}}(x)$ at every link of the matroid simplicial complex has **at most one positive eigenvalue**, implying that the 1-skeleton of every link $X_\sigma$ of the matroid independent-set complex has **zero positive second eigenvalue** ($\lambda_2(X_\sigma) \le 0$)!
- Applying the Garland / Oppenheim local-to-global spectral decomposition immediately implies that the down-up walk $P_{r-1}^{\downarrow\uparrow}$ on the bases $\mathcal{B}$ of *any* rank-$r$ matroid has spectral gap $\ge \frac{1}{r}$ and mixes in $O(r (\log r + \log \log |\mathcal{B}|))$ steps—resolving Mihail and Vazirani's (1989) 30-year-old conjecture!

### 4.3 Left-Right Cayley Complexes and Quantum Tanner Codes (Panteleev & Kalachev STOC 2022; Leverrier & Zémor FOCS 2022; Dinur et al. STOC 2022)
Why did 1D graph products get stuck at $D = O(\sqrt{N})$? Because in a Cartesian product $G_A \times G_B$, the groups acting on the two coordinates commute globally without mixing.

**Dinur, Evra, Livne, Lubotzky, and Mozes (STOC 2022)**, **Panteleev and Kalachev (STOC 2022)**, and **Leverrier and Zémor (FOCS 2022)** replaced Cartesian graph products with a **Left-Right Cayley Complex** (or lifted product over a non-abelian group $G$, such as $\text{PSL}_2(\mathbb{F}_q)$):
- Let $G$ be a finite group with two symmetric generating sets $A, B \subset G$ of constant size $\Delta = |A| = |B|$ satisfying the **Total No-Conjugacy condition** ($a g \ne g b$ for $a \in A, b \in B, g \in G$).
- Construct a 2-dimensional cubical complex $X$ with:
  - **Vertices** $X(0) = G \times \{0, 1\}^2$ (four copies $V_{00}, V_{01}, V_{10}, V_{11}$ of $G$).
  - **Horizontal / Left edges** generated by left multiplication $(g \mapsto a g)$ for $a \in A$.
  - **Vertical / Right edges** generated by right multiplication $(g \mapsto g b)$ for $b \in B$.
  - **2D Squares (4-cycles)** $X(2)$: Since left multiplication and right multiplication commute in $G$—that is, $(a g) b = a (g b)$—every triplet $(g, a, b) \in G \times A \times B$ forms a canonical 4-cycle $(g, ag, agb, gb)$!
- By placing qubits (or code bits) on the squares $Q = X(2)$ and placing local classical base codes $C_A, C_B \subseteq \mathbb{F}_2^\Delta$ on the local link views $A \times B$ around vertices in $V_{00} \cup V_{11}$ ($X$-checks) and $V_{01} \cup V_{10}$ ($Z$-checks), the commutation $(ag)b = a(gb)$ automatically guarantees $H_X H_Z^\top = 0$ while the non-abelian Ramanujan spectral expansion of $(G, A)$ and $(G, B)$ prevents low-weight codewords from trapping inside 1D fibers!

### 4.4 Explicit Lossless Vertex Expanders from HDX (Hsieh, Lin, Mohanty, O'Donnell & Zhang, FOCS 2025)
In **FOCS 2025**, **Hsieh, Lin, Mohanty, O'Donnell, and Zhang** resolved the long-standing open problem of constructing explicit constant-degree **lossless vertex expanders** by combining a high-dimensional expander base complex (specifically, a 2D Ramanujan / Cayley complex whose links have small sub-graph density) with a customized **gadget-lifting** operation, bypassing Kahale's 1D spectral barrier by controlling 2-face triangle/4-cycle collisions directly via HDX link expansion.

---

## 5. What Has Actually Been Proven?

### Theorem 3.1 (Oppenheim's Trickle-Down Theorem — Oppenheim, *Comb. Probab. Comput.* 2018)
*Let $X$ be a pure $d$-dimensional weighted simplicial complex such that $X^{(1)}$ is connected and the 1-skeleton of every link $X_\sigma$ of codimension $\ge 2$ is connected. If for every vertex $v \in X(0)$, the normalized random walk on the link $X_v$ satisfies $\lambda_2(X_v) \le \lambda \le \frac{1}{2}$, then:*
$$\lambda_2\left(X^{(1)}\right) \le \frac{\lambda}{1 - \lambda}.$$

### Theorem 3.2 (Rapid Mixing of Matroid Basis Exchange Walks — Anari, Liu, Oveis Gharan & Vinzant, STOC 2019)
*For any matroid $\mathcal{M} = ([n], \mathcal{B})$ of rank $r$, the generating polynomial $g_{\mathcal{M}}(x)$ is strongly log-concave on $\mathbb{R}_{>0}^n$. Consequently, the down-up basis-exchange Markov chain on $\mathcal{B}$ has spectral gap $\ge \frac{1}{r}$ and mixing time $T_{\text{mix}}(\epsilon) \le O\left(r \left(\log r + \log \frac{1}{\epsilon}\right)\right)$ from a warm start (and $O(r^2 \log n)$ from an arbitrary basis).*

### Theorem 3.3 (Existence of $c^3$-Locally Testable Codes — Dinur, Evra, Livne, Lubotzky & Mozes, STOC 2022; Panteleev & Kalachev, STOC 2022)
*There exists an explicit infinite family of binary linear codes $\{C_N \subseteq \mathbb{F}_2^N\}_{N \to \infty}$ mounted on Left-Right Cayley Complexes that simultaneously achieve:*
1. **Constant Rate**: $R = \frac{\dim(C_N)}{N} \ge c_1 > 0$,
2. **Constant Relative Distance**: $\delta = \frac{d(C_N)}{N} \ge c_2 > 0$, and
3. **Constant-Query Local Testability**: $q = O(1)$ queries with constant soundness $\kappa > 0$.

### Theorem 3.4 (Asymptotically Good Quantum LDPC Codes — Panteleev & Kalachev, STOC 2022; Leverrier & Zémor, FOCS 2022)
*There exists an explicit family of CSS Quantum LDPC codes $[[N, K, D]]$ with constant stabilizer weight $w = O(1)$, linear dimension $K = \Theta(N)$, and linear minimum distance $D = \Theta(N)$, together with a linear-time $O(N)$ syndrome decoding algorithm correcting up to $\Omega(N)$ adversarial qubit errors.*

### Theorem 3.5 (Explicit Lossless Vertex Expanders — Hsieh, Lin, Mohanty, O'Donnell & Zhang, FOCS 2025)
*For every $\epsilon > 0$ and target constant imbalance ratio, there exist explicit, strongly polynomial-time constructible bipartite graphs $G = (L \cup R, E)$ with constant left-degree $D = O_{\epsilon}(1)$ such that every subset $S \subseteq L$ of size $|S| \le \delta |L|$ satisfies $|N(S)| \ge (1 - \epsilon) D |S|$.*

---

## 6. What Remains Unresolved?

1. **Quantum PCP Conjecture (qPCP)**: Now that the Quantum LDPC Code Conjecture (the "zero-temperature / exact ground-state" prerequisite to qPCP) is solved via Quantum Tanner Codes, the **Quantum PCP Conjecture** asks whether approximating the ground-state energy of a local quantum Hamiltonian $H = \sum_{i=1}^m H_i$ to within constant relative error $\epsilon m$ is $\text{QMA}$-hard.
2. **Optimal Mixing Time $O(r \log r)$ from Worst-Case Start for Matroids and Beyond**: Following Anari et al. (STOC 2019), modified log-Sobolev inequalities (Cryplan, Jerrum, Vigoda; Anari, Liu, Oveis Gharan, Vinzant, Vuong STOC 2021) improved matroid basis mixing to $O(r \log r)$. Extending spectral independence and optimal log-Sobolev constants to all anti-matroids, general polymatroids, and spin systems right up to the uniqueness threshold remains active.
3. **Practical Small-Block Quantum Tanner Codes and Fault-Tolerant Logical Gates**: While Quantum Tanner Codes achieve $[[N, \Theta(N), \Theta(N)]]$ asymptotically, the group size $|G| = |\text{PSL}_2(\mathbb{F}_q)| = \Theta(q^3)$ makes the smallest non-trivial instances relatively large ($N \sim 10^3 - 10^4$), and designing low-overhead transversal or fault-tolerant non-Clifford gates on HDX complexes is a major 2024–2026 research front.

---

## 7. Which Lower Bounds or Barriers Are Known?

- **Bravyi-Poulin-Terhal Geometric Locality Barrier (2010)**: Any CSS quantum code embedded in $D$-dimensional Euclidean space $\mathbb{R}^D$ whose stabilizers have bounded geometric diameter $O(1)$ must obey $K \cdot d^{\frac{2}{D-1}} \le O(N)$. In particular, in 2D ($D=2$), $K d^2 = O(N)$ and $d = O(\sqrt{N})$. Thus, asymptotically good qLDPC codes **cannot** be geometrically local in any finite Euclidean dimension $\mathbb{R}^D$; they require expander interconnectivity!
- **Kahale's Eigenvalue Barrier (1995)**: For any $D$-regular graph, second-eigenvalue expansion alone cannot guarantee vertex expansion better than $\frac{D}{2} \left(1 + o(1)\right)$, proving that lossless expansion $(1-\epsilon)D$ must inspect higher-order subgraph structure (as achieved via HDX in FOCS 2025).

---

## 8. What Assumptions Are Required?

- All theorems in this area (Oppenheim 2018, Anari et al. 2019, Panteleev-Kalachev 2022, Leverrier-Zémor 2022, Dinur et al. 2022, Hsieh et al. 2025) are **unconditional mathematical theorems**.
- Explicit constructions rely on explicit families of **Ramanujan Cayley graphs** (Lubotzky, Phillips & Sarnak 1988) over $\text{PSL}_2(\mathbb{F}_q)$ or $\text{PGL}_2(\mathbb{F}_q)$.

---

## 9. Most Important Recent Papers (2018–2025)

| Paper & Authors | Venue & Year | Identifier (DOI / arXiv) | Status | Core Result |
| :--- | :--- | :--- | :--- | :--- |
| **I. Oppenheim**, *Local Spectral Expansion Approach to High Dimensional Expanders Part I: Descent of Spectral Gaps* | *Comb. Probab. Comput.* 2018 | `DOI:10.1017/S0963548317000384` / `arXiv:1709.04431` | Peer-Reviewed Journal | Proves the Trickle-Down Theorem $\lambda_2(X^{(1)}) \le \frac{\lambda}{1-\lambda}$ descending spectral gaps from links to global 1-skeletons. |
| **N. Anari, K. Liu, S. Oveis Gharan & C. Vinzant**, *Log-Concave Polynomials II: High-Dimensional Walks and an FPRAS for Counting Bases of a Matroid* | STOC 2019 / *Annals of Math.* 2024 | `DOI:10.1145/3313276.3316385` / `arXiv:1811.01816` | Peer-Reviewed Conference & Journal | Proves strong log-concavity of matroid basis polynomials and rapid mixing of matroid basis-exchange walks via HDX. |
| **P. Panteleev & G. Kalachev**, *Asymptotically Good Quantum and Locally Testable Classical LDPC Codes* | STOC 2022 | `DOI:10.1145/3519935.3520017` / `arXiv:2111.03654` | Peer-Reviewed Conference | First construction of asymptotically good qLDPC codes $[[N, \Theta(N), \Theta(N)]]$ and $c^3$-LTCs via lifted products. |
| **I. Dinur, S. Evra, R. Livne, A. Lubotzky & S. Mozes**, *Locally Testable Codes with Constant Rate, Distance, and Locality* | STOC 2022 | `DOI:10.1145/3519935.3520024` / `arXiv:2111.04808` | Peer-Reviewed Conference | Constructs $c^3$-LTCs using Left-Right Cayley Complexes and iterative error reduction on 2D cubical HDX. |
| **A. Leverrier & G. Zémor**, *Quantum Tanner Codes* | FOCS 2022 | `DOI:10.1109/FOCS54457.2022.00117` / `arXiv:2202.13641` | Peer-Reviewed Conference | Clean geometric formulation of good qLDPC codes on Left-Right Cayley Complexes with linear-time decoders. |
| **J.-T. Hsieh, T.-C. Lin, S. Mohanty, R. O'Donnell & R. Zhang**, *Explicit Lossless Vertex Expanders* | FOCS 2025 | `arXiv:2502.02587` | Peer-Reviewed Conference | Constructs the first explicit constant-degree lossless bipartite vertex expanders via high-dimensional expanders. |

---

## 10. Mathematical Prerequisites Needed

1. **Spectral Graph Theory & Markov Chain Mixing**: Normalized Laplacians, Rayleigh quotients, Cheeger's inequality, conductance, and Poincaré / log-Sobolev inequalities.
2. **Algebraic Topology of Chain Complexes**: Boundary $\partial_k$ and coboundary $\delta^k$ operators over $\mathbb{F}_2$ and $\mathbb{R}$, homology $H_k = \ker \partial_k / \text{im } \partial_{k+1}$, cohomology $H^k = \ker \delta^k / \text{im } \delta^{k-1}$, and Hodge Laplacians $L_k = \partial_{k+1}\partial_{k+1}^* + \partial_k^* \partial_k$.
3. **Matroid Theory & Real-Stable / Lorentzian Polynomials**: Basis exchange axiom, rank functions, and Hessian signatures of homogeneous polynomials.
4. **Algebraic Coding Theory & Group Theory**: Parity-check matrices, Tanner graphs, Reed-Solomon / tensor codes, and Cayley graphs of $\text{PSL}_2(\mathbb{F}_q)$.

---

## 11. What Should I Study in Stages 00–03 First?

1. **[`02-advanced-tda/matroid-and-submodular-optimization/`](../../02-advanced-tda/matroid-and-submodular-optimization/)**: Master matroid axioms, independent sets, basis exchange, and matroid intersection.
2. **[`03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md`](../../03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md)**: Study the graph Laplacian $L = D - A$, normalized Laplacian $\mathcal{L}$, and Cheeger's inequality.
3. **[`03-beyond-tda/other-fields/computational-topology-and-persistent-homology.md`](../../03-beyond-tda/other-fields/computational-topology-and-persistent-homology.md)**: Study simplicial complexes, boundary matrices $\partial_k$ with $\partial_{k-1} \partial_k = 0$, and Hodge theory.
4. **[`03-beyond-tda/branches/08-information-theory-and-coding/`](../../03-beyond-tda/branches/08-information-theory-and-coding/README.md)**: Review classical linear error-correcting codes, rate-distance trade-offs, and parity checks.
