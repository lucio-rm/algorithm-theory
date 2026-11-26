# Missing Branches & Curriculum Boundary Investigation (`R3(G)`)

> **Mission 16 Architectural Audit** · Evaluates all 9 candidate algorithmic disciplines against `AGENTS.md` Rule 7 (*"From the earliest genuine point of divergence, allow specialized branches to develop independently... Do not artificially merge disciplines merely because they share foundational mathematics"*) and curatorial non-duplication across Stages `00`–`04`.

---

## 1. Decision Framework & Admission Criteria

Every candidate topic flagged during the Mission 14/16 curriculum audit is evaluated against **five explicit Stage 03 admission gates**:

1. **Genuine Model Divergence**: Does the area introduce a distinct computational model, complexity measure, or algebraic/communication bottleneck that cannot be faithfully represented inside an existing Stage 01–02 module or Stage 03 branch?
2. **Coherent Primary Literature Corpus**: Does it possess a self-contained textbook and peer-reviewed paper lineage supporting three progressive sub-branches (Stage 03 structure: hub `README.md` + 3 focused sub-branches + runnable Python reference module + 15 graded Levels `0`–`6` exercises)?
3. **Clean Typed-DAG Integration**: Does it attach cleanly to Stage 00–02 prerequisites and feed genuine Stage 04 doctoral research areas without creating circular dependencies or splitting an existing branch artificially?
4. **Pedagogical Non-Redundancy**: Would promoting it as a standalone directory teach genuinely new proof mechanisms (rather than re-packaging theorems already taught in `02-advanced-tda/`, `03-beyond-tda/branches/`, or `04-research-frontier/`)?
5. **Engineering & Frontier Traceability**: Does it connect verifiable theory (proven theorems, tight lower bounds, open conjectures) to reproducible algorithmic implementations?

```mermaid
flowchart LR
    C["Candidate Area (9 Audited)"] --> Q1{"Distinct Model or Asymptotic Bottleneck?"}
    Q1 -- "Yes + No Existing Home" --> A["ADMIT: Standalone Branch 03.26 / 03.27"]
    Q1 -- "Yes, Already Housed" --> B["RETAIN: Verify Coverage & Upgrade Target"]
    Q1 -- "Cross-Cutting Substrate" --> C2["INTEGRATE: Explicit Cross-Links / Sub-Branch Queue"]
    A --> B26["03.26 Algebraic Complexity & Tensor Rank"]
    A --> B27["03.27 Distributed & Parallel Graph Algorithms"]
    B --> DP["Upgrade 03.OF.2 Differential Privacy"]
    B --> S02["Retain 02.08 / 02.09 / 02.11 / 03.04"]
    C2 --> LEAN["03.06.03 + 03.14.03 (Lean 4 / Proof Assistants)"]
    C2 --> COMM["03.08 + 02.08 + 03.27.02 (Communication Complexity)"]
    C2 --> SYMB["03.07.01 + 03.26 + 03.17.01 (Symbolic Computation)"]
```

---

## 2. Executive Triage Matrix (All 9 Candidates)

| # | Candidate Area | Disposition | Curriculum Location(s) | Core Mathematical Model / Bottleneck |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Algebraic Complexity & Tensor Rank** | **ADMITTED — Branch `03.26`** | [`03.26 Algebraic Complexity`](../03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/README.md) (`03-algcomp`) | Arithmetic circuits ($\mathrm{VP}$ vs. $\mathrm{VNP}$), bilinear tensor rank & border rank ($\omega$), PIT derandomization, GCT |
| 2 | **Distributed & Massively Parallel Graph Algorithms (`LOCAL` / `CONGEST` / `MPC`)** | **ADMITTED — Branch `03.27`** | [`03.27 Distributed Graph Algorithms`](../03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/README.md) (`03-distgraph`) | Locality radius (`LOCAL`), $O(\log n)$-bit link bandwidth (`CONGEST`), sublinear per-machine memory & round compression (`MPC`) |
| 3 | **Mechanized Theorem Proving & Lean 4 Formalization** | **INTEGRATED (Cross-Cutting)** | [`03.06.03`](../03-beyond-tda/branches/06-formal-verification-and-program-logics/03-program-logics-and-type-theory/README.md), [`03.14.03`](../03-beyond-tda/branches/14-computability-theory-and-mathematical-logic/03-godel-incompleteness-and-model-theory/README.md), [`04.8`](../04-research-frontier/open-problems/README.md) | Dependent type theory, Curry–Howard correspondence, tactical proof elaboration, verified invariant extraction |
| 4 | **Streaming, Sublinear Algorithms & Property Testing** | **ALREADY COVERED** | [`02.08 Streaming`](../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md), [`02.09 Sublinear`](../02-advanced-tda/sublinear-algorithms-and-property-testing/README.md), [Capstone `01`](../workspace/projects/01-stream-telemetry/README.md), [`04.4`](../04-research-frontier/research-areas/modern-data-structures-and-online-optimization.md) | One-pass sublinear space sketches, query-complexity $\varepsilon$-testing against Boolean/graph properties |
| 5 | **Communication Complexity & Information Complexity** | **INTEGRATED (Cross-Cutting)** | [`03.08`](../03-beyond-tda/branches/08-information-theory-and-coding/README.md), [`02.08`](../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md), [`03.27.02`](../03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/02-congest-model-and-bandwidth-lower-bounds/README.md), [`04.5`](../04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md) | Two-party & multiparty bit transcript lower bounds, fooling sets, discrepancy, Alice–Bob simulation in `CONGEST` and streaming |
| 6 | **Differential Privacy & Continual Observation** | **COVERED & UPGRADED** | [`03.OF.2` Differential Privacy](../03-beyond-tda/other-fields/differential-privacy-and-continual-observation.md) | $(\varepsilon, \delta)$-DP, binary-tree continual release, Moments Accountant, Rényi DP, Gaussian/$f$-DP |
| 7 | **Fine-Grained Complexity** | **ALREADY COVERED** | [`02.11 Fine-Grained`](../02-advanced-tda/fine-grained-complexity/README.md), [`04.1`](../04-research-frontier/research-areas/modern-graph-and-flow-algorithms.md), [`04.5`](../04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md) | Fine-grained reductions from SETH, 3SUM, APSP, and Orthogonal Vectors inside $\mathrm{P}$ |
| 8 | **Quantum Algorithms & Hamiltonian Complexity** | **ALREADY COVERED** | [`03.04 Quantum`](../03-beyond-tda/branches/04-quantum-computation-and-information/README.md), [Capstone `06`](../workspace/projects/06-quantum-error-correction/README.md), [`04.6`](../04-research-frontier/research-areas/quantum-algorithms-and-counting-complexity.md) | Unitary query/circuit complexity, stabilizer/LDPC QEC, $\mathrm{QMA}$-complete local Hamiltonians |
| 9 | **Symbolic Computation & Computer Algebra Systems** | **CROSS-CUTTING (Future Sub-Branch Queue)** | [`03.07.01`](../03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/01-algorithmic-number-theory-and-algebra/README.md), [`03.26`](../03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/README.md), [`03.17.01`](../03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/01-configuration-spaces-and-exact-planning/README.md) | Exact polynomial factorization, Gröbner bases / Buchberger reduction, Cylindrical Algebraic Decomposition |

---

## 3. Detailed R3(G) Candidate Evaluations

### Candidate 1 — Algebraic Complexity & Tensor Rank (**ADMITTED: Branch `03.26`**)

- **Location**: [`03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/README.md`](../03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/README.md) (`id: 03-algcomp`), with sub-branches:
  - `03.26.01`: [Arithmetic Circuits, `VP` vs. `VNP` & Depth Reduction](../03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/01-arithmetic-circuits-vp-and-vnp/README.md)
  - `03.26.02`: [Tensor Rank, Border Rank & the Matrix Multiplication Exponent $\omega$](../03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/02-tensor-rank-border-rank-and-omega/README.md)
  - `03.26.03`: [Polynomial Identity Testing, Algebraic Lower Bounds & GCT](../03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/03-pit-algebraic-lower-bounds-and-gct/README.md)
- **Divergence Justification**: Before Mission 16, Strassen's $O(n^{\log_2 7})$ algorithm (`01-dyc`) served as an elementary divide-and-conquer example, while `04.5` (`complexity-barriers-and-circuit-lower-bounds.md`) and Level 6 Dossier 7/13 jumped straight to Geometric Complexity Theory and the modern $\omega$ frontier without intermediate scaffolding. Algebraic complexity operates over formal polynomials in $\mathbb{F}[x_1,\dots,x_n]$ (not Boolean bitstrings), with fundamentally distinct notions of computation (division-free straight-line programs, partial derivative / Baur–Strassen projection, asymptotic tensor degeneration, and Zariski-closure orbit obstructions). Branch `03.07` focuses on number theory and cryptography over finite rings/lattices, leaving formal algebraic complexity unbuilt.
- **Verified Literature Anchor**:
  - Strassen (1969), *Numer. Math.* (`10.1007/BF02165411`); Valiant (1979), *STOC* (`10.1145/800135.804419`) & *TCS* (`10.1016/0304-3975(79)90044-6`); Bini et al. (1979), *IPL* (`10.1016/0020-0190(79)90113-3`); Schwartz (1980), *J. ACM* (`10.1145/322217.322225`); Schönhage (1981), *SICOMP* (`10.1137/0210032`); Baur & Strassen (1983), *TCS* (`10.1016/0304-3975(83)90082-9`); Valiant et al. (1983), *SICOMP* (`10.1137/0212043`); Berkowitz (1984), *IPL* (`10.1016/0020-0190(84)90018-8`); Coppersmith & Winograd (1990), *J. Symb. Comput.* (`10.1016/S0747-7171(08)80013-2`); Mulmuley & Sohoni (2001), *SICOMP* (`10.1137/S009753970038715X`); Kabanets & Impagliazzo (2004), *Comput. Complex.* (`10.1007/s00037-004-0182-6`); Bürgisser, Ikenmeyer, Panova (2019), *J. AMS* (`10.1090/jams/908`); Limaye, Srinivasan, Tavenas (2025), *J. ACM* (`10.1145/3734215`, FOCS 2021 `10.1109/FOCS52979.2021.00083`); Alman et al. (SODA 2025, $\omega < 2.371339$, `10.1137/1.9781611978322.63`); `[Preprint (arXiv)]` Dupont et al. (2026, $\omega < 2.371177$, `arXiv:2608.16884`).

---

### Candidate 2 — Distributed & Massively Parallel Graph Algorithms (`LOCAL` / `CONGEST` / `MPC`) (**ADMITTED: Branch `03.27`**)

- **Location**: [`03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/README.md`](../03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/README.md) (`id: 03-distgraph`), with sub-branches:
  - `03.27.01`: [The `LOCAL` Model & Symmetry Breaking](../03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/01-local-model-symmetry-breaking/README.md)
  - `03.27.02`: [The `CONGEST` Model & Bandwidth Lower Bounds](../03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/02-congest-model-and-bandwidth-lower-bounds/README.md)
  - `03.27.03`: [Massively Parallel Computation (`MPC`) & Round Compression](../03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/03-massively-parallel-computation-mpc/README.md)
- **Divergence Justification**: Existing Branch `03.03` (`03-distrib`) addresses fault-tolerant consensus, SMR, Byzantine agreement, and crash failures in asynchronous/partially synchronous message networks. Existing Branch `03.24` (`03-parallel`) teaches shared-memory PRAM Work-Span scheduling and external-memory / cache-oblivious I/O. Neither branch teaches synchronous graph-topology locality (`LOCAL` neighborhood-view indistinguishability, Linial's $\Omega(\log^* n)$ ring-coloring barrier, Cole–Vishkin deterministic coin tossing, Luby's MIS, Rozhoň–Ghaffari network decomposition), link-congestion information bottlenecks (`CONGEST` $O(\log n)$-bit messages, GHS MST, Das Sarma et al. $\tilde{\Omega}(\sqrt{n})$ cut-verification bounds), nor sublinear-memory `MPC` cluster round compression ($\mathcal{O}(\log \log n)$ / $O(\log D)$ graph exponentiation). Merging graph locality into Raft/Paxos (`03.03`) or cache-oblivious Funnelsort (`03.24`) would violate `AGENTS.md` Rule 7.
- **Verified Literature Anchor**:
  - Gallager, Humblet, Spira (1983), *ACM TOPLAS* (`10.1145/357195.357200`); Cole & Vishkin (1986), *STOC* (`10.1145/12130.12151`); Luby (1986), *SICOMP* (`10.1137/0215074`); Linial (1992), *SICOMP* (`10.1137/0221015`); Peleg (2000), *SIAM* (`10.1137/1.9780898719772`); Karloff, Suri, Vassilvitskii (2010), *SODA* (`10.1137/1.9781611973075.76`); Das Sarma et al. (2012), *SICOMP* (`10.1137/11085178X`); Andoni et al. (2018), *FOCS* (`10.1109/FOCS.2018.00070`); Ghaffari, Kuhn, Uitto (2019), *FOCS* (`10.1109/FOCS.2019.00097`); Rozhoň & Ghaffari (2020), *STOC* (`10.1145/3357713.3384298`).

---

### Candidate 3 — Mechanized Theorem Proving & Lean 4 Formalization (**INTEGRATED: Cross-Cutting**)

- **Current Home**:
  - [`03.06.03` Program Logics & Dependent Type Theory](../03-beyond-tda/branches/06-formal-verification-and-program-logics/03-program-logics-and-type-theory/README.md) (Curry–Howard isomorphism, Hoare/Separation logic, Lean 4 kernel & tactic-based theorem proving, De Moura & Ullrich *CADE-28* 2021, DOI `10.1007/978-3-030-79876-5_37`).
  - [`03.14.03` Gödel Incompleteness & Model Theory](../03-beyond-tda/branches/14-computability-theory-and-mathematical-logic/03-godel-incompleteness-and-model-theory/README.md) (axiomatic consistency, formal arithmetic, expressive boundaries).
  - [`04.8` Open Problems](../04-research-frontier/open-problems/README.md) & [`04-research-frontier/research-areas/README.md`](../04-research-frontier/research-areas/README.md) (mechanized verification of randomized algorithms and polynomial bounds).
- **Disposition Rationale**: Lean 4 is a *proof-formalization substrate and verification methodology*, not an independent algorithmic paradigm separate from automated deduction / dependent type theory (`03.06`) and mathematical logic (`03.14`). Creating a standalone `03.28` branch for one specific software assistant would conflate proof engineering tooling with disciplinary theory and duplicate `03.06.03`. Future practical expansion can optionally add runnable formal proof artifacts inside a dedicated tooling sandbox without altering the 27-branch spine.

---

### Candidate 4 — Streaming Algorithms, Sublinear Algorithms & Property Testing (**ALREADY COVERED**)

- **Current Home**:
  - [`02.08` Streaming Algorithms & Linear Sketches](../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md) (`02-streaming`: Morris/Flajolet–Martin, AMS $F_2$, Count-Min, $\ell_p$ heavy hitters, dynamic turnstile graph sketching).
  - [`02.09` Sublinear Algorithms & Property Testing](../02-advanced-tda/sublinear-algorithms-and-property-testing/README.md) (`02-sublinear`: BLR linearity testing, distribution uniformity/identity testing, bounded-degree bipartiteness, Goldreich–Goldwasser–Ron graph property testing).
  - [Capstone Project `01` — Stream Telemetry](../workspace/projects/01-stream-telemetry/README.md) and Stage 04 [`04.4` Modern Data Structures & Online Optimization](../04-research-frontier/research-areas/modern-data-structures-and-online-optimization.md).
- **Disposition Rationale**: Both models sit at the heart of Advanced TDA (`02-advanced-tda/`) precisely because nearly every Stage 03 branch (`03.08` Information Theory, `03.15` RandNLA, `03.16` Database Joins, `03.21` IR/LSH) consumes them directly. Re-locating or duplicating them into Stage 03 would weaken the central Stage 02 trunk.

---

### Candidate 5 — Communication Complexity & Information Complexity (**INTEGRATED: Cross-Cutting**)

- **Current Home**:
  - [`03.08` Information Theory & Coding](../03-beyond-tda/branches/08-information-theory-and-coding/README.md) (mutual information, pinsker/KL divergence, Yao's minimax & distributional communication lower bounds, direct-sum information cost).
  - [`02.08` Streaming Lower Bounds](../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md) (`INDEX` and `DISJOINTNESS` one-way communication reductions).
  - [`03.27.02` CONGEST Bandwidth Lower Bounds](../03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/02-congest-model-and-bandwidth-lower-bounds/README.md) (Das Sarma et al. two-party Set Disjointness reductions to $\tilde{\Omega}(\sqrt{n})$ distributed graph lower bounds).
  - [`04.5` Complexity Barriers & Circuit Lower Bounds](../04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md) (Karchmer–Wigderson games, lifting theorems, query-to-communication lower bounds).
- **Disposition Rationale**: Communication complexity functions simultaneously as an information-theoretic branch extension (`03.08`) and a universal lower-bound transfer engine across streaming (`02.08`), `CONGEST` distributed graphs (`03.27.02`), and proof/circuit complexity (`03.10.01`, `04.5`). Rather than isolating it into a disconnected directory that strips reductions away from streaming and `CONGEST`, we retain it as an explicitly cross-linked mathematical pillar (with an optional future sub-branch `03.08.04` *Communication & Information Complexity* if log-rank conjecture / lifting theorems expand into full self-contained treatise form).

---

### Candidate 6 — Differential Privacy & Continual Observation (**COVERED & UPGRADED: `03.OF.2`**)

- **Current Home**: [`03.OF.2` Differential Privacy and Continual Observation](../03-beyond-tda/other-fields/differential-privacy-and-continual-observation.md).
- **Mission 16 Upgrade Completed**: Expanded beyond pure $(\varepsilon,\delta)$-DP, Laplace/Gaussian mechanisms, and Dwork–Naor–Pitassi–Rothblum binary-tree continual release to include:
  - **Moments Accountant** (Abadi et al., *ACM CCS* 2016, DOI `10.1145/2976749.2978318`) for tight subsampled Gaussian composition in iterative private optimization.
  - **Rényi Differential Privacy (RDP)** (Mironov, *IEEE CSF* 2017, DOI `10.1109/CSF.2017.11`) characterizing additive Rényi divergence composition under $\alpha > 1$ orders.
  - **Gaussian / $f$-Differential Privacy ($f$-DP)** (Dong, Roth, Su, *JRSSB* 2022, DOI `10.1111/rssb.12454`) framing privacy via hypothesis-testing trade-off functions $T(P, Q)$ and central-limit convergence under composition.
- **Disposition Rationale**: `03-beyond-tda/other-fields/` exists for compact, high-density disciplinary monographs anchored to existing core paradigms (`01-rand`, `03.08`, `04.4`). Retaining `03.OF.2` as an upgraded monograph preserves clean taxonomy parity while covering all modern composition accountants. Re-evaluation for standalone branch status would only become justified if private statistical query theory, local DP, and differentially private continual graph release warrant 3 full sub-branches plus a 15-problem set.

---

### Candidate 7 — Fine-Grained Complexity (**ALREADY COVERED**)

- **Current Home**:
  - [`02.11` Fine-Grained Complexity](../02-advanced-tda/fine-grained-complexity/README.md) (`02-fine-grained`: SETH $\to$ Orthogonal Vectors / Edit Distance / LCS; APSP $\leftrightarrow$ Negative Triangle; 3SUM).
  - [`04.1` Modern Graph & Flow Algorithms](../04-research-frontier/research-areas/modern-graph-and-flow-algorithms.md) & [`04.5` Complexity Barriers](../04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md).
  - Connected inside Branch [`03.25` String Algorithms](../03-beyond-tda/branches/25-string-algorithms-and-suffix-structures/README.md) and Branch [`03.26.02` Tensor Rank & $\omega$](../03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/02-tensor-rank-border-rank-and-omega/README.md) (since Combinatorial BMM / Strassen / Williams APSP techniques directly shape fine-grained hypotheses).
- **Disposition Rationale**: Placed deliberately as the terminal Stage 02 bridge (`order=25`) linking classical NP-completeness (`01.07`) directly to polynomial-time hardness frontiers across strings, graphs, and algebra.

---

### Candidate 8 — Quantum Algorithms & Hamiltonian Complexity (**ALREADY COVERED**)

- **Current Home**:
  - [`03.04` Quantum Computation and Information](../03-beyond-tda/branches/04-quantum-computation-and-information/README.md) (`03-quantum`), plus all 3 sub-branches: Quantum Circuits & Algorithms (`03.04.01`), Quantum Information & Error Correction (`03.04.02`), and Hamiltonian Complexity & $\mathrm{QMA}$ (`03.04.03`).
  - [Capstone Project `06` — Quantum Error Correction](../workspace/projects/06-quantum-error-correction/README.md) and [`04.6` Quantum Algorithms & Counting Complexity](../04-research-frontier/research-areas/quantum-algorithms-and-counting-complexity.md).
- **Disposition Rationale**: Fully materialized across theory, sub-branches, runnable Python simulator (`quantum_computation.py`), 15 graded exercises, capstone project, and Stage 04 frontier synthesis. Zero branch deficit.

---

### Candidate 9 — Symbolic Computation & Computer Algebra Systems (**CROSS-CUTTING: Future Sub-Branch Queue**)

- **Current Home**:
  - [`03.07.01` Algorithmic Number Theory & Algebra](../03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/01-algorithmic-number-theory-and-algebra/README.md): univariate FFT/NTT multiplication, Hensel lifting, Berlekamp & Cantor–Zassenhaus finite-field polynomial factorization, primality.
  - [`03.26` Algebraic Complexity & Tensor Rank](../03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/README.md): algebraic circuits, Strassen/Bini/Schönhage bilinear algorithms, exact determinant/Pfaffian algorithms, Schwartz–Zippel PIT.
  - [`03.17.01` Configuration Spaces & Exact Planning](../03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/01-configuration-spaces-and-exact-planning/README.md): Cylindrical Algebraic Decomposition (Collins CAD) and Canny's roadmap for semi-algebraic sets.
- **Disposition Rationale**: Most classical algebraic subroutines (fast polynomial arithmetic, modular factoring, bilinear matrix evaluation, semi-algebraic roadmaps) already live cleanly in `03.07`, `03.26`, and `03.17`. The remaining unmaterialized pillar—**multivariate Gröbner bases, Buchberger's S-polynomial algorithm, F4/F5 matrix linearizations, and Mayr–Meyer EXPSPACE-completeness of polynomial ideal membership**—sharply specializes commutative algebra over $\mathbb{F}[x_1,\dots,x_n]$ rather than creating an unrelated 28th paradigm. **Recommendation**: queue as a focused future sub-branch `03.07.04` (*Gröbner Bases, Resultants & Ideal Membership*) or `03.26.04` rather than splitting Symbolic Computation into a separate redundant branch.
