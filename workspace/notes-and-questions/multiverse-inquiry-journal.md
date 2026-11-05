# Multiverse Inquiry & Conjectures Journal (`workspace/notes-and-questions/multiverse-inquiry-journal.md`)

**Repository**: `theory-of-algorithms`  
**Purpose**: Cross-disciplinary inquiry journal, tracking deep mathematical isomorphisms across the 8 Multiverse Branches and recording student hypotheses, open conjectures, and frontier research insights.

---

## 1. The Grand Isomorphisms: How the Branches Connect

While each branch of the Multiverse departs from a specific nexus node on the Sacred Spine (Core TDA), profound mathematical dualities link branches that appear on opposite sides of the intellectual spectrum:

| Mathematical Structure | Branch A | Branch B | Fundamental Isomorphism |
| :--- | :--- | :--- | :--- |
| **Statistical Mechanics & Free Energy** | **Branch 02 (Biology & Metaheuristics)**: Simulated Annealing ($e^{-\Delta E / T}$) | **Branch 04 (Cognitive Science)**: Hopfield Energy & Restricted Boltzmann Machines | Both minimize a Helmholtz free energy functional $\mathcal{F} = \langle E \rangle - T S$, where temperature balances greedy descent against entropic exploration. |
| **Entropic Regularization** | **Branch 06 (Information Theory)**: Shannon Entropy $H(P) = -\sum p_i \ln p_i$ | **Branch 08 (Geometry & TDA)**: Sinkhorn Divergence / Entropic Optimal Transport | Adding Shannon entropy makes the optimal transport LP strictly convex, turning $O(n^3)$ Hungarian into near-linear matrix scaling via Sinkhorn-Knopp. |
| **Convex Duality & Zero-Sum Games** | **Branch 01 (Economics & Game Theory)**: von Neumann Minimax Theorem | **Branch 03 (Quantum Computing)**: Quantum State Discrimination & SDP Duality | von Neumann's minimax theorem is equivalent to LP duality; in quantum computing, distinguishability of quantum states is formulated as a semidefinite program dual. |
| **Lattice Geometry & Metric Embeddings** | **Branch 05 (Algebra & Cryptography)**: Shortest Vector Problem (SVP / LLL) | **Branch 08 (Geometry & TDA)**: Johnson-Lindenstrauss & Metric Spanners | Both analyze distortion of discrete point sets under geometric projections and search for short basis vectors in high-dimensional normed spaces. |
| **Impossibility & Consensus Boundaries** | **Branch 07 (Distributed Systems)**: Fischer-Lynch-Paterson (FLP) Impossibility | **Branch 04 (Cognitive Science)**: Deadly Triad of Off-Policy TD Learning | Both identify non-convergence invariants caused by asynchronous message interleaving or non-contractive projection operators. |

---

## 2. Open Conjectures & Frontier Research Tracking

Record your analysis, attempted proof strategies, and questions regarding the most challenging open problems across the 8 branches:

### Branch 01: Economics & Algorithmic Game Theory
- **Open Problem**: What is the exact computational complexity of finding an $\epsilon$-Nash equilibrium in 2-player games for small constants $\epsilon$?
  - *Current Frontier*: Deligkas, Fasoulakis, and Markakis (2022) achieved $\epsilon \approx 0.3393$. Rubinstein (2018) proved that no PTAS exists assuming ETH for PPAD. Is $1/3$ the true boundary?
  - *My Observations & Questions*:
    ```markdown
    [Record notes or observations here]
    ```

### Branch 02: Biology & Evolutionary Metaheuristics
- **Open Problem**: Can theoretical drift analysis prove tight non-asymptotic runtime bounds for CMA-ES on general non-convex ill-conditioned quadratic functions?
  - *Current Frontier*: Well-understood for spherical and axis-aligned ellipsoids; open for arbitrary full-rank condition numbers with dynamic population size adaptation.
  - *My Observations & Questions*:
    ```markdown
    [Record notes or observations here]
    ```

### Branch 03: Physics & Quantum Computation
- **Open Problem**: Does there exist an unconditioned separation between $\mathbf{BQP}$ and $\mathbf{NP}$ (i.e. is $\mathbf{NP} \not\subseteq \mathbf{BQP}$ provable without oracles)?
  - *Current Frontier*: The polynomial hierarchy separation $\mathbf{BQP} \not\subseteq \mathbf{PH}$ holds relative to an oracle (Raz & Tal 2019), but unconditioned separation implies $\mathbf{P} \ne \mathbf{NP}$.
  - *My Observations & Questions*:
    ```markdown
    [Record notes or observations here]
    ```

### Branch 04: Cognitive Science & Reinforcement Learning
- **Open Problem**: Can the exact storage capacity of Continuous Modern Hopfield Networks with structured correlated memory patterns be bounded in terms of the Wasserstein geometry of the dataset?
  - *Current Frontier*: Exponential capacity $O(e^{c d})$ is proven for independent Gaussian vectors; capacity bounds for natural data manifolds remain an active research question.
  - *My Observations & Questions*:
    ```markdown
    [Record notes or observations here]
    ```

### Branch 05: Algebra, Number Theory & Cryptography
- **Open Problem**: Can Graph Isomorphism be solved in deterministic polynomial time $\mathbf{P}$?
  - *Current Frontier*: Babai (2016) achieved quasipolynomial time $2^{O((\log n)^c)}$; Grohe (2017) proved polynomial time for graphs excluding a topological minor.
  - *My Observations & Questions*:
    ```markdown
    [Record notes or observations here]
    ```

### Branch 06: Information Theory & Data Compression
- **Open Problem**: Can non-binary polar codes or systematic polar codes achieve capacity over general non-symmetric memoryless channels with deterministic $O(N \log N)$ successive cancellation list decoding?
  - *Current Frontier*: Capacity-achieving for all binary-input symmetric memoryless channels (Arıkan 2009); non-binary kernels $K_m$ require exponential state spaces.
  - *My Observations & Questions*:
    ```markdown
    [Record notes or observations here]
    ```

### Branch 07: Distributed Systems & Consensus
- **Open Problem**: What is the optimal communication complexity (bit complexity) of asynchronous Byzantine consensus with an optimal resilient threshold $f < n/3$?
  - *Current Frontier*: Abraham et al. (2019) achieved $O(n^2)$ word complexity; achieving $O(n \log n)$ bits remains open.
  - *My Observations & Questions*:
    ```markdown
    [Record notes or observations here]
    ```

### Branch 08: Computational Geometry & Topological Data Analysis
- **Open Problem**: Can multi-parameter persistent homology decompose into stable, computable invariants that preserve bottleneck stability?
  - *Current Frontier*: Carlsson & Zomorodian (2009) showed that multi-parameter persistence modules do not admit a single barcode decomposition due to commutative algebra representation types being wild.
  - *My Observations & Questions*:
    ```markdown
    [Record notes or observations here]
    ```

---

## 3. Personal Inquiries & Research Log

Use the structured format below to log questions that arise when studying across branches:

```markdown
### [INQ-001] Title / Topic
- **Date**: YYYY-MM-DD
- **Branches Involved**: e.g., Branch 01 (Econ) + Branch 07 (Distributed)
- **Conceptual Dilemma**: What fundamental question or tension emerged?
- **Mathematical Form**: State the equation, graph, or game structure.
- **Hypothesis / Intuition**: What mechanism might resolve this?
- **Status**: [EXPLORING / PROVEN / COUNTEREXAMPLE FOUND]
```
