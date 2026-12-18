# Cognitive Study Methodology & Pedagogical Design (`docs/study-methodology.md`)

**Repository**: `theory-of-algorithms`  
**Last Updated**: November 3, 2026

---

## 1. Scientific Foundations of Algorithmic Mastery

Learning theoretical computer science at a research level requires constructing mental models that connect **combinatorial structures**, **algebraic/analytic invariants**, and **executable procedures**. Passively reading proofs creates an *illusion of explanatory depth* (Rozenblit & Keil, 2002). Accordingly, this repository integrates eleven evidence-based cognitive science principles directly into the structure of its theory chapters, exercise collections, HTML slide decks, and interactive dashboard:

| Principle | Primary Literature | Concrete Integration in `theory-of-algorithms` |
| :--- | :--- | :--- |
| **1. Retrieval Practice** | Roediger & Karpicke (*Perspectives on Psychological Science*, 2006; *Science*, 2008) | Every theory module embeds active **Self-Assessment Checkpoints** where the reader must predict an algorithm's trace, construct a counterexample, or state the loop invariant *before* expanding the analytical answer. |
| **2. Spaced Repetition** | Cepeda et al. (*Psychological Bulletin*, 2006) | Later modules explicitly revisit earlier paradigms at higher levels of abstraction (e.g., Dijkstra in `00.3` $\to$ Greedy exchange proofs in `01.02` $\to$ Johnson potentials in Min-Cost Flow `01.06` $\to$ Universally Optimal Dijkstra in `04`). |
| **3. Interleaving** | Rohrer & Taylor (*Instructional Science*, 2007); Bjork (1994) | Exercise sets mix paradigms and include diagnostic questions asking *which paradigm applies* when a tiny constraint changes (e.g., Interval Scheduling [Greedy] vs. Weighted Interval Scheduling [DP] vs. Interval Scheduling with Conflicts [NP-complete]). |
| **4. Worked Examples** | Sweller (*Cognitive Load Theory*, 1988); Renkl (2014) | Every core algorithm includes a complete, concrete, small-instance step-by-step trace (with explicit table values or residual graph capacities) before proving general correctness. |
| **5. Progressive Fading of Assistance** | Atkinson, Derry, Renkl & Wortham (2000) | Exercises are separated into [`problems.md`](../01-core-tda/divide-and-conquer/exercises/problems.md) (containing progressive hints) and [`solutions.md`](../01-core-tda/divide-and-conquer/exercises/solutions.md) (containing complete proofs and implementations), allowing notebook work with minimal or zero hints first. |
| **6. Deliberate Practice** | Ericsson, Krampe & Tesch-Römer (*Psychological Review*, 1993) | Exercises target specific cognitive bottlenecks: modeling ambiguous constraints, finding tight counterexamples, proving $\Omega(\cdot)$ lower bounds, and designing reductions in the correct direction. |
| **7. Conceptual Understanding** | Rittle-Johnson, Siegler & Alibali (2001) | Every algorithm is introduced through **Why Naive Approaches Fail**, showing the exact structural bottleneck that necessitates the new technique. |
| **8. Self-Explanation** | Chi, Bassok, Lewis, Reimann & Glaser (*Cognitive Science*, 1989) | Proofs highlight the critical step (*"Why does this inequality hold?"*, *"Where did we use submodularity / total unimodularity?"*) so the student explains the role of each hypothesis. |
| **9. Error Analysis** | Kapur (*Instructional Science*, 2014 — Productive Failure) | Every core module includes a dedicated **Limitations, Counterexamples & Flawed Proofs** section dissecting plausible-looking heuristics and bogus reductions (including real errors audited from legacy materials). |
| **10. Cumulative Exercises** | Halpern & Hakel (2003) | Level 4 and Level 5 problems synthesize multiple techniques (e.g., combining binary search with max-flow feasibility, or LP duality with randomized rounding). |
| **11. Transfer of Knowledge** | Barnett & Ceci (*Psychological Bulletin*, 2002) | Problems vary input topologies (sequences, trees, planar graphs, hypergraphs, streaming updates, metric spaces) so students recognize invariant structures across domains. |

---

## 2. Standard 15-Part Teaching Sequence for Core Modules

To ensure pedagogical clarity without rigid boilerplate, core subjects in `00-prerequisites/` and `01-core-tda/` follow a 15-part conceptual arc:

1. **Motivation**: What fundamental computational problem are we trying to solve, and where does it arise?
2. **Mathematical Foundations**: Which formal definitions, algebraic structures, or graph properties govern the problem?
3. **Intuition Through a Small Example**: A concrete 4-to-6 element instance solved by hand to expose the core tension.
4. **Naive Approaches**: Brute-force enumeration or natural greedy heuristics.
5. **Why Naive Approaches Fail**: Explicit counterexamples or combinatorial blowup analysis ($\Omega(2^n)$, $\Omega(n!)$, or unbounded approximation ratio).
6. **Formal Problem Definition**: Input specification, feasible solution space $\mathcal{F}$, and objective function $\min/\max_{x \in \mathcal{F}} f(x)$ or decision predicate.
7. **Algorithmic Model**: Model of computation (Word RAM, comparison model, oracle model, LP relaxation) and key structural invariant.
8. **Algorithm Construction**: Step-by-step derivation of the algorithm and clear pseudocode.
9. **Python Implementation**: Clean, idiomatic, type-annotated Python 3 implementation in `python/`, with zero external framework bloat.
10. **Correctness Proof**: Rigorous mathematical proof (induction, exchange argument, loop invariant, or duality certificate).
11. **Complexity Analysis**: Tight time and auxiliary space bounds ($O, \Omega, \Theta$), distinguishing worst-case, amortized, expected, and pseudo-polynomial bounds.
12. **Limitations and Counterexamples**: Boundary cases where the algorithm fails (e.g., Dijkstra with negative edges, Greedy coin change on non-canonical systems, 0/1 Knapsack when $W = 2^{\Theta(n)}$).
13. **Alternative Approaches**: Trade-offs against competing algorithms (e.g., Edmonds-Karp vs. Dinic vs. Push-Relabel).
14. **Connections with Previous and Future Subjects**: Explicit dependency links backward to `00-prerequisites/` and forward to `02-advanced-tda/`, `03-beyond-tda/`, and `04-research-frontier/`.
15. **Exercises and Research Extensions**: Direct links to the graded exercise collection (`exercises/problems.md` & `solutions.md`) and frontier papers.

---

## 3. Internal Exercise Difficulty Scale (Levels 0 to 5)

All exercises across the repository use a consistent **6-tier internal educational scale (Levels 0–5)**.

> [!IMPORTANT]
> This is an internal pedagogical progression designed for structured study, **not** a universally recognized academic classification. In accordance with Section 6.2 of the repository standards, there is **no `Level 6`**.

| Level | Label | Pedagogical Meaning & Expected Student Activity |
| :---: | :--- | :--- |
| **Level 0** | **Foundational Mechanics & Trace** | Direct manual execution of an algorithm or definition on a small concrete instance (e.g., tracing residual graphs, computing an AVL rotation, or evaluating a recurrence). Verifies that basic definitions are unambiguous. |
| **Level 1** | **Mathematical Modeling** | Translating a concrete problem specification into a formal mathematical model (graph construction, DP state definition, LP constraints, or flow network capacities) and proving basic structural properties. |
| **Level 2** | **Algorithm Construction & Elementary Proofs** | Adapting a canonical paradigm to a new problem variant, proving loop invariants or exchange lemmas by induction, and analyzing time/space complexity. |
| **Level 3** | **Non-Trivial Design & Tight Analysis** | Designing multi-step algorithms (e.g., combining preprocessing, binary search on the answer, and a modified paradigm), constructing non-trivial counterexamples, or proving tight amortized/expected bounds. |
| **Level 4** | **Advanced Techniques, Reductions & Synthesis** | Constructing polynomial-time NP-completeness or fine-grained reductions, proving LP duality / integrality gap bounds, or synthesizing multiple paradigms (e.g., Primal-Dual approximation or Min-Cost Circulation modeling). |
| **Level 5** | **Research-Style Reasoning & Lower Bounds** | Proving information-theoretic, decision-tree, communication, or conditional lower bounds; analyzing approximation barriers; or working through self-contained miniature versions of landmark research papers (STOC/FOCS/SODA level with scaffolded hints). |

### Mandatory Metadata for Every Exercise

Every problem in `exercises/problems.md` and `exercises/solutions.md` includes:
- **Difficulty**: `Level 0` through `Level 5`.
- **Learning Objectives**: What specific skill or theorem the exercise tests.
- **Prerequisites**: Which sections or prior modules are needed.
- **Statement**: Clear, unambiguous mathematical problem formulation.
- **Hints**: Progressive hints in `problems.md` (hidden inside collapsible `<details>` blocks so they are never read accidentally).
- **Complete Solution** (in `solutions.md`): Full mathematical derivation, correctness proof, complexity analysis, Python implementation when computational, and primary references when applicable.

---

## 4. Recommended Physical Notebook Workflow

To maximize retention and proof-writing fluency:

1. **Before Reading a Proof**: Read the theorem statement in `theory/` or `slides/`, close or pause the reveal, and spend 5 minutes testing a $3$-vertex or $4$-element example in your physical notebook to see *why* the theorem should be true and *where* each hypothesis is needed.
2. **Attempting Exercises (`problems.md`)**:
   - Work in your physical notebook with [`exercises/problems.md`](../01-core-tda/divide-and-conquer/exercises/problems.md) open and `solutions.md` closed.
   - Always write down: (a) the formal input/output signature, (b) a small counterexample test against your first naive idea, (c) the key invariant or reduction gadget, and (d) the explicit time/space complexity before opening any hint.
   - Only expand **Hint 1** if stuck for more than 15–20 minutes on Levels 1–3 (or 30 minutes on Levels 4–5).
3. **Auditing Your Own Solution (`solutions.md`)**:
   - When comparing your notebook proof against `exercises/solutions.md`, check specifically:
     - Did your reduction prove **both directions** ($\Phi \in L \iff f(\Phi) \in L'$)?
     - Did your DP complexity bound account for **numeric bit-length** (polynomial vs. pseudo-polynomial)?
     - Did your greedy exchange argument preserve **feasibility** after swapping elements?
4. **Mastery Checklists**: Do not advance from a core topic to its `02-advanced-tda/` counterpart until you can check off every item in the topic's Mastery Checklist without consulting notes.
