# 01.07 — Reductions and Complexity (`01-core-tda/reductions-and-complexity/`)

**Module ID**: `01.07`  
**Stage**: [`01-core-tda`](../README.md)  
**Prerequisites**: [`01.01 Divide and Conquer`](../divide-and-conquer/README.md), [`01.02 Greedy Algorithms`](../greedy/README.md), [`01.03 Backtracking`](../backtracking/README.md), [`01.04 Dynamic Programming`](../dynamic-programming/README.md), [`01.06 Network Flows`](../network-flows/README.md)  
**Unlocks**: [`01.08 Approximation Algorithms`](../approximation-algorithms/README.md), [`01.09 Randomized Algorithms`](../randomized-algorithms/README.md), [`02.11 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/README.md), [`02.12 Parameterized Complexity & FPT`](../../02-advanced-tda/parameterized-algorithms-and-treewidth/README.md)

---

## 1. Module Overview

**Reductions and Computational Complexity** formalizes the limits of efficient computation. Through the lens of Turing machines, polynomial-time certificates, and Karp reductions, this module establishes how problems across logic, graph theory, geometry, and arithmetic are intimately coupled:

- **The P vs NP Architecture**: Formal languages, deterministic vs non-deterministic Turing machines, polynomial-time verifiers, certificates, and the Cook–Levin Theorem.
- **The Implication Graph Frontier**: The mathematical barrier separating **2-SAT** (solvable in linear time $O(V + E)$ via Kosaraju's Strongly Connected Components) from **3-SAT** (NP-complete).
- **The Web of Karp Reductions**: Systematic, bidirectional reductions establishing the NP-completeness of the canonical Karp family:
  $$\text{Circuit-SAT} \le_P \text{3-SAT} \le_P \text{Independent Set} \le_P \text{Vertex Cover} \le_P \text{Set Cover}$$
  $$\text{3-SAT} \le_P \text{Subset Sum} \le_P \text{Knapsack}$$
  $$\text{3-SAT} \le_P \text{Directed Hamiltonian Path} \le_P \text{Undirected Hamiltonian Path} \le_P \text{TSP}$$
- **Structural Complexity**: The class $\mathbf{co\text{-}NP}$, the Polynomial Hierarchy ($\mathbf{PH}$), **Ladner's Theorem** on NP-intermediate problems, the **Baker–Gill–Solovay Relativization Barrier**, and the **Exponential Time Hypothesis (ETH)**.

```mermaid
flowchart TD
    CSAT["Circuit-SAT\n(Cook-Levin)"] --> SAT3["3-SAT"]
    SAT3 --> IS["Independent Set"]
    SAT3 --> SS["Subset Sum"]
    SAT3 --> DHP["Directed Ham Path"]
    IS --> VC["Vertex Cover"]
    IS --> CLIQUE["Clique"]
    VC --> SC["Set Cover"]
    VC --> DS["Dominating Set"]
    VC --> FVS["Feedback Vertex Set"]
    SS --> KS["Knapsack"]
    SS --> PART["Partition"]
    DHP --> UHP["Undirected Ham Path"]
    UHP --> TSP["Traveling Salesperson"]
```

---

## 2. File Guide

| File | Description |
| :--- | :--- |
| [`theory/fundamentals.md`](theory/fundamentals.md) | Complete 15-part theoretical exposition covering formal language definitions, the Cook–Levin theorem, 2-SAT SCC linear-time algorithm, Karp reduction mechanics, bidirectional gadget proofs, and structural complexity (Ladner, BGS, ETH). |
| [`exercises/problems.md`](exercises/problems.md) | 18 graded exercises spanning **Levels 0–5**, equipped with progressive `<details>` hints covering 2-SAT traces, certificate verifiers, Half-Clique, Dominating Set, FVS, Directed-to-Undirected Ham-Path, weak vs strong NP-hardness, and BGS relativization. |
| [`exercises/solutions.md`](exercises/solutions.md) | Comprehensive mathematical solutions and proofs for all 18 exercises. |
| [`python/reductions_and_2sat.py`](python/reductions_and_2sat.py) | Self-testing Python 3 module implementing 2-SAT via Kosaraju SCC, polynomial verifiers (3-SAT, VC, IS, Clique, HamCycle, Subset Sum), and executable reduction gadgets with certificate pullbacks. |
| [`references.md`](references.md) | Annotated bibliography of foundational papers (Turing 1936, Cook 1971, Levin 1973, Karp 1972, Ladner 1975, BGS 1975, Impagliazzo 2001). |
| [`gaps.md`](gaps.md) | Analysis of curriculum gaps in the undergraduate FIUBA coverage of complexity theory. |

---

## 3. Mastery Checklist

Before advancing to [`01.08 Approximation Algorithms`](../approximation-algorithms/README.md) or [`02.11 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/README.md), verify that you can perform each of the following from memory:

- [ ] **2-SAT SCC Soundness & Completeness**: Prove that $\Phi \in \text{2-SAT} \iff \forall x_i, \text{SCC}(x_i) \neq \text{SCC}(\neg x_i)$. Construct the topological order truth assignment from the condensation DAG.
- [ ] **Karp Reduction Direction Rule**: Explain why $A_{\text{known}} \le_P B_{\text{new}}$ is required to prove NP-completeness of $B_{\text{new}}$, and why proving $B_{\text{new}} \le_P A_{\text{known}}$ is a classic novice error.
- [ ] **3-SAT $\le_P$ Independent Set**: Draw the triangle gadget, state the edge placement rules (intra-clause vs inter-clause conflicting literals), and execute the bidirectional proof ($x \in \Phi \iff G$ has IS of size $m$).
- [ ] **Independent Set $\le_P$ Vertex Cover**: Prove that $S$ is an independent set in $G = (V, E)$ iff $V \setminus S$ is a vertex cover, establishing $k_{\text{VC}} = |V| - k_{\text{IS}}$.
- [ ] **Weak vs Strong NP-Hardness**: Explain why dynamic programming solves Subset Sum in $O(n W)$ without violating $\mathbf{P} \neq \mathbf{NP}$, and distinguish unary vs binary input length.
- [ ] **Relativization Barrier**: State the Baker–Gill–Solovay theorem and explain why relativizing techniques cannot resolve $\mathbf{P} \text{ vs } \mathbf{NP}$.
