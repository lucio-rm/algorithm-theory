# Practical Project 10: Equality Saturation (`egg`-Style E-Graph) & Polyhedral Affine Loop Optimizer

**Identifier**: `10-egraph-and-polyhedral-optimizer`  
**Project Tier**: `Research-oriented`  
**Difficulty**: `Level 5`  
**Estimated Hours**: `16 hours`  
**Stage / Branch Alignment**: [Stage 03 Branch 20 — Compilers & Polyhedral Optimization (`03-compilers`)](../../../03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/README.md) × [Stage 00 — Data Structures (`00-ds`)](../../../00-prerequisites/data-structures/README.md) × [Stage 01 — Linear Programming (`01-lp`)](../../../01-core-tda/linear-programming/README.md) × [Stage 03 Branch 06 — Formal Verification (`03-verif`)](../../../03-beyond-tda/branches/06-formal-verification-and-program-logics/README.md)  
**Two-Month Roadmap Subset**: `Post-Two-Month Track (Weeks 17–24)`  
**Language**: Pure Python 3.10+ standard library only (`fractions`, `dataclasses`, `math`, `typing`)

---

## 1. Problem Statement & Motivation

Optimizing compilers (such as Bytecode Alliance's `Cranelift`, MLIR's `Affine` dialect, LLVM `Polly`, and tensor graph compilers like `Tensat`) must solve two deep structural challenges:
1. **The Phase-Ordering Problem in Term Rewriting**: Applying destructive rewrite rules sequentially (e.g., strength-reducing `x * 2 -> x << 1`) destroys algebraic patterns required by downstream simplifications (such as `(x * 2) / 2 -> x`).
2. **Loop Dependence Legality & Cache-Locality Transformations**: Restructuring nested tensor and stencil loops into cache-resident $B \times B$ tiles requires formally proving that no data dependence $\vec{d}_r = \vec{j} - \vec{i}$ points backward in tiled execution order.

This capstone integrates **Equality Saturation over Congruence-Closed E-Graphs (`EGraph`)** with **Polyhedral Affine Schedule Synthesis & Unimodular Tiling via Exact Rational Simplex (`PolyhedralDependenceSystem`)** in [`src/polyhedral_egraph_engine.py`](src/polyhedral_egraph_engine.py) (with [`src/egraph_polyhedral.py`](src/egraph_polyhedral.py) provided as a compatibility re-export shim).

### System Architecture

```text
+-----------------------------------------------------------------------------------+
|               Middle-End E-Graph & Polyhedral Compiler Pipeline                   |
+-----------------------------------------------------------------------------------+
|                                                                                   |
|  1. Equality Saturation (`egg`)          2. Polyhedral Affine Loop Scheduler      |
|  +----------------------------------+    +-------------------------------------+  |
|  | EGraph                           |    | PolyhedralDependenceSystem          |  |
|  | - Union-Find + Hashcons memo     |    | - Exact Rational Phase-I/II Simplex |  |
|  | - Non-linear Pattern E-Matching  |    |   min ||c||_1  s.t.  c . d_r >= 1   |  |
|  | - Read-then-write saturation     |    | - Farkas Dual Infeasibility Certs   |  |
|  | - Batched Nelson-Oppen rebuild() |    | - Unimodular Skewing & Pluto Tiling |  |
|  | - Bellman-Ford AST extraction    |    |   check_tilable_band (H . d_r >= 0) |  |
|  +----------------------------------+    +-------------------------------------+  |
+-----------------------------------------------------------------------------------+
```

---

## 2. Mathematical Foundations & Algorithms

### 2.1 Nelson–Oppen Congruence Closure & Deferred Batched Rebuilding
An **E-Graph** maintains an equivalence relation $\equiv$ over **E-Nodes** $f(c_1, \dots, c_k)$ partitioned into **E-Classes**, where child IDs $c_i$ are canonical E-Class representatives maintained by a path-compressed Union-Find structure.

**Definition 1 (Congruence Invariant)**: *An E-Graph is congruence-closed iff for all E-Nodes $u = f(a_1, \dots, a_k)$ and $v = f(b_1, \dots, b_k)$:*
$$\big(\forall i \in \{1, \dots, k\}: \mathrm{find}(a_i) = \mathrm{find}(b_i)\big) \implies \mathrm{find}(u) = \mathrm{find}(v).$$

Following Willsey et al. (*POPL* 2021, `egg`), `union(c_1, c_2)` defers upward parent propagation by enqueuing merged roots onto a `worklist`. After each rewrite batch, `rebuild()` processes the worklist to fixed point, re-canonicalizing parent E-Nodes in `memo` and restoring congruence closure (certified by `EGraph.verify_congruence_invariant()`).

### 2.2 Cycle-Safe Minimum-Cost AST Extraction
Equational rules such as commutativity ($a + b = b + a$) and identity introduction ($x = x + 0$) create cycles across E-Classes. Because every operator and leaf has strictly positive base cost $w(\text{op}) > 0$, any minimum-cost AST is acyclic and is computed via bottom-up Bellman–Ford fixed-point relaxation:
$$C^{(t+1)}(c) = \min_{f(c_1, \dots, c_k) \in c} \left( w(f) + \sum_{i=1}^k C^{(t)}(\mathrm{find}(c_i)) \right)$$
converging in at most $|E\text{-Classes}|$ sweeps without recursive cycle overflow.

### 2.3 Polyhedral Causality, Exact Rational Simplex & Farkas Duality
Given a $k$-dimensional loop nest with uniform dependence distance vectors $D = \{\vec{d}_1, \dots, \vec{d}_m\} \subset \mathbb{Z}^k$, a 1D affine schedule $\Theta(\vec{i}) = \vec{c} \cdot \vec{i}$ ($\vec{c} \in \mathbb{Z}^k$) is causally valid iff:
$$\vec{c} \cdot \vec{d}_r \ge 1 \quad \forall \vec{d}_r \in D.$$
Splitting $\vec{c} = \vec{c}^+ - \vec{c}^-$ ($\vec{c}^+, \vec{c}^- \ge \vec{0}$), `find_valid_affine_schedule_simplex()` solves $\min \sum_{j=0}^{k-1} (c_j^+ + c_j^-)$ in exact `fractions.Fraction` arithmetic with Bland's anti-cycling rule:
- **Feasible Case**: Scales $\vec{c}^* \in \mathbb{Q}^k$ by $L = \mathrm{lcm}(\text{denominators}) \ge 1$ to obtain an integer schedule $\vec{c} = L \vec{c}^* \in \mathbb{Z}^k$.
- **Infeasible Case (Farkas' Lemma)**: Extracts an exact rational dual vector $\vec{\lambda} \in \mathbb{Q}_{\ge 0}^m$ certifying:
  $$\vec{\lambda} \ge \vec{0}, \qquad \sum_{r=1}^m \lambda_r \vec{d}_r = \vec{0}, \qquad \sum_{r=1}^m \lambda_r > 0.$$
- **Irigoin–Triolet / Bondhugula–Pluto Band Tilability**: A full-rank hyperplane band $H = (\vec{h}_1, \dots, \vec{h}_k)$ permits rectangular cache tiling iff $\vec{h}_q \cdot \vec{d}_r \ge 0$ for all $q, r$. When an anti-dependence such as $\vec{d} = (1, -1)$ violates rectangular tilability along $\vec{e}_2 = (0, 1)$, `synthesize_skewed_tilable_band()` applies unimodular loop skewing $\vec{h}_q = \vec{e}_q + \alpha_q \vec{h}_1$ until $\vec{h}_q \cdot \vec{d}_r \ge 0$ holds universally.

---

## 3. Evidence-Backed Real-World Relevance

| Organization / System | Deployed Algorithmic Component | Production Engineering Problem Solved | Primary Reference |
| :--- | :--- | :--- | :--- |
| **UW PLSE (`egg`, `Herbie`, `Tensat`)** | Equality saturation with deferred batched `rebuild()` and cost-guided extraction | Resolving compiler phase-ordering in floating-point accuracy rewriting and ML tensor graph substitution | Willsey et al. (*POPL* 2021) |
| **Bytecode Alliance (`Cranelift` / `Wasmtime`)** | Acyclic E-Graphs (`aegraph`) & `ISLE` term-rewriting middle-end optimizer | Verified instruction selection, global value numbering (GVN), and algebraic simplification in WebAssembly compilation | Alliance RFC / Willsey et al. (*POPL* 2021) |
| **LLVM (`Polly`, `MLIR Affine`) & `Pluto`** | Polyhedral dependence analysis, Farkas/Simplex affine schedule synthesis, and loop skewing/tiling | Automatic parallelization and L1/L2 cache locality tiling for dense linear algebra and stencil pipelines | Feautrier (*IJPP* 1992); Bondhugula et al. (*PLDI* 2008) |

**Systems Engineering Trade-Offs**: Exact rational Simplex guarantees soundness for arbitrary dependence cones and zero floating-point schedule violations, whereas production polyhedral compilers (`Pluto`, `MLIR Affine`) also model parameterized symbolic iteration domains ($N$-dependent loop bounds) via Farkas-lemma linearizing projections (`FM`/`PipLib`/`ISL`).

---

## 4. Testing Strategy

Automated verification in [`tests/test_polyhedral_egraph_engine.py`](tests/test_polyhedral_egraph_engine.py) (`TestPolyhedralEGraphEngine`) spans all four [`integrative-project-design`](../../../.agents/skills/integrative-project-design/SKILL.md) tiers:

1. **Smoke / Minimal Inputs**: `test_01_smoke_and_boundary_cases` checks single-leaf AST extraction (`"42"`), 0-rule saturation, empty dependence sets, and `ValueError` validation guards on empty tuples, zero dimensions, mismatched vector lengths, and invalid tiling bounds.
2. **Differential / Oracle Baseline Comparison**: `test_03_equality_saturation_phase_ordering_and_evaluator_oracle` tests `(x * 2) / 2 -> x` and distributive factoring + strength reduction against `eval_expr` across 50 random integer environments; `test_04` tests associative-commutative saturation across 30 random environments.
3. **Boundary & Pathological Cases**: `test_04_commutative_associative_cycles_and_node_budget` verifies cycle-safe extraction under commutative/associative rules and `max_nodes` caps; `test_05` verifies exact Farkas dual extraction on cyclic dependences `[(1,-1), (-1,1), (1,0)]` (redundant `d3` gets `0` dual weight) and zero vector `(0,0)`.
4. **Structural Invariants**: `test_02_nelson_oppen_congruence_closure_and_rebuild` checks congruence violation pre-`rebuild()` and restoration post-`rebuild()` (`f(g(h(a))) == f(g(h(b)))`); `test_06_loop_skewing_and_cache_tiled_execution_order` checks Gauss–Seidel anti-dependence `(1, -1)` fails naive tiling and succeeds with `synthesize_skewed_tilable_band()`, preserving causal order across all 36 points in a $6 \times 6$ domain.

```bash
python3 -B -m unittest discover -s workspace/projects/10-egraph-and-polyhedral-optimizer/tests -p "test_*.py" -v
```

---

## 5. Benchmark Protocol

[`benchmarks/benchmark.py`](benchmarks/benchmark.py) executes two scaling studies with `tracemalloc` peak memory (`KB`):
- **Part 1 — E-Graph Equality Saturation Scaling**: Balanced redundant algebraic ASTs over `num_blocks in {1, 2, 4, 8, 16}` (`15` to `225` AST nodes), tracking E-Classes, E-Nodes, $>3\times$ cost reduction, `Time / (N log2 N)`, and Peak KB.
- **Part 2 — Polyhedral 3D Affine Loop Schedule Synthesis**: Random causally consistent 3D stencil systems with $|D| \in \{5, 15, 30, 45, 60\}$ dependences, verifying causal schedules $\vec{c}^*$, unimodular skewed tilable bands, `Time / |D|^3 (s)`, and Peak KB.

```bash
python3 -B workspace/projects/10-egraph-and-polyhedral-optimizer/benchmarks/benchmark.py
```

---

## 6. Evaluation Criteria & Rubric

Passing requires **100% unit test pass rate** (`6/6` tests) and a total score $\ge 80/100$:

| Criterion | Max Points | Grading Standard |
| :--- | :---: | :--- |
| **Correctness & Algorithmic Invariants** | 35 | Congruence invariant certified after every `rebuild()`; `(x * 2) / 2 -> x` discovered without phase ordering; 100% evaluator oracle parity; Simplex schedules causal and Farkas duals exact in `Fraction`. |
| **Asymptotic & Empirical Scaling** | 25 | E-Graph saturation stays near $O(N \log N)$ with $>3\times$ AST cost reduction; 3D Simplex + Pluto skewing scales smoothly through $\lvert D \rvert=60$ constraints. |
| **Mathematical Documentation & Proofs** | 20 | Clear formulation of congruence closure, positive-weight Bellman–Ford cycle-safety, Simplex variable splitting, Farkas infeasibility duality, and Irigoin–Triolet band tilability ($\vec{h}_q \cdot \vec{d}_r \ge 0$). |
| **Edge Cases & Pure-Python Code Quality** | 20 | Pure Python 3.10+ stdlib only, exact `fractions.Fraction` pivoting with Bland's rule, node-cap termination, and invalid tiling/dimension guards. |
| **Total** | **100** | **Pass threshold: $\ge 80/100$ with zero failing tests** |

---

## 7. Deliverables

- [ ] [`src/polyhedral_egraph_engine.py`](src/polyhedral_egraph_engine.py): Complete `EGraph`, `RewriteRule`, `PolyhedralDependenceSystem`, exact Simplex scheduler, Farkas dual verifier, and skewed tiler.
- [ ] [`src/egraph_polyhedral.py`](src/egraph_polyhedral.py): Compatibility re-export shim preserving backward module imports.
- [ ] [`tests/test_polyhedral_egraph_engine.py`](tests/test_polyhedral_egraph_engine.py): Passing `unittest` suite across all 6 tests.
- [ ] [`benchmarks/benchmark.py`](benchmarks/benchmark.py): Clean exit-0 benchmark log across E-Graph and Polyhedral 3D Simplex scaling.
- [ ] Short research replication note explaining why deferred batched `rebuild()` avoids $O(n^2)$ redundant hashcons updates and why unimodular skewing preserves determinant $\pm 1$.

---

## 8. Skills Demonstrated

- **Algorithmic Skills**: Nelson–Oppen congruence closure, `egg` equality saturation, Bellman–Ford cyclic AST extraction, exact rational Simplex & Farkas duality, unimodular polyhedral skewing and cache tiling.
- **Systems Engineering Skills**: Hashcons canonicalization with Union-Find, read-then-write pattern e-matching, exact rational loop verification, `tracemalloc` scaling instrumentation.
- **Related Engineering Domains**: Optimizing compiler middle-ends, ML tensor graph compilers, polyhedral loop parallelizers, formal equivalence checkers.

---

## 9. Two-Month Roadmap Fit & File Organization

- **Catalog Reference**: [`docs/projects-catalog.md`](../../../docs/projects-catalog.md)
- **Two-Month Schedule Placement**: **Post-Two-Month Track — Phase 3 (Weeks 17–24, Research-oriented Tier)** — advanced compiler optimization capstone integrating Stage 00, Stage 01, and Stage 03 Branch 20.
- **Prerequisites**: [`00-prerequisites/data-structures/`](../../../00-prerequisites/data-structures/README.md) (`00-ds`), [`01-core-tda/linear-programming/`](../../../01-core-tda/linear-programming/README.md) (`01-lp`), [`03-beyond-tda/branches/06-formal-verification-and-program-logics/`](../../../03-beyond-tda/branches/06-formal-verification-and-program-logics/README.md) (`03-verif`), [`03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/`](../../../03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/README.md) (`03-compilers`).

| File | Description |
| :--- | :--- |
| [`src/__init__.py`](src/__init__.py) | Package marker exporting Project 10 modules. |
| [`src/polyhedral_egraph_engine.py`](src/polyhedral_egraph_engine.py) | `EGraph`, `RewriteRule`, `PolyhedralDependenceSystem`, exact rational Simplex scheduler, Farkas verifier, and skewed tiling simulator. |
| [`src/egraph_polyhedral.py`](src/egraph_polyhedral.py) | Compatibility re-export shim forwarding all public symbols from `polyhedral_egraph_engine`. |
| [`tests/test_polyhedral_egraph_engine.py`](tests/test_polyhedral_egraph_engine.py) | 6-group `unittest` suite covering smoke guards, congruence closure, equality saturation, cyclic extraction, Farkas certs, and Gauss–Seidel tiling. |
| [`benchmarks/benchmark.py`](benchmarks/benchmark.py) | 2-part benchmark profiling E-Graph saturation and 3D Simplex + skewed tiling scaling. |

```bash
# Run Project 10 unit tests standalone
python3 -B -m unittest discover -s workspace/projects/10-egraph-and-polyhedral-optimizer/tests -p "test_*.py" -v

# Run Project 10 empirical scaling and memory benchmark
python3 -B workspace/projects/10-egraph-and-polyhedral-optimizer/benchmarks/benchmark.py
```
