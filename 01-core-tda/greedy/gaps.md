# Greedy Algorithms — Curriculum Gap Analysis (`gaps.md`)

**Module**: `01.02` — Greedy Algorithms

---

## 1. What the Standard FIUBA TDA Course Covers vs. Omissions

In the undergraduate *Teoría de Algoritmos* curriculum at FIUBA (`tda/clases/prePRIMERparcial/5_Greedy.pptx` through `7_Greedy_ejercicios.pptx`), Greedy is introduced through classic textbook problems:
- Interval Scheduling (Earliest Finish Time) with high-level intuitive justification,
- Minimizing Maximum Lateness,
- Huffman Coding,
- Fractional Knapsack, and
- Minimum Spanning Trees (Kruskal & Prim).

While the standard syllabus succeeds in demonstrating that "making locally optimal choices can sometimes solve a problem globally," **it leaves several critical mathematical and algorithmic gaps unaddressed**:

| Omitted Topic in FIUBA TDA | Why the Omission Matters | How `01.02` and `02-advanced-tda/` Bridge the Gap |
| :--- | :--- | :--- |
| **1. Formal Proof Templates (Greedy Stays Ahead vs. Exchange Arguments)** | Students frequently attempt to "prove" greedy algorithms by simply restating the algorithm's decision rule or arguing that "any other choice is worse" without a well-defined inductive invariant or candidate optimal perturbation. | [`theory/fundamentals.md` §2 & §10](theory/fundamentals.md) establishes the 3 rigorous proof templates: (1) Greedy Stays Ahead via prefix invariants, (2) Adjacent Exchange Arguments via inversion reduction, and (3) Structural Dual Certificates ($d = \text{OPT}$). |
| **2. Optimal Offline Caching (Belady's Rule)** | Offline caching (Farthest-in-Future) is a masterclass in exchange arguments on systems with multi-step memory state. It is omitted from lectures despite being a standard interview and theoretical benchmark. | Formalized in [`theory/fundamentals.md` §8.4](theory/fundamentals.md), implemented in [`python/greedy_algorithms.py`](python/greedy_algorithms.py), and proved in [`exercises/solutions.md` Ex. 13](exercises/solutions.md). |
| **3. Matroids and Edmonds' Characterization Theorem** | The undergraduate syllabus never answers the foundational question: *What exact mathematical structure guarantees that greedy will always find the global optimum?* Matroids are ignored. | Introduced in [`theory/fundamentals.md` §7](theory/fundamentals.md) and fully proved in [`exercises/solutions.md` Ex. 17](exercises/solutions.md); thoroughly explored in [`02.01 Matroid & Submodular Optimization`](../../02-advanced-tda/matroid-and-submodular-optimization/README.md). |
| **4. Structural Lower-Bound Certificates (Duality Preview)** | Students often believe that proving a greedy algorithm requires comparing it directly to an unknown optimum $\mathcal{O}$. Interval Partitioning ($k = d$) teaches how a simple structural bottleneck (depth $d$) proves optimality immediately. | Covered in depth in [`theory/fundamentals.md` §10.2](theory/fundamentals.md) and [`exercises/problems.md` Ex. 5](exercises/problems.md), establishing a bridge to Linear Programming Duality (`01.05`). |
| **5. Counterexample Methodology & Heuristic Traps** | In exams and practical projects, students routinely jump to greedy heuristics for NP-hard problems (such as 0/1 Knapsack or Coin Change) without realizing that their intuition fails. The distinction between continuous (Fractional) and discrete (0/1) knapsack is frequently confused. | [`theory/fundamentals.md` §12](theory/fundamentals.md) provides a dedicated **Counterexample Gallery** and [`exercises/problems.md` Ex. 7 & 8](exercises/problems.md) trains students to immediately construct minimal refuting counterexamples. |
| **6. Tree Optimization via Post-Order Greedy** | Many graph problems that are NP-hard on general graphs (such as Vertex Cover or Dominating Set) admit elegant $O(n)$ greedy solutions on trees via leaves-to-root induction. FIUBA TDA rarely emphasizes this transition. | Covered in [`theory/fundamentals.md` §8](theory/fundamentals.md), implemented in [`python/greedy_algorithms.py`](python/greedy_algorithms.py), and proved in [`exercises/problems.md` Ex. 12](exercises/problems.md). |
