# Reductions and Complexity — Curriculum Gap Analysis (`gaps.md`)

**Module**: `01.07` — Reductions and Computational Complexity

---

## 1. What the Standard FIUBA TDA Course Covers vs. Omissions

In the undergraduate *Teoría de Algoritmos* curriculum at FIUBA (`tda/clases/postPRIMERparcial/1_P_NP.pptx` through `4_Reducciones.pptx`), Reductions and Complexity are taught across three to four lectures focusing on:
- Informal definitions of $\mathbf{P}$, $\mathbf{NP}$, and polynomial verifiers.
- The concept of Karp reductions ($A \le_P B$).
- Standard reductions: 3-SAT to Independent Set, Independent Set to Vertex Cover, Vertex Cover to Set Cover, and 3-SAT to Subset Sum.
- Solving 2-SAT in polynomial time (often mentioned conceptually without the SCC implication graph proof).

While this introduces students to the mechanics of reductions, the standard undergraduate syllabus **omits four foundational pillars** of computational complexity theory:

| Omitted Topic in FIUBA TDA | Why the Omission Matters | How `01.07` and Stage 02 Bridge the Gap |
| :--- | :--- | :--- |
| **1. Weak vs. Strong NP-Hardness & Number Encodings** | Students routinely confuse pseudo-polynomial dynamic programming ($O(nW)$) with polynomial time, failing to distinguish bit complexity from unary values. | Covered in [`theory/fundamentals.md` §5 & §12](theory/fundamentals.md) and Exercise 13 with the unary encoding barrier and 3-Partition. |
| **2. Karp (Many-One) vs. Cook (Turing) Reductions** | The distinction between mapping a single instance vs. making adaptive oracle queries is ignored, masking why $\mathbf{co\text{-}NP}$-completeness requires Karp reductions. | Fully analyzed in [`theory/fundamentals.md` §2.5 & §12](theory/fundamentals.md), and Exercise 14. |
| **3. Structural Landscape: Ladner's Theorem & Relativization** | Students assume all problems in $\mathbf{NP} \setminus \mathbf{P}$ are NP-complete, missing NP-intermediate problems (Graph Isomorphism, Factoring) and the Baker-Gill-Solovay proof barrier. | Proven and contextualized in [`theory/fundamentals.md` §11](theory/fundamentals.md) and Exercises 16–17. |
| **4. Fine-Grained Complexity & The Exponential Time Hypothesis** | NP-completeness is presented as a binary boundary (polynomial vs exponential), without explaining whether algorithms can run in $2^{O(\sqrt{n})}$ or require $2^{\Omega(n)}$. | Bridge established in [`theory/fundamentals.md` §14](theory/fundamentals.md), Exercise 18, and [`02.11 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/README.md). |
