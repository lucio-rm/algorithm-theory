# Stage 02: Advanced Theory of Algorithms and Mastery (`02-advanced-tda/`)

**Stage**: `02` of `00`–`04`  
**Prerequisites**: Complete mastery of [`00-prerequisites/`](../00-prerequisites/) and [`01-core-tda/`](../01-core-tda/)  
**Unlocks**: [`03-beyond-tda/`](../03-beyond-tda/) and [`04-research-frontier/`](../04-research-frontier/)  
**Slide Decks**: [`slides/advanced-tda/`](../slides/advanced-tda/)

---

## 1. Purpose & Architectural Role of Stage 02

In [`01-core-tda/`](../01-core-tda/), each of the nine classical algorithmic families is studied under standard undergraduate assumptions: static inputs that fit in random-access memory, exact combinatorial structure (such as unweighted intervals or graphic spanning trees), black-box linear programming, and coarse polynomial-vs-NP-hard complexity distinctions.

**Stage 02 (`02-advanced-tda/`)** systematically relaxes those assumptions and answers the deeper structural questions that define graduate-level Theory of Algorithms:

1. **Exact Boundaries of Greedy & Submodular Optimization (`02.01`)**: What is the exact mathematical characterization of set systems where greedy optimization is optimal for *every* weight function (Matroids & Rado–Edmonds), how can we optimize over the intersection of two matroids, and how does greedy generalize to diminishing-returns set functions ($1 - 1/e$ Nemhauser–Wolsey and Vondrák's Continuous Greedy)?
2. **Structural Tractability Beyond Worst-Case NP-Hardness (`02.02`)**: When an input graph is NP-hard in the worst case but exhibits small structural parameter $k$ or small treewidth $tw(G)$, how do Bounded Search Trees, Polynomial Kernelization (Nemhauser–Trotter), and Nice Tree Decomposition Dynamic Programming achieve $f(k)\cdot n^{O(1)}$ fixed-parameter tractability—and why does SETH forbid $(2-\epsilon)^{tw}$ for Independent Set or $(3-\epsilon)^{tw}$ for Dominating Set?
3. **Spectrahedral & Polynomial Hierarchies Beyond Linear Programming (`02.03` & `02.04`)**: When linear programming relaxations suffer from constant integrality gaps (such as $1/2$ for Max-Cut or $2$ for Vertex Cover on $K_n$), how do Semidefinite Programming (Goemans–Williamson $0.87856$), Sum-of-Squares (Lasserre), Chvátal–Gomory cutting planes, and Lovász–Schrijver / Sherali–Adams hierarchies tighten the relaxation—and where do they hit unconditional rank and degree lower bounds (Schoenebeck on 3-XOR, Barak et al. on Planted Clique, Rothvoss on Matching)?
4. **Continuous-Combinatorial Synthesis in Network Flows (`02.05`)**: How do we route flow over time with edge transit delays in strongly polynomial time (Ford–Fulkerson Temporally Repeated Flows), and how do Graph Laplacian solvers, electrical flows, $\ell_1$-Interior Point Methods, and dynamic min-ratio cycle data structures solve exact Minimum-Cost Flow in nearly linear $m^{1+o(1)}$ time (Chen et al., FOCS 2022)?
5. **Dynamic, Online, Streaming, and Sublinear Computation (`02.06`–`02.09`)**: How do we design and prove tight unconditional lower bounds for algorithms when decisions must be made online without knowing the future (with or without untrusted ML predictions), when graphs undergo adversarial edge insertions/deletions in the cell-probe model, when massive turnstile streams must be compressed into polylogarithmic linear sketches, or when only $o(n)$ queries are permitted to test global properties?
6. **Metric Geometry & Fine-Grained Complexity Within $\text{P}$ (`02.10` & `02.11`)**: How do Bourgain's $\ell_2$ embedding and Fakcharoenphol–Rao–Talwar (FRT) probabilistic tree embeddings reduce arbitrary metric optimization to tree optimization with $O(\log n)$ distortion, and how do SETH, 3SUM, APSP, and OMv reductions explain why $O(n^2)$ Edit Distance and $O(n^3)$ All-Pairs Shortest Paths resist polynomial speedups?

---

## 2. Paradigm Extension Map (`01-core-tda/` $\longrightarrow$ `02-advanced-tda/`)

```mermaid
flowchart LR
    subgraph S1["Stage 01: Core TDA Paradigms"]
        C1["01.01 Divide & Conquer"]
        C2["01.02 Greedy Algorithms"]
        C3["01.03 Backtracking & B&B"]
        C4["01.04 Dynamic Programming"]
        C5["01.05 Linear Programming"]
        C6["01.06 Network Flows"]
        C7["01.07 Reductions & Complexity"]
        C8["01.08 Approximation Algorithms"]
        C9["01.09 Randomized Algorithms"]
    end

    subgraph S2["Stage 02: Advanced TDA Modules"]
        A1["02.01 Matroid & Submodular Optimization"]
        A2["02.02 Parameterized Algorithms & Treewidth"]
        A3["02.03 Convex Hierarchies: SDP & SoS"]
        A4["02.04 Cutting Planes & Lift-and-Project"]
        A5["02.05 Dynamic & Nearly-Linear Flows"]
        A6["02.06 Online & Learning-Augmented"]
        A7["02.07 Dynamic Graphs & Cell-Probe"]
        A8["02.08 Streaming & Linear Sketches"]
        A9["02.09 Sublinear & Property Testing"]
        A10["02.10 Metric Embeddings: Bourgain & FRT"]
        A11["02.11 Fine-Grained Complexity"]
    end

    C2 --> A1
    C8 --> A1
    C3 --> A2
    C4 --> A2
    C7 --> A2
    C5 --> A3
    C8 --> A3
    C5 --> A4
    C5 --> A5
    C6 --> A5
    C2 --> A6
    C9 --> A6
    C9 --> A7
    C9 --> A8
    C9 --> A9
    C8 --> A10
    C9 --> A10
    C1 --> A11
    C4 --> A11
    C7 --> A11
```

---

## 3. Complete Index of Stage 02 Modules

Every module directory contains a comprehensive **`README.md`** following the mandatory **10-point analytical architecture** (1. Classical paradigm extended, 2. Why classical approach fails, 3. New mathematical concepts, 4. Advanced technique & complete proofs, 5. Assumptions required, 6. Complexity guarantees, 7. Limitations, 8. Known lower bounds, 9. Cross-paradigm connections, 10. Active research directions, plus an **Explicit Mastery Checklist** and **8–10 Graded Exercises across Levels 0–5 with complete collapsible solutions**) alongside an executable Python implementation:

| Module ID | Module Directory & Monograph | Executable Python Implementation | Classical Paradigms Extended | Key Theorems, Algorithms & Corrected Audit Results |
| :---: | :--- | :--- | :--- | :--- |
| **02.01** | [`matroid-and-submodular-optimization/`](matroid-and-submodular-optimization/README.md) | [`submodular_and_matroids.py`](matroid-and-submodular-optimization/submodular_and_matroids.py) | `01.02` Greedy, `01.08` Approx | Rado–Edmonds theorem ($\text{Greedy exact } \forall w \ge 0 \iff \text{Matroid}$), Cunningham–Edmonds Matroid Intersection ($M_1 \cap M_2$), Nemhauser–Wolsey $(1-1/e)$ monotone submodular greedy with exact coverage tightness construction (`U02-1`), Multilinear Extension $F(x)$ & Vondrák's Continuous Greedy, Feige's $(1-1/e)$ NP-hardness. |
| **02.02** | [`parameterized-algorithms-and-treewidth/`](parameterized-algorithms-and-treewidth/README.md) | [`algorithm.py`](parameterized-algorithms-and-treewidth/algorithm.py) | `01.03` Backtracking, `01.04` DP, `01.07` NP | $\text{FPT}$ vs. $\text{XP}$, Bounded Search Trees ($O(2^k n)$ & $O(1.618^k n)$ Vertex Cover), Nemhauser–Trotter $2k$ LP half-integrality kernel, Nice Tree Decompositions & $O(2^{tw} n)$ Treewidth DP, Courcelle's $\text{MSO}_2$ theorem, $W[1]/W[2]$ hierarchy, and Lokshtanov–Marx–Saurabh SETH lower bounds ($(2-\epsilon)^{tw}$ IS, $(3-\epsilon)^{tw}$ DomSet, $(q-\epsilon)^{tw}$ $q$-Coloring — `U03-1`). |
| **02.03** | [`convex-hierarchies-sdp-and-sos/`](convex-hierarchies-sdp-and-sos/README.md) | [`algorithm.py`](convex-hierarchies-sdp-and-sos/algorithm.py) | `01.05` LP, `01.08` Approx | PSD cone $\mathbb{S}_+^n$ & Cholesky factorization, Goemans–Williamson $0.87856$ Max-Cut rounding & Khot's UGC optimality, Lovász $\vartheta(G)$ Sandwich Theorem, Lasserre / Sum-of-Squares (SoS) hierarchy & pseudo-expectations $\tilde{\mathbb{E}}$, Grigoriev/Schoenebeck degree-$\Omega(n)$ random 3-XOR lower bound vs. Barak et al. (FOCS 2016) Planted Clique pseudo-calibration with variance normalization (`U05-1`, `U05-2`). |
| **02.04** | [`cutting-planes-and-lift-and-project-hierarchies/`](cutting-planes-and-lift-and-project-hierarchies/README.md) | [`algorithm.py`](cutting-planes-and-lift-and-project-hierarchies/algorithm.py) | `01.05` LP/ILP | Gomory fractional cuts, Chvátal–Gomory closure $P'$ & rank, exact polyhedral analysis on $K_n$ (LP opt $n/2$, 1st CG opt $\lceil n/2 \rceil$, true integral Vertex Cover opt $n-1$, CG rank $\lceil \log_2(n-1) \rceil$, $N$-rank $n-2$, $N_+$-rank $1$ — `U26-1`), Balas–Ceria–Cornuéjols, Sherali–Adams vs. Lovász–Schrijver, Rothvoss $2^{\Omega(n)}$ matching extension complexity. |
| **02.05** | [`dynamic-and-nearly-linear-flows/`](dynamic-and-nearly-linear-flows/README.md) | [`algorithm.py`](dynamic-and-nearly-linear-flows/algorithm.py) | `01.05` LP, `01.06` Flows | Ford–Fulkerson (1958) Temporally Repeated Flows via static Min-Cost Circulation (`U01-1`–`U01-3`), Quickest Flow parametric search, Graph Laplacians $L = B^T R^{-1} B$ & Electrical Flows (Thomson's Principle, Effective Resistance, Christiano et al. $\tilde{O}(m n^{1/3})$), Chen et al. (FOCS 2022) $m^{1+o(1)}$ exact min-cost flow via $\ell_1$-IPM (`U08-1`), and Henzinger et al. (STOC 2015) dynamic OMv flow lower bound (`U08-2`). |
| **02.06** | [`online-and-learning-augmented-algorithms/`](online-and-learning-augmented-algorithms/README.md) | [`algorithm.py`](online-and-learning-augmented-algorithms/algorithm.py) | `01.02` Greedy, `01.09` Rand | Competitive analysis, Deterministic ($2$) & Randomized ($e/(e-1)$) Ski Rental, LRU/FIFO ($k$) vs. Fiat et al. Randomized Marking ($2H_k-1$) & Yao's Minimax Principle ($H_k$ lower bound), Online Primal-Dual (Buchbinder–Naor), $k$-Server on HSTs (`U06-2`), and Learning-Augmented Ski Rental with trust $\lambda \in (0,1)$ achieving $(1+\lambda)$-consistency and $(1+1/\lambda)$-robustness (Purohit et al. 2018 — `U06-1`). |
| **02.07** | [`dynamic-graph-algorithms-and-cell-probe/`](dynamic-graph-algorithms-and-cell-probe/README.md) | [`dynamic_connectivity.py`](dynamic-graph-algorithms-and-cell-probe/dynamic_connectivity.py) | `00.2` Data Structures, `00.3` Graphs | Euler Tour Trees, Holm–de Lichtenberg–Thorup $O(\log^2 n)$ deterministic amortized dynamic connectivity, Kapron–King–Mountjoy $O(\log^5 n)$ worst-case XOR $\ell_0$-sketch connectivity, Yao's Cell-Probe model, Pătrașcu–Demaine $\Omega(\log n)$ connectivity lower bound, and Pătrașcu (STOC 2007) / Larsen (FOCS 2012) $\Omega((\log n / \log(wt_u))^2)$ dynamic range counting bounds (`U17-1`). |
| **02.08** | [`streaming-algorithms-and-linear-sketches/`](streaming-algorithms-and-linear-sketches/README.md) | [`streaming_sketches.py`](streaming-algorithms-and-linear-sketches/streaming_sketches.py) | `01.09` Randomized | Morris counter, Flajolet–Martin / HyperLogLog $F_0$, Alon–Matias–Szegedy 4-wise independent $F_2$ sketch, Count-Min ($\ell_1$) vs. Count-Sketch ($\ell_2$), exact $\frac{p}{p-1}\mathbf{1}[\langle r,x\rangle \not\equiv 0]$ $\mathbb{F}_p$ estimator (`U25-1`), Bar-Yossef–Jayram–Kumar–Sivakumar $t$-party NIH Multiparty Disjointness $\Omega(n^{1-2/k})$ lower bound for $F_k$ (`U25-2`), and Adversarially Robust Streaming. |
| **02.09** | [`sublinear-algorithms-and-property-testing/`](sublinear-algorithms-and-property-testing/README.md) | [`algorithm.py`](sublinear-algorithms-and-property-testing/algorithm.py) | `01.09` Randomized | Blum–Luby–Rubinfeld linearity testing & local self-correction over $\mathbb{F}_2^n$, $O(\epsilon^{-1}\log n)$ monotonicity testing, Dense Graph Property Testing (Triangle-Freeness, Szemerédi Regularity, Alon–Fischer–Newman–Shapira characterization showing NP-complete hereditary properties are $O_\epsilon(1)$-testable — `U20-1`), Bounded-Degree testing ($\Omega(n)$ 3-Colorability/3-SAT lower bounds), and Birthday-Paradox / Valiant–Valiant $\Theta(n/\log n)$ distribution testing. |
| **02.10** | [`metric-embeddings-bourgain-and-frt/`](metric-embeddings-bourgain-and-frt/README.md) | [`algorithm.py`](metric-embeddings-bourgain-and-frt/algorithm.py) | `01.08` Approx, `01.09` Rand | Bi-Lipschitz distortion, Fréchet embeddings, Bourgain's $O(\log n)$ $\ell_2$/$\ell_p$ theorem with exact $(1-2^{-j})^{\lvert B(x,r_{j-1}) \rvert} \ge 1/4$ inner-ball probability (`U19-2`, `U19-3`), Linial–London–Rabinovich $\Omega(\log n)$ expander lower bound (`U19-1`), Johnson–Lindenstrauss lemma, $C_n$ vs. $Q_d$ single-tree distortion (`U01-4`), and Fakcharoenphol–Rao–Talwar (FRT) $O(\log n)$ probabilistic HST embeddings. |
| **02.11** | [`fine-grained-complexity/`](fine-grained-complexity/README.md) | [`algorithm.py`](fine-grained-complexity/algorithm.py) | `01.01` D&C, `01.04` DP, `01.07` NP | Fine-grained reductions $\le_{\text{FGR}}$, ETH & SETH (Impagliazzo–Paturi), SETH $\to$ Orthogonal Vectors $\to$ Edit Distance / LCS $\Omega(n^{2-o(1)})$ (Backurs–Indyk), 3SUM $\to$ Convolution-3SUM via Pătrașcu's collision-safe sub-bucketing (`U11-1`), Williams–Williams APSP $\equiv$ Min-Plus Product $\equiv$ Negative Triangle subcubic equivalence, and OMv hypothesis. |

---

## 4. Consolidated Stage 01 $\longrightarrow$ Stage 02 Mastery Checklists

Before advancing from Stage 01 to a specific Stage 02 module—and before marking Stage 02 complete—verify that you can execute each of the following proofs and constructions from memory in a physical notebook:

### 4.1 Discrete & Combinatorial Optimization (`02.01` & `02.02`)
- [ ] Prove both directions of the **Rado–Edmonds Theorem**: if $(E, \mathcal{I})$ is a hereditary system where the greedy algorithm is optimal for every non-negative weight function $w: E \to \mathbb{R}_{\ge 0}$, then $(E, \mathcal{I})$ satisfies the matroid exchange axiom.
- [ ] Derive the $(1 - (1 - 1/k)^k) > 1 - 1/e$ guarantee for greedy monotone submodular maximization under a cardinality constraint $k$, and construct the exact layered set-coverage instance showing tightness.
- [ ] Prove that the Vertex Cover LP relaxation is half-integral ($x_v \in \{0, 1/2, 1\}$) via bipartite reduction, and use **Nemhauser–Trotter persistance** to obtain a $2k$-vertex problem kernel.
- [ ] Formulate the 4 transition equations (Leaf, Introduce, Forget, Join) on a **Nice Tree Decomposition** of width $tw$ to solve Maximum Weight Independent Set in $O(2^{tw} \cdot n)$ time.

### 4.2 Polyhedral & Convex Optimization (`02.03` & `02.04`)
- [ ] Prove the **Goemans–Williamson** expected cut identity $\Pr[\text{sgn}(v_i^T r) \ne \text{sgn}(v_j^T r)] = \frac{1}{\pi}\arccos(v_i^T v_j)$ for a uniform random unit vector $r \in \mathbb{S}^{n-1}$ and verify $\min_{-1 \le \rho < 1} \frac{2\arccos(\rho)}{\pi(1-\rho)} \approx 0.87856$.
- [ ] Construct a degree-2 **Sum-of-Squares pseudo-expectation** $\tilde{\mathbb{E}}$ over an unsatisfiable system of linear equations over $\mathbb{F}_2$ and explain why Schoenebeck's theorem forces $\Omega(n)$ SoS degree on random 3-XOR.
- [ ] Contrast the polyhedral ranks of the **Odd Set / Complete Graph $K_n$ Vertex Cover polytope**: fractional LP optimum $n/2$, first Chvátal–Gomory closure $\lceil n/2 \rceil$, true integral optimum $n-1$, Chvátal rank $\lceil \log_2(n-1) \rceil$, Lovász–Schrijver $N$-rank $n-2$, and $N_+$-rank $1$.

### 4.3 Flows, Online, Dynamic, Streaming & Sublinear (`02.05`–`02.09`)
- [ ] Prove that **Ford & Fulkerson's Temporally Repeated Flow** maximizes total flow sent within horizon $T$ by reducing to a single static Minimum-Cost Circulation instance with cost $\tau_e$ and return arc capacity $\infty$, cost $-(T+1)$, requiring zero intermediate vertex storage.
- [ ] Derive the $(1+\lambda)$-consistency and $(1 + 1/\lambda)$-robustness trade-off of **Learning-Augmented Ski Rental** as a function of the trust parameter $\lambda \in (0,1)$, and prove that it matches the Pareto-optimal frontier.
- [ ] Prove why the level invariant $|V(C)| \le n / 2^i$ in **Holm–de Lichtenberg–Thorup** bounds the number of level increases of each edge by $\lfloor \log_2 n \rfloor$, yielding $O(\log^2 n)$ amortized update time.
- [ ] Prove the **Alon–Matias–Szegedy $F_2$ variance bound** $\text{Var}(Z^2) \le 2 F_2^2$ using 4-wise independence, and explain why proving the $\Omega(n^{1-2/k})$ streaming space lower bound for $F_k$ ($k > 2$) requires **$t = \Theta(n^{1/k})$ players** in Number-in-Hand Multiparty Disjointness rather than 2 players.
- [ ] Prove completeness and soundness of the **Blum–Luby–Rubinfeld (BLR)** linearity test via Discrete Fourier Analysis $\Pr[\text{Pass}] = \frac{1}{2} + \frac{1}{2}\sum_{\alpha} \hat{f}(\alpha)^3$.

### 4.4 Metric Geometry & Fine-Grained Reductions (`02.10` & `02.11`)
- [ ] Carry out the exact probability calculation in **Bourgain's Embedding Theorem**: show that at density $p_j = 2^{-j}$, a random subset $A$ misses $B(x, r_{j-1})$ (of size $\le 2^j$) and hits $B(y, r_j)$ (of size $\ge 2^{j-1}$) with constant probability $\ge \frac{1 - e^{-1/2}}{4}$ independent of $n$.
- [ ] Construct **Ryan Williams' SETH-to-Orthogonal-Vectors** split-and-list reduction ($N = 2^{n/2}$) and **Pătrașcu's 3SUM-to-Convolution-3SUM** reduction using almost-linear hashing with collision-safe sub-bucketing.
