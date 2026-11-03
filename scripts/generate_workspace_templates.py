#!/usr/bin/env python3
"""
Generate clean, user-friendly markdown templates for student exercise notebooks.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

topics_00 = [
    ("00.1-mathematical-foundations.md", "Mathematical Foundations", "../../../00-prerequisites/mathematical-foundations/exercises/problems.md", "../../../00-prerequisites/mathematical-foundations/exercises/solutions.md"),
    ("00.2-data-structures.md", "Core Data Structures", "../../../00-prerequisites/data-structures/exercises/problems.md", "../../../00-prerequisites/data-structures/exercises/solutions.md"),
    ("00.3-graph-foundations.md", "Graph Foundations", "../../../00-prerequisites/graph-foundations/exercises/problems.md", "../../../00-prerequisites/graph-foundations/exercises/solutions.md"),
    ("00.4-elementary-algorithms.md", "Elementary Algorithms", "../../../00-prerequisites/elementary-algorithms/exercises/problems.md", "../../../00-prerequisites/elementary-algorithms/exercises/solutions.md"),
    ("00.5-diagnostic-exercises.md", "Diagnostic Assessment", "../../../00-prerequisites/diagnostic-exercises/problems.md", "../../../00-prerequisites/diagnostic-exercises/solutions.md"),
]

topics_01 = [
    ("01.01-divide-and-conquer.md", "Divide and Conquer", "../../../01-core-tda/divide-and-conquer/exercises/problems.md", "../../../01-core-tda/divide-and-conquer/exercises/solutions.md"),
    ("01.02-greedy.md", "Greedy Algorithms", "../../../01-core-tda/greedy/exercises/problems.md", "../../../01-core-tda/greedy/exercises/solutions.md"),
    ("01.03-backtracking.md", "Backtracking & Branch-and-Bound", "../../../01-core-tda/backtracking/exercises/problems.md", "../../../01-core-tda/backtracking/exercises/solutions.md"),
    ("01.04-dynamic-programming.md", "Dynamic Programming", "../../../01-core-tda/dynamic-programming/exercises/problems.md", "../../../01-core-tda/dynamic-programming/exercises/solutions.md"),
    ("01.05-linear-programming.md", "Linear Programming & Duality", "../../../01-core-tda/linear-programming/exercises/problems.md", "../../../01-core-tda/linear-programming/exercises/solutions.md"),
    ("01.06-network-flows.md", "Network Flows", "../../../01-core-tda/network-flows/exercises/problems.md", "../../../01-core-tda/network-flows/exercises/solutions.md"),
    ("01.07-reductions-and-complexity.md", "Reductions & Complexity Classes", "../../../01-core-tda/reductions-and-complexity/exercises/problems.md", "../../../01-core-tda/reductions-and-complexity/exercises/solutions.md"),
    ("01.08-approximation-algorithms.md", "Approximation Algorithms", "../../../01-core-tda/approximation-algorithms/exercises/problems.md", "../../../01-core-tda/approximation-algorithms/exercises/solutions.md"),
    ("01.09-randomized-algorithms.md", "Randomized Algorithms", "../../../01-core-tda/randomized-algorithms/exercises/problems.md", "../../../01-core-tda/randomized-algorithms/exercises/solutions.md"),
]

topics_02 = [
    ("02.01-matroid-and-submodular.md", "Matroid & Submodular Optimization", "../../../02-advanced-tda/matroid-and-submodular-optimization/README.md"),
    ("02.02-parameterized-algorithms.md", "Parameterized Algorithms & Treewidth", "../../../02-advanced-tda/parameterized-algorithms-and-treewidth/README.md"),
    ("02.03-convex-hierarchies.md", "Convex Hierarchies, SDP & SoS", "../../../02-advanced-tda/convex-hierarchies-sdp-and-sos/README.md"),
    ("02.04-cutting-planes.md", "Cutting Planes & Lift-and-Project", "../../../02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/README.md"),
    ("02.05-dynamic-flows.md", "Dynamic & Nearly-Linear Flows", "../../../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md"),
    ("02.06-online-algorithms.md", "Online & Learning-Augmented Algorithms", "../../../02-advanced-tda/online-and-learning-augmented-algorithms/README.md"),
    ("02.07-dynamic-graphs.md", "Dynamic Graph Algorithms & Cell-Probe", "../../../02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/README.md"),
    ("02.08-streaming-algorithms.md", "Streaming Algorithms & Linear Sketches", "../../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md"),
    ("02.09-sublinear-algorithms.md", "Sublinear Algorithms & Property Testing", "../../../02-advanced-tda/sublinear-algorithms-and-property-testing/README.md"),
    ("02.10-metric-embeddings.md", "Metric Embeddings (Bourgain & FRT)", "../../../02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md"),
    ("02.11-fine-grained-complexity.md", "Fine-Grained Complexity (3SUM, APSP, SETH)", "../../../02-advanced-tda/fine-grained-complexity/README.md"),
]

topics_03 = [
    ("03.01-algorithmic-game-theory.md", "Algorithmic Game Theory & Mechanism Design", "../../../03-beyond-tda/algorithmic-game-theory/README.md"),
    ("03.02-information-theory.md", "Information Theory & Communication Complexity", "../../../03-beyond-tda/information-theory/README.md"),
    ("03.03-computability-theory.md", "Computability Theory, Infinite Words & Verification", "../../../03-beyond-tda/computability-theory/README.md"),
    ("03.04-evolutionary-algorithms.md", "Evolutionary & Nature-Inspired Algorithms", "../../../03-beyond-tda/evolutionary-algorithms/README.md"),
]


def make_template_15(title: str, prob_link: str, sol_link: str) -> str:
    return f"""# My Solutions: {title}

**Problem Set**: [`problems.md`]({prob_link})  
**Reference Solutions**: [`solutions.md`]({sol_link})  
**Author**: [Your Name / Student ID]  
**Status**: In Progress  

---

## Instructions
1. Write down your mathematical proofs, recurrences, invariants, and step-by-step traces here.
2. For implementation exercises, code and test your solution in [`workspace/sandbox/sandbox.py`](../../sandbox/sandbox.py).
3. Once completed, compare your derivation against [`solutions.md`]({sol_link}) and note any discrepancies or new insights.

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1:
- **My Solution / Trace**:
```text
[Write your step-by-step trace or manual table execution here]
```
- **Self-Audit**:
  - [ ] Base cases verified
  - [ ] Correct invariant maintained

---

## Level 1 — Standard Implementation (1 Problem)

### Exercise 2:
- **My Algorithm Design & Invariants**:
```text
[Describe your loop invariant and asymptotic complexity]
```
- **Python Implementation Link**: [`workspace/sandbox/sandbox.py`](../../sandbox/sandbox.py)

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3:
- **My Solution**:

### Exercise 4:
- **My Solution**:

### Exercise 5:
- **My Solution**:

### Exercise 6:
- **My Solution**:

### Exercise 7:
- **My Solution**:

---

## Level 4 — Rigorous Mathematical Proofs (5 Problems)

### Exercise 8:
- **Theorem / Invariant to Prove**:
- **Proof by Induction / Exchange Argument**:

### Exercise 9:
- **Theorem / Invariant to Prove**:
- **Proof**:

### Exercise 10:
- **Theorem / Invariant to Prove**:
- **Proof**:

### Exercise 11:
- **Theorem / Invariant to Prove**:
- **Proof**:

### Exercise 12:
- **Theorem / Invariant to Prove**:
- **Proof**:

---

## Level 5 — Research Frontier Challenges (3 Problems)

### Exercise 13:
- **Hardness / Lower Bound / SOTA Technique**:
- **Derivation**:

### Exercise 14:
- **Hardness / Lower Bound / SOTA Technique**:
- **Derivation**:

### Exercise 15:
- **Hardness / Lower Bound / SOTA Technique**:
- **Derivation**:

---

## Notes & Reflections
- What was the most challenging insight in this topic?
- What pattern connects this topic to previous modules?
"""


def make_template_advanced(title: str, module_link: str) -> str:
    return f"""# My Solutions & Notes: {title}

**Primary Monograph**: [`README.md`]({module_link})  
**Author**: [Your Name / Student ID]  
**Status**: In Progress  

---

## Instructions
Use this document to work through the graded exercises at the end of [`README.md`]({module_link}), test companion code in [`workspace/sandbox/sandbox.py`](../../sandbox/sandbox.py), and record your research notes.

---

## Exercise Solutions & Proof Derivations

### Exercise 1 (Warmup):
- **Derivation**:

### Exercise 2 (Structural Invariant):
- **Proof**:

### Exercise 3 (Algorithm Extension):
- **Design & Complexity**:

### Exercise 4 (Lower Bound / Hardness):
- **Reduction / Adversary Bound**:

### Exercise 5 (Research Frontier Analysis):
- **Critical Reading & Verification**:

---

## Key Invariants & Summary
- **Primal / Dual Invariants**:
- **Complexity Trade-offs**:
- **Open Conjectures Connected to this Module**:
"""


def main() -> None:
    for fname, title, pl, sl in topics_00:
        path = ROOT / "workspace" / "my-solutions" / "00-prerequisites" / fname
        path.write_text(make_template_15(title, pl, sl), encoding="utf-8")
        print(f"Generated {path.relative_to(ROOT)}")

    for fname, title, pl, sl in topics_01:
        path = ROOT / "workspace" / "my-solutions" / "01-core-tda" / fname
        path.write_text(make_template_15(title, pl, sl), encoding="utf-8")
        print(f"Generated {path.relative_to(ROOT)}")

    for fname, title, ml in topics_02:
        path = ROOT / "workspace" / "my-solutions" / "02-advanced-tda" / fname
        path.write_text(make_template_advanced(title, ml), encoding="utf-8")
        print(f"Generated {path.relative_to(ROOT)}")

    for fname, title, ml in topics_03:
        path = ROOT / "workspace" / "my-solutions" / "03-beyond-tda" / fname
        path.write_text(make_template_advanced(title, ml), encoding="utf-8")
        print(f"Generated {path.relative_to(ROOT)}")

    print("All workspace notebook templates generated successfully!")


if __name__ == "__main__":
    main()
