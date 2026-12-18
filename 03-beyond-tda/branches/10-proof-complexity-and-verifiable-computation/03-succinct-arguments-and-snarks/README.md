# Sub-Branch 10.3 — Succinct Arguments and SNARKs

> **Parent Branch**: [Proof Complexity and Verifiable Computation](../README.md)  
> **Companion Module**: [`proof_complexity_and_ip.py`](../proof_complexity_and_ip.py)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Interactive proofs ($\mathbf{IP} = \mathbf{PSPACE}$) require the verifier to inspect an evaluation of a multivariate polynomial over the entire input, and classical PCPs are far too large to send over a network. **SNARKs** (Succinct Non-Interactive Arguments of Knowledge) turn any general-purpose program execution into a cryptographic proof only a few hundred bytes long that a smartphone can verify in milliseconds—even if the prover ran a computation taking hours!

The modern recipe splits verifiable computation into two clean layers:
1. **Arithmetization (R1CS / Plonkish)**: Compile the CPU execution trace into a system of sparse low-degree polynomial equations over a finite field $\mathbb{F}_p$.
2. **Polynomial Commitment Scheme (PCS) + Fiat–Shamir**: Commit concisely to the witness polynomials (using bilinear pairings as in **KZG**, or hash-based folding as in **FRI**), then replace the interactive verifier's random challenges with cryptographic hashes of the transcript!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $z = (1, x, w) \in \mathbb{F}_p^{1 + \lvert x \rvert + \lvert w \rvert}$ | Full witness vector combining public inputs $x$ and private witness $w$. |
| $A, B, C \in \mathbb{F}_p^{m \times N}$ | Sparse R1CS constraint matrices enforcing $(Az) \circ (Bz) = Cz$ (Hadamard product $\circ$). |
| $\text{SRS}$ | Structured Reference String $([1]_1, [\tau]_1, \dots, [\tau^d]_1, [\tau]_2)$ for secret toxic-waste $\tau \in \mathbb{F}_p$. |
| $e : \mathbb{G}_1 \times \mathbb{G}_2 \to \mathbb{G}_T$ | Bilinear pairing satisfying $e([a]_1, [b]_2) = e([1]_1, [1]_2)^{a b}$. |
| $Q(X) = \frac{P(X) - y}{X - z}$ | Quotient witness polynomial certifying $P(z) = y$ via $(X - z) \mid (P(X) - y)$. |
| $\text{FRI}$ | Fast Reed–Solomon Interactive Oracle Proof of Proximity testing degree-$< d$ over evaluation domain $D$. |

- **SNARK Properties**: (1) *Completeness*; (2) *Knowledge Soundness* (any passing prover can be extracted to recover $w$); (3) *Succinctness* ($|\pi| = O_\lambda(\operatorname{polylog}(T))$, verify time $O_\lambda(|x| + \operatorname{polylog}(T))$); (4) *Non-Interactivity* (single message via Fiat–Shamir).

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. KZG Polynomial Commitment Correctness & Soundness (Kate, Zaverucha & Goldberg, 2010)
Let $P(X) = \sum_{i=0}^d c_i X^i \in \mathbb{F}_p[X]$. The prover computes $C = [P(\tau)]_1 = \sum_{i=0}^d c_i [\tau^i]_1$ without knowing $\tau$. To prove $P(z) = y$:
1. Prover computes $Q(X) = \frac{P(X) - y}{X - z}$ and sends $\pi = [Q(\tau)]_1$.
2. Verifier checks $e(C - [y]_1, [1]_2) \stackrel{?}{=} e(\pi, [\tau]_2 - [z]_2)$.

*Proof of Completeness & Binding under $q$-SDH.*
- **Completeness**: By the Polynomial Remainder Theorem, $P(z) = y \iff (X - z)$ divides $P(X) - y$ in $\mathbb{F}_p[X]$, so $P(X) - y = Q(X)(X - z)$ as a formal polynomial identity. Evaluating at $X = \tau$ inside the pairing exponent yields:
  $$e(C - [y]_1, [1]_2) = e([P(\tau) - y]_1, [1]_2) = e([1]_1, [1]_2)^{P(\tau) - y} = e([1]_1, [1]_2)^{Q(\tau)(\tau - z)} = e([Q(\tau)]_1, [\tau - z]_2) = e(\pi, [\tau]_2 - [z]_2).$$
- **Evaluation Binding**: Suppose an adversary produces valid proofs $\pi, \pi'$ for two distinct values $y \neq y'$ at the same point $z$ against commitment $C$. Dividing the pairing difference gives $e(\pi - \pi', [\tau - z]_2) = e([y' - y]_1, [1]_2)$, so $\big((\pi - \pi')^{(y' - y)^{-1}}\big) = [(\tau - z)^{-1}]_1$—directly breaking the **$q$-Strong Diffie–Hellman ($q$-SDH)** assumption! $\blacksquare$

### B. FRI Degree-Halving Folding (Ben-Sasson et al., 2018)
To test in $O(\log d)$ rounds whether a committed vector $f : D \to \mathbb{F}_p$ (on multiplicative subgroup $D$ of size $|D| = 2^k$, generator $\omega$) is close to a polynomial of degree $< d$:
1. Decompose $P(X) = P_{\text{even}}(X^2) + X \cdot P_{\text{odd}}(X^2)$, where $\deg(P_{\text{even}}), \deg(P_{\text{odd}}) < d/2$.
2. On every antipodal pair $\{x, -x\} \subset D$, since $P(x) = P_{\text{even}}(x^2) + x P_{\text{odd}}(x^2)$ and $P(-x) = P_{\text{even}}(x^2) - x P_{\text{odd}}(x^2)$, solving the $2 \times 2$ linear system directly yields:
   $$P_{\text{even}}(x^2) = \frac{P(x) + P(-x)}{2}, \qquad P_{\text{odd}}(x^2) = \frac{P(x) - P(-x)}{2 x}.$$
3. Verifier sends random challenge $\alpha \sim \mathbb{F}_p$, and prover folds to $P^{(1)}(Y) = P_{\text{even}}(Y) + \alpha P_{\text{odd}}(Y)$ on the squared half-domain $D^2$ ($|D^2| = |D|/2$, degree $< d/2$)!
4. By Schwartz–Zippel + Johnson proximity bounds, any high-degree error component cannot hide under random linear combination $\alpha$, converging to a constant polynomial in $\log_2 d$ rounds with **zero** trusted setup and **post-quantum** hash-only security!

---

## 4. Worked Numerical Trace

Compile the cubic relation $y = x^3 + x + 5$ into **R1CS** over $\mathbb{F}_{101}$ and check KZG / FRI algebra:
1. **Circuit Flattening ($3$ multiplication gates)**:
   - $v_1 = x \cdot x$, $\quad v_2 = v_1 \cdot x$, $\quad (v_2 + x + 5) \cdot 1 = y$.
   - Witness vector: $z = (1, x, y, v_1, v_2)^T \in \mathbb{F}_{101}^5$.
   - Matrices ($3 \times 5$):
     $$A = \begin{pmatrix} 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 5 & 1 & 0 & 0 & 1 \end{pmatrix}, \quad B = \begin{pmatrix} 0 & 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 \\ 1 & 0 & 0 & 0 & 0 \end{pmatrix}, \quad C = \begin{pmatrix} 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 & 0 \end{pmatrix}.$$
   - Test at $x = 3$: $v_1 = 9$, $v_2 = 27$, $y = 27 + 3 + 5 = 35$, so $z = (1, 3, 35, 9, 27)^T$.
   - Evaluate $(Az) \circ (Bz) = (3, 9, 35)^T \circ (3, 3, 1)^T = (9, 27, 35)^T = Cz$ (exact satisfaction!).
2. **FRI Folding Step Trace**: Let $P(X) = 1 + 2X + 3X^2 + 4X^3$ ($\deg < 4$).
   - Even/odd split: $P_{\text{even}}(Y) = 1 + 3Y$, $P_{\text{odd}}(Y) = 2 + 4Y$.
   - For challenge $\alpha = 5$: $P^{(1)}(Y) = (1 + 3Y) + 5(2 + 4Y) = 11 + 23Y$ (degree $< 2$, halved!).
   - Check consistency at $x = 2$ ($Y = x^2 = 4$): $P(2) = 1 + 4 + 12 + 32 = 49$, $P(-2) = 1 - 4 + 12 - 32 = -23$.
     From $P(\pm 2)$: $P_{\text{even}}(4) = \frac{49 - 23}{2} = 13 = 1 + 3(4)$, $P_{\text{odd}}(4) = \frac{49 - (-23)}{4} = 18 = 2 + 4(4)$, and $13 + 5(18) = 103 = 11 + 23(4)$ — exact match!

---

## 5. Complexity Comparison Table

| SNARK / STARK Family | Setup Model | Proof Size | Verifier Time | Post-Quantum? |
| :--- | :--- | :--- | :--- | :--- |
| **Groth16 (QAP + Pairings)** | Circuit-specific trusted SRS | $3$ group elements ($\sim 192$ B) | $O(\lvert x \rvert)$ + $3$ pairings | No (ECC broken by Shor) |
| **PLONK / Halo2 (KZG)** | Universal updatable SRS | $\sim 400$–$800$ B | $O(1)$ pairings | No |
| **STARK (FRI)** | Transparent (hash only) | $O(\log^2 T)$ ($\sim 50$–$150$ KB) | $O(\log^2 T)$ hashes | **Yes** (collision-resistant hash) |
| **Lattice-Based SNARKs** | Transparent | $O_\lambda(\operatorname{polylog} T)$ | Sublinear | **Yes** (MSIS / RLWE) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Toxic-Waste Compromise in Groth16 / KZG**: If any participant learns the trapdoor $\tau$ used to construct the SRS, they can forge fake proofs for false statements by evaluating $Q(\tau) = \frac{P(\tau) - y}{\tau - z}$ directly without polynomial division! Multi-party computation (MPC) powers-of-tau ceremonies mitigate this risk, whereas FRI avoids $\tau$ altogether.
2. **Underconstrained R1CS / Plonk Bugs**: Omitting a range check (e.g., failing to enforce $b(b - 1) = 0$ for Boolean bits) allows a malicious prover to supply field wraparound witnesses $w \equiv -1 \pmod p$ that satisfy arithmetic equations without representing valid bit executions.
3. **Python Correspondence**: Explore polynomial arithmetization, Sum-Check folding, and PLONKish custom gates + permutation grand-product copy constraints (`PlonkishCircuit`) in [`proof_complexity_and_ip.py`](../proof_complexity_and_ip.py) and [`exercises/solutions.md`](../exercises/solutions.md).

---

## 7. PLONKish Arithmetization: Custom Gates & Permutation Grand Products (`[gabizon2019plonk]`)

While R1CS encodes circuits strictly as quadratic inner products $(Az)\circ(Bz) = Cz$, **PLONK** (`[gabizon2019plonk]`) arithmetizes an $n$-gate computation into a $3$-column execution table $(a_i, b_i, c_i)_{i=0}^{n-1}$ interpolated over a multiplicative subgroup $H = \{\omega^0, \dots, \omega^{n-1}\} \subset \mathbb{F}_p^\times$:
1. **Selector-Controlled Gate Constraints**: Five preprocessed selector polynomials $(q_L, q_R, q_O, q_M, q_C)$ enforce a general degree-2 gate identity at every row $\omega^i \in H$:
   $$(q_L)_i a_i + (q_R)_i b_i + (q_O)_i c_i + (q_M)_i a_i b_i + (q_C)_i = 0 \quad (\forall i \in \{0, \dots, n-1\}),$$
   cleanly subsuming additions ($q_L=q_R=1, q_O=-1$), multiplications ($q_M=1, q_O=-1$), constants ($q_L=1, q_C=-v$), and custom TurboPlonk/Halo2 high-degree polynomial gates.
2. **Copy Constraints via Permutation Grand Product**: To prove a wire-wiring permutation $\sigma$ over all $3n$ cells satisfies $w_j = w_{\sigma(j)}$, the verifier samples independent challenges $(\beta, \gamma) \in \mathbb{F}_p^2$ and tests the Bayer–Groth permutation grand-product polynomial $Z(X)$ initialized at $Z(\omega^0) = 1$:
   $$Z(\omega^{i+1}) = Z(\omega^i) \cdot \frac{(a_i + \beta \omega^i + \gamma)(b_i + \beta k_1 \omega^i + \gamma)(c_i + \beta k_2 \omega^i + \gamma)}{(a_i + \beta \sigma_a(\omega^i) + \gamma)(b_i + \beta \sigma_b(\omega^i) + \gamma)(c_i + \beta \sigma_c(\omega^i) + \gamma)},$$
   where quadratic non-residues/coset shifts $1, k_1, k_2$ give disjoint tags to the three wire columns. By Schwartz–Zippel, $Z(\omega^n) = 1$ holds with probability $\ge 1 - \frac{3n}{p}$ **if and only if** the tagged wire multiset equals its $\sigma$-permuted multiset ($w_j = w_{\sigma(j)}$ everywhere)! $\blacksquare$

---

## 8. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`interactive-proofs-and-pcps`](../02-interactive-proofs-and-pcps/README.md) | [`lattice-based-and-post-quantum-cryptography`](../../07-algebra-number-theory-and-cryptography/02-lattice-based-and-post-quantum-cryptography/README.md).
- **Verified References**: Kate, Zaverucha & Goldberg (2010, *ASIACRYPT*); Ben-Sasson, Bentov, Horesh & Riabzev (2018, *ICALP* — FRI); Groth (2016, *EUROCRYPT*); Gabizon, Williamson & Ciobotaru (`[gabizon2019plonk]`, 2019).
- **Mastery Check**:
  - [ ] Compile an arithmetic expression into sparse R1CS matrices $(A, B, C)$ and verify $(Az)\circ(Bz) = Cz$.
  - [ ] Encode an arithmetic circuit as a PLONKish gate table and prove why the grand product $Z(\omega^n) = 1$ enforces copy constraints with error $\le 3n / |\mathbb{F}|$.
  - [ ] Prove KZG evaluation correctness and derive why forged evaluations break $q$-SDH.
  - [ ] Execute one FRI degree-halving step $P(X) \mapsto P_{\text{even}}(Y) + \alpha P_{\text{odd}}(Y)$ and verify collinearity from $P(\pm x)$.
  - [ ] Contrast pairing-based SNARKs (tiny proofs, trusted setup, pre-quantum) with FRI-based STARKs (larger proofs, transparent, post-quantum).
