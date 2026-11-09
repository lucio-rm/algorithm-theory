# Sub-Branch 10.2: Interactive Proofs and PCPs

**Parent Branch**: [`../`](../README.md) (Proof Complexity and Verifiable Computation)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Interactive proofs replace passive mathematical verification with a randomized dialogue between an all-powerful prover and a probabilistic polynomial-time verifier. Probabilistically Checkable Proofs (PCPs) transform written proofs into robust, error-tolerant holograms that can be validated with high confidence by reading only a constant number of randomly chosen bits.

---

## 2. Mathematical Formalization

### 2.1 The Sum-Check Protocol (LFKN 1992)
Given a degree-$d$ multivariate polynomial $g(x_1, \dots, x_n)$ over field $\mathbb{F}$:
Goal: Verify $H = \sum_{b_1 \in \{0, 1\}} \dots \sum_{b_n \in \{0, 1\}} g(b_1, \dots, b_n)$.
1. Round 1: Prover sends univariate polynomial $s_1(X_1) = \sum_{b_2 \dots b_n} g(X_1, b_2, \dots, b_n)$.
   Verifier checks $s_1(0) + s_1(1) = H$, then picks random $r_1 \in \mathbb{F}$.
2. Round $i$: Prover sends $s_i(X_i) = \sum_{b_{i+1} \dots b_n} g(r_1, \dots, r_{i-1}, X_i, b_{i+1}, \dots, b_n)$.
   Verifier checks $s_i(0) + s_i(1) = s_{i-1}(r_{i-1})$, then picks random $r_i \in \mathbb{F}$.
3. Final Step: Verifier computes $g(r_1, \dots, r_n)$ directly in a single evaluation.
- Cheating prover error: $\le n d / |\mathbb{F}|$ by the Schwartz-Zippel Lemma.

### 2.2 The PCP Theorem (Arora et al. 1998, Dinur 2007)
**Theorem.** $\mathbf{NP} = \mathbf{PCP}(O(\log n), O(1))$.
Every language in $\mathbf{NP}$ has a proof of polynomial length that can be verified with completeness 1 and soundness $1/2$ by a randomized verifier using $O(\log n)$ random coins and querying only $O(1)$ bits!
- **Dinur's Combinatorial Proof**: Replaces algebraic polynomials with graph expander walks. Successively squares an expander graph and applies derandomized alphabet reduction, amplifying the constraint violation gap from $1/|E|$ to a constant $\varepsilon > 0$.

---

## 3. Enterprise Applications

- **Inapproximability Proofs**: Establishing matching hardness thresholds (e.g. Håstad's $7/8 + \varepsilon$ for Max-3SAT and $n^{1-\varepsilon}$ for Max-Clique).
- **Decentralized Oracles & Light Verifiers**: Zero-overhead verification of large database queries.
