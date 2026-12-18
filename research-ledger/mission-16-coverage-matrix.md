# Mission 16 Curriculum Coverage Matrix & Milestone M3 Blueprint

> **Research Ledger Record — Milestone M2 Synthesis** · Documents the complete structural, pedagogical, and bibliographic audit (`R3(A)`–`R3(G)`) across Stages `00`–`04` (`27` Canonical Stage 03 Branches, `82` Sub-Branches, `9` Connected Monographs, `11` Capstone Projects, `7` Stage 04 Research Areas), alongside the exact Milestone M3 schema specification for updating `data/study-path.json` (`145 → 153` nodes) and `data/references.json`.

---

## 1. Executive Audit Summary (`M2` Verified State vs. `M3` Queue)

| Architectural Layer | Baseline (`M1 / c3f2eeb`) | Post-`M2` Markdown & Python State | Post-`M3` Target (`study-path.json`) | Verification Notes |
| :--- | :---: | :---: | :---: | :--- |
| **Stage 00 (`00-prerequisites`)** | 5 topics | **5 topics** (all 5/5 with Mastery Checklists) | 5 nodes (`00.1`–`00.5`) | Complete mathematical & algorithmic trunk |
| **Stage 01 (`01-core-tda`)** | 9 topics | **9 topics** (`01.01`–`01.09`, `01.03` restored in map) | 9 nodes (`01.01`–`01.09`) | Code drift normalized across Stage 03 index |
| **Stage 02 (`02-advanced-tda`)** | 11 topics | **11 topics** (`02.01`–`02.11`) | 11 nodes (`02.01`–`02.11`) | Includes `02.08` Streaming, `02.09` Sublinear, `02.11` Fine-Grained |
| **Stage 03 Branches (`03-beyond-tda/branches/`)** | 25 hubs / 76 subs | **27 hubs / 82 subs** (`+03.26`, `+03.27`) | **27 hubs / 82 subs** (`145 → 153` total nodes) | All `27/27` have Stages A–P, 6-part R3(F), Checklists, `.py`, `15` exercises |
| **Stage 03 Monographs (`other-fields/`)** | 9 monographs | **9 monographs** (`03.OF.1`–`03.OF.9`; `03.OF.2` upgraded) | 9 nodes (`03.OF.1`–`03.OF.9`) | `03.OF.2` expanded with Moments Accountant, RDP, $f$-DP |
| **Stage 04 (`04-research-frontier`)** | 7 surveys / 10 nodes | **7 surveys / 10 nodes** (`52` papers, `18` dossiers/assignments) | 10 nodes (`04.1`–`04.10`) | Fixed survey/paper/DOI drift (`10.1090/jams/908`, `CADE-28`, $\omega$ bounds) |
| **Capstone Projects (`workspace/projects/`)** | 9 projects | **11 projects** (`01`–`11`) | `12+` `masterJourney.integrationMilestones` | Project `10` E-graphs/Polyhedral, Project `11` Vector ANN |
| **Bibliography (`data/references.json`)** | 325 entries | **357 verified entries** on disk | `357 + 6` queued entries (`363`) | 6 remaining `03.26`/`03.27` primary entries queued for M3/Bibliographer |

---

## 2. Stage `00`–`02` Trunk Coverage (`R3(A)`–`R3(C)`)

### 2.1 Stage `00-prerequisites` (`5/5` Complete)

| Code | Node ID | Directory (`00-prerequisites/`) | Checklist | Runnable `.py` | Frontier / Branch Unlocks |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `00.1` | `00-math` | [`mathematical-foundations`](../00-prerequisites/mathematical-foundations/README.md) | 5/5 Verified | Yes | `00-ds`, `01-dp`, `01-lp`, `03-verif`, `03-algebra`, `03-algcomp` |
| `00.2` | `00-ds` | [`data-structures`](../00-prerequisites/data-structures/README.md) | 5/5 Verified | Yes | `00-graphs`, `00-sorting`, `01-greedy`, `02-dynamic-graphs` |
| `00.3` | `00-graphs` | [`graph-foundations`](../00-prerequisites/graph-foundations/README.md) | 5/5 Verified | Yes | `01-flows`, `03-distrib`, `03-distgraph` (`03.27`), `03-networks` |
| `00.4` | `00-sorting` | [`elementary-algorithms`](../00-prerequisites/elementary-algorithms/README.md) | 5/5 Verified | Yes | `01-dyc`, `03-parallel`, `03-strings` |
| `00.5` | `00-diag` | [`diagnostic-exercises`](../00-prerequisites/diagnostic-exercises/README.md) | 5/5 Verified | Yes | Checkpoint `chk-stage-00` → Stage 01 |

### 2.2 Stage `01-core-tda` (`9/9`) & Stage `02-advanced-tda` (`11/11`)

| Code | Node ID | Module Directory | Status | Key Downstream Stage 03 / 04 Links |
| :--- | :--- | :--- | :---: | :--- |
| `01.01` | `01-dyc` | [`01-core-tda/divide-and-conquer`](../01-core-tda/divide-and-conquer/README.md) | Complete | `03-quantum`, `03-algebra`, `03-scicomp`, `03-parallel`, **`03-algcomp`** |
| `01.02` | `01-greedy` | [`01-core-tda/greedy`](../01-core-tda/greedy/README.md) | Complete | `02-matroids`, `02-online`, `03-info`, **`03-distgraph`** |
| `01.03` | `01-bt` | [`01-core-tda/backtracking`](../01-core-tda/backtracking/README.md) | Complete (restored in 03 diagram) | `02-fpt`, `03-verif` |
| `01.04` | `01-dp` | [`01-core-tda/dynamic-programming`](../01-core-tda/dynamic-programming/README.md) | Complete | `02-fpt`, `02-fine-grained`, `03-compbio`, `03-cogsci` |
| `01.05` | `01-lp` | [`01-core-tda/linear-programming`](../01-core-tda/linear-programming/README.md) | Complete | `02-sdp-sos`, `02-cutting-planes`, `02-flows-ipm`, `03-opt`, `03-or`, `03-compilers` |
| `01.06` | `01-flows` | [`01-core-tda/network-flows`](../01-core-tda/network-flows/README.md) | Complete | `02-flows-ipm`, `03-distrib`, `03-networks`, `04-flows-sssp` |
| `01.07` | `01-np` | [`01-core-tda/reductions-and-complexity`](../01-core-tda/reductions-and-complexity/README.md) | Complete | `02-fpt`, `02-fine-grained`, `03-log`, `03-computability`, **`03-algcomp`**, `04-barriers` |
| `01.08` | `01-approx` | [`01-core-tda/approximation-algorithms`](../01-core-tda/approximation-algorithms/README.md) | Complete | `02-sdp-sos`, `02-matroids`, `03-agt`, `03-or`, **`03-distgraph`** |
| `01.09` | `01-rand` | [`01-core-tda/randomized-algorithms`](../01-core-tda/randomized-algorithms/README.md) | Complete | `02-streaming`, `02-sublinear`, `02-embeddings`, `03-rnla`, `03-of-privacy`, **`03-algcomp`**, **`03-distgraph`** |
| `02.01` | `02-matroids` | [`02-advanced-tda/matroid-and-submodular-optimization`](../02-advanced-tda/matroid-and-submodular-optimization/README.md) | Complete | `03-or`, `03-econ` |
| `02.02` | `02-fpt` | [`02-advanced-tda/parameterized-algorithms-and-treewidth`](../02-advanced-tda/parameterized-algorithms-and-treewidth/README.md) | Complete | `02-fine-grained`, `03-dbtheory` |
| `02.03` | `02-sdp-sos` | [`02-advanced-tda/convex-hierarchies-sdp-and-sos`](../02-advanced-tda/convex-hierarchies-sdp-and-sos/README.md) | Complete | `03-opt`, `04-barriers` |
| `02.04` | `02-cutting-planes` | [`02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies`](../02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/README.md) | Complete | `03-or`, `04-barriers` |
| `02.05` | `02-flows-ipm` | [`02-advanced-tda/dynamic-and-nearly-linear-flows`](../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md) | Complete | `03-opt`, `03-or`, `03-scicomp`, `04-flows-sssp` |
| `02.06` | `02-online` | [`02-advanced-tda/online-and-learning-augmented-algorithms`](../02-advanced-tda/online-and-learning-augmented-algorithms/README.md) | Complete | `03-agt`, `03-of-oco`, `03-of-bandits`, `04-ds-online` |
| `02.07` | `02-dynamic-graphs` | [`02-advanced-tda/dynamic-graph-algorithms-and-cell-probe`](../02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/README.md) | Complete | `03-dbtheory`, `03-parallel`, `04-ds-online`, **`03-distgraph`** |
| `02.08` | `02-streaming` | [`02-advanced-tda/streaming-algorithms-and-linear-sketches`](../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md) | Complete | `03-info`, `03-rnla`, `03-ir`, `04-ds-online` |
| `02.09` | `02-sublinear` | [`02-advanced-tda/sublinear-algorithms-and-property-testing`](../02-advanced-tda/sublinear-algorithms-and-property-testing/README.md) | Complete | `03-info`, `03-phys`, `03-of-conformal`, `04-barriers` |
| `02.10` | `02-embeddings` | [`02-advanced-tda/metric-embeddings-bourgain-and-frt`](../02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md) | Complete | `03-rnla`, `03-ir`, `03-networks` |
| `02.11` | `02-fine-grained` | [`02-advanced-tda/fine-grained-complexity`](../02-advanced-tda/fine-grained-complexity/README.md) | Complete | `03-strings`, `04-flows-sssp`, `04-barriers`, `03-algcomp` |

---

## 3. Complete Stage `03` Branch & Monograph Coverage Matrix (`27` Branches + `9` Monographs)

> Every branch `03.01`–`03.27` is verified on disk to contain: (i) full hub `README.md`, (ii) **6-part R3(F) Interdisciplinary Boundaries**, (iii) **Mastery Verification Checklist**, (iv) `3`–`4` sub-branches (`82` total), (v) runnable `.py` implementation, and (vi) `15` graded exercises across Levels `0`–`6` (`problems.md`, `hints.md`, `solutions.md`).

| Code | Node ID | Directory / File | R3(F) 6-Part | Checklist | Subs | Verified `data/references.json` `literatureIds` (for M3 sync) |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `03.01` | `03-econ` | [`01-economics-and-market-design`](../03-beyond-tda/branches/01-economics-and-market-design/README.md) | Yes | Yes | 3 | `akrami2023efx`, `caragiannis2019unreasonable`, `rothvoss2017matching` *(+ Aziz/Peters PB queued)* |
| `03.02` | `03-agt` | [`02-algorithmic-game-theory`](../03-beyond-tda/branches/02-algorithmic-game-theory/README.md) | Yes | Yes | 4 | `nash1950equilibrium`, `daskalakis2009complexity`, `nisan2007algorithmic`, `roughgarden2015intrinsic`, `roughgarden2016twenty`, `plaut2020almost` |
| `03.03` | `03-distrib` | [`03-distributed-systems-and-consensus`](../03-beyond-tda/branches/03-distributed-systems-and-consensus/README.md) | Yes | Yes | 3 | `dwork1988consensus`, `fischer1985impossibility`, `castro1999practical`, `karger2000minimum` |
| `03.04` | `03-quantum` | [`04-quantum-computation-and-information`](../03-beyond-tda/branches/04-quantum-computation-and-information/README.md) | Yes | Yes | 3 | `shor1997polynomial`, `grover1996fast`, `aaronson2009algebrization`, `montanaro2024query` |
| `03.05` | `03-opt` | [`05-continuous-optimization-and-manifolds`](../03-beyond-tda/branches/05-continuous-optimization-and-manifolds/README.md) | Yes | Yes | 3 | `boyd2004convex`, `nesterov-nemirovski-1994`, `absil-riemannian-2008`, `amari-info-geometry-1998` |
| `03.06` | `03-verif` | [`06-formal-verification-and-program-logics`](../03-beyond-tda/branches/06-formal-verification-and-program-logics/README.md) | Yes | Yes | 3 | `cousot-abstract-interpretation-1977`, `nelson-oppen-1979`, `reynolds-separation-logic-2002`, `demoura2021lean` |
| `03.07` | `03-algebra` | [`07-algebra-number-theory-and-cryptography`](../03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/README.md) | Yes | Yes | 3 | `regev2009lattices`, `bos2018crystals`, `nist2024fips203`, `gabizon2019plonk` |
| `03.08` | `03-info` | [`08-information-theory-and-coding`](../03-beyond-tda/branches/08-information-theory-and-coding/README.md) | Yes | Yes | 3 | `shannon1948mathematical`, `huffman1952method`, `cover2006elements`, `arikan2009channel`, `duda2006asymmetric`, `yao1979some` |
| `03.09` | `03-geom` | [`09-computational-geometry-and-tda`](../03-beyond-tda/branches/09-computational-geometry-and-tda/README.md) | Yes | Yes | 3 | `edelsbrunner2000topological`, `edelsbrunner2010computational` |
| `03.10` | `03-log` | [`10-proof-complexity-and-verifiable-computation`](../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/README.md) | Yes | Yes | 3 | `haken1985intractability`, `arora1998proof`, `razborov1997natural`, `bensasson2016interactive`, `bensasson2018fast`, `bensasson2019aurora`, `gabizon2019plonk` |
| `03.11` | `03-phys` | [`11-statistical-physics-and-random-structures`](../03-beyond-tda/branches/11-statistical-physics-and-random-structures/README.md) | Yes | Yes | 3 | `mezard-cavity-2002` |
| `03.12` | `03-evolutionary` | [`12-evolutionary-and-nature-inspired-search`](../03-beyond-tda/branches/12-evolutionary-and-nature-inspired-search/README.md) | Yes | Yes | 3 | `holland1975adaptation`, `dorigo1992optimization`, `dorigo1996ant`, `he2001drift`, `doerr2012multiplicative` |
| `03.13` | `03-cogsci` | [`13-cognitive-science-and-reinforcement-learning`](../03-beyond-tda/branches/13-cognitive-science-and-reinforcement-learning/README.md) | Yes | Yes | 3 | `krotov2016dense` |
| `03.14` | `03-computability` | [`14-computability-theory-and-mathematical-logic`](../03-beyond-tda/branches/14-computability-theory-and-mathematical-logic/README.md) | Yes | Yes | 3 | `turing1936computable`, `herlihy-shavit-1999` |
| `03.15` | `03-rnla` | [`15-randomized-numerical-linear-algebra`](../03-beyond-tda/branches/15-randomized-numerical-linear-algebra/README.md) *(fixed $\omega < 2.371339$)* | Yes | Yes | 3 | `halko2011finding`, `mahoney2011randomized`, `clarkson2013low`, `woodruff2014sketching`, `spielman2014nearly`, `ghashami2016frequent` |
| `03.16` | `03-dbtheory` | [`16-database-theory-and-worst-case-optimal-joins`](../03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/README.md) | Yes | Yes | 3 | `gottlob2002hypertree`, `atserias2013size`, `olteanu2015size`, `abokhamis2016faq`, `ngo2018worst` |
| `03.17` | `03-robotics` | [`17-algorithmic-robotics-and-motion-planning`](../03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/README.md) | Yes | **Added M2** | 3 | `canny1987new`, `kavraki1996probabilistic`, `lavalle2001randomized`, `karaman2011sampling` |
| `03.18` | `03-compbio` | [`18-computational-biology-and-genomics`](../03-beyond-tda/branches/18-computational-biology-and-genomics/README.md) | Yes | **Added M2** | 3 | `burrows1994block`, `ferragina2000opportunistic`, `pevzner2001eulerian`, `garrison2018variation` |
| `03.19` | `03-or` | [`19-operations-research-and-combinatorial-optimization`](../03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/README.md) | Yes | **Added M2** | 3 | `dantzig1963linear`, `nemhauser1978analysis`, `calinescu2011maximizing`, `chekuri2014submodular` |
| `03.20` | `03-compilers` | [`20-compilers-and-polyhedral-optimization`](../03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/README.md) | **Added M2** | Yes | 3 | `nelson1980fast`, `chaitin1981register`, `cytron1991efficiently`, `feautrier1992some`, `bondhugula2008practical`, `willsey2021egg` |
| `03.21` | `03-ir` | [`21-information-retrieval-and-vector-search`](../03-beyond-tda/branches/21-information-retrieval-and-vector-search/README.md) | **Added M2** | Yes | 3 | `indyk1998approximate`, `robertson2009probabilistic`, `andoni2015optimal`, `subramanya2019diskann`, `malkov2020efficient`, `indyk2023worstcase` |
| `03.22` | `03-networks` | [`22-computer-networks-and-routing-algebras`](../03-beyond-tda/branches/22-computer-networks-and-routing-algebras/README.md) | **Added M2** | Yes | 3 | `kelly1998rate`, `griffin2002stable`, `sobrinho2002algebra`, `sobrinho2003network`, `racke2008optimal`, `cardwell2016bbr` |
| `03.23` | `03-scicomp` | [`23-scientific-computing-and-pde-solvers`](../03-beyond-tda/branches/23-scientific-computing-and-pde-solvers/README.md) | **Added M2** | Yes | 3 | `barnes1986hierarchical`, `greengard1987fast`, `spielman2014nearly`, `spielman2019spectral` |
| `03.24` | `03-parallel` | [`24-parallel-and-cache-oblivious-algorithms`](../03-beyond-tda/branches/24-parallel-and-cache-oblivious-algorithms/README.md) | **Added M2** | Yes | 3 | `brent1974parallel`, `aggarwal1988input`, `blelloch1990prefix`, `jaja1992introduction`, `frigo1999cache` |
| `03.25` | `03-strings` | [`25-string-algorithms-and-suffix-structures`](../03-beyond-tda/branches/25-string-algorithms-and-suffix-structures/README.md) | **Added M2** | Yes | 3 | `knuth1977fast`, `ukkonen1995online`, `ferragina2000opportunistic`, `karkkainen2006linear`, `nong2011two`, `backurs2015edit` |
| **`03.26`** | **`03-algcomp`** | [`26-algebraic-complexity-and-tensor-rank`](../03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/README.md) *(NEW M2)* | **Yes (M2)** | **Yes (M2)** | **3** | `strassen1969gaussian`, `valiant1979completeness`, `valiant1979complexity`, `bini1979`, `schwartz1980fast`, `strassen1987relative`, `coppersmith1990matrix`, `burgisser1997algebraic`, `mulmuley2001gct`, `kabanets2004derandomizing`, `raz2004multilinear`, `ambainis2015fast`, `burgisser2019no`, `limaye2021superpolynomial`, `limaye2025superpolynomial`, `alman2025more`, `dupont2026improving` *(+ 4 queued IDs below)* |
| **`03.27`** | **`03-distgraph`** | [`27-distributed-and-parallel-graph-algorithms`](../03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/README.md) *(NEW M2)* | **Yes (M2)** | **Yes (M2)** | **3** | `luby1986simple`, `linial1992locality`, `peleg2000distributed`, `karloff2010model`, `dassarma2012distributed`, `ghaffari2016improved`, `andoni2018parallel`, `ghaffari2019conditional`, `rozhon2020polylogarithmic` *(+ 2 queued IDs below)* |

### 3.1 Connected Monographs Registry (`03.OF.1`–`03.OF.9`)

| Code | Node ID | File (`03-beyond-tda/other-fields/`) | Verified `data/references.json` IDs | M2 / M3 Status |
| :--- | :--- | :--- | :--- | :--- |
| `03.OF.1` | `03-of-persistence` | [`computational-topology-and-persistent-homology.md`](../03-beyond-tda/other-fields/computational-topology-and-persistent-homology.md) | `edelsbrunner2000topological`, `edelsbrunner2010computational` | Verified |
| `03.OF.2` | `03-of-privacy` | [`differential-privacy-and-continual-observation.md`](../03-beyond-tda/other-fields/differential-privacy-and-continual-observation.md) | `abadi2016deep`, `mironov2017renyi`, `dong2022gaussian` | **Upgraded M2** (Moments, RDP, $f$-DP) |
| `03.OF.3` | `03-of-conformal` | [`distribution-free-uncertainty-and-conformal-prediction.md`](../03-beyond-tda/other-fields/distribution-free-uncertainty-and-conformal-prediction.md) | — *(queue Vovk/Angelopoulos in M3 if desired)* | Verified |
| `03.OF.4` | `03-of-irl` | [`inverse-reinforcement-learning-and-maxent.md`](../03-beyond-tda/other-fields/inverse-reinforcement-learning-and-maxent.md) | — *(queue Ng & Russell / Ziebart in M3 if desired)* | Verified |
| `03.OF.5` | `03-of-lattice` | [`lattice-algorithms-and-cryptography.md`](../03-beyond-tda/other-fields/lattice-algorithms-and-cryptography.md) | `regev2009lattices`, `bos2018crystals`, `nist2024fips203` | Verified |
| `03.OF.6` | `03-of-oco` | [`online-convex-optimization-and-mirror-descent.md`](../03-beyond-tda/other-fields/online-convex-optimization-and-mirror-descent.md) | `zinkevich2007regret`, `hazan2016introduction` | Verified |
| `03.OF.7` | `03-of-spectral` | [`spectral-graph-theory-and-geometric-layouts.md`](../03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md) | `chung1997spectral`, `spielman2014nearly`, `spielman2019spectral` | Verified |
| `03.OF.8` | `03-of-bandits` | [`stochastic-control-and-restless-bandits.md`](../03-beyond-tda/other-fields/stochastic-control-and-restless-bandits.md) | — *(queue Auer/Whittle/Lattimore in M3 if desired)* | Verified |
| `03.OF.9` | `03-of-tropical` | [`tropical-geometry-and-min-plus-algebra.md`](../03-beyond-tda/other-fields/tropical-geometry-and-min-plus-algebra.md) | — *(queue Maclagan–Sturmfels in M3 if desired)* | Verified |

### 3.2 Bibliographic Entries Queued for Milestone M3 (`data/references.json`)

While `357` entries already exist in `data/references.json`, the following **6 verified foundational papers** cited in Branches `03.26` and `03.27` do not yet have `id` records in `data/references.json` and should be appended by `m16-bibliographer` in Milestone M3 before attaching them to `literatureIds`:

| Proposed `references.json` ID | Branch | Citation | Verified DOI |
| :--- | :--- | :--- | :--- |
| `schonhage1981partial` | `03.26.02` | Schönhage, A. (1981). *Partial and Total Matrix Multiplication*. SIAM J. Comput., 10(3):434–455. | `10.1137/0210032` |
| `baur1983complexity` | `03.26.01` | Baur, W., & Strassen, V. (1983). *The Complexity of Partial Derivatives*. Theor. Comput. Sci., 22(3):317–330. | `10.1016/0304-3975(83)90082-9` |
| `vsbr1983fast` | `03.26.01` | Valiant, L. G., Skyum, S., Berkowitz, S., & Rackoff, C. (1983). *Fast Parallel Computation of Polynomials Using Few Processors*. SIAM J. Comput., 12(4):641–644. | `10.1137/0212043` |
| `berkowitz1984computing` | `03.26.01` | Berkowitz, S. J. (1984). *On Computing the Determinant in Small Parallel Time Using a Small Number of Processors*. Inf. Process. Lett., 18(3):147–150. | `10.1016/0020-0190(84)90018-8` |
| `gallager1983distributed` | `03.27.02` | Gallager, R. G., Humblet, P. A., & Spira, P. M. (1983). *A Distributed Algorithm for Minimum-Weight Spanning Trees*. ACM TOPLAS, 5(1):66–77. | `10.1145/357195.357200` |
| `cole1986deterministic` | `03.27.01` | Cole, R., & Vishkin, U. (1986). *Deterministic Coin Tossing and Accelerating Cascades*. STOC 1986, pp. 206–219. | `10.1145/12130.12151` |

---

## 4. Stage `04-research-frontier` Alignment (`7` Surveys / `10` Nodes / `18` Dossiers)

| Code | Node ID | Artifact Path | M2 Drift Corrections Applied | Feeds From `03.26` / `03.27` |
| :--- | :--- | :--- | :--- | :--- |
| `04.1` | `04-flows-sssp` | [`modern-graph-and-flow-algorithms.md`](../04-research-frontier/research-areas/modern-graph-and-flow-algorithms.md) | Verified | `03-distgraph` (`CONGEST` / `MPC` routing & cuts) |
| `04.2` | `04-space` | [`space-bounded-computation-and-catalytic-computing.md`](../04-research-frontier/research-areas/space-bounded-computation-and-catalytic-computing.md) | Verified | `03-computability`, `03-algcomp` |
| `04.3` | `04-hdx` | [`high-dimensional-expanders-and-coding-theory.md`](../04-research-frontier/research-areas/high-dimensional-expanders-and-coding-theory.md) | Verified | `03-info`, `03-quantum`, `03-algebra` |
| `04.4` | `04-ds-online` | [`modern-data-structures-and-online-optimization.md`](../04-research-frontier/research-areas/modern-data-structures-and-online-optimization.md) | Verified | `03-distgraph`, `03-of-privacy` |
| `04.5` | `04-barriers` | [`complexity-barriers-and-circuit-lower-bounds.md`](../04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md) | Linked from `03.26` & `research-areas/README.md` | **`03-algcomp`** ($\mathrm{VP}$ vs. $\mathrm{VNP}$, GCT, PIT) |
| `04.6` | `04-quantum` | [`quantum-algorithms-and-counting-complexity.md`](../04-research-frontier/research-areas/quantum-algorithms-and-counting-complexity.md) | Verified | `03-quantum`, **`03-algcomp`** (`#P` / permanent) |
| `04.7` | `04-evolutionary` | [`evolutionary-and-metaheuristic-complexity.md`](../04-research-frontier/research-areas/evolutionary-and-metaheuristic-complexity.md) | Verified `7th` survey indexed in `README` | `03-evolutionary` |
| `04.8` | `04-open-problems` | [`open-problems/README.md`](../04-research-frontier/open-problems/README.md) & [`level-6-frontier-dossiers.md`](../04-research-frontier/open-problems/level-6-frontier-dossiers.md) | Fixed Dossier 7 ($\omega < 2.371339$, `[Preprint (arXiv)]` `dupont2026improving` $\omega < 2.371177$) & Dossier 13 DOI (`10.1090/jams/908`) | **`03-algcomp`**, **`03-distgraph`** |
| `04.9` | `04-phd-pathways` | [`phd-pathways/README.md`](../04-research-frontier/phd-pathways/README.md) | `18` Level 5 / `18` Level 6 count synchronized | All tracks |
| `04.10` | `04-research-papers` | [`research-papers/README.md`](../04-research-frontier/research-papers/README.md) | `52`-paper count synchronized in [`04-research-frontier/README.md`](../04-research-frontier/README.md) | Primary DOI registry |

---

## 5. Milestone M3 Blueprint for `data/study-path.json` (`145 → 153` Nodes)

> **Important Constraint Verification (`scripts/validate_master_journey.py`)**:
> 1. `recommendedOrder` MUST remain a tight bijection `1..153` with `prereq.recommendedOrder < node.recommendedOrder` for every edge.
> 2. `node.prerequisites <-> node.unlocks` MUST remain symmetrically synchronized, with a strict `1:1` match to `PREREQUISITE_OF` and `SPECIALIZES_IN` entries in `relationships`.
> 3. Every non-empty `resources.slides` value MUST resolve to an existing file on disk. Because Wave 2 HTML decks for `03.26` and `03.27` are not yet authored, M3 MUST initially set `"slides": "slides/README.md"` (or omit `"slides"` until Wave 2 replaces it with `slides/beyond-tda/26-algebraic-complexity-and-tensor-rank.html` and `slides/beyond-tda/27-distributed-and-parallel-graph-algorithms.html`).
> 4. Every new node ID MUST appear inside `masterJourney.branchCheckpoints` and `masterJourney.parallelTracks`.

### 5.1 Recommended `recommendedOrder` Shift Schedule (`1..153`)

| Range | Old Orders (`145` total) | New Orders (`153` total) | Nodes Covered |
| :--- | :---: | :---: | :--- |
| Stages `00`–`02` | `1..25` | **`1..25`** (unchanged) | `00-math` .. `02-fine-grained` |
| Stage `03` Branches `01..25` | `26..126` | **`26..126`** (unchanged) | `03-econ` .. `03-strings-03-lyndon-words-bwt-and-lce-queries` |
| **NEW Branch `03.26` Hub + 3 Subs** | — | **`127..130`** | `03-algcomp` (`127`), `03-algcomp-01..03` (`128..130`) |
| **NEW Branch `03.27` Hub + 3 Subs** | — | **`131..134`** | `03-distgraph` (`131`), `03-distgraph-01..03` (`132..134`) |
| Stage `03` Monographs (`03.OF.1..9`) | `127..135` | **`135..143`** (`+8`) | `03-of-persistence` .. `03-of-tropical` |
| Stage `04` Frontier (`04.1..10`) | `136..145` | **`144..153`** (`+8`) | `04-flows-sssp` .. `04-research-papers` |

*(Wait-free topological sanity: every prerequisite of `03-algcomp` is $\le 25$; every unlock target of `03-algcomp` is `03-algcomp-01..03` $\in \{128..130\}$ or Stage 04 $\ge 144$. Every prerequisite of `03-distgraph` is $\le 25$; every unlock target is `03-distgraph-01..03` $\in \{132..134\}$ or Stage 04 $\ge 144$. All sub-branches linearly satisfy $127 < 128 < 129 < 130$ and $131 < 132 < 133 < 134$.)*

### 5.2 Complete Node Specifications (`03-algcomp` & `03-distgraph`)

```json
[
  {
    "id": "03-algcomp",
    "code": "03.26",
    "title": "Algebraic Complexity & Tensor Rank",
    "stage": "03-beyond-tda",
    "stageLabel": "Stage 03: Disciplinary Multiverse",
    "recommendedOrder": 127,
    "tracks": ["all", "complexity-lowerbounds", "scientific-strings-computing"],
    "x": 1520,
    "y": 1760,
    "topicCategory": "Algebraic Complexity & Tensor Rank",
    "learningLevel": "Level 3",
    "levelNumeric": 3,
    "knowledgeClassification": "Central Algorithmic Discipline",
    "whyLearnFirst": "Establishes division-free arithmetic circuits (VP vs. VNP), bilinear tensor rank and border rank (omega), polynomial identity testing derandomization, and geometric complexity theory obstructions.",
    "prerequisites": ["00-math", "01-dyc", "01-np", "01-rand", "02-fine-grained"],
    "unlocks": [
      "03-algcomp-01-arithmetic-circuits-vp-and-vnp",
      "03-algcomp-02-tensor-rank-border-rank-and-omega",
      "03-algcomp-03-pit-algebraic-lower-bounds-and-gct",
      "04-barriers",
      "04-quantum",
      "04-open-problems"
    ],
    "nextRecommended": "03-algcomp-01-arithmetic-circuits-vp-and-vnp",
    "parallelWith": ["03-algebra", "03-log", "03-rnla"],
    "mathRequired": [
      "Multilinear Algebra, Tensor Rank R(T) & Degeneration Border Rank R_underline(T)",
      "Arithmetic Circuit Formal Degree, Depth Reduction (VSBR) & Partial Derivatives (Baur-Strassen)",
      "Schwartz-Zippel Lemma & Algebraic Geometry / Representation Theory (GCT)"
    ],
    "recommendedReadings": [
      "Valiant (STOC 1979 / TCS 1979) — VP vs. VNP & Permanent Completeness",
      "Bürgisser, Clausen & Shokrollahi (1997) — Algebraic Complexity Theory",
      "Alman et al. (SODA 2025, omega < 2.371339) & Limaye, Srinivasan, Tavenas (J. ACM 2025)"
    ],
    "practiceBeforeAdvancing": [
      "Verify Strassen 2x2 rank-7 bilinear factorization and Bini border-rank epsilon approximation in algebraic_complexity.py.",
      "Implement Berkowitz division-free determinant vs. Ryser permanent and Schwartz-Zippel PIT.",
      "Solve all 15 graded exercises in 03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/exercises/problems.md."
    ],
    "literatureIds": [
      "strassen1969gaussian", "valiant1979completeness", "valiant1979complexity",
      "bini1979", "schwartz1980fast", "strassen1987relative", "coppersmith1990matrix",
      "burgisser1997algebraic", "mulmuley2001gct", "kabanets2004derandomizing",
      "raz2004multilinear", "ambainis2015fast", "burgisser2019no",
      "limaye2021superpolynomial", "limaye2025superpolynomial",
      "alman2025more", "dupont2026improving"
    ],
    "resources": {
      "readme": "03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/README.md",
      "theory": "03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/README.md",
      "python": "03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/algebraic_complexity.py",
      "slides": "slides/README.md",
      "problems": "03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/exercises/problems.md",
      "solutions": "03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/exercises/solutions.md"
    },
    "subBranches": [
      "03-algcomp-01-arithmetic-circuits-vp-and-vnp",
      "03-algcomp-02-tensor-rank-border-rank-and-omega",
      "03-algcomp-03-pit-algebraic-lower-bounds-and-gct"
    ],
    "layer": 3,
    "layerTitle": "Layer 3: Algebraic Complexity & Tensor Rank",
    "rarity": "Level 3 · Multiverse Frontier Branch",
    "rarityScore": 4
  },
  {
    "id": "03-algcomp-01-arithmetic-circuits-vp-and-vnp",
    "code": "26.1",
    "title": "Arithmetic Circuits, VP vs. VNP, Baur-Strassen & VSBR Depth Reduction",
    "stage": "03-beyond-tda",
    "stageLabel": "Stage 03: Disciplinary Multiverse",
    "parentBranchId": "03-algcomp",
    "recommendedOrder": 128,
    "tracks": ["all", "complexity-lowerbounds", "scientific-strings-computing"],
    "x": 1750,
    "y": 1760,
    "topicCategory": "Algebraic Complexity & Tensor Rank",
    "learningLevel": "Level 4",
    "levelNumeric": 4,
    "knowledgeClassification": "Central Algorithmic Discipline",
    "whyLearnFirst": "Formalizes Valiant's VP vs. VNP separation, Strassen division elimination, Baur-Strassen reverse-mode differentiation, VSBR depth reduction, and Berkowitz vs. Ryser permanent complexity.",
    "prerequisites": ["03-algcomp"],
    "unlocks": ["03-algcomp-02-tensor-rank-border-rank-and-omega"],
    "nextRecommended": "03-algcomp-02-tensor-rank-border-rank-and-omega",
    "parallelWith": [],
    "mathRequired": ["Homogenization & Strassen Division Elimination", "Reverse-Mode AD (Baur-Strassen) & Valiant Completeness"],
    "recommendedReadings": ["Valiant (STOC 1979 / TCS 1979)", "Valiant, Skyum, Berkowitz, Rackoff (SICOMP 1983)", "Berkowitz (IPL 1984)"],
    "practiceBeforeAdvancing": ["Derive the Baur-Strassen 5C(f) bound and implement Berkowitz's Toeplitz chain."],
    "literatureIds": ["valiant1979completeness", "valiant1979complexity", "burgisser1997algebraic"],
    "resources": {
      "readme": "03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/01-arithmetic-circuits-vp-and-vnp/README.md",
      "theory": "03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/01-arithmetic-circuits-vp-and-vnp/README.md"
    },
    "layer": 3,
    "layerTitle": "Layer 3: Algebraic Complexity · Sub-Branch",
    "rarity": "Level 4 · Specialized Sub-Branch Investigation",
    "rarityScore": 4
  },
  {
    "id": "03-algcomp-02-tensor-rank-border-rank-and-omega",
    "code": "26.2",
    "title": "Tensor Rank, Border Rank, Schönhage Tau-Theorem & the Laser Method for omega",
    "stage": "03-beyond-tda",
    "stageLabel": "Stage 03: Disciplinary Multiverse",
    "parentBranchId": "03-algcomp",
    "recommendedOrder": 129,
    "tracks": ["all", "complexity-lowerbounds", "scientific-strings-computing"],
    "x": 1750,
    "y": 1880,
    "topicCategory": "Algebraic Complexity & Tensor Rank",
    "learningLevel": "Level 4",
    "levelNumeric": 4,
    "knowledgeClassification": "Central Algorithmic Discipline",
    "whyLearnFirst": "Builds bilinear matrix multiplication tensors from Strassen's 7-product identity through Bini border rank, Schönhage asymptotic sum inequality, Coppersmith-Winograd, and modern omega < 2.371339 / 2.371177 bounds.",
    "prerequisites": ["03-algcomp-01-arithmetic-circuits-vp-and-vnp"],
    "unlocks": ["03-algcomp-03-pit-algebraic-lower-bounds-and-gct"],
    "nextRecommended": "03-algcomp-03-pit-algebraic-lower-bounds-and-gct",
    "parallelWith": [],
    "mathRequired": ["Kruskal / Bilinear Tensor Rank & Kronecker Powers", "Schönhage Tau-Theorem & Laser Method Entropy Bounds"],
    "recommendedReadings": ["Strassen (1969)", "Bini et al. (1979)", "Coppersmith & Winograd (1990)", "Alman et al. (SODA 2025)", "Dupont et al. (2026 Preprint)"],
    "practiceBeforeAdvancing": ["Verify the 2x2 tensor rank bound R(MM_2) = 7 and Bini epsilon border-rank convergence."],
    "literatureIds": ["strassen1969gaussian", "bini1979", "strassen1987relative", "coppersmith1990matrix", "ambainis2015fast", "alman2025more", "dupont2026improving"],
    "resources": {
      "readme": "03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/02-tensor-rank-border-rank-and-omega/README.md",
      "theory": "03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/02-tensor-rank-border-rank-and-omega/README.md"
    },
    "layer": 3,
    "layerTitle": "Layer 3: Algebraic Complexity · Sub-Branch",
    "rarity": "Level 4 · Specialized Sub-Branch Investigation",
    "rarityScore": 4
  },
  {
    "id": "03-algcomp-03-pit-algebraic-lower-bounds-and-gct",
    "code": "26.3",
    "title": "Polynomial Identity Testing, Shifted Partial Derivatives & Geometric Complexity Theory",
    "stage": "03-beyond-tda",
    "stageLabel": "Stage 03: Disciplinary Multiverse",
    "parentBranchId": "03-algcomp",
    "recommendedOrder": 130,
    "tracks": ["all", "complexity-lowerbounds", "scientific-strings-computing"],
    "x": 1750,
    "y": 2000,
    "topicCategory": "Algebraic Complexity & Tensor Rank",
    "learningLevel": "Level 4",
    "levelNumeric": 4,
    "knowledgeClassification": "Central Algorithmic Discipline",
    "whyLearnFirst": "Connects black-box/white-box PIT and Kabanets-Impagliazzo derandomization hardness to Raz multilinear bounds, Limaye-Srinivasan-Tavenas constant-depth lower bounds, and GCT representation-theoretic barriers.",
    "prerequisites": ["03-algcomp-02-tensor-rank-border-rank-and-omega"],
    "unlocks": ["04-barriers", "04-open-problems"],
    "nextRecommended": "04-barriers",
    "parallelWith": [],
    "mathRequired": ["Schwartz-Zippel & Kabanets-Impagliazzo Hardness-vs-Randomness", "Partial Derivative Matrix Rank & Schur-Weyl Multiplicity Obstructions"],
    "recommendedReadings": ["Schwartz (1980)", "Kabanets & Impagliazzo (2004)", "Limaye, Srinivasan, Tavenas (J. ACM 2025)", "Bürgisser, Ikenmeyer, Panova (J. AMS 2019)"],
    "practiceBeforeAdvancing": ["Prove the rank invariance of evaluation matrices under variable specialization for constant-depth lower bounds."],
    "literatureIds": ["schwartz1980fast", "mulmuley2001gct", "kabanets2004derandomizing", "raz2004multilinear", "burgisser2019no", "limaye2021superpolynomial", "limaye2025superpolynomial"],
    "resources": {
      "readme": "03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/03-pit-algebraic-lower-bounds-and-gct/README.md",
      "theory": "03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/03-pit-algebraic-lower-bounds-and-gct/README.md"
    },
    "layer": 3,
    "layerTitle": "Layer 3: Algebraic Complexity · Sub-Branch",
    "rarity": "Level 4 · Specialized Sub-Branch Investigation",
    "rarityScore": 4
  },
  {
    "id": "03-distgraph",
    "code": "03.27",
    "title": "Distributed & Massively Parallel Graph Algorithms (LOCAL, CONGEST, MPC)",
    "stage": "03-beyond-tda",
    "stageLabel": "Stage 03: Disciplinary Multiverse",
    "recommendedOrder": 131,
    "tracks": ["all", "graphs-flows", "systems-ir-compilers-net"],
    "x": 1520,
    "y": 1920,
    "topicCategory": "Distributed & Massively Parallel Graph Algorithms",
    "learningLevel": "Level 3",
    "levelNumeric": 3,
    "knowledgeClassification": "Central Algorithmic Discipline",
    "whyLearnFirst": "Separates locality bottlenecks (LOCAL neighborhood view, Linial Omega(log* n)), link bandwidth congestion (CONGEST O(log n)-bit packets, GHS MST, Das Sarma cuts), and cluster memory-vs-rounds (MPC O(log D) / O(log log n) graph exponentiation).",
    "prerequisites": ["00-graphs", "01-greedy", "01-approx", "01-rand", "02-dynamic-graphs"],
    "unlocks": [
      "03-distgraph-01-local-model-symmetry-breaking",
      "03-distgraph-02-congest-model-and-bandwidth-lower-bounds",
      "03-distgraph-03-massively-parallel-computation-mpc",
      "04-flows-sssp",
      "04-ds-online",
      "04-open-problems"
    ],
    "nextRecommended": "03-distgraph-01-local-model-symmetry-breaking",
    "parallelWith": ["03-distrib", "03-parallel"],
    "mathRequired": [
      "Neighborhood-Graph Isomorphism, Chromatic Number & Linial Ramsey Reductions",
      "Two-Party Set Disjointness Communication Reductions in CONGEST",
      "Sublinear-Memory MPC Simulation & Graph Exponentiation Round Compression"
    ],
    "recommendedReadings": [
      "Linial (SICOMP 1992) & Peleg (2000) — Locality & Distributed Graph Algorithms",
      "Das Sarma et al. (SICOMP 2012) & Rozhoň-Ghaffari (STOC 2020) — CONGEST & Network Decomposition",
      "Karloff-Suri-Vassilvitskii (SODA 2010), Andoni et al. (FOCS 2018) & Ghaffari-Kuhn-Uitto (FOCS 2019) — MPC"
    ],
    "practiceBeforeAdvancing": [
      "Simulate Cole-Vishkin 3-coloring, Linial O(Delta^2) coloring, and Luby O(log n) MIS in distributed_graph_algorithms.py.",
      "Run synchronous GHS MST in CONGEST and MPC graph exponentiation connectivity.",
      "Solve all 15 graded exercises in 03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/exercises/problems.md."
    ],
    "literatureIds": [
      "luby1986simple", "linial1992locality", "peleg2000distributed",
      "karloff2010model", "dassarma2012distributed", "ghaffari2016improved",
      "andoni2018parallel", "ghaffari2019conditional", "rozhon2020polylogarithmic"
    ],
    "resources": {
      "readme": "03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/README.md",
      "theory": "03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/README.md",
      "python": "03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/distributed_graph_algorithms.py",
      "slides": "slides/README.md",
      "problems": "03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/exercises/problems.md",
      "solutions": "03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/exercises/solutions.md"
    },
    "subBranches": [
      "03-distgraph-01-local-model-symmetry-breaking",
      "03-distgraph-02-congest-model-and-bandwidth-lower-bounds",
      "03-distgraph-03-massively-parallel-computation-mpc"
    ],
    "layer": 3,
    "layerTitle": "Layer 3: Distributed & Parallel Graph Algorithms",
    "rarity": "Level 3 · Multiverse Frontier Branch",
    "rarityScore": 4
  },
  {
    "id": "03-distgraph-01-local-model-symmetry-breaking",
    "code": "27.1",
    "title": "The LOCAL Model, Symmetry Breaking, Linial Lower Bound & Network Decomposition",
    "stage": "03-beyond-tda",
    "stageLabel": "Stage 03: Disciplinary Multiverse",
    "parentBranchId": "03-distgraph",
    "recommendedOrder": 132,
    "tracks": ["all", "graphs-flows", "systems-ir-compilers-net"],
    "x": 1990,
    "y": 1760,
    "topicCategory": "Distributed & Massively Parallel Graph Algorithms",
    "learningLevel": "Level 4",
    "levelNumeric": 4,
    "knowledgeClassification": "Central Algorithmic Discipline",
    "whyLearnFirst": "Establishes T-hop indistinguishability, Cole-Vishkin log* n bit compression, Linial's neighborhood-graph chromatic lower bound, Luby's MIS, and Rozhoň-Ghaffari deterministic polylogarithmic network decomposition.",
    "prerequisites": ["03-distgraph"],
    "unlocks": ["03-distgraph-02-congest-model-and-bandwidth-lower-bounds"],
    "nextRecommended": "03-distgraph-02-congest-model-and-bandwidth-lower-bounds",
    "parallelWith": [],
    "mathRequired": ["Indistinguishability of T-Round Neighborhoods", "Ramsey / Chromatic Bound on Neighborhood Graphs B_{T,n}"],
    "recommendedReadings": ["Cole & Vishkin (STOC 1986)", "Luby (SICOMP 1986)", "Linial (SICOMP 1992)", "Rozhoň & Ghaffari (STOC 2020)"],
    "practiceBeforeAdvancing": ["Prove the single-step bit-length reduction L -> 1 + ceil(log2 L) in Cole-Vishkin."],
    "literatureIds": ["luby1986simple", "linial1992locality", "ghaffari2016improved", "rozhon2020polylogarithmic"],
    "resources": {
      "readme": "03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/01-local-model-symmetry-breaking/README.md",
      "theory": "03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/01-local-model-symmetry-breaking/README.md"
    },
    "layer": 3,
    "layerTitle": "Layer 3: Distributed Graphs · Sub-Branch",
    "rarity": "Level 4 · Specialized Sub-Branch Investigation",
    "rarityScore": 4
  },
  {
    "id": "03-distgraph-02-congest-model-and-bandwidth-lower-bounds",
    "code": "27.2",
    "title": "The CONGEST Model, GHS Distributed MST, BFS/SSSP & Bandwidth Lower Bounds",
    "stage": "03-beyond-tda",
    "stageLabel": "Stage 03: Disciplinary Multiverse",
    "parentBranchId": "03-distgraph",
    "recommendedOrder": 133,
    "tracks": ["all", "graphs-flows", "systems-ir-compilers-net"],
    "x": 1990,
    "y": 1880,
    "topicCategory": "Distributed & Massively Parallel Graph Algorithms",
    "learningLevel": "Level 4",
    "levelNumeric": 4,
    "knowledgeClassification": "Central Algorithmic Discipline",
    "whyLearnFirst": "Separates diameter-D LOCAL problems from congested link-bandwidth problems via GHS fragment merging, Kutten-Peleg O(D + sqrt(n) log* n) MST, and Das Sarma et al. Omega~(sqrt(n) + D) verification lower bounds.",
    "prerequisites": ["03-distgraph-01-local-model-symmetry-breaking"],
    "unlocks": ["03-distgraph-03-massively-parallel-computation-mpc"],
    "nextRecommended": "03-distgraph-03-massively-parallel-computation-mpc",
    "parallelWith": [],
    "mathRequired": ["Borůvka / GHS Level Invariants", "Das Sarma Alice-Bob Bridge Graph Disjointness Simulation"],
    "recommendedReadings": ["Gallager, Humblet, Spira (ACM TOPLAS 1983)", "Peleg (SIAM 2000)", "Das Sarma et al. (SICOMP 2012)"],
    "practiceBeforeAdvancing": ["Verify the O(n log n) message complexity bound of synchronous/asynchronous GHS."],
    "literatureIds": ["peleg2000distributed", "dassarma2012distributed"],
    "resources": {
      "readme": "03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/02-congest-model-and-bandwidth-lower-bounds/README.md",
      "theory": "03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/02-congest-model-and-bandwidth-lower-bounds/README.md"
    },
    "layer": 3,
    "layerTitle": "Layer 3: Distributed Graphs · Sub-Branch",
    "rarity": "Level 4 · Specialized Sub-Branch Investigation",
    "rarityScore": 4
  },
  {
    "id": "03-distgraph-03-massively-parallel-computation-mpc",
    "code": "27.3",
    "title": "Massively Parallel Computation (MPC), Graph Exponentiation & Round Compression",
    "stage": "03-beyond-tda",
    "stageLabel": "Stage 03: Disciplinary Multiverse",
    "parentBranchId": "03-distgraph",
    "recommendedOrder": 134,
    "tracks": ["all", "graphs-flows", "systems-ir-compilers-net"],
    "x": 1990,
    "y": 2000,
    "topicCategory": "Distributed & Massively Parallel Graph Algorithms",
    "learningLevel": "Level 4",
    "levelNumeric": 4,
    "knowledgeClassification": "Central Algorithmic Discipline",
    "whyLearnFirst": "Analyzes sublinear-memory MPC clusters (O(n^eps) words per machine), Karloff filtering, Andoni et al. O(log D) connectivity via graph exponentiation, O(log log n) symmetry-breaking compression, and conditional 1-vs-2-cycle hardness.",
    "prerequisites": ["03-distgraph-02-congest-model-and-bandwidth-lower-bounds"],
    "unlocks": ["04-flows-sssp", "04-ds-online"],
    "nextRecommended": "04-flows-sssp",
    "parallelWith": [],
    "mathRequired": ["Sublinear vs. Linear MPC Memory Regimes", "Degree-Budgeted Graph Exponentiation & Conditional Hardness"],
    "recommendedReadings": ["Karloff, Suri, Vassilvitskii (SODA 2010)", "Andoni et al. (FOCS 2018)", "Ghaffari, Kuhn, Uitto (FOCS 2019)"],
    "practiceBeforeAdvancing": ["Verify the doubling invariant of MPC graph exponentiation under bounded total cluster memory."],
    "literatureIds": ["karloff2010model", "andoni2018parallel", "ghaffari2019conditional"],
    "resources": {
      "readme": "03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/03-massively-parallel-computation-mpc/README.md",
      "theory": "03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/03-massively-parallel-computation-mpc/README.md"
    },
    "layer": 3,
    "layerTitle": "Layer 3: Distributed Graphs · Sub-Branch",
    "rarity": "Level 4 · Specialized Sub-Branch Investigation",
    "rarityScore": 4
  }
]
```

### 5.3 Global Schema Additions (`topicCategory`, `learningLevel`, `parallelTracks`, `branchCheckpoints`)

1. **`topicCategory` & `learningLevel` / `levelNumeric` Standardization across Existing Nodes (M3)**:
   - Currently `null` on all `145` baseline nodes. In Milestone M3, populate consistently across every node without altering `knowledgeClassification` (`Central Algorithmic Discipline`, `Algorithmic Intensive Neighbor`, `Mathematical Foundation`, `Application Domain`):
     - Stage `00` (`5` nodes): `learningLevel: "Level 0"`, `levelNumeric: 0`, `topicCategory: "Axiomatic & Discrete Foundations"`.
     - Stage `01` (`9` nodes): `learningLevel: "Level 1"`, `levelNumeric: 1`, `topicCategory: "Core Algorithmic Paradigms"`.
     - Stage `02` (`11` nodes): `learningLevel: "Level 2"`, `levelNumeric: 2`, `topicCategory: "Advanced TDA Trunk"`.
     - Stage `03` Hubs (`27` nodes) & Monographs (`9` nodes): `learningLevel: "Level 3"`, `levelNumeric: 3`, `topicCategory`: node branch theme (e.g., `"Algebraic Complexity & Tensor Rank"`, `"Distributed & Massively Parallel Graph Algorithms"`).
     - Stage `03` Sub-Branches (`82` nodes): `learningLevel: "Level 4"`, `levelNumeric: 4`, matching parent branch `topicCategory`.
     - Stage `04` (`10` nodes): `learningLevel: "Level 5"`, `levelNumeric: 5` (with `"Open Problems"` linking Level `6` Frontier Dossiers cleanly), `topicCategory: "Doctoral Research Frontier"`.
2. **`masterJourney.parallelTracks` Updates (M3)**:
   - Append `"03-algcomp"` to `complexity-lowerbounds.stage03Branches` AND `scientific-strings-computing.stage03Branches`.
   - Append `"03-distgraph"` to `graphs-flows.stage03Branches` AND `systems-ir-compilers-net.stage03Branches`.
3. **`masterJourney.branchCheckpoints` Additions (M3 — raising `29 → 31`)**:
   - Insert immediately before `chk-03-other-fields`:

```json
[
  {
    "id": "chk-03-algcomp",
    "nodeId": "03-algcomp",
    "title": "Branch 03.26 Checkpoint: Algebraic Complexity & Tensor Rank",
    "requiredNodes": [
      "03-algcomp",
      "03-algcomp-01-arithmetic-circuits-vp-and-vnp",
      "03-algcomp-02-tensor-rank-border-rank-and-omega",
      "03-algcomp-03-pit-algebraic-lower-bounds-and-gct"
    ],
    "topicChecklist": [
      "Verify Strassen's 7-product 2x2 bilinear factorization and Bini border-rank approximation in algebraic_complexity.py.",
      "Compare Berkowitz division-free determinant vs. Ryser permanent complexity and run Schwartz-Zippel PIT.",
      "Solve exercises in 03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/exercises/problems.md."
    ],
    "acceptanceCriteria": [
      "Complete hub treatise and all 3 sub-branches of Algebraic Complexity & Tensor Rank.",
      "Verify all unit assertions in 03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/algebraic_complexity.py."
    ],
    "unlocksFrontierNodes": ["04-barriers", "04-quantum", "04-open-problems"]
  },
  {
    "id": "chk-03-distgraph",
    "nodeId": "03-distgraph",
    "title": "Branch 03.27 Checkpoint: Distributed & Massively Parallel Graph Algorithms",
    "requiredNodes": [
      "03-distgraph",
      "03-distgraph-01-local-model-symmetry-breaking",
      "03-distgraph-02-congest-model-and-bandwidth-lower-bounds",
      "03-distgraph-03-massively-parallel-computation-mpc"
    ],
    "topicChecklist": [
      "Verify Cole-Vishkin ring 3-coloring, Linial O(Delta^2) coloring, and Luby MIS in distributed_graph_algorithms.py.",
      "Validate synchronous GHS MST message bounds and MPC graph exponentiation connectivity.",
      "Solve exercises in 03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/exercises/problems.md."
    ],
    "acceptanceCriteria": [
      "Complete hub treatise and all 3 sub-branches of Distributed & Massively Parallel Graph Algorithms.",
      "Verify all unit assertions in 03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/distributed_graph_algorithms.py."
    ],
    "unlocksFrontierNodes": ["04-flows-sssp", "04-ds-online", "04-open-problems"]
  }
]
```

### 5.4 Typed DAG Relationships (`relationships`) for M3 Insertion

| Source | Target | Type | Rationale Summary |
| :--- | :--- | :--- | :--- |
| `00-math` / `01-dyc` / `01-np` / `01-rand` / `02-fine-grained` | `03-algcomp` | `PREREQUISITE_OF` | Synchronizes `03-algcomp.prerequisites` (5 exact edges) |
| `03-algcomp` | `03-algcomp-01..03` | `PREREQUISITE_OF` | Linear branch hub-to-sub-branch entry & chaining (`01 → 02 → 03`) |
| `03-algcomp-01..03` | `03-algcomp` | `SPECIALIZES_IN` | 3 bidirectional sub-branch specialization links (`spec_pairs` 1:1 sync) |
| `03-algcomp` | `04-barriers` / `04-quantum` / `04-open-problems` | `PREREQUISITE_OF` | Feeds GCT/low-depth barriers, permanent `#P` separations, and $\omega$ frontier |
| `01-dyc` | `03-algcomp` | `HISTORICALLY_DERIVED_FROM` | Strassen (1969) extended divide-and-conquer matrix recursion into general bilinear tensor rank |
| `03-algebra` | `03-algcomp` | `SHARES_MATHEMATICS_WITH` | Both rely on multivariate polynomials over fields, finite-field Schwartz–Zippel evaluations, and FFT/NTT convolutions |
| `03-algcomp` | `03-rnla` | `INTERACTS_WITH` | Fast matrix multiplication $\omega$ accelerates block sketching and SVD preconditioning (cf. `03.15`) |
| `00-graphs` / `01-greedy` / `01-approx` / `01-rand` / `02-dynamic-graphs` | `03-distgraph` | `PREREQUISITE_OF` | Synchronizes `03-distgraph.prerequisites` (5 exact edges) |
| `03-distgraph` | `03-distgraph-01..03` | `PREREQUISITE_OF` | Linear branch hub-to-sub-branch entry & chaining (`01 → 02 → 03`) |
| `03-distgraph-01..03` | `03-distgraph` | `SPECIALIZES_IN` | 3 bidirectional sub-branch specialization links (`spec_pairs` 1:1 sync) |
| `03-distgraph` | `04-flows-sssp` / `04-ds-online` / `04-open-problems` | `PREREQUISITE_OF` | Feeds distributed minor-aggregation / shortcutting, parallel derandomization, and open `MPC` cycle conjecture |
| `03-parallel` | `03-distgraph` | `SHARES_MATHEMATICS_WITH` | PRAM/Work-Span pointer jumping and PRAM-to-MPC simulation transfer directly to `MPC` graph exponentiation |
| `03-distrib` | `03-distgraph` | `INTERACTS_WITH` | Fault-tolerant distributed consensus contrasts with synchronous graph-topology `LOCAL`/`CONGEST` symmetry breaking |
| `03-distgraph` | `03-networks` | `APPLIES_TO` | Distributed MST, congestion-aware routing trees, and local coloring inform real network control-plane protocols |
| `03-distgraph-01-local-model-symmetry-breaking` | `03-distgraph-02-congest-model-and-bandwidth-lower-bounds` | `UNLOCKS` | Unlocks congested link-bandwidth reasoning after establishing locality radius barriers |
| `01-np` | `03-algcomp` | `GENERALIZES` *(direction: `03-algcomp` → `01-np` / algebraic analog)* | Note: use `03-algcomp` → `03-algebra` (`INTERACTS_WITH`) or `01-rand` → `03-algcomp` (`UNLOCKS`) matching existing relationship polarity rules |

*(Note on `GENERALIZES`: in baseline `study-path.json`, `02-sdp-sos --GENERALIZES--> 01-lp` expresses that the source generalizes the target; similarly `03-distgraph-02-congest-model-and-bandwidth-lower-bounds --GENERALIZES--> 03-distgraph-01-local-model-symmetry-breaking` would not apply because `CONGEST` restricts `LOCAL`, whereas `03-distgraph-01 --GENERALIZES--> 03-distgraph-02` in channel capacity holds cleanly: `LOCAL` is unbounded-bandwidth `CONGEST`!)*

---

## 6. Post-M2 Verification Evidence

All Stage 03 Branches `01`–`27`, Stage 00–04 indices, relative links, and newly authored Branch `26` and `27` Python exercise suites are validated via:
- `python3 -B scripts/validate_structure.py`
- `python3 -B scripts/verify_all_exercises.py --stage 03 --filter 26-` (`15/15` blocks passing)
- `python3 -B scripts/verify_all_exercises.py --stage 03 --filter 27-` (`15/15` blocks passing)

Exact run logs and remaining M3 handoff items (`data/study-path.json`, `data/references.json`, and Wave 2 HTML decks `26-*.html` / `27-*.html`) are recorded cleanly in the Milestone M2 completion report.
