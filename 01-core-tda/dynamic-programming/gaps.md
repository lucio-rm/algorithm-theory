# Dynamic Programming — Curriculum Gap Analysis (`gaps.md`)

**Module**: `01.04` — Dynamic Programming

---

## 1. What the Standard FIUBA TDA Course Covers vs. Omissions

In the undergraduate *Teoría de Algoritmos* curriculum at FIUBA (`tda/clases/prePRIMERparcial/8_PD.pptx` through `9_PD_ejercicios.pptx`), Dynamic Programming is taught as table filling for canonical problems:
- Fibonacci and Rod Cutting,
- 0/1 Knapsack (standard 2D matrix),
- Longest Common Subsequence (LCS) and Edit Distance, and
- Weighted Interval Scheduling.

While this builds basic recurrence formulation skills, **the standard curriculum leaves several major theoretical and operational gaps**:

| Omitted Topic in FIUBA TDA | Why the Omission Matters | How `01.04` and `02-advanced-tda/` Bridge the Gap |
| :--- | :--- | :--- |
| **1. Space Optimization & The 1D Knapsack Invariant** | Students routinely allocate full $O(n W)$ matrices in practical projects (TP1/TP2), leading to `MemoryError` when $W = 10^7$. Furthermore, students often accidentally invert the loop direction, turning 0/1 Knapsack into Unbounded Knapsack. | [`theory/fundamentals.md` §7.2](theory/fundamentals.md) and [`exercises/solutions.md` Ex. 5](exercises/solutions.md) prove why the reverse iteration loop preserves the 0/1 invariant, compressing memory from $O(n W)$ to $O(W)$. |
| **2. Stratified Graphs with Cyclic Dependencies (Flagship Research)** | The undergraduate course states that "if a graph has cycles, Dynamic Programming cannot be applied, and one must use Dijkstra." It omits how directional state decomposition decouples intra-layer 2-cycles. | Fully analyzed in [`theory/dag-and-stratified-dp.md`](theory/dag-and-stratified-dp.md) with complete mathematical proofs ($\Omega(n^2)$ lower bound, $\Theta(n^2)$ DP, $\Theta(n)$ rolling array, and corner dominance pruning), outperforming Dijkstra by $> 6\times$. |
| **3. Bitmask Dynamic Programming** | Problems requiring exact subsets (like TSP or Min-Weight Bipartite Matching) are left to naive backtracking ($O(n!)$) without introducing bitmask compression ($O(n^2 2^n)$). | Formulated in [`theory/fundamentals.md` §8.4](theory/fundamentals.md) and implemented in [`python/dynamic_programming.py`](python/dynamic_programming.py). |
| **4. Tree Dynamic Programming** | Optimization problems on trees (e.g., Maximum Independent Set, Vertex Cover, Dominating Set) that admit elegant $O(n)$ two-state post-order DP are rarely connected to the core paradigm. | Formalized in [`exercises/problems.md` Ex. 13](exercises/problems.md) with linear time proof. |
| **5. Pseudo-Polynomial Time Rigor** | Students frequently claim that 0/1 Knapsack is "polynomial time $O(n W)$," failing to understand bit-length representation $\log_2 W$ and weak vs strong NP-completeness. | Dissected in [`theory/fundamentals.md` §12.1](theory/fundamentals.md), establishing the bridge to [`01.07 Reductions & Complexity`](../reductions-and-complexity/README.md). |
| **6. Fine-Grained Complexity (SETH Lower Bounds)** | Students often wonder if quadratic Edit Distance $O(n^2)$ can be improved to $O(n^{1.5})$. Undergraduate courses provide no theoretical answer. | Analyzed in [`exercises/solutions.md` Ex. 18](exercises/solutions.md) via the 2015 Backurs–Indyk SETH reduction, unlocking [`02.11 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/README.md). |
