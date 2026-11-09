# Sub-Branch 10.3: Succinct Arguments and SNARKs

**Parent Branch**: [`../`](../README.md) (Proof Complexity and Verifiable Computation)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Succinct Non-Interactive Arguments of Knowledge (SNARKs) enable a computationally powerful untrusted server to prove to a resource-constrained client that a specific computer program was executed correctly on input $x$ producing output $y$, without requiring the verifier to re-run the computation.

---

## 2. Mathematical Formalization

### 2.1 Arithmetization & R1CS
A computer program trace of length $T$ is compiled into a Rank-1 Constraint System (R1CS):
$$(A z) \circ (B z) = C z$$
where $z = (1, x_1, \dots, x_n, w_1, \dots, w_m)^\top$ is the assignment vector, $\circ$ is the Hadamard (element-wise) product, and $A, B, C \in \mathbb{F}^{m \times (|x|+|w|+1)}$ are sparse matrices.
- Modern Plonkish arithmetization generalizes R1CS to higher-degree custom gates and permutation copy constraints.

### 2.2 Polynomial Commitment Schemes (PCS)
- **KZG (Kate-Zaverucha-Goldberg 2010)**:
  - Setup: structured reference string $\text{SRS} = ([1]_1, [\tau]_1, [\tau^2]_1, \dots, [\tau^d]_1, [\tau]_2)$ under pairing-friendly elliptic curves $e: \mathbb{G}_1 \times \mathbb{G}_2 \to \mathbb{G}_T$.
  - Commitment: $C = [P(\tau)]_1 = \sum_i c_i [\tau^i]_1 \in \mathbb{G}_1$ (constant size: 48 bytes).
  - Evaluation proof at point $z$: $Q(X) = \frac{P(X) - P(z)}{X - z}$. Proof is $\pi = [Q(\tau)]_1$.
  - Verification: single bilinear pairing check $e(C - [P(z)]_1, [1]_2) \stackrel{?}{=} e(\pi, [\tau - z]_2)$.
- **FRI (Fast Reed-Solomon IOP of Proximity)**:
  - Transparent setup (no trusted setup, only collision-resistant hash functions).
  - Recursively splits polynomials of degree $d$ into even and odd parts, reducing degree by half each round until constant size.

---

## 3. Enterprise Applications

- **Ethereum Layer 2 Validity Proofs (StarkNet / zkSync / Scroll)**: Verifying batch transaction rollups off-chain, eliminating gas fees by orders of magnitude.
- **Private Decentralized Identity (Worldcoin / Polygon ID)**: Proving eligibility without revealing identity attributes via zero-knowledge proofs.
