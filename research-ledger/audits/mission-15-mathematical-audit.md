# Mission 15 — Adversarial Mathematical & Implementation Audit Report

- **Date**: 2026-11-20
- **Auditor**: Mathematical Auditor (Mission 15)
- **Repository Root**: `/home/lucio_romero_m/Documents/materias_fiuba/3_año3_Cuatri1/tda_premium/Teoria-Algoritmica`
- **Audit Scope**: Branches `20`–`24` (theory, proofs, complexity bounds, Python implementations, exercise suites), Intra-Branch M1 expansions (`01`, `07`, `10`), and Stage 04 Level 5/6 pathways & dossiers (`11`–`18`).

---

## 1. Executive Summary & Overall Verdict

An adversarial mathematical, bibliographic, and computational audit across Branches `20`–`24`, M1 expansions (`01`, `07`, `10`), and Stage 04 Level 5/6 (`11`–`18`) uncovered and remediated multiple quantifier overclaims, numerical discrepancies, algorithmic verification bugs, broken internal links, and draft scratch annotations. Following remediation:

- **Universal Exercise Validator (`scripts/verify_all_exercises.py`)**: **50/50 modules passed**, **486/486 code blocks executed**, **0 failures**, **0 placeholder warnings** (including **15/15** in Branch 22, **15/15** in Branch 24, and **7/7** each in `01`, `07`, `10`).
- **Companion Python Modules**: All 8 modules (`01`, `07`, `10`, `20`, `21`, `22`, `23`, `24`) executed cleanly via `python3 -B` with exit status `0`.
- **Structural Link Validator (`scripts/validate_structure.py`)**: **0 errors** across Branches `20`–`24`, `01`, `07`, `10`, `level-6-frontier-dossiers.md`, and Level 5 Assignments `11`–`18`. (20 pre-existing broken links remain strictly outside Mission 15's write scope; see Section 6.)

---

## 2. Branch 22 Mathematical Audit & Complete Exercise Suite

### 2.1 Theoretical & Historical Remediations
Audited `03-beyond-tda/branches/22-computer-networks-and-routing-algebras/README.md` and Sub-Branches `22.1`, `22.2`, `22.3`:

1. **Sobrinho Routing Algebras (`22-.../README.md`, `01-.../README.md`)**:
   - *Defect*: Conflated universal path-vector convergence (**strict monotonicity**, Sobrinho *SIGCOMM* 2003) with hop-by-hop global optimality (**left-isotonicity + monotonicity**, Sobrinho *IEEE/ACM ToN* 2002), claimed unqualified `iff` without quantifying over **all** topologies $G$, and misclassified `Shortest-Widest` monotonicity as `Weak` instead of `Strict` (`01-.../README.md:76`).
   - *Fix*: Separated convergence across arbitrary topologies ($\iff$ strict monotonicity) from hop-by-hop optimality ($\implies$ / universal $\iff$ with left-isotonicity + monotonicity), fixed fixed-topology caveats, and updated `Shortest-Widest` (with $h_e \ge 1$) to `Strict` monotone (`sw.check_monotonicity(..., strict=True) == (True, None)`).
2. **Griffin–Shepherd–Wilfong Dispute-Wheel Scope (`22-.../README.md`, `01-.../README.md`)**:
   - *Defect*: Stage H complexity table (`line 216`) and Theorem 2 wording overstated Dispute-Wheel absence as necessary & sufficient (`iff`) for SPVP convergence.
   - *Fix*: Clarified that absence of a Dispute Wheel is **sufficient, not necessary**, for unique stability and asynchronous SPVP convergence (its contrapositive makes a Dispute Wheel necessary for non-uniqueness or oscillation, while instances containing masked Dispute Wheels can still admit unique stable assignments).
3. **Valiant Load Balancing & Verification Tool Attribution (`22-.../README.md`, `03-.../README.md`)**:
   - *Defect*: Credited the factor-of-$2$ hose-model bound exclusively to Valiant (1982) and blurred Batfish, Minesweeper, and Bagpipe under a single "Sobrinho algebra" umbrella.
   - *Fix*: Credited Valiant & Brebner (*STOC* 1981) and Valiant (*SIAM J. Comput.* 1982) alongside Chang, Lee, & Jou (*Comput. Commun.* 2002) and Keslassy et al. (2005) for two-stage load-balanced switch / hose-model $2\times$ bounds; separated **Batfish** (Fogel et al., NSDI 2015: configuration parsing & data-plane simulation) and **Minesweeper** (Beckett et al., SIGCOMM 2017: SMT encoding of BGP selection rules) from **Bagpipe** (Weitz et al., OOPSLA 2016) and **Daggitt & Griffin** (direct algebraic convergence formalization).

### 2.2 Newly Authored Branch 22 Exercise Suite
Created [`problems.md`](../../03-beyond-tda/branches/22-computer-networks-and-routing-algebras/exercises/problems.md), [`hints.md`](../../03-beyond-tda/branches/22-computer-networks-and-routing-algebras/exercises/hints.md), and [`solutions.md`](../../03-beyond-tda/branches/22-computer-networks-and-routing-algebras/exercises/solutions.md) spanning Levels `0`–`6` (1/2/3/3/3/2/1 tier split, 15 problems total), matching Sub-Branch topic indices (`22.1`: 1–5, 13; `22.2`: 6–9, 15; `22.3`: 10–12, 14) with 15 runnable pure-stdlib verification blocks exercising `networks_and_routing.py`.

---

## 3. Defect Fixes Across Branches 20, 21, 23, and 24

1. **Branch 24 Cleanup, Theory & Exercise Fixes**:
   - Removed all 15 temporary debug files `03-beyond-tda/branches/24-parallel-and-cache-oblivious-algorithms/exercises/_blk*.py`.
   - **Block 10**: Corrected cache-oblivious matrix transpose accounting ($n=48, M=128, B=8$ yields `1108` misses = `576` cold + `532` unaligned boundary reloads vs `2592` naive; verified aligned asymptotic ratio $4.50\times$ at $n \in \{64, 128\}$ with $2n^2/B$ misses). Updated Hint 10 tall-cache threshold to $s \le \min(B, M/(4B))$ (`4s` subblocks) and resolved a contradictory table cell in `24-.../03-.../README.md:67`.
   - **Block 12**: Replaced accidental 2-hop independent-set loop (`if v not in blocked and cur_pred[v] not in blocked and cur_succ[v] not in blocked:`) with true 1-hop greedy MIS (`if v not in blocked:`) over **4 contraction rounds** matching $(2/3)^4 = 16/81 < 1/4$ (deterministic bound $\le 14 \le 16 = n/4$ for all 64-node paths; measured `38 -> 20 -> 13 -> 8`).
   - **Block 13**: Increased benchmark array from `N=180` ($71\%$ cache-resident in $M=128$) to `N=512 = 4M`, demonstrating Funnelsort (`~814` misses) vs Insertion sort (`~6850` misses, $>8\times$ reduction).
   - Fixed 4 broken links in `24-.../README.md` (`elementary-algorithms/README.md`, `modern-data-structures-and-online-optimization.md`) and `24-.../exercises/problems.md` (`../../../../04-research-frontier/...`).
2. **Branch 23 Fixes**:
   - Eliminated `](` false-link regex matches inside math (`\big](D + L)` $\to$ `\big] \, (D + L)`) in `23-.../README.md:229`, `hints.md:82`, and `solutions.md:517`.
   - Fixed `../../../04-...` $\to$ `../../../../04-...` in `23-.../exercises/problems.md:197` and removed scratch comments in `scicomp_and_pde_solvers.py:1260-1343`.
3. **Branch 20 Fixes**:
   - Fixed circular Lengauer–Tarjan postcondition typo in `20-.../README.md:159` to reference bucket-min proxy vertex $u$ (`\operatorname{sdom}(u) = \operatorname{sdom}(w)`).
   - Tightened Feautrier schedule depth claim (`20-.../03-.../README.md:53`) to account for inter-statement SCC ordering dimensions alongside loop depth, and cleaned scratch note at `line 92`.
4. **Branch 21 Fixes**:
   - Corrected numerical E2LSH values (`0.1937` $\to$ `0.19542`, $\rho = 0.0640 \to 0.0644$) in `21-.../02-.../README.md:63`, matching `ir_and_vector_search.e2lsh_collision_prob`.
   - Replaced scratch Law-of-Cosines notes in `21-.../03-.../README.md:41` and `21-.../01-.../README.md:55` with exact derivations, updated slow-build complexity (`\Theta(n^2)` $\to$ `\Omega(n^2)\text{--}O(n^3)`) in `21-.../README.md:290`, and cleaned line 181.

---

## 4. Intra-Branch M1 Expansions (`01`, `07`, `10`)

- **Branch 01 (`01-economics-and-market-design`)**:
  - Added Participatory Budgeting **Method of Equal Shares (MES)** & **EJR-1** theory (`02-.../README.md`) citing Peters & Skowron (`[peters2020proportionality]`) and Peters, Pierczyński, & Skowron (`[peters2021proportional]`, NeurIPS 2021).
  - Implemented `ParticipatoryBudgetingMES` using exact `fractions.Fraction` arithmetic and exhaustive EJR-1 certification in `market_design.py`.
  - Cleaned draft `"Wait:"` notes in `02-.../README.md:44` and `03-.../README.md:41`.
- **Branch 07 (`07-algebra-number-theory-and-cryptography`)**:
  - Added Buchberger's S-polynomial Gröbner basis criterion (`[buchberger2006algorithm]`, Faugère 1999 $F_4$ DOI `10.1016/S0022-4049(99)00005-5`) and Cantor–Zassenhaus EDF (`[cantor1981new]`) in `07.1`, plus FIPS 203 ML-KEM parameters and 7-layer incomplete NTT algebra ($\mathbb{Z}_{3329}[X]/(X^{256}+1)$, $\zeta = 17$, `q-1 = 13*256`) in `07.2` (`[nist2024fips203]`).
  - Implemented and tested `buchberger_groebner_basis`, `cantor_zassenhaus_edf`, `MLKEMParams`, and `MLKEMIncompleteNTT` (verified against negacyclic schoolbook product) inside `07-.../algebra_and_cryptography.py`.
- **Branch 10 (`10-proof-complexity-and-verifiable-computation`)**:
  - Added **PLONKish** selector gates and permutation grand-product $Z(X)$ wiring constraints (`[gabizon2019plonk]`) in `10.3/README.md` and `PlonkishCircuit` / `PlonkishGate` in `proof_complexity_and_ip.py` (testing honest witness $Z[n] = 1$ and copy-forging detection).

---

## 5. Level 5 & Level 6 Frontier Audits (`11`–`18`)

- **Level 5 (`04-research-frontier/phd-pathways/level-5-doctoral-thesis-assignments.md`)**:
  - Fixed `[tarjan1983data]` DOI display text (`10.1145/3828.3835` $\to$ `10.1137/1.9781611970265`, line 883).
  - Fixed Assignment 14 Participatory Budgeting cohesion definition (`$\ell$-cohesive` $\to$ `$(\alpha, T)$-cohesive`, line 1132).
- **Level 6 (`04-research-frontier/open-problems/level-6-frontier-dossiers.md`)**:
  - Fixed Dossier 18 summary table delimiter spacing (`line 57`), clarified `Micro-Conjecture 12.1` (`(1-\varepsilon, \delta)` UGC vs `(1/2-\varepsilon, \delta)` 2-to-2 vs perfect-completeness $(1, \delta)$ 2-to-2, `line 908`), aligned Dossier 18 Indyk–Xu query bound with Branch 21 Theorem 6 (`O(\log_\alpha \Delta)` hops / `O(\alpha^d \log_\alpha \Delta)` degree bound for $(\frac{\alpha+1}{\alpha-1})$-ANN, `line 1339`), and fixed publication venues (`Yang et al., MLSys 2021; Goharshady et al., OOPSLA 2024`, `line 1346`).

---

## 6. Out-of-Scope Pre-Existing Observations (Logged Only)

The following pre-existing repository issues lie strictly outside Mission 15's authorized write scope and were **not** modified:
1. `data/references.json` stores DOI `10.1145/1374376.1374418` for `racke2008optimal`; the true ACM STOC 2008 DOI for Harald Räcke's *Optimal Hierarchical Decompositions for Congestion Minimization in Networks* is `10.1145/1374376.1374415` (kept intact in Branch 22).
2. `scripts/validate_structure.py` flags 20 pre-existing broken links outside Mission 15's scope: 1 in `slides/README.md`, 5 in `04-research-frontier/phd-pathways/README.md`, and 14 in Assignments `1`–`10` of `level-5-doctoral-thesis-assignments.md` referencing legacy `03-beyond-tda/information-theory/`, `computability-theory/`, and un-nested branch `.py` paths.

---

## 7. Verification Evidence

- **`python3 -B scripts/verify_all_exercises.py`**: `50/50` modules `[PASS]`, `486/486` blocks passed, `0` failed, `0` placeholder warnings.
- **`python3 -B scripts/validate_structure.py`**: `0` errors in Branches `20`–`24`, `01`, `07`, `10`, `level-6-frontier-dossiers.md`, and Assignments `11`–`18` (`20` out-of-scope errors noted in Section 6).
- **Direct Python Execution (`python3 -B`)**:
  - `01-economics-and-market-design/market_design.py` $\to$ exit `0` (Fisher, Cobb-Douglas, EF1, Dubins-Spanier, MES EJR-1 passed).
  - `07-algebra-number-theory-and-cryptography/algebra_and_cryptography.py` $\to$ exit `0` (Gram-Schmidt, LLL, Babai CVP, AKS, LWE, Buchberger, Cantor-Zassenhaus, FIPS 203 ML-KEM NTT passed).
  - `10-proof-complexity-and-verifiable-computation/proof_complexity_and_ip.py` $\to$ exit `0` (Sumcheck, Resolution PHP/Tseitin, GMR GNI HVZK, PLONKish gates + grand product passed).
  - `20-compilers-and-polyhedral-optimization/compilers_and_polyhedral.py` $\to$ exit `0`.
  - `21-information-retrieval-and-vector-search/ir_and_vector_search.py` $\to$ exit `0`.
  - `22-computer-networks-and-routing-algebras/networks_and_routing.py` $\to$ exit `0`.
  - `23-scientific-computing-and-pde-solvers/scicomp_and_pde_solvers.py` $\to$ exit `0`.
  - `24-parallel-and-cache-oblivious-algorithms/parallel_and_cache_oblivious.py` $\to$ exit `0`.
