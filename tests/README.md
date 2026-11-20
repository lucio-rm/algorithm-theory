# Automated Test Suite (`tests/`)

Python `unittest` verification suites covering syntax integrity, Stage 00–03 algorithmic implementations, Stage 04 frontier replications, cumulative capstone projects, universal exercise blocks, and the 145-node curriculum DAG. Pure Python 3 standard library only.

---

## Test Modules

| File | Coverage |
| :--- | :--- |
| [`test_all_algorithms.py`](test_all_algorithms.py) | Master repository test suite comprising 13 `TestCase` classes: `TestPythonSyntax` (repo-wide `py_compile`), `TestDataStructures` (Stage 00), `TestCoreTDAAlgorithms` (Stage 01), `TestDynamicProgrammingSpeedups` (Knuth–Yao, CHT, D&C DP), `TestAlgorithmicGameTheory` (Branch 02), `TestEvolutionaryAlgorithms` (Branch 12), `TestWorkspaceSandbox`, `TestStage02AdvancedAlgorithms` (11 modules), `TestStage03BeyondTDA` (Branches 01–19 + connected monographs), `TestPracticalProjects` (integrative capstones), `TestStage04ResearchFrontier` (frontier replications), `TestCurriculumTools`, and `TestUniversalExerciseVerification` (`scripts/verify_all_exercises.py`). |
| [`test_branches_20_25.py`](test_branches_20_25.py) | `TestBranches20To25` verifying canonical Python modules for Branches 20–25 (compilers/polyhedral e-graphs, IR/BM25/HNSW, algebraic routing/BGP, FMM/AMG/PCG, parallel/cache-oblivious scan & layouts, string SA-IS/BWT/LCE) plus `scripts/validate_master_journey.py` integrity across all 145 DAG nodes and 36 L5/L6 doctoral targets. |

---

## Running Tests

```bash
# Run the full unittest discovery suite
python3 -B -m unittest discover -s tests -v

# Run only Branches 20–25 & Master Journey checks
python3 -B -m unittest tests.test_branches_20_25 -v

# Companion certification validators (see ../scripts/README.md)
python3 -B scripts/validate_structure.py
python3 -B scripts/validate_html.py
python3 -B scripts/validate_master_journey.py
python3 -B scripts/verify_all_exercises.py
```
