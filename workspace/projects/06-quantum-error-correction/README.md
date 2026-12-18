# Practical Project 06: Quantum Stabilizer Code Syndrome Decoding & Topological Surface Code Fault-Tolerance Engine

**Identifier**: `quantum-error-correction`  
**Project Tier**: `Research-oriented`  
**Difficulty**: `Level 5`  
**Estimated Hours**: `16 hours`  
**Stage / Branch Alignment**: [Stage 03 Branch 04 — Quantum Computation & Information (`03-quantum`)](../../../03-beyond-tda/branches/04-quantum-computation-and-information/README.md) × [Stage 03 Branch 08 — Information Theory & Coding (`03-info`)](../../../03-beyond-tda/branches/08-information-theory-and-coding/README.md) × [Stage 01 — Network Flows (`01-flows`)](../../../01-core-tda/network-flows/README.md)  
**Two-Month Roadmap Subset**: `Post-Two-Month Track (Weeks 17–24)`  
**Language**: Pure Python 3.10+ standard library only (zero external dependencies)

---

## 1. Problem Statement & Motivation

Physical quantum processors experience continuous decoherence, gate imperfections, and measurement bit-flips at physical error rates $p \approx 10^{-3} - 10^{-2}$, whereas utility-scale quantum algorithms require logical error rates far below $10^{-12}$. Because the **Quantum No-Cloning Theorem** (Wootters & Zurek 1982) forbids copying unknown quantum states $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$, and direct qubit measurement collapses superposition, **Quantum Error Correction (QEC)** extracts discrete parity-check syndromes without observing the encoded logical information.

This capstone implements a pure-Python **Quantum Stabilizer & Topological Surface Code Fault-Tolerance Engine**:
1. **Binary Symplectic Pauli Tableau Engine (`PauliOperator`, `StabilizerCode`)**: Encodes $n$-qubit Pauli operators into binary symplectic vectors $(x \mid z) \in \mathbb{F}_2^{2n}$, computing commutativity and syndrome extraction via symplectic inner products over $\mathbb{F}_2$.
2. **Block Stabilizer & CSS Decoders**: Full syndrome lookup and degeneracy-aware verification for **Steane $[[7, 1, 3]]$** (`steane_7_1_3_code`) and **Shor $[[9, 1, 3]]$** (`shor_9_1_3_code`).
3. **Kitaev 2D Toric Code $[[2L^2, 2, L]]$ (`ToricCodeLattice`)**: Periodic $L \times L$ lattice with $2L^2$ edge qubits, vertex star stabilizers $A_v$, face plaquette stabilizers $B_p$, and non-trivial homology cycles $\bar{X}_1, \bar{X}_2, \bar{Z}_1, \bar{Z}_2$.
4. **Topological Syndrome Decoders**: Exact **Minimum-Weight Perfect Matching (`ToricMinimumWeightDecoder`)** over toroidal Manhattan geodesics alongside the **Delfosse–Nickerson Union-Find Peeling Decoder (`UnionFindPeelingDecoder`)** in nearly linear $O(n \alpha(n))$ time.

### System Architecture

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

## 2. Mathematical Foundations & Algorithms

### 2.1 Gottesman Stabilizer Formalism & Binary Symplectic Geometry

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

### 2.2 Calderbank-Shor-Steane (CSS) Codes, Steane $[[7,1,3]]$, and Shor $[[9,1,3]]$

Given two classical binary linear codes $C_1 = [n, k_1, d_1]$ and $C_2 = [n, k_2, d_2]$ with $C_2^\perp \subseteq C_1$, the **CSS construction** (Calderbank & Shor 1996; Steane 1996) places the parity-check matrix $H(C_2^\perp)$ in the $X$-block and $H(C_1)$ in the $Z$-block:
$$H_{\text{CSS}} = \begin{pmatrix} H_X & 0 \\ 0 & H_Z \end{pmatrix}, \qquad H_X H_Z^T \equiv 0 \pmod 2$$
yielding an $[[n, k_1 + k_2 - n, \ge \min(d_1, d_2)]]$ quantum code where bit-flip ($X$) and phase-flip ($Z$) syndromes decouple completely.

- **Steane $[[7, 1, 3]]$ Code**: Uses the self-orthogonal classical $[7, 4, 3]$ Hamming parity-check matrix for both $H_X$ and $H_Z$. Since $H_X$ has all $7$ distinct non-zero 3-bit columns, every single-qubit $X_q, Z_q, Y_q$ error produces a unique 6-bit syndrome (**non-degenerate** distance-3 code).
- **Shor $[[9, 1, 3]]$ Code**: Concatenates the 3-qubit phase-flip code with the 3-qubit bit-flip code using $6$ weight-2 $Z$-stabilizers and $2$ weight-6 $X$-stabilizers. It is **degenerate**: $Z_0, Z_1, Z_2$ share the identical syndrome because $Z_0 Z_1 \in \mathcal{S}$, so applying $R = Z_0$ when $E = Z_1$ leaves residual $R E = Z_0 Z_1 \in \mathcal{S}$, acting trivially on the encoded logical state.

### 2.3 Kitaev 2D Toric / Surface Code $[[2L^2, 2, L]]$ & Homology Proof

Consider an $L \times L$ square lattice on the periodic 2-torus $\mathbb{T}^2 = \mathbb{Z}_L \times \mathbb{Z}_L$ with $|V| = L^2$ vertices, $|E| = 2L^2$ edges ($L^2$ horizontal, $L^2$ vertical), and $|F| = L^2$ plaquettes. Place one physical qubit on each edge $e \in E$ ($n = 2L^2$). For each vertex $v \in V$ and face $p \in F$, define the **star** and **plaquette** generators (Kitaev 2003):
$$A_v = \prod_{e \ni v} X_e, \qquad B_p = \prod_{e \in \partial p} Z_e.$$

**Theorem 2 (Topological Commutativity & Code Parameters of the Toric Code)**:
Every star operator $A_v$ commutes with every plaquette operator $B_p$, and the code parameters are $[[2L^2, 2, L]]$.

*Proof*:
1. **Commutativity**: A vertex $v$ and a face $p$ are either disjoint ($0$ shared edges) or $v$ is a corner of $p$ ($2$ shared edges). Since $0$ and $2$ are even, $\langle v(A_v), v(B_p) \rangle_s \equiv 0 \pmod 2$, so $[A_v, B_p] = 0$.
2. **Dimension $k = 2$**: Because $\prod_{v \in V} A_v = I$ and $\prod_{p \in F} B_p = I$ are the only dependencies among the generators, there are $(L^2 - 1) + (L^2 - 1) = 2L^2 - 2$ independent stabilizer generators, leaving $k = 2L^2 - (2L^2 - 2) = 2$ encoded logical qubits.
3. **Homology & Distance $d = L$**: Viewing $Z$-type operators as $\mathbb{F}_2$ 1-chains $c \in C_1(\mathbb{T}^2; \mathbb{F}_2)$, the star syndrome is the boundary map $\partial_1 c \in C_0(\mathbb{T}^2; \mathbb{F}_2)$. An operator commutes with all $A_v$ iff $\partial_1 c = 0$ ($c \in \ker \partial_1 = Z_1$), and lies in the plaquette stabilizer group iff $c \in \operatorname{im} \partial_2 = B_1$. Logical operators correspond to non-trivial first homology classes in $H_1(\mathbb{T}^2; \mathbb{F}_2) = Z_1 / B_1 \cong \mathbb{F}_2 \oplus \mathbb{F}_2$, whose shortest non-contractible cycles wrap around the torus with minimum weight $d = L$. $\blacksquare$

### 2.4 Minimum-Weight Perfect Matching (MWPM) & Union-Find Peeling Decoders

- **Minimum-Weight Perfect Matching Decoder (`ToricMinimumWeightDecoder`)** (Dennis, Kitaev, Landahl & Preskill 2002): Constructs the complete graph on $2m$ syndrome defects weighted by toroidal Manhattan distance $d_{\mathbb{T}}(u, v)$, solves minimum-weight perfect matching, and applies shortest geodesic paths. Guarantees trivial-homology recovery for all errors of weight $w \le \lfloor (L - 1) / 2 \rfloor$.
- **Delfosse–Nickerson Union-Find Peeling Decoder (`UnionFindPeelingDecoder`)** (Delfosse & Nickerson 2021): Grows odd-parity defect clusters using Tarjan's Disjoint-Set Union-Find structure until every cluster has even parity, then peels a spanning forest from leaves inward in $O(n)$ time—achieving nearly linear $O(n \alpha(n))$ time.

---

## 3. Evidence-Backed Real-World Relevance

| Organization / System | Hardware / Architecture | Documented Deployment & Verifiable Public Reference |
| :--- | :--- | :--- |
| **Google Quantum AI (`Willow` & `Sycamore` Processors)** | Superconducting Transmon Surface Code Arrays ($d=3, 5, 7$) | Demonstrated below-threshold exponential logical error suppression using real-time minimum-weight matching and correlated syndrome decoders (Google Quantum AI, *Nature* 2023 & *Nature* Dec 2024). |
| **IBM Quantum (`Heron` / `Flamingo` & `Gross` Code)** | Bivariate Bicycle Quantum LDPC Codes (`[[144, 12, 12]]`) | Generalizes topological surface codes to degree-6 CSS stabilizer check matrices achieving $10\times$ higher encoding rate than surface codes, decoded via BP+OSD (Bravyi et al., *Nature* 2024). |
| **Riverlane (`Deltaflow` QEC Stack)** | Real-Time FPGA & ASIC Syndrome Decoding Hardware | Implements hardware-accelerated Union-Find and Collision Clustering decoders meeting sub-microsecond superconducting syndrome cycle latencies (Delfosse & Nickerson 2021, *Quantum*; Barber et al. 2025, *Nature Electronics*). |

**Systems Engineering Trade-Offs**: Real quantum hardware suffers correlated measurement/reset faults and hook errors requiring 3D $(2+1)\text{D}$ space-time syndrome graphs and cryogenic FPGA decoding budgets ($< 1\,\mu\text{s}$), explaining why industrial stacks favor $O(n \alpha(n))$ Union-Find or sparse-blossom decoders over dense $O(m^3)$ matching.

---

## 4. Testing Strategy

Automated verification in [`test_stabilizer_decoder.py`](test_stabilizer_decoder.py) (`TestStabilizerDecoder`) spans all four [`integrative-project-design`](../../../.agents/skills/integrative-project-design/SKILL.md) tiers:

1. **Smoke / Minimal Inputs**: `test_01_symplectic_pauli_algebra_and_commutativity` checks single-qubit `X, Y, Z, I` and two-qubit `XX, ZZ, XZ` symplectic inner products and group multiplication; `test_02` checks the zero-weight identity error.
2. **Differential / Oracle Baseline Comparison**: `test_02_steane_7_1_3_exhaustive_single_qubit_correction` exhaustively verifies 100% correction of all 21 single-qubit Pauli errors (and 21 unique 6-bit syndromes) on Steane $[[7,1,3]]$; `test_03_shor_9_1_3_exhaustive_single_qubit_and_degeneracy` checks all 27 single-qubit errors on Shor $[[9,1,3]]$.
3. **Boundary & Pathological Cases**: `test_03` verifies syndrome degeneracy ($s(Z_0) = s(Z_1) = s(Z_2)$) where $R \ne E$ yet $R E \in \mathcal{S}$; `test_05` and `test_06` test all 150 single-qubit errors plus representative weight-2 errors on $L=5$ ($d=5 \implies t=2$).
4. **Structural Invariants**: `test_04_toric_code_stabilizer_and_logical_homology_algebra` verifies $[A_v, B_p] = 0$, zero stabilizer syndrome on $\bar{X}_1, \bar{X}_2, \bar{Z}_1, \bar{Z}_2$, and canonical anticommutation $\{\bar{X}_i, \bar{Z}_j\} = \delta_{i,j}$ for $L \in \{3, 4, 5\}$; `test_06` asserts zero residual defects after Union-Find peeling.

```bash
python3 -B -m unittest workspace/projects/06-quantum-error-correction/test_stabilizer_decoder.py -v
```

---

## 5. Benchmark Protocol

[`benchmark.py`](benchmark.py) executes two Monte Carlo studies (`seed=2026`, `trials=400` shots/point):
- **Part 1 — Depolarizing Channel Threshold Simulation**: Evaluates logical failure rate $P_L$ across $p \in \{0.01, 0.03, 0.05, 0.08, 0.10\}$ comparing Steane $[[7,1,3]]$, Shor $[[9,1,3]]$, and Kitaev Toric lattices $L \in \{3, 4, 5\}$.
- **Part 2 — Decoder Latency & Throughput**: Measures average decode latency (`ms`) and throughput (`decodes/sec`) at $p = 0.04$ (`200` shots) comparing `ToricMinimumWeightDecoder` vs. `UnionFindPeelingDecoder`.

```bash
python3 -B workspace/projects/06-quantum-error-correction/benchmark.py
```

---

## 6. Evaluation Criteria & Rubric

Passing requires **100% unit test pass rate** (`6/6` tests) and a total score $\ge 80/100$:

| Criterion | Max Points | Grading Standard |
| :--- | :---: | :--- |
| **Correctness & Algorithmic Invariants** | 35 | Binary symplectic commutation/syndrome exact; 21/21 Steane and 27/27 Shor single-qubit correction; Toric homology algebra exact; 100% weight-1 & weight-2 recovery on $L=5$ MWPM. |
| **Asymptotic & Empirical Scaling** | 25 | Union-Find peeling demonstrates near-linear $O(n \alpha(n))$ throughput advantage over MWPM on $L \in \{3, 4, 5\}$; Monte Carlo $P_L$ exhibits below-threshold suppression with increasing $L$. |
| **Mathematical Documentation & Proofs** | 20 | Rigorous exposition of symplectic inner product criterion, CSS decoupling, Toric $H_1(\mathbb{T}^2; \mathbb{F}_2)$ homology proof ($k=2, d=L$), and MWPM vs. Union-Find cluster parity. |
| **Edge Cases & Pure-Python Code Quality** | 20 | Pure Python 3.10+ stdlib only, clean handling of degenerate stabilizer cosets, periodic torus wrapping, and typed algebraic classes. |
| **Total** | **100** | **Pass threshold: $\ge 80/100$ with zero failing tests** |

---

## 7. Deliverables

- [ ] [`stabilizer_decoder.py`](stabilizer_decoder.py): Complete symplectic `PauliOperator`, `StabilizerCode`, Steane/Shor codes, `ToricCodeLattice`, `ToricMinimumWeightDecoder`, and `UnionFindPeelingDecoder`.
- [ ] [`test_stabilizer_decoder.py`](test_stabilizer_decoder.py): Passing `unittest` suite across all 6 unit tests.
- [ ] [`benchmark.py`](benchmark.py): Clean exit-0 Monte Carlo threshold and decoder throughput output log.
- [ ] Short research replication note explaining why Shor $[[9,1,3]]$ is degenerate while Steane $[[7,1,3]]$ is non-degenerate, and how Union-Find avoids Blossom's $O(m^3)$ step.

---

## 8. Skills Demonstrated

- **Algorithmic Skills**: Binary symplectic linear algebra over $\mathbb{F}_2$, CSS & topological stabilizer codes, algebraic homology on $\mathbb{T}^2$, minimum-weight matching, Union-Find cluster peeling.
- **Systems Engineering Skills**: Exhaustive error-space test enumeration, Monte Carlo physical error simulation, decoder latency/throughput benchmarking, degeneracy-preserving coset verification.
- **Related Engineering Domains**: Quantum fault-tolerance software engineering, real-time QEC control firmware design, error-correcting coding systems.

---

## 9. Two-Month Roadmap Fit & File Organization

- **Catalog Reference**: [`docs/projects-catalog.md`](../../../docs/projects-catalog.md)
- **Two-Month Schedule Placement**: **Post-Two-Month Track (Weeks 17–24, Research-oriented Tier)** — capstone synthesis bridging Stage 01 Network Flows and Stage 03 Branches 04 & 08.
- **Prerequisites**: [`01-core-tda/network-flows/`](../../../01-core-tda/network-flows/README.md) (`01-flows`), [`03-beyond-tda/branches/04-quantum-computation-and-information/`](../../../03-beyond-tda/branches/04-quantum-computation-and-information/README.md) (`03-quantum`), [`03-beyond-tda/branches/08-information-theory-and-coding/`](../../../03-beyond-tda/branches/08-information-theory-and-coding/README.md) (`03-info`).

| File | Description |
| :--- | :--- |
| [`stabilizer_decoder.py`](stabilizer_decoder.py) | Symplectic `PauliOperator` & `StabilizerCode`, Steane $[[7,1,3]]$ & Shor $[[9,1,3]]$, `ToricCodeLattice`, `ToricMinimumWeightDecoder`, and `UnionFindPeelingDecoder`. |
| [`test_stabilizer_decoder.py`](test_stabilizer_decoder.py) | 6 unit tests validating symplectic commutativity, Steane/Shor recovery, Toric homology algebra, and MWPM/Union-Find decoding. |
| [`benchmark.py`](benchmark.py) | Monte Carlo depolarizing channel simulation across $p \in [0.01, 0.10]$ and $L \in \{3, 4, 5\}$, plus MWPM vs. Union-Find throughput. |

```bash
# Run unit test suite
python3 -B -m unittest workspace/projects/06-quantum-error-correction/test_stabilizer_decoder.py -v

# Run Monte Carlo threshold and decoder throughput benchmark
python3 -B workspace/projects/06-quantum-error-correction/benchmark.py
```
