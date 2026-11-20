# Project 10: Equality Saturation (`egg`-Style E-Graph) & Polyhedral Affine Loop Optimizer

**Stage Alignment**: Candidate Branch 20 (Compilers & Polyhedral Optimization) $\times$ Stage 00 (Disjoint-Set Union-Find & Congruence Closure) $\times$ Stage 01 Topic 05 (Linear Programming Duality & Exact Rational Simplex)  
**Implementation Language**: Pure Python 3 Standard Library (`fractions`, `dataclasses`, `math`, `typing`)  
**Verification Entrypoint**: `python3 -B -m unittest discover -s workspace/projects/10-egraph-and-polyhedral-optimizer/tests -p "test_*.py" -v`

---

## 1. System Architecture & Algorithmic Synthesis

Modern Optimizing Compilers (such as Bytecode Alliance's `Cranelift`, MLIR's `Affine` dialect, and tensor graph compilers like `XLA` and `Tensat`) must overcome two fundamental obstacles:
1. **The Phase-Ordering Problem in Term Rewriting**: Applying destructive rewrite rules sequentially (e.g., strength-reducing `x * 2 -> x << 1`) can destroy structural patterns needed by downstream algebraic simplifications (such as `(x * 2) / 2 -> x`).
2. **Loop Dependence Legality & Cache-Locality Transformations**: Restructuring nested tensor and stencil loops into cache-resident $B \times B$ tiles requires proving that no data dependence $\vec{d}_r = \vec{j} - \vec{i}$ points backward in tile execution order.

This capstone integrates **Equality Saturation over Congruence-Closed E-Graphs** with **Polyhedral Affine Schedule Synthesis via Exact Rational Simplex**:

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

## 2. Mathematical Foundations & Formal Guarantees

### 2.1 Nelson–Oppen Congruence Closure & Deferred Batched Rebuilding
An **E-Graph** maintains an equivalence relation $\equiv$ over **E-Nodes** $f(c_1, \dots, c_k)$ partitioned into **E-Classes**, where children $c_i$ are canonical E-Class IDs maintained by a path-compressed Union-Find structure.

**Definition 1 (Congruence Invariant)**. *An E-Graph is congruence-closed if for all E-Nodes $u = f(a_1, \dots, a_k)$ and $v = f(b_1, \dots, b_k)$:*
$$\big(\forall i \in \{1, \dots, k\}: \mathrm{find}(a_i) = \mathrm{find}(b_i)\big) \implies \mathrm{find}(u) = \mathrm{find}(v)$$

Following Willsey et al. (*POPL* 2021, `egg`), `union(c_1, c_2)` defers upward parent merges by pushing merged roots onto a `worklist`. At the end of each rewrite batch, `rebuild()` processes the worklist until fixed point, re-canonicalizing parent E-Nodes in `memo` and restoring strict congruence closure (verified by `EGraph.verify_congruence_invariant()`).

### 2.2 Cycle-Safe Minimum-Cost AST Extraction
Equational rules such as commutativity ($a + b = b + a$) and identity introduction ($x = x + 0$) create directed cycles across E-Classes. Because every operator and terminal has strictly positive base cost $w(\text{op}) > 0$, any minimum-cost expression tree is guaranteed to be acyclic and can be computed via bottom-up Bellman–Ford relaxation over canonical E-Classes:
$$C^{(t+1)}(c) = \min_{f(c_1, \dots, c_k) \in c} \left( w(f) + \sum_{i=1}^k C^{(t)}(\mathrm{find}(c_i)) \right)$$
converging in at most $|E\text{-Classes}|$ iterations without recursion errors.

### 2.3 Polyhedral Causality, Exact Rational Simplex & Farkas Duality
Given a $k$-dimensional loop nest with uniform dependence distance vectors $D = \{\vec{d}_1, \dots, \vec{d}_m\} \subset \mathbb{Z}^k$, a 1D affine schedule $\Theta(\vec{i}) = \vec{c} \cdot \vec{i}$ ($\vec{c} \in \mathbb{Z}^k$) is causally valid if and only if:
$$\vec{c} \cdot \vec{d}_r \ge 1 \quad \forall \vec{d}_r \in D$$
Using variable splitting $\vec{c} = \vec{c}^+ - \vec{c}^-$ ($\vec{c}^+, \vec{c}^- \ge \vec{0}$), `find_valid_affine_schedule_simplex()` solves the linear program $\min \sum_{j=0}^{k-1} (c_j^+ + c_j^-)$ in exact `fractions.Fraction` arithmetic with Bland's anti-cycling rule:
- **Feasible Case**: Scales the optimal rational vector $\vec{c}^* \in \mathbb{Q}^k$ by $L = \mathrm{lcm}(\text{denominators}) \ge 1$ to obtain an exact integer schedule $\vec{c} = L \vec{c}^* \in \mathbb{Z}^k$.
- **Infeasible Case (Farkas' Lemma)**: Extracts an exact rational dual vector $\vec{\lambda} \in \mathbb{Q}_{\ge 0}^m$ from the optimal Phase-I objective row certifying:
  $$\vec{\lambda} \ge \vec{0}, \qquad \sum_{r=1}^m \lambda_r \vec{d}_r = \vec{0}, \qquad \sum_{r=1}^m \lambda_r > 0$$
- **Irigoin–Triolet / Bondhugula–Pluto Band Tilability**: A full-rank band of hyperplanes $H = (\vec{h}_1, \dots, \vec{h}_k)$ permits rectangular cache tiling if and only if $\vec{h}_q \cdot \vec{d}_r \ge 0$ for all $q, r$. When an anti-dependence such as $\vec{d} = (1, -1)$ violates rectangular tilability along $\vec{e}_2 = (0, 1)$, `synthesize_skewed_tilable_band()` applies unimodular loop skewing $\vec{h}_q = \vec{e}_q + \alpha_q \vec{h}_1$ so that $\vec{h}_q \cdot \vec{d}_r \ge 0$ for all $r$.

---

## 3. Verified Industrial Deployments

| Organization / System | Deployed Algorithmic Component | Production Engineering Problem Solved | Primary Reference |
| :--- | :--- | :--- | :--- |
| **UW PLSE (`egg` / `egraphs-good`, Herbie, Tensat)** | Equality saturation with deferred batched `rebuild()` and cost-guided extraction | Resolving compiler phase-ordering in floating-point accuracy rewriting and deep learning tensor graph substitution | Willsey et al. (*POPL* 2021) |
| **Bytecode Alliance (`Cranelift` / Wasmtime)** | Acyclic E-Graphs (`aegraph`) and `ISLE` term-rewriting middle-end optimizer | Fast, verified instruction selection, global value numbering (GVN), and algebraic simplification in WebAssembly JIT/AOT compilation | Alliance RFC / Willsey et al. (*POPL* 2021) |
| **LLVM (`Polly`, `MLIR Affine` Dialect) & `Pluto`** | Polyhedral dependence analysis, Farkas/Simplex affine schedule synthesis, and loop skewing/tiling | Automatic parallelization and L1/L2 cache locality tiling of dense linear algebra and image stencil pipelines | Feautrier (*IJPP* 1992); Bondhugula et al. (*PLDI* 2008) |

---

## 4. Package Structure & Verification Commands

```text
workspace/projects/10-egraph-and-polyhedral-optimizer/
├── README.md
├── src/
│   ├── __init__.py
│   ├── polyhedral_egraph_engine.py
│   └── egraph_polyhedral.py
├── tests/
│   └── test_polyhedral_egraph_engine.py
└── benchmarks/
    └── benchmark.py
```

```bash
# Run Project 10 unit tests standalone
python3 -B -m unittest discover -s workspace/projects/10-egraph-and-polyhedral-optimizer/tests -p "test_*.py" -v

# Run Project 10 empirical scaling and memory benchmark
python3 -B workspace/projects/10-egraph-and-polyhedral-optimizer/benchmarks/benchmark.py
```
