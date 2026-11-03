# Open Problems & Landmark Frontiers in Theoretical Computer Science (`open-problems/README.md`)

**Stage**: `04 — Research Frontier & PhD Preparation`  
**Scope**: Catalogue of Fundamental Open Conjectures, Structural Barriers, and Recently Resolved Breakthroughs  
**Synchronized With**: [`04-research-frontier/research-papers/`](../research-papers/), [`04-research-frontier/research-areas/`](../research-areas/), and [`docs/bibliography.md`](../../docs/bibliography.md)  
**Verification Cutoff Date**: November 3, 2026

---

## 1. Navigating the Open Problem Landscape

A critical milestone in transitioning from a graduate student to an independent researcher is distinguishing between **fruitful open problems** (where partial progress reveals deep mathematical structure), **notorious barrier problems** (where classical proof techniques are mathematically proven to fail), and **recently resolved milestones** (where barriers were recently dismantled between 2020 and 2026).

```mermaid
flowchart TD
    subgraph OpenLandscape["TCS Open Problem Landscape"]
        U["Unconditional Complexity Conjectures\n(P vs NP, VP vs VNP, NEXP ⊄ P/poly)"]
        O["Optimization & Structural Conjectures\n(UGC, Strongly Poly LP, ω = 2?, PIT ∈ P)"]
        D["Data Structures & Algorithmic Conjectures\n(Dynamic Optimality, O(m) SSSP, EFX Existence)"]
    end

    subgraph Barriers["Known Impossibility Barriers"]
        B1["Relativization Barrier (BGS 1975)"]
        B2["Natural Proofs Barrier (RR 1997)"]
        B3["Algebrization Barrier (AW 2009)"]
        B4["Laser Method / Tensor Rank Barriers"]
    end

    subgraph Resolved["2020–2026 Breakthrough Resolutions"]
        R1["Almost-Linear Min-Cost Flow (Chen et al. 2022)"]
        R2["Good Quantum LDPC Codes (Panteleev-Kalachev 2022)"]
        R3["Locally Testable Codes cLTCs (Dinur et al. 2022)"]
        R4["Sublinear Space TreeEval (Cook-Mertz 2024)"]
        R5["Time Simulation in Root Space (Williams 2025)"]
        R6["Breaking Dijkstra Sorting Barrier (Duan et al. 2025)"]
        R7["Real-Weight Negative SSSP (Fineman 2024)"]
        R8["Elastic Non-Reordering Hashing (Bender et al. 2024)"]
        R9["Deterministic Min-Cut (Henzinger et al. 2024)"]
    end

    OpenLandscape --- Barriers
    OpenLandscape -.->|Bypassed via New Machinery| Resolved
```

---

## 2. Unconditional Complexity Conjectures

### 2.1 P vs. NP
- **Statement**: Is $\text{P} = \text{NP}$ or $\text{P} \ne \text{NP}$? Does the verification of a solution in polynomial time imply the ability to find a solution in polynomial time?
- **Origin**: Formalized independently by Stephen Cook (STOC 1971) and Leonid Levin (1973); named one of the seven Millennium Prize Problems by the Clay Mathematics Institute (2000).
- **Current Status**: Open. Universally conjectured that $\text{P} \ne \text{NP}$.
- **Active Structural Barriers**:
  1. *Relativization Barrier* (Baker, Gill, Solovay 1975): There exist oracles $A, B$ such that $\text{P}^A = \text{NP}^A$ and $\text{P}^B \ne \text{NP}^B$. Any proof must be non-relativizing.
  2. *Natural Proofs Barrier* (Razborov & Rudich 1997): If secure pseudorandom function generators exist (standard in cryptography), then any circuit lower bound proof possessing "constructivity" and "largeness" cannot prove super-polynomial lower bounds against general circuit classes like $\text{P/poly}$.
  3. *Algebrization Barrier* (Aaronson & Wigderson 2009): Extends relativization to low-degree algebraic polynomial extensions of oracles, showing that techniques like IP = PSPACE or PCP sum-checks cannot resolve $\text{P vs. NP}$.
- **Promising Modern Horizons**: Ryan Williams' Algorithmic Method (using non-trivial circuit satisfiability algorithms to prove circuit lower bounds); meta-complexity connections to Minimum Circuit Size Problem (MCSP).

### 2.2 VP vs. VNP (Valiant's Algebraic P vs. NP)
- **Statement**: Is the permanent polynomial family strictly harder to compute than the determinant polynomial family over fields of characteristic $\ne 2$? That is, does $\text{VP} = \text{VNP}$?
- **Origin**: Leslie Valiant (STOC 1979).
- **Current Status**: Open. Conjectured that $\text{VP} \ne \text{VNP}$, meaning the permanent requires algebraic circuits of size $n^{\omega(1)}$.
- **Active Structural Barriers**:
  - Mulmuley and Sohoni (2001, 2008) launched **Geometric Complexity Theory (GCT)** to find representation-theoretic "occurrence obstructions" in the coordinate rings of orbit closures $\overline{\text{GL}_{n^2} \cdot \text{det}_m}$ vs $\overline{\text{GL}_{n^2} \cdot \text{perm}_n}$.
  - *Bürgisser-Ikenmeyer-Panova Barrier* (JAMS 2019): Proved that **no occurrence obstructions exist** for VP vs VNP; any separation in GCT must rely on "multiplicity obstructions" (analyzing exact Kronecker and plethysm coefficients), which is computationally and algebraically formidable.
- **Why It Matters**: Provides a purely algebraic path to lower bounds free from boolean combinatorial subtleties, directly governing efficient matrix evaluation and algebraic counting.

### 2.3 Non-Uniform Circuit Lower Bounds ($\text{NP} \not\subset \text{P/poly}$ and $\text{NEXP} \not\subset \text{P/poly}$)
- **Statement**: Can $\text{NP}$ (or $\text{NEXP}$) be computed by families of polynomial-size boolean circuits?
- **Origin**: Karp-Lipton Theorem (1980) showed that if $\text{NP} \subset \text{P/poly}$, then the polynomial hierarchy collapses to its second level ($\text{PH} = \Sigma_2^{\text{P}}$).
- **Current Status**:
  - Unconditionally proved: $\text{NEXP} \not\subset \text{ACC}^0$ (Ryan Williams 2011/2014).
  - Unconditionally proved: $\text{EXP}^{\text{NP}} \not\subset \text{P/poly}$ (Buhrman, Fortnow & Thierauf 1998).
  - Major Open Frontier: Proving $\text{NEXP} \not\subset \text{P/poly}$ or $\text{NP} \not\subset \text{P/poly}$.
- **Why It's Hard**: Any technique proving super-polynomial lower bounds against circuits with threshold or majority gates hits the Razborov-Rudich Natural Proofs barrier.

---

## 3. Optimization & Structural Conjectures

### 3.1 The Unique Games Conjecture (UGC) & The 2-to-2 Games Breakthrough
- **Statement**: For every $\epsilon, \delta > 0$, there exists an alphabet size $k = k(\epsilon, \delta)$ such that it is $\text{NP}$-hard to distinguish whether a 2-prover 1-round game where all constraint relations are permutations (bijections) has value $\ge 1 - \epsilon$ or value $\le \delta$.
- **Origin**: Subhash Khot (STOC 2002).
- **The Landmark 2-to-2 Games Breakthrough (Khot, Minzer & Safra, FOCS 2018 Best Paper; Dinur et al. 2018)**:
  - For 16 years, whether any non-trivial multi-prover game with small multi-valued constraints was NP-hard remained open.
  - In a celebrated breakthrough, **Subhash Khot, Dor Minzer, and Muli Safra (2018)** proved the **2-to-2 Games Conjecture with Imperfect Completeness**: it is $\text{NP}$-hard to distinguish whether a 2-to-2 constraint game has value $\ge \frac{1}{2}$ or value $\le \epsilon$.
  - The proof developed **Grassmann Graph Hypercontractivity**: analyzing global-to-local expansion on Grassmann manifolds (subspaces of $\mathbb{F}_2^n$), establishing an invariance principle over high-dimensional linear algebraic topologies.
  - **Direct Consequence**: Unconditionally proved that Minimum Vertex Cover is $\text{NP}$-hard to approximate within factor $\sqrt{2} \approx 1.414$ (beating the $1.3606$ Dinur-Safra bound without assuming UGC).
- **Current Status of Full UGC**: Open. The 2-to-2 theorem proved the "half-completeness" step; closing the gap from $1/2$ to $1 - \epsilon$ for 1-to-1 permutations remains the foremost frontier in hardness of approximation.
- **Why It Matters**: UGC is the central linchpin of optimal inapproximability:
  - Implies Goemans-Williamson's $0.87856$ SDP rounding is optimal for Max-Cut.
  - Implies $2 - \epsilon$ is the optimal approximation factor for Vertex Cover.
  - Raghavendra (STOC 2008) proved that under UGC, for *every* Constraint Satisfaction Problem (CSP), the simple SDP relaxation achieves the mathematically optimal approximation ratio in polynomial time!
- **Active Attack Vectors**: Sum-of-Squares (SoS) degree-$d$ hierarchies; hypercontractivity and local-to-global expansion on the Grassmann graph.

### 3.2 Matrix Multiplication Exponent: Is $\omega = 2$?
- **Statement**: Does the exponent of matrix multiplication $\omega$ equal $2$? That is, can two $n \times n$ matrices be multiplied in $O(n^{2+\epsilon})$ arithmetic operations for every $\epsilon > 0$?
- **Origin**: Volker Strassen (1969) proved $\omega \le \log_2 7 \approx 2.807$.
- **Chronological Descent of the World Record (1969–2026)**:
  1. **Strassen (1969)**: $\omega < 2.807355$ ($2 \times 2$ tensor rank 7).
  2. **Bini, Capovani, Lotti & Romani (1979)**: $\omega < 2.7799$ (border rank).
  3. **Schönhage (1981)**: $\omega < 2.548$ (asymptotic sum inequality).
  4. **Coppersmith & Winograd (1990)**: $\omega < 2.3755$ (laser method on the CW tensor).
  5. **Stothers (2010)**: $\omega < 2.37369$ (4th power of CW tensor).
  6. **Virginia Vassilevska Williams (STOC 2012)**: $\omega < 2.372864$ (8th power of CW tensor).
  7. **François Le Gall (ISSAC 2014)**: $\omega < 2.3728639$ (convex optimization on CW tensor powers).
  8. **Josh Alman & Virginia Vassilevska Williams (SODA 2021)**: $\omega < 2.3728596$ (analyzing negative diagonals).
  9. **Ran Duan, Hongxun Wu & Renfei Zhou (FOCS 2022 / arXiv 2022)**: $\omega < 2.37188$ via asymmetric hashing and combination loss reduction!
  10. **Virginia Vassilevska Williams, Yinzhan Xu, Zixuan Xu & Renfei Zhou (SODA 2024 / arXiv 2023)**: $\omega < 2.37156$ by combining higher-power laser method with new dual padding constructions.
  11. **Josh Alman, Ran Duan, Virginia Vassilevska Williams, Yinzhan Xu, Zixuan Xu & Renfei Zhou (SODA 2025 / arXiv 2024)**: Current world record:
      $$\omega < 2.37155.$$
- **Active Structural Barriers**:
  - *Laser Method Barrier* (Ambainis, Filmus & Le Gall, STOC 2014): The classical Coppersmith-Winograd laser method applied to the standard CW tensor *cannot* prove $\omega < 2.3078$.
  - *Powers of CW Tensor Barrier* (Alman & Vassilevska Williams, FOCS 2018): Any application of the laser method to *any* tensor power of the Coppersmith-Winograd tensor cannot prove $\omega \le 2.168$.
  - *Group-Theoretic / Coppersmith-Winograd Barriers* (Blasiak et al. 2017; Michael Cohen & Richard Peng, STOC 2024): Any approach using abelian group algebras or symmetric tensor powerings hits structural representation-theoretic limits above $2.11$. Reaching $\omega = 2$ requires a completely novel tensor family outside the Coppersmith-Winograd lineage.
- **Why It Matters**: $\omega$ governs the asymptotic complexity of determinant computation, matrix inversion, LUP decomposition, context-free grammar parsing, and algebraic dynamic subgraph connectivity.

### 3.3 Strongly Polynomial Linear Programming (Smale's 9th Problem)
- **Statement**: Does there exist a strongly polynomial algorithm for Linear Programming? That is, an algorithm that solves $\min \{c^\top x : Ax = b, x \ge 0\}$ in a number of arithmetic operations bounded by $\text{poly}(m, n)$, completely independent of the bit-length of the coefficients of $A, b, c$?
- **Origin**: Steve Smale (1998, list of 18 greatest mathematical problems for the 21st century).
- **Current Status**: Open.
  - Éva Tardos (1985) proved strongly polynomial solvability when the constraint matrix $A$ has integer entries bounded by $\Delta$ (e.g., network flow matrices where entries are $\{-1, 0, 1\}$).
  - Interior Point Methods (IPMs) and the Ellipsoid method are *weakly polynomial*: their arithmetic operation count depends on $L = \sum \log(|a_{ij}| + |b_i| + |c_j|)$.
  - Simplex pivot rules (Dantzig, Bland, random-facet) have known exponential or sub-exponential worst-case examples (Klee-Minty cubes, Friedmann-Hansen-Zwick counterexamples).
- **Recent Progress**: Dadush, Hähnle, Nematollahi & Végh (STOC 2020) and subsequent works developed interior point methods with curvature-based rescalings whose runtimes depend on the geometric conditioning $\bar{\chi}(A)$ rather than the numerical values of $b$ and $c$.

### 3.4 Polynomial Identity Testing (PIT) in Deterministic Polynomial Time ($\text{BPP} = \text{P}$?)
- **Statement**: Can we decide deterministically in polynomial time whether an arithmetic circuit over a field $\mathbb{F}$ computes the identically zero polynomial?
- **Origin**: Schwartz-Zippel Lemma (1979/1980) gives a trivial randomized algorithm in $\text{coRP}$.
- **Current Status**: Open. Known to be equivalent to deep circuit lower bounds!
  - *Kabanets-Impagliazzo Theorem* (2004): A deterministic polynomial-time algorithm for PIT implies that either $\text{NEXP} \not\subset \text{P/poly}$ or the permanent requires super-polynomial arithmetic circuits ($\text{VNP} \ne \text{VP}$).
- **Why It Matters**: Demonstrates that derandomizing a single natural algebraic problem is mathematically equivalent to proving major complexity lower bounds.

---

## 4. Data Structures & Algorithmic Conjectures

### 4.1 The Dynamic Optimality Conjecture for Binary Search Trees
- **Statement**: Do **Splay Trees** (or any online binary search tree algorithm) achieve an $O(1)$ competitive ratio against the optimal offline binary search tree on *every* access sequence $X$?
- **Origin**: Daniel Sleator and Robert Tarjan (J. ACM 1985).
- **Current Status**: Open.
  - Demaine, Harmon, Iacono, and Pătrașcu (FOCS 2004) constructed **Tango Trees**, which achieve an $O(\log \log n)$ competitive ratio against the Wilber First Lower Bound.
  - Bose et al. and subsequent works established equivalence between dynamic optimality and geometric stabbing problems in the plane (independent sets on point-search lattices).
  - Haeupler et al. (FOCS 2024) established universal optimality for priority-queue shortest path ordering, renewing intense interest in whether the potential-function method can close the gap for Splay Trees.
- **Why It Matters**: The foremost foundational open conjecture in data structure theory; resolving it would determine whether self-adjusting heuristics achieve instance-optimal online execution.

### 4.2 Deterministic $O(m)$ Single-Source Shortest Paths in the Comparison-Addition Model
- **Statement**: Can Single-Source Shortest Paths (SSSP) on directed or undirected graphs with non-negative real edge weights be computed deterministically in $O(m)$ time in the comparison-addition model?
- **Origin**: Classical question dating to Dijkstra (1959).
- **Current Status**: Open.
  - For undirected graphs with integer weights on a Word-RAM machine, Mikkel Thorup (J. ACM 1999) achieved deterministic $O(m)$ time.
  - For directed graphs with non-negative real weights in the comparison-addition model, Duan et al. (STOC 2025) broke Dijkstra's $\Omega(m + n \log n)$ sorting barrier, achieving $O(m \log^{2/3} n)$.
  - The remaining gap between $O(m \log^{2/3} n)$ and linear time $O(m)$ is an active research frontier.

### 4.3 Existence of Envy-Free up to Any Good (EFX) Allocations for $n \ge 4$ Agents
- **Statement**: Given a set of $m$ indivisible goods and $n$ agents with monotone additive valuation functions, does there always exist an allocation that is **Envy-Free up to Any Good (EFX)**? That is, for every pair of agents $i, j$, agent $i$ does not envy agent $j$ after removing *any* single item from $j$'s bundle ($v_i(A_i) \ge v_i(A_j \setminus \{g\})$ for all $g \in A_j$).
- **Origin**: Caragiannis et al. (EC 2016).
- **Current Status**: Open for $n \ge 4$.
  - Proved for $n = 2$ agents (trivial / Plaut & Roughgarden 2018).
  - Proved for $n = 3$ agents by Chaudhury, Garg, and Mehlhorn (EC 2020 / J. ACM 2024).
  - Proved for general $n$ with a sublinear number of discarded items (Akrami et al. EC 2023).
  - Existence of complete EFX allocations for $n = 4$ agents remains open.

---

## 5. Recently Resolved Landmark Breakthroughs (2019–2026)

The table below contrasts historical bottlenecks with the mathematical innovations that recently resolved them:

| Problem & Classical Barrier | Prior Best Bound | Year Resolved & Venue | Landmark Paper | New Mathematical Mechanism |
| :--- | :--- | :---: | :--- | :--- |
| **Exact Min-Cost Flow & Max Flow**<br>$\Omega(m \sqrt{n})$ classical IPM barrier | $O(m^{4/3+o(1)})$<br>(Madry 2013/2016) | **2022**<br>FOCS | **Chen, Kyng, Liu, Peng, Probst Gutenberg & Sachdeva** [44] | $\ell_1$-Interior Point Methods, dynamic min-ratio cycles, $\ell_1$-expander hierarchies |
| **Good Quantum LDPC Codes**<br>25-year distance-rate trade-off | $d = O(\sqrt{n \log n})$<br>hyperbolic surface | **2022**<br>STOC / IEEE TIT | **Panteleev & Kalachev** [42]<br>(also Leverrier & Zémor 2022) | Lifted products of classical expander codes; fiber bundles over group algebras |
| **Locally Testable Codes ($c^3$-LTC)**<br>PCP query locality vs rate | Inverse polylog rate<br>or distance | **2022**<br>STOC | **Dinur, Evra, Livne, Lubotzky & Mozes** [43] | Left-right Cayley square complexes; high-dimensional topological expanders |
| **Tree Evaluation Problem (TEP)**<br>Conjectured $\Omega(h \log k)$ space | DFS $O(h \log k)$ space<br>(Cook et al. 2010) | **2024**<br>STOC | **Cook & Mertz** [48] | Reversible algebraic registers; catalytic polynomial evaluation over finite fields |
| **Deterministic Time in Sublinear Space**<br>Hopcroft-Paul-Valiant 48-year deadlock | $\text{SPACE}[O(t / \log t)]$<br>(HPV 1977) | **2025**<br>STOC | **Ryan Williams** [50] | Catalytic TreeEval embedding of Turing machine spacetime computation DAGs: $\text{SPACE}[O(\sqrt{t \log t})]$ |
| **Beating Dijkstra's Sorting Barrier**<br>66-year $\Omega(m + n \log n)$ barrier | $O(m + n \log n)$<br>(Fredman-Tarjan 1987) | **2025**<br>STOC | **Duan, Mao, Mao, Shu & Yin** [51] | Non-monotonic frontier relaxations; multi-level block-partition trees: $O(m \log^{2/3} n)$ |
| **Negative Real-Weight SSSP**<br>66-year Bellman-Ford $O(mn)$ wall | $O(mn)$ strongly poly<br>(Bellman-Ford 1958) | **2024**<br>STOC | **Jeremy T. Fineman** [47] | Fractional hop-reduction and recursive cycle-shortening hubs: $\tilde{O}(mn^{8/9})$ |
| **Optimal Non-Reordering Hash Tables**<br>Yao's 1985 Uniform Probing Conjecture | $\Omega(1/\delta)$ insertion<br>(Yao 1985) | **2024**<br>FOCS | **Bender, Farach-Colton, Kuszmaul, Kuszmaul & Liu** [52] | Elastic Hashing: geometric capacity tiers and decaying search probability |
| **Deterministic Undirected Min-Cut**<br>28-year gap since Karger's randomized | $O(m \log^3 n)$ randomized<br>$O(mn)$ deterministic | **2024**<br>SODA | **Henzinger, Li, Rao & Wang** [46] | Deterministic expander decompositions and non-crossing cut packings: $O(m^{1+o(1)})$ |
| **Sensitivity Conjecture**<br>30-year polynomial equivalence | $s(f) \le \text{deg}(f)^2$<br>degree separation | **2019**<br>Annals of Math | **Hao Huang** [40-pre] | Spectral eigenvalue interlacing on the hypercube $Q_n$ via Cauchy-Poincaré theorem |

---

## 6. How to Select a Tractable PhD Research Frontier

When choosing a PhD thesis topic, avoid tackling grand barrier problems ($\text{P vs. NP}$, general $\text{VP vs. VNP}$) directly without a radical new mathematical paradigm. Instead, pursue **adjacent frontier problems** where recent breakthroughs have unlocked new mathematical machinery:

```mermaid
flowchart LR
    subgraph RecentBreakthrough["Recent Breakthrough Tool"]
        T1["Dynamic $\ell_1$-IPMs\n(Chen et al. 2022)"]
        T2["Catalytic Registers\n(Cook-Mertz / Williams)"]
        T3["High-Dimensional Expanders\n(Dinur / Lubotzky / Anari)"]
        T4["Out-of-Order SSSP Relaxations\n(Duan et al. 2025)"]
    end

    subgraph TractableHorizons["High-Value PhD Frontiers"]
        H1["Deterministic almost-linear min-cost flow\nStrongly-polynomial bipartite matching"]
        H2["Catalytic logspace for branching programs\nDerandomization of RL in small space"]
        H3["Explicit HDX constructions from simple groups\nDecodable quantum LDPC codes with local syndrome"]
        H4["Undirected/Directed SSSP in $O(m \log^{1/2} n)$ or $O(m)$\nDynamic negative-weight shortest paths"]
    end

    T1 --> H1
    T2 --> H2
    T3 --> H3
    T4 --> H4
```

See **[`phd-pathways/README.md`](../phd-pathways/README.md)** for detailed course syllabi, foundational reading lists, and concrete starter problems across each of these six active specializations.
