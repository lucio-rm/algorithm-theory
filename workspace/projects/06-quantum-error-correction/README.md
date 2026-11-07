# Practical Project 06: Quantum Stabilizer Code Syndrome Decoding & Topological Surface Code Fault-Tolerance Engine

**Identifier**: `quantum-error-correction`  
**Paradigms**: Stage 03 Branch 06 (Quantum Information, Stabilizer Formalism & Fault-Tolerant Topological Codes) + Stage 01/02 (Graph Shortest Paths, Minimum-Weight Perfect Matching & Disjoint-Set Union-Find Peeling) + Linear Algebra over $\mathbb{F}_2$ (Symplectic Geometry)  
**Standard**: AGENTS.md Rules 3, 4, 6, 9, 10 & `integrative-project-design` Protocol  
**Language**: Pure Python 3 standard library (zero external dependencies)

---

## 1. Problem Statement & Motivation

Physical quantum processors suffer from continuous decoherence, gate imperfections, and measurement bit-flips at physical error rates $p \approx 10^{-3} - 10^{-2}$, whereas utility-scale quantum algorithms (such as Shor's factoring algorithm or quantum chemistry Hamiltonian simulation) require logical gate error rates below $10^{-12}$. Because the **Quantum No-Cloning Theorem** (Wootters & Zurek 1982) forbids copying unknown quantum states $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$, and direct measurement collapses superposition, **Quantum Error Correction (QEC)** must extract discrete error syndromes via non-destructive multi-qubit parity checks without learning any information about the encoded logical state.

This capstone project implements a complete, zero-dependency **Quantum Stabilizer & Topological Surface Code Fault-Tolerance Engine**:
1. **Binary Symplectic Pauli Tableau Engine**: Maps $n$-qubit Pauli operators $P \in \mathcal{P}_n$ into binary symplectic vectors $(x \mid z) \in \mathbb{F}_2^{2n}$, verifying commutativity and extracting syndromes via symplectic inner products over $\mathbb{F}_2$.
2. **Block Stabilizer & CSS Decoders**: Full syndrome lookup and degeneracy-aware verification for the **Steane $[[7, 1, 3]]$ CSS Code** and **Shor $[[9, 1, 3]]$ Nine-Qubit Code**.
3. **Kitaev 2D Toric / Surface Code $[[2L^2, 2, L]]$**: Periodic $L \times L$ lattice generator with $2L^2$ edge qubits, $L^2$ vertex star stabilizers $A_v$, $L^2$ face plaquette stabilizers $B_p$, and non-trivial homology cycles $\bar{X}_1, \bar{X}_2, \bar{Z}_1, \bar{Z}_2$.
4. **Topological Syndrome Decoders**: Both an exact **Minimum-Weight Perfect Matching (MWPM)** decoder over toroidal Manhattan geodesics and the **Delfosse-Nickerson Union-Find Peeling Decoder** running in nearly linear $O(n \alpha(n))$ time.

---

## 2. System Architecture

```text
                +-----------------------------------------------+
                | Depolarizing Channel Error E in P_n           |
                | Pr(I) = 1 - p, Pr(X) = Pr(Y) = Pr(Z) = p / 3  |
                +-----------------------------------------------+
                                        |
                                        v
                +-----------------------------------------------+
                | Binary Symplectic Mapper: E <-> e = (e_x|e_z) |
                | Syndrome Extraction: s = H_symp * Omega * e^T |
                +-----------------------------------------------+
                                        |
                   +--------------------+--------------------+
                   |                                         |
                   v                                         v
+-------------------------------------+   +-------------------------------------+
| Block Stabilizer Codes              |   | Topological 2D Toric Code [[2L^2,2]]|
| - Steane [[7, 1, 3]] CSS Hamming    |   | - Star A_v = prod X_e (Z-defects)   |
| - Shor [[9, 1, 3]] Concatenated     |   | - Plaquette B_p = prod Z_e (X-def)  |
+-------------------------------------+   +-------------------------------------+
                   |                                         |
                   v                              +----------+----------+
+-------------------------------------+           |                     |
| Minimum-Weight Coset Lookup Decoder |           v                     v
| Recovery R = argmin wt(E') s.t.     |   +---------------+   +-----------------+
| H_symp * Omega * (E')^T = s         |   | Toric MWPM    |   | Union-Find      |
+-------------------------------------+   | Geodesic      |   | Cluster Growth  |
                   |                      | Matching      |   | & Tree Peeling  |
                   |                      +---------------+   +-----------------+
                   +--------------------+--------------------+
                                        |
                                        v
                +-----------------------------------------------+
                | Homology & Logical Verification               |
                | Residual C = R * E:                           |
                |   1. Syndrome(C) == 0                         |
                |   2. <C, bar_X_l>_s == 0 & <C, bar_Z_l>_s == 0|
                +-----------------------------------------------+
```

---

## 3. Mathematical Formulation & Proofs

### 3.1 Gottesman Stabilizer Formalism & Binary Symplectic Geometry

The **$n$-qubit Pauli group** is defined as:
$$\mathcal{P}_n = \{\pm 1, \pm i\} \times \{I, X, Y, Z\}^{\otimes n}.$$
An $[[n, k, d]]$ **stabilizer code** (Gottesman 1997) is the $2^k$-dimensional joint $+1$-eigenspace $\mathcal{C}(\mathcal{S}) = \{|\psi\rangle \in (\mathbb{C}^2)^{\otimes n} : S|\psi\rangle = +|\psi\rangle \ \forall S \in \mathcal{S}\}$ of an abelian subgroup $\mathcal{S} = \langle g_1, \dots, g_{n-k} \rangle \subset \mathcal{P}_n$ satisfying $-I^{\otimes n} \notin \mathcal{S}$.

Every $n$-qubit Pauli operator $P = i^\phi \bigotimes_{q=0}^{n-1} X^{x_q} Z^{z_q}$ (where $Y = i X Z$ corresponds to $x_q = 1, z_q = 1$) projects modulo global phase onto a $2n$-bit row vector in the **binary symplectic vector space** $\mathbb{F}_2^{2n}$:
$$v(P) = (x_0, \dots, x_{n-1} \mid z_0, \dots, z_{n-1}) \in \mathbb{F}_2^{2n}.$$
Group multiplication modulo phase reduces to vector addition over $\mathbb{F}_2$: $v(P \cdot Q) = v(P) \oplus v(Q)$.

**Theorem 1 (Symplectic Commutativity Criterion)**:
Two Pauli operators $P, Q \in \mathcal{P}_n$ with binary symplectic vectors $u = (u_x \mid u_z)$ and $v = (v_x \mid v_z)$ commute ($PQ = QP$) if and only if their **symplectic inner product** vanishes modulo 2:
$$\langle u, v \rangle_s := u_x \cdot v_z + u_z \cdot v_x = u \Omega v^T \equiv 0 \pmod 2, \qquad \Omega = \begin{pmatrix} 0 & I_n \\ I_n & 0 \end{pmatrix}.$$

*Proof*: On each single qubit $q \in \{0, \dots, n-1\}$, $X^{u_{x,q}} Z^{u_{z,q}}$ and $X^{v_{x,q}} Z^{v_{z,q}}$ anticommute (picking up a factor of $(-1)^1$) if and only if $u_{x,q} v_{z,q} + u_{z,q} v_{x,q} \equiv 1 \pmod 2$. Multiplying across all $n$ tensor factors yields $P Q = (-1)^{\sum_{q=0}^{n-1} (u_{x,q} v_{z,q} + u_{z,q} v_{x,q})} Q P = (-1)^{\langle u, v \rangle_s} Q P$. $\blacksquare$

Arranging the $m = n - k$ stabilizer generators as rows of the parity-check matrix $H_{\text{symp}} = (H_X \mid H_Z) \in \mathbb{F}_2^{m \times 2n}$, the abelian condition is $H_{\text{symp}} \Omega H_{\text{symp}}^T = H_X H_Z^T + H_Z H_X^T = 0 \pmod 2$, and the **syndrome** of an error $E \leftrightarrow e = (e_x \mid e_z)$ is:
$$s(E) = H_{\text{symp}} \Omega e^T = (H_X e_z^T + H_Z e_x^T) \bmod 2 \in \mathbb{F}_2^{n-k}.$$

---

### 3.2 Calderbank-Shor-Steane (CSS) Codes, Steane $[[7,1,3]]$, and Shor $[[9,1,3]]$

Given two classical binary linear codes $C_1 = [n, k_1, d_1]$ and $C_2 = [n, k_2, d_2]$ with $C_2^\perp \subseteq C_1$, the **CSS construction** (Calderbank & Shor 1996; Steane 1996) places the parity-check matrix $H(C_2^\perp)$ in the $X$-block and $H(C_1)$ in the $Z$-block:
$$H_{\text{CSS}} = \begin{pmatrix} H_X & 0 \\ 0 & H_Z \end{pmatrix}, \qquad H_X H_Z^T \equiv 0 \pmod 2$$
yielding an $[[n, k_1 + k_2 - n, \ge \min(d_1, d_2)]]$ quantum code where bit-flip ($X$) and phase-flip ($Z$) syndromes decouple completely.

- **Steane $[[7, 1, 3]]$ Code**: Uses the self-orthogonal classical $[7, 4, 3]$ Hamming parity-check matrix for both $H_X$ and $H_Z$:
  $$H_X = H_Z = \begin{pmatrix} 1 & 0 & 1 & 0 & 1 & 0 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 & 1 & 1 \end{pmatrix}.$$
  Since $H_X$ has all $7$ distinct non-zero 3-bit columns, every single-qubit $X_q, Z_q, Y_q$ error produces a unique 6-bit syndrome, making the Steane code a **non-degenerate** distance-$3$ code.
- **Shor $[[9, 1, 3]]$ Code**: Concatenates the 3-qubit phase-flip code with the 3-qubit bit-flip code using $6$ weight-2 $Z$-stabilizers ($Z_0 Z_1, Z_1 Z_2, Z_3 Z_4, Z_4 Z_5, Z_6 Z_7, Z_7 Z_8$) and $2$ weight-6 $X$-stabilizers ($X_0 \cdots X_5, X_3 \cdots X_8$). It is **degenerate**: single-qubit phase errors $Z_0, Z_1, Z_2$ share the identical syndrome because $Z_0 Z_1 \in \mathcal{S}$, so applying $R = Z_0$ when $E = Z_1$ leaves residual $R E = Z_0 Z_1 \in \mathcal{S}$, which acts as the identity on the logical codespace.

---

### 3.3 Kitaev 2D Toric / Surface Code $[[2L^2, 2, L]]$ & Homology Proof

Consider an $L \times L$ square lattice on the periodic 2-torus $\mathbb{T}^2 = \mathbb{Z}_L \times \mathbb{Z}_L$ with $|V| = L^2$ vertices, $|E| = 2L^2$ edges ($L^2$ horizontal, $L^2$ vertical), and $|F| = L^2$ square faces (plaquettes). Place one physical qubit on each edge $e \in E$ ($n = 2L^2$). For each vertex $v \in V$ and face $p \in F$, define the **star** and **plaquette** stabilizer generators (Kitaev 2003):
$$A_v = \prod_{e \ni v} X_e, \qquad B_p = \prod_{e \in \partial p} Z_e.$$

**Theorem 2 (Topological Commutativity & Code Parameters of the Toric Code)**:
Every star operator $A_v$ commutes with every plaquette operator $B_p$, and the code parameters are $[[2L^2, 2, L]]$.

*Proof*:
1. **Commutativity**: A vertex $v$ and a face $p$ are either disjoint (sharing $0$ edges) or $v$ is one of the $4$ corner vertices of the square face $p$, in which case exactly $2$ edges of $\partial p$ are incident to $v$. Since $0$ and $2$ are both even, $\langle v(A_v), v(B_p) \rangle_s \equiv 0 \pmod 2$, so $[A_v, B_p] = 0$.
2. **Dimension $k = 2$**: Because $\prod_{v \in V} A_v = I$ and $\prod_{p \in F} B_p = I$ are the only dependencies among the generators, there are $(L^2 - 1) + (L^2 - 1) = 2L^2 - 2$ independent stabilizer generators, leaving $k = 2L^2 - (2L^2 - 2) = 2$ encoded logical qubits.
3. **Homology & Distance $d = L$**: Viewing $Z$-type operators as $\mathbb{F}_2$ 1-chains $c \in C_1(\mathbb{T}^2; \mathbb{F}_2)$, the star syndrome is the boundary map $\partial_1 c \in C_0(\mathbb{T}^2; \mathbb{F}_2)$. An operator commutes with all $A_v$ iff $\partial_1 c = 0$ ($c \in \ker \partial_1 = Z_1$, a 1-cycle), and lies in the plaquette stabilizer group iff $c \in \operatorname{im} \partial_2 = B_1$ (a 1-boundary). Thus logical operators correspond to non-trivial first homology classes in $H_1(\mathbb{T}^2; \mathbb{F}_2) = Z_1 / B_1 \cong \mathbb{F}_2 \oplus \mathbb{F}_2$, whose shortest non-contractible cycles wrap around the torus with minimum weight $d = L$. $\blacksquare$

---

### 3.4 Minimum-Weight Perfect Matching (MWPM) & Union-Find Peeling Decoders

An error chain $E_X$ on primal edges violates plaquette stabilizers at its boundary $\partial^* E_X = \{p_1, \dots, p_{2m}\}$.
- **Minimum-Weight Perfect Matching Decoder** (Dennis, Kitaev, Landahl & Preskill 2002): Constructs the complete graph on the $2m$ syndrome defects weighted by toroidal Manhattan distance $d_{\mathbb{T}}(u, v)$, finds a perfect matching minimizing total distance, and flips qubits along the shortest geodesics connecting matched pairs. Any error of weight $w \le \lfloor (L - 1) / 2 \rfloor$ is guaranteed to pair within the trivial homology class.
- **Delfosse-Nickerson Union-Find Peeling Decoder** (Delfosse & Nickerson 2021): Avoids the $O(m^3)$ Blossom matching bottleneck by growing odd-parity syndrome clusters along lattice edges using Tarjan's Disjoint-Set Union-Find structure until every cluster has even defect parity, then peeling a spanning forest from the leaves up in $O(n)$ time—achieving $O(n \alpha(n))$ total runtime for real-time cryogenic FPGA/ASIC syndrome decoding.

---

## 4. Verified Industrial Systems Deployments

| Organization / System | Hardware / Architecture | Algorithmic Deployment & Verified Reference |
| :--- | :--- | :--- |
| **Google Quantum AI (Willow & Sycamore Processors)** | Superconducting Transmon Surface Code Arrays ($d=3, 5, 7$) | Demonstrated exponential logical error suppression below the surface code fault-tolerance threshold using real-time minimum-weight matching and correlated syndrome decoders (Google Quantum AI, *Nature* 2023 & *Nature* Dec 2024). |
| **IBM Quantum (Heron / Flamingo & Gross Code Architecture)** | High-Rate Bivariate Bicycle Quantum LDPC Codes (`[[144, 12, 12]]`) | Generalizes topological surface codes to degree-6 CSS stabilizer check matrices achieving $10\times$ higher encoding density decoded via belief propagation with ordered statistics / clustering (Bravyi et al., *Nature* 2024). |
| **Riverlane (Deltaflow QEC Stack)** | Real-Time FPGA & ASIC Syndrome Decoding Control Hardware | Implements hardware-accelerated Union-Find and Collision Clustering peeling decoders capable of decoding surface code syndrome rounds under the $1\,\mu\text{s}$ superconducting cycle budget (Delfosse & Nickerson 2021, *Quantum*; Barber et al. 2025, *Nature Electronics*). |

---

## 5. File Organization

| File | Description |
| :--- | :--- |
| [`stabilizer_decoder.py`](stabilizer_decoder.py) | Symplectic `PauliOperator` & `StabilizerCode` engine, Steane $[[7,1,3]]$ & Shor $[[9,1,3]]$ codes, `ToricCodeLattice`, `ToricMinimumWeightDecoder`, and `UnionFindPeelingDecoder`. |
| [`test_stabilizer_decoder.py`](test_stabilizer_decoder.py) | 6 rigorous unit tests validating symplectic commutativity, exhaustive 100% single-error recovery on Steane $[[7,1,3]]$ and Shor $[[9,1,3]]$, Toric homology algebra, and MWPM / Union-Find decoding on $L=4, 5$ lattices. |
| [`benchmark.py`](benchmark.py) | Monte Carlo depolarizing channel simulation measuring logical error rates across $p \in [0.01, 0.10]$ and $L \in \{3, 4, 5\}$, plus MWPM vs. Union-Find throughput. |

---

## 6. Execution Instructions

```bash
# Run unit test suite
python3 -m unittest workspace/projects/06-quantum-error-correction/test_stabilizer_decoder.py -v

# Run Monte Carlo threshold and decoder throughput benchmark
python3 workspace/projects/06-quantum-error-correction/benchmark.py
```
