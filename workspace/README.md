# Student & Researcher Interactive Workspace (`workspace/`)

Welcome to your dedicated working area inside **`theory-of-algorithms`**.

This workspace is designed specifically for you to solve exercises, draft mathematical derivations, record doubts and emerging questions, and test custom Python algorithms—all without modifying the canonical course materials.

---

## 1. Directory Structure

```text
workspace/
├── README.md                      # This onboarding and workflow guide
│
├── my-solutions/                  # Personal exercise notebooks (see my-solutions/README.md)
│   ├── README.md                  # Full index across all 52 topic notebooks
│   ├── 00-prerequisites/          # Solutions for Stage 00 (00.1 through 00.5)
│   ├── 01-core-tda/               # Solutions for Stage 01 (01.01 through 01.09)
│   ├── 02-advanced-tda/           # Solutions for Stage 02 (02.01 through 02.11)
│   └── 03-beyond-tda/             # 27 Multiverse notebooks (03.01 through 03.27)
│
├── notes-and-questions/           # Conceptual synthesis and inquiry tracking
│   ├── questions-log.md           # Track doubts, unresolved proofs, and breakthroughs
│   ├── intuition-journal.md       # Geometric intuitions, analogies, and conceptual summaries
│   ├── multiverse-inquiry-journal.md # Cross-disciplinary isomorphisms and open conjecture tracking
│   └── exam-prep-cheatsheet.md    # High-yield formulas, invariants, and reduction recipes
│
├── projects/                      # 11 cumulative integrative capstone projects (01–11)
│   └── README.md                  # Portfolio capstone index, industrial links, and test commands
│
└── sandbox/                       # Interactive algorithmic programming lab
    ├── sandbox.py                 # Ready-to-run Python script with repo imports pre-loaded
    └── test_my_solutions.py       # Custom test runner to benchmark your implementations
```

---

## 2. Recommended Study Workflow

```mermaid
flowchart LR
    A["1. Read Theory<br/>(fundamentals.md)"] --> B["2. View Slides<br/>(slides/core-tda/)"]
    B --> C["3. Solve Exercises<br/>(workspace/my-solutions/)"]
    C --> D["4. Code Algorithm<br/>(workspace/sandbox/)"]
    D --> E["5. Compare with Solution<br/>(solutions.md)"]
    E --> F["6. Log Questions/Insights<br/>(notes-and-questions/)"]
```

1. **Read & Absorb**: Study the graduate-level exposition in `01-core-tda/<topic>/theory/fundamentals.md`.
2. **Visualize**: Open the corresponding presentation deck in `slides/core-tda/` in your browser.
3. **Attempt Problems**: Open your template in `workspace/my-solutions/01-core-tda/` and write your proof or trace before looking at `solutions.md`.
4. **Implement & Experiment**: Code the algorithm in `workspace/sandbox/sandbox.py` using `import python as top`.
5. **Verify**: Compare your solution with the canonical proofs in `exercises/solutions.md`.
6. **Synthesize**: Note any unresolved questions or neat geometric intuitions in `workspace/notes-and-questions/`.

---

## 3. Python Sandbox Quickstart

The sandbox is already configured to import all 50+ canonical data structures and algorithms from the root package:

```bash
# Run the sandbox
python3 workspace/sandbox/sandbox.py

# Run your custom test harness
python3 workspace/sandbox/test_my_solutions.py
```

Example in `workspace/sandbox/sandbox.py`:
```python
import sys
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))

import python as top

# Experiment with Dinic's Max-Flow algorithm
g = top.Dinic(vertices_count=4)
g.add_edge(0, 1, 10)
g.add_edge(0, 2, 10)
g.add_edge(1, 2, 1)
g.add_edge(1, 3, 10)
g.add_edge(2, 3, 10)
print("Max Flow:", g.max_flow(source=0, sink=3))
```

---

## 4. Personal Tracking

- **Questions Log** ([`notes-and-questions/questions-log.md`](notes-and-questions/questions-log.md)): Use this whenever a proof step is not obvious or when you want to explore a conjecture.
- **Intuition Journal** ([`notes-and-questions/intuition-journal.md`](notes-and-questions/intuition-journal.md)): Write explanations in your own words. Teaching an algorithm to your future self is the fastest way to achieve mastery.
- **Interactive Dashboard** ([`index.html`](../index.html)): Check off topics as you complete them to track your curriculum progression in real time!
