# Sub-Branch 04.3 — Hamiltonian Complexity and QMA

> **Parent Branch**: [Quantum Computation and Information](../README.md)  
> **Companion Module**: [`quantum_computation.py`](../quantum_computation.py)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

The Cook–Levin theorem anchors classical NP-completeness by encoding the step-by-step tableau of any nondeterministic verifier into a local Boolean satisfiability formula ($3$-SAT). **Hamiltonian Complexity** performs the exact quantum analogue for **$\mathbf{QMA}$** (Quantum Merlin–Arthur): instead of checking whether a classical bitstring satisfies all clauses of a CSP, Arthur checks whether an untrusted quantum proof state $|\psi\rangle$ achieves low energy under a sum of local quantum interaction terms $H = \sum_j H_j$.

Kitaev's **Circuit-to-Hamiltonian construction** translates any polynomial-time quantum verification circuit $U_T \cdots U_1$ into a local Hamiltonian whose ground state is the coherent **Feynman–Kitaev history superposition** $\frac{1}{\sqrt{T+1}}\sum_{t=0}^T |t\rangle \otimes |\psi_t\rangle$—establishing that estimating ground-state energies of physical many-body systems is $\mathbf{QMA}$-complete even for 2-body nearest-neighbor interactions.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $n, T \in \mathbb{Z}_{>0}$ | Total qubits $n$ (witness + ancilla) and gate count $T = \operatorname{poly}(n)$ of Arthur's verifier circuit. |
| $\mathbf{QMA}$ | Class of promise problems $(L_{\text{yes}}, L_{\text{no}})$ verifiable in $\operatorname{poly}(n)$ quantum time with completeness $\ge 2/3$, soundness $\le 1/3$. |
| $H = \sum_{j=1}^m H_j$ | $k$-local Hermitian operator on $(\mathbb{C}^2)^{\otimes n}$; each term $H_j$ acts non-trivially on $\le k$ qubits with $0 \preceq H_j \preceq I$. |
| $\lambda_{\min}(H)$ | Ground-state energy $\min_{\lVert \psi \rVert_2 = 1} \langle \psi \mid H \mid \psi \rangle$. |
| $a < b$ | Energy promise gap parameters satisfying $b - a \ge 1 / \operatorname{poly}(n)$. |
| $\\mid t\rangle_{\text{clock}}$ | Basis state encoding computation timestep $t \in \{0, 1, \dots, T\}$ in the clock register. |
| $H_{\text{prop}}(t)$ | Propagation penalty operator enforcing $\lvert \psi_t\rangle = U_t \rvert\psi_{t-1}\rangle$ between steps $t-1$ and $t$. |

- **$k$-Local Hamiltonian Problem ($\text{LH}_k$)**: Given $m = \operatorname{poly}(n)$ local terms $\{H_j\}_{j=1}^m$ ($0 \preceq H_j \preceq I$) and promise thresholds $a, b$ with $b - a \ge 1/\operatorname{poly}(n)$, decide whether $\lambda_{\min}(H) \le a$ (YES) or $\lambda_{\min}(H) \ge b$ (NO).

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Containment $\text{LH}_k \in \mathbf{QMA}$
Given a $k$-local Hamiltonian $H = \sum_{j=1}^m H_j$ and witness $|\psi\rangle$:
1. Arthur picks an index $j \in \{1, \dots, m\}$ uniformly at random.
2. Since $0 \preceq H_j \preceq I$ acts on $k = O(1)$ qubits, Arthur measures $|\psi\rangle$ in the eigenbasis of $H_j$, obtaining eigenvalue $\lambda \in [0, 1]$, and accepts with probability $1 - \lambda$ (or rejects with probability $\lambda$).
3. The overall rejection probability is $\mathbb{E}_j[\langle\psi|H_j|\psi\rangle] = \frac{1}{m}\langle\psi|H|\psi\rangle$. Thus YES instances yield acceptance probability $\ge 1 - a/m$, NO instances yield $\le 1 - b/m$, and the gap $(b-a)/m \ge 1/\operatorname{poly}(n)$ is amplified to $(2/3, 1/3)$ via majority vote over $O(m^2/(b-a)^2)$ parallel copies (without entangling witness registers—Wait: parallel repetition of witnesses via Marriott–Watrous amplification keeps the witness polynomial!).

### B. Kitaev's $\mathbf{QMA}$-Hardness Proof via Circuit-to-Hamiltonian Construction (1999)
**Theorem 3.1 (Kitaev, 1999; Kempe–Kitaev–Regev, 2006).** *The $k$-Local Hamiltonian problem is $\mathbf{QMA}$-complete for $k = 5$ (and remains $\mathbf{QMA}$-complete even for $k = 2$ via perturbation gadgets).*

*Proof Outline (Completeness & Soundness Eigenvalue Gap).*
1. Let $U = U_T \cdots U_1$ act on witness register $W$ and zero-initialized ancilla register $A$ ($|0\dots 0\rangle_A$), plus a $(T+1)$-state unary clock register $C$ ($|t\rangle = |1^t 0^{T-t}\rangle$).
2. Define $H = H_{\text{in}} + H_{\text{clock}} + H_{\text{prop}} + H_{\text{out}}$, where:
   - $H_{\text{in}} = |0\rangle\langle 0|_C \otimes \sum_{q \in A} |1\rangle\langle 1|_q$ (penalizes non-zero ancillas at $t = 0$),
   - $H_{\text{clock}} = \sum_{j=1}^{T-1} |01\rangle\langle 01|_{C_j, C_{j+1}}$ (penalizes invalid non-unary clock strings),
   - $H_{\text{prop}} = \sum_{t=1}^T \frac{1}{2}\big(|t\rangle\langle t|_C \otimes I + |t-1\rangle\langle t-1|_C \otimes I - |t\rangle\langle t-1|_C \otimes U_t - |t-1\rangle\langle t|_C \otimes U_t^\dagger\big)$,
   - $H_{\text{out}} = |T\rangle\langle T|_C \otimes |0\rangle\langle 0|_{\text{out}}$ (penalizes rejection at $t = T$).
   Each unary clock check uses $3$ clock qubits ($|1\rangle\langle 1|_{t-1} \otimes |0\rangle\langle 0|_{t+1}$? Wait: checking $t$ vs $t-1$ requires examining $3$ consecutive unary bits $(1, \cdot, 0)$) plus $2$ computation qubits, yielding $k = 5$ locality!
3. **YES Instance (Completeness)**: Suppose Arthur accepts witness $|\psi_{\text{wit}}\rangle$ with probability $\ge 1 - \varepsilon$. Form the history state:
   $$|\Psi\rangle = \frac{1}{\sqrt{T+1}} \sum_{t=0}^T |t\rangle_C \otimes \big(U_t \cdots U_1 |\psi_{\text{wit}}\rangle_W |0\dots 0\rangle_A\big).$$
   By construction, $H_{\text{in}}|\Psi\rangle = 0$, $H_{\text{clock}}|\Psi\rangle = 0$, and every term of $H_{\text{prop}}$ cancels identically across adjacent timesteps $(t-1, t)$! Only $H_{\text{out}}$ contributes:
   $$\langle \Psi | H | \Psi \rangle = \langle \Psi | H_{\text{out}} | \Psi \rangle = \frac{1}{T+1} \Pr[\text{Reject}] \le \frac{\varepsilon}{T+1}.$$
4. **NO Instance (Soundness)**: Let $W_{\text{comp}} = \operatorname{diag}(I, U_1, U_2 U_1, \dots, U_T \cdots U_1)$ be the block-diagonal unitary changing into the computation basis at each timestep $t$. Under $W_{\text{comp}}^\dagger H W_{\text{comp}}$:
   - $H_{\text{prop}}$ transforms into the Laplacian $L(P_{T+1}) \otimes I$ of a $(T+1)$-vertex path graph! Its smallest non-zero eigenvalue is $\lambda_2(L(P_{T+1})) = 1 - \cos(\frac{\pi}{T+1}) = \Omega(1/T^2)$, whose nullspace is spanned *exclusively* by uniform history states!
   - By Kitaev's Geometric Lemma (for two positive operators $A, B \succeq 0$ whose nullspaces are separated by angle $\theta$, $\lambda_{\min}(A + B) \ge \min(\lambda_2(A), \lambda_2(B)) \cdot 2\sin^2(\theta/2)$), because no witness can achieve both zero ancilla error and acceptance probability $> \varepsilon$, $\lambda_{\min}(H) = \Omega((1-\varepsilon)/T^3)$, preserving a $1/\operatorname{poly}(n)$ energy gap! $\blacksquare$

---

## 4. Worked Numerical Trace

Verify the propagation energy on a tiny $T = 2$-step circuit ($U_1 = X$, $U_2 = H$) acting on $1$ computation qubit with initial state $|\psi_0\rangle = |0\rangle$:
1. **Valid Computation Trajectory**:
   - $t = 0$: $|\psi_0\rangle = |0\rangle$.
   - $t = 1$: $|\psi_1\rangle = X|0\rangle = |1\rangle$.
   - $t = 2$: $|\psi_2\rangle = H|1\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)$.
   - History state: $|\Psi\rangle = \frac{1}{\sqrt{3}}\left(|0\rangle|0\rangle + |1\rangle|1\rangle + |2\rangle \frac{|0\rangle - |1\rangle}{\sqrt{2}}\right)$.
2. **Checking $H_{\text{prop}}(1)$ on $|\Psi\rangle$**:
   $$2 H_{\text{prop}}(1) |\Psi\rangle = \frac{1}{\sqrt{3}}\Big(|1\rangle|1\rangle + |0\rangle|0\rangle - |1\rangle(X|0\rangle) - |0\rangle(X^\dagger|1\rangle)\Big) = \frac{1}{\sqrt{3}}\Big(|1\rangle|1\rangle + |0\rangle|0\rangle - |1\rangle|1\rangle - |0\rangle|0\rangle\Big) = 0.$$
   Identically, $H_{\text{prop}}(2)|\Psi\rangle = 0$, so $\langle \Psi | (H_{\text{prop}}(1) + H_{\text{prop}}(2)) | \Psi \rangle = 0$!
3. **Corrupted Trajectory Check**: Suppose an invalid state places $|\psi'_1\rangle = |0\rangle$ at $t = 1$: $|\Psi'\rangle = |1\rangle|0\rangle$. Then:
   $$\langle \Psi' | H_{\text{prop}}(1) | \Psi' \rangle = \frac{1}{2} \langle 1, 0 | \Big(|1,0\rangle - |0\rangle(X^\dagger|0\rangle)\Big) = \frac{1}{2} > 0,$$
   incurring a strictly positive energy penalty!

---

## 5. Complexity Comparison Table

| Problem / Variant | Complexity Class | Key Technique / Landmark |
| :--- | :--- | :--- |
| **Stoquastic / Classical CSP ($2$-SAT, Ising)** | $\mathbf{P}$ / $\mathbf{NP}$-complete | No sign problem ($H_{ij} \le 0$ off-diagonal); stoquastic LH $\in \mathbf{AM}$ |
| **$5$-Local & $2$-Local Hamiltonian** | $\mathbf{QMA}$-complete | Kitaev (1999) history state; Kempe–Kitaev–Regev (2006) perturbation gadgets |
| **1D Nearest-Neighbor Spin Chain** | $\mathbf{QMA}$-complete | Aharonov–Gottesman–Irani–Kempe (2009) ($d \ge 8$-dim spins) |
| **Quantum PCP Conjecture ($\text{LH}_k$ with constant gap $\varepsilon m$)** | **OPEN** (Level 6 Frontier) | Quantum analogue of Dinur's PCP theorem; vs. NLTS theorem (Anshu et al. 2023) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Disappearing Energy Gap ($b - a = 2^{-\Omega(n)}$)**: Without the inverse-polynomial promise gap $b - a \ge 1/\operatorname{poly}(n)$, $\text{LH}_k$ jumps from $\mathbf{QMA}$-complete all the way to $\mathbf{PSPACE}$-complete (`PreciseQMA` = $\mathbf{PSPACE}$, Fefferman & Lin, 2018)!
2. **Naive Binary Clock Failure**: Using a $\lceil \log_2 T \rceil$-bit binary counter instead of unary encoding forces transitions like `0111 -> 1000` to touch $\Omega(\log T)$ qubits simultaneously, destroying constant $k$-locality.
3. **Python Correspondence**: Build and inspect unitary propagation operators $U_t$ and eigenspectra using [`quantum_computation.py`](../quantum_computation.py) and [`exercises/solutions.md`](../exercises/solutions.md).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`reductions-and-complexity`](../../../../01-core-tda/reductions-and-complexity/README.md) | [`proof-complexity-and-verifiable-computation`](../../10-proof-complexity-and-verifiable-computation/README.md).
- **Verified References**: Kitaev, Shen & Vyalyi (2002, *Classical and Quantum Computation*, AMS); Kempe, Kitaev & Regev (2006, *SIAM J. Comput.*); Level 6 Quantum PCP Dossier in [`04-research-frontier/open-problems/level-6-frontier-dossiers.md`](../../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md).
- **Mastery Check**:
  - [ ] Explain why $\text{LH}_k \in \mathbf{QMA}$ uses random term sampling and why Marriott–Watrous witness amplification is required.
  - [ ] Prove that the Feynman–Kitaev history state $|\Psi\rangle$ lies in the zero-energy kernel of $H_{\text{in}} + H_{\text{clock}} + H_{\text{prop}}$.
  - [ ] Derive $\lambda_2(L(P_{T+1})) = \Omega(1/T^2)$ after conjugating by $W_{\text{comp}}$ and explain why this gives a $1/\operatorname{poly}(n)$ soundness gap.
  - [ ] Contrast constant-gap Quantum PCP against the polynomial-gap $\text{LH}_k$ problem and the NLTS theorem.
