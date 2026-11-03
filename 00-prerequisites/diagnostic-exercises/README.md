# Stage 00 Diagnostic Assessment: Readiness Evaluation for Stage 01

**Directory**: `00-prerequisites/diagnostic-exercises/`  
**Target Audience**: Students, researchers, and engineers completing Stage 00 (`00-prerequisites/`) before progressing to Stage 01 (`01-core-tda/`).

---

## 1. Purpose of the Diagnostic Assessment

Stage 01 (*Core Theory of Algorithms*) assumes complete, instinctive fluency in four foundational domains:
1. **Mathematical Rigor**: Formal induction, loop invariants, exchange arguments, potential functions for amortized analysis, and recurrence solving (Master Theorem and Akra-Bazzi).
2. **Core Data Structures**: Abstract Data Types (ADTs), memory layout invariants, internal/external iterators, hash tables (Carter-Wegman universal hashing, linear/quadratic probing, tombstones), search trees (BST, AVL rotations, B-trees), binary heaps, and Disjoint-Set Union-Find.
3. **Graph Foundations**: Representations, BFS (shortest unweighted paths, 2-coloring bipartiteness), DFS (edge classification, directed/undirected cycles), topological sorting (Kahn and DFS), Tarjan's SCC algorithm, articulation points and bridges, shortest paths (Dijkstra, Bellman-Ford), and Minimum Spanning Trees (Cut/Cycle properties, Prim, Kruskal).
4. **Elementary Algorithms**: Monotone predicate binary search, unimodal peak finding, comparative sorting ($\Omega(n \log n)$ decision-tree lower bound, Merge/Quick/Heapsort), non-comparative sorting (Counting, Radix, Bucket), and streaming Top-$K$ selection.

This diagnostic assessment provides **15 cumulative exercises** spanning **Levels 0 to 5** that rigorously evaluate conceptual understanding, mathematical proof construction, and algorithmic problem-solving ability.

---

## 2. Evaluation Rubric & Readiness Benchmarks

Attempt all 15 problems under closed-book, timed conditions (recommended: 4 to 5 hours in a physical notebook) before inspecting hints or companion solutions.

| Score Range | Competency Tier | Diagnostic Recommendation |
| :---: | :--- | :--- |
| **13–15 Problems Solved** | **Stage 01 Ready (Exemplary)** | Unconditional readiness. Proceed immediately to [`01-core-tda/divide-and-conquer/`](../../01-core-tda/divide-and-conquer/). |
| **10–12 Problems Solved** | **Substantial Mastery** | Minor gaps in advanced invariants or formal proof techniques. Review flagged modules in `00-prerequisites/` before starting dynamic programming or network flows. |
| **7–9 Problems Solved** | **Conditional Readiness** | Fundamental mechanics sound, but structural proof techniques (exchange arguments, potential functions, low-link trees) require remediation. Revisit `00.1` and `00.3`. |
| **< 7 Problems Solved** | **Prerequisite Deficit** | Do not proceed to Stage 01 yet. Thoroughly study all four prerequisite modules (`00.1` through `00.4`) and redo their respective exercise sets. |

---

## 3. Assessment Structure

- **[`problems.md`](problems.md)**: 15 cumulative problems structured by progressive difficulty (Levels 0 through 5), featuring progressive collapsible `<details>` hints.
- **[`solutions.md`](solutions.md)**: Comprehensive reference solutions with airtight mathematical proofs, ASCII/Mermaid trace diagrams, and clean Python standard library implementations.
