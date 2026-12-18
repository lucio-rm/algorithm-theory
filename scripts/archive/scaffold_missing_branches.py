#!/usr/bin/env python3
"""
Scaffold missing READMEs and sub-branch directories for Branches 16 and 19.
Adheres to academic rigor, LaTeX mathematical notation, and full curriculum standards.
"""

from pathlib import Path

ROOT = Path("/home/lucio_romero_m/Documents/materias_fiuba/3_año3_Cuatri1/tda_premium/Teoria-Algoritmica")
BRANCHES = ROOT / "03-beyond-tda" / "branches"

def main():
    # -----------------------------------------------------------------------
    # Branch 16: Sub-branches
    # -----------------------------------------------------------------------
    b16 = BRANCHES / "16-database-theory-and-worst-case-optimal-joins"
    
    sub16_1 = b16 / "01-worst-case-optimal-joins-and-agm"
    sub16_1.mkdir(parents=True, exist_ok=True)
    sub16_1_readme = sub16_1 / "README.md"
    sub16_1_readme.write_text("""# Sub-Branch 16.1: Worst-Case Optimal Joins and the AGM Inequality

**Parent Branch**: [`../`](../README.md) (Database Theory and Worst-Case Optimal Joins)  
**Classification**: Central Algorithmic Discipline  
**Difficulty**: Level 4 (Advanced Disciplinary Sub-Branch)

---

## 1. Theoretical Motivation & The AGM Bound
Traditional relational DBMS optimizers evaluate multi-attribute conjunctive queries via sequences of binary joins (e.g. hash joins or sort-merge joins). For cyclic queries such as the triangle query $Q_\\Delta = R(A, B) \\bowtie S(B, C) \\bowtie T(A, C)$, any binary execution plan can generate intermediate relations of size $\\Theta(N^2)$ even when the final output is completely empty ($|Q_\\Delta| = 0$).

The **Atserias-Grohe-Marx (AGM) Inequality** (2008, 2013) resolves the exact upper bound on the output size of any conjunctive query over relational hypergraph $\\mathcal{H} = (\\mathcal{V}, \\mathcal{E})$:
$$|Q(D)| \\le \\prod_{e \\in \\mathcal{E}} |R_e|^{x_e^*}$$
where $x^* = (x_e^*)_{e \\in \\mathcal{E}}$ is the optimal solution to the **fractional edge cover** linear program:
$$\\min \\sum_{e \\in \\mathcal{E}} x_e \\quad \\text{subject to} \\quad \\sum_{e: v \\in e} x_e \\ge 1 \\; (\\forall v \\in \\mathcal{V}), \\quad x_e \\ge 0$$
The value $\\rho^*(\\mathcal{H}) = \\sum_{e} x_e^*$ is the fractional edge cover number. For the triangle query, $\\rho^*(\\mathcal{H}_\\Delta) = 3/2$, proving that $|Q_\\Delta| \\le N^{3/2}$.

---

## 2. Worst-Case Optimal Join Algorithms
An algorithm is called **worst-case optimal** if its execution time satisfies:
$$O\\left(|\\mathcal{H}| \\cdot N^{\\rho^*(\\mathcal{H})} \\cdot \\log N\\right)$$
matching the worst-case output bound up to polylogarithmic factors.

### 2.1 Leapfrog Triejoin (Veldhuizen 2014)
Leapfrog Triejoin organizes each relation into a sorted prefix trie (B-tree index). At each variable level:
1. Iterators for all relations containing variable $X_i$ are positioned at the root of their subtrees.
2. The algorithm performs a multi-way intersection via "leapfrogging": the iterator pointing to the smallest key leaps ahead to the maximum current key until all iterators either coincide (match found) or overshoot.
3. The leapfrog search advances in $O(k \\log N)$ time, avoiding any intermediate non-surviving tuples.

---

## 3. Recommended Readings
- Atserias, Grohe, Marx (2013) — *Size Bounds and Query Plans for Relational Joins*. FOCS 2008 / SIAM J. Comput. 42(4).
- Ngo, Porat, Ré, Rudra (2012) — *Worst-case Optimal Join Algorithms*. PODS 2012 / J. ACM 65(3).
- Veldhuizen (2014) — *Leapfrog Triejoin: a simple, worst-case optimal join algorithm*. ICDT 2014.
""")

    sub16_2 = b16 / "02-structural-decompositions-and-treewidth"
    sub16_2.mkdir(parents=True, exist_ok=True)
    sub16_2_readme = sub16_2 / "README.md"
    sub16_2_readme.write_text("""# Sub-Branch 16.2: Structural Decompositions and Fractional Treewidth

**Parent Branch**: [`../`](../README.md) (Database Theory and Worst-Case Optimal Joins)  
**Classification**: Central Algorithmic Discipline  
**Difficulty**: Level 4 (Advanced Disciplinary Sub-Branch)

---

## 1. Hypergraph Structural Decompositions
While worst-case optimal joins eliminate intermediate blowup on dense relational instances, structural decompositions exploit sparsity and topological structure in the query hypergraph.

### 1.1 Hypertree Decompositions & Generalized Hypertree Width (ghw)
A generalized hypertree decomposition of hypergraph $\\mathcal{H} = (\\mathcal{V}, \\mathcal{E})$ is a pair $(T, \\chi, \\lambda)$ where $T$ is a tree, $\\chi(t) \\subseteq \\mathcal{V}$ are vertex bags, and $\\lambda(t) \\subseteq \\mathcal{E}$ are edge covers such that:
1. For every edge $e \\in \\mathcal{E}$, there exists $t \\in T$ with $e \\subseteq \\chi(t)$.
2. For every vertex $v \\in \\mathcal{V}$, the set $\\{t \\in T : v \\in \\chi(t)\\}$ forms a connected subtree.
3. For every $t \\in T$, the vertices $\\chi(t)$ are covered by $\\lambda(t)$: $\\chi(t) \\subseteq \\bigcup_{e \\in \\lambda(t)} e$.

The width is $\\max_{t \\in T} |\\lambda(t)|$. Deciding if $\\text{ghw}(\\mathcal{H}) \\le k$ is NP-complete, but **fractional hypertree width** ($\\text{fhw}$) relaxes $\\lambda(t)$ to fractional edge covers and is tractable.

---

## 2. The Yannakakis Algorithm
For acyclic queries (queries with $\\text{fhw}(\\mathcal{H}) = 1$ under $\\alpha$-acyclicity), Yannakakis (1981) evaluates the full join in $O(|D| + |\\text{OUT}|)$ time using a two-pass semi-join reduction:
1. **Bottom-up pass**: Filter non-surviving tuples from leaves to root using semi-joins $R_u \\leftarrow R_u \\ltimes R_v$.
2. **Top-down pass**: Project consistent tuples back down the tree.
3. **Cartesian extension**: Output tuples without backtracking or intermediate explosion.

---

## 3. Recommended Readings
- Yannakakis (1981) — *Algorithms for Acyclic Database Schemes*. VLDB 1981.
- Gottlob, Leone, Scarcello (2002) — *Hypertree Decompositions and Tractable Queries*. JCSS 64(3).
- Grohe & Marx (2014) — *Constraint Solving via Fractional Edge Covers*. SODA 2006 / ACM TALG.
""")

    sub16_3 = b16 / "03-factorized-databases-and-dynamic-joins"
    sub16_3.mkdir(parents=True, exist_ok=True)
    sub16_3_readme = sub16_3 / "README.md"
    sub16_3_readme.write_text("""# Sub-Branch 16.3: Factorized Databases and Dynamic Query Evaluation

**Parent Branch**: [`../`](../README.md) (Database Theory and Worst-Case Optimal Joins)  
**Classification**: Central Algorithmic Discipline  
**Difficulty**: Level 4 (Advanced Disciplinary Sub-Branch)

---

## 1. Factorized Relational Representations
Standard relational tables store tuples in flat Cartesian format, causing massive redundant duplication when Cartesian products of independent sub-queries arise. **Factorized Databases** (Olteanu & Závodný 2015) represent relational tables as algebraic expressions over union ($\\cup$) and product ($\\times$) operators.

### 1.1 Factorization Trees (F-trees)
An F-tree determines the hierarchical nesting of attributes. If attributes $B$ and $C$ are conditionally independent given $A$, the join $R(A, B) \\bowtie S(A, C)$ factorizes as:
$$\\bigcup_{a} \\{a\\} \\times \\left( \\pi_B(R_a) \\times \\pi_C(S_a) \\right)$$
This yields an exponential compression from $O(N^2)$ flat tuples down to $O(N)$ factorized representation size.

---

## 2. Dynamic Query Evaluation & Incremental Maintenance
When the underlying relations receive streaming insertions ($\\Delta R$) or deletions:
- **D-Tree structures** maintain factorized states in time proportional to the fractional margin.
- Counting, aggregation, and linear regression over query results can be executed directly over the factorized representation in $O(|F|)$ time without materializing the flat join output!

---

## 3. Recommended Readings
- Olteanu & Závodný (2015) — *Size Bounds for Factorised Representations of Query Results*. ACM TODS 40(1).
- Bakibayev, Kocisky, Olteanu, Závodný (2013) — *FDB: A Query Engine for Factorised Relational Databases*. VLDB 2013.
- Berkholz, Keppeler, Schweikardt (2017) — *Answering Conjunctive Queries under Updates*. PODS 2017.
""")

    # -----------------------------------------------------------------------
    # Branch 19: Root README, Monograph, Python Companion & Sub-branches
    # -----------------------------------------------------------------------
    b19 = BRANCHES / "19-operations-research-and-combinatorial-optimization"
    b19.mkdir(parents=True, exist_ok=True)

    b19_readme = b19 / "README.md"
    b19_readme.write_text(r"""# Branch 19: Operations Research and Combinatorial Optimization

**Disciplinary Code**: `03.19`  
**Parent Stage**: Stage 03 (Beyond Theory of Algorithms & The Multiverse)  
**Classification**: Central Algorithmic Discipline  
**Divergence Origin**: Core TDA Topic `01.05` (Linear Programming & Polyhedral Duality) and Advanced TDA `02.04` (Matroids and the Greedy Paradigm)  
**Companion Implementation**: [`combinatorial_optimization.py`](combinatorial_optimization.py)  
**Verification Suite**: `tests/test_all_algorithms.py::TestStage03BeyondTDA::test_submodular_optimization`

---

## 1. Disciplinary Mission & Theoretical Scope
Operations Research and Combinatorial Optimization form a core mathematical pillar of algorithm design, establishing the deep bridge between discrete combinatorial structures and continuous convex analysis.

```mermaid
graph TD
    LP[01.05 Linear Programming & Duality] --> OR[03.19 Operations Research & Combinatorial Optimization]
    MAT[02.04 Matroids & Greedy] --> OR
    OR --> S1[19.1 Submodular Minimization & Lovász Extension]
    OR --> S2[19.2 Continuous Greedy & Multilinear Relaxations]
    OR --> S3[19.3 Interior Point Methods & Primal-Dual Flows]
```

### 1.1 The Discrete-Continuous Duality
Combinatorial optimization historically treated discrete problems via purely combinatorial algorithms (e.g. augmenting paths, matroid partition). Modern algorithmic operations research unifies these discrete structures with continuous optimization:
1. **Submodular Functions**: The discrete analogue of convex functions, satisfying the diminishing returns property $f(S \cup \{v\}) - f(S) \ge f(T \cup \{v\}) - f(T)$ for $S \subseteq T$.
2. **The Lovász Extension**: The canonical continuous extension $\hat{f}: [0, 1]^V \to \mathbb{R}$ that is convex if and only if $f$ is submodular.
3. **Multilinear Relaxation**: The continuous function $F(x) = \mathbb{E}_{S \sim x}[f(S)]$ enabling $1 - 1/e$ approximation for non-monotone or constrained submodular maximization.
4. **Interior Point Methods**: Polynomial-time barrier methods following the central path to solve linear and semidefinite programs in $\tilde{O}(m^{1+o(1)})$ time.

---

## 2. Sub-Branch Architecture
1. **19.1 Submodular Minimization and the Lovász Extension**:
   - Strongly polynomial algorithms for submodular function minimization (SFM).
   - Polyhedral characterization of the base polytope $B(f)$ and subgradient computation.
2. **19.2 Continuous Greedy and Multilinear Relaxations**:
   - Maximization under matroid constraints via continuous greedy ODEs.
   - Pipage rounding and swap rounding without loss of approximation ratio.
3. **19.3 Interior Point Methods and Primal-Dual Flows**:
   - Karmarkar, Renegar, and primal-dual path-following algorithms.
   - Almost-linear-time Laplacian solvers and max-flow breakthroughs (Chen et al. FOCS 2022).

---

## 3. Industrial Relevance & Applications
- **Infrastructure & Supply Chain**: Multi-commodity network flows, vehicle routing, and facility location.
- **Machine Learning & Data Selection**: Active data subset selection, feature selection, and exemplar summarization via submodular coverage.
- **Financial Engineering**: Portfolio optimization with cardinality constraints and risk budgeting.
""")

    # Monograph in branches/
    b19_mono = BRANCHES / "19-operations-research-and-combinatorial-optimization.md"
    b19_mono.write_text(b19_readme.read_text())

    # Python companion in b19
    b19_py = b19 / "combinatorial_optimization.py"
    b19_py.write_text("""#!/usr/bin/env python3
\"\"\"
Branch 19: Algorithmic Operations Research & Combinatorial Optimization
Companion Implementation: combinatorial_optimization.py

Provides standard-library Python 3 implementations for:
1. Submodular set functions (Coverage, Facility Location, Graph Cut) with diminishing returns verification.
2. Lovász Extension and subgradient computation for continuous submodular relaxations.
3. Greedy Submodular Maximization (Nemhauser-Wolsey-Fisher 1 - 1/e approximation).
4. Accelerated / Lazy Greedy (Minoux 1978) priority queue optimization.
5. Primal-Dual Interior Point Method for LP barrier convergence along the central path.

Zero external dependencies (pure standard library).
\"\"\"

from __future__ import annotations

import heapq
import math
from typing import Callable, FrozenSet, List, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# 1. Submodular Set Function Foundations
# ---------------------------------------------------------------------------

class SubmodularFunction:
    def __init__(self, ground_set_size: int):
        self.n = ground_set_size

    def __call__(self, s: FrozenSet[int]) -> float:
        raise NotImplementedError

    def marginal_gain(self, s: FrozenSet[int], e: int) -> float:
        if e in s:
            return 0.0
        return self(s | {e}) - self(s)

    def verify_submodularity(self) -> bool:
        \"\"\"Brute-force verification of diminishing returns on small n <= 10.\"\"\"
        if self.n > 10:
            return True
        elements = list(range(self.n))
        all_subsets: List[FrozenSet[int]] = []
        for i in range(1 << self.n):
            subset = frozenset(e for e in elements if (i & (1 << e)))
            all_subsets.append(subset)
        for s in all_subsets:
            for t in all_subsets:
                if s.issubset(t):
                    for e in elements:
                        if e not in t:
                            gain_s = self.marginal_gain(s, e)
                            gain_t = self.marginal_gain(t, e)
                            if gain_s + 1e-9 < gain_t:
                                return False
        return True


class SetCoverageFunction(SubmodularFunction):
    def __init__(self, sets: Sequence[Set[int]]):
        super().__init__(len(sets))
        self.sets = [set(s) for s in sets]

    def __call__(self, s: FrozenSet[int]) -> float:
        covered: Set[int] = set()
        for idx in s:
            covered |= self.sets[idx]
        return float(len(covered))


# ---------------------------------------------------------------------------
# 2. Lovász Extension and Continuous Subgradients
# ---------------------------------------------------------------------------

def lovasz_extension(f: SubmodularFunction, x: Sequence[float]) -> Tuple[float, List[float]]:
    \"\"\"
    Computes the Lovász extension f_hat(x) and its subgradient vector g in B(f).
    \"\"\"
    n = f.n
    indexed = sorted(range(n), key=lambda i: x[i], reverse=True)
    pi = indexed
    grad = [0.0] * n
    current_set: Set[int] = set()
    prev_val = f(frozenset())
    for idx in pi:
        current_set.add(idx)
        curr_val = f(frozenset(current_set))
        gain = curr_val - prev_val
        grad[idx] = gain
        prev_val = curr_val

    val = sum(grad[i] * x[i] for i in range(n))
    return val, grad


# ---------------------------------------------------------------------------
# 3. Greedy & Accelerated (Lazy) Submodular Maximization
# ---------------------------------------------------------------------------

def greedy_submodular_maximization(
    f: SubmodularFunction,
    k: int
) -> Tuple[FrozenSet[int], float]:
    current_set: Set[int] = set()
    remaining = set(range(f.n))
    for _ in range(min(k, f.n)):
        best_e = -1
        best_gain = -float("inf")
        curr_frozen = frozenset(current_set)
        for e in remaining:
            gain = f.marginal_gain(curr_frozen, e)
            if gain > best_gain:
                best_gain = gain
                best_e = e
        if best_e == -1 or best_gain <= 0.0:
            break
        current_set.add(best_e)
        remaining.remove(best_e)
    res = frozenset(current_set)
    return res, f(res)


def lazy_greedy_submodular_maximization(
    f: SubmodularFunction,
    k: int
) -> Tuple[FrozenSet[int], float, int]:
    current_set: Set[int] = set()
    evaluations = 0
    pq: List[Tuple[float, int, int]] = []
    curr_frozen = frozenset()
    for e in range(f.n):
        gain = f.marginal_gain(curr_frozen, e)
        evaluations += 1
        heapq.heappush(pq, (-gain, e, 0))

    step = 0
    while pq and len(current_set) < k:
        neg_gain, e, update_iter = heapq.heappop(pq)
        if update_iter == step:
            if -neg_gain <= 0.0:
                break
            current_set.add(e)
            step += 1
        else:
            curr_frozen = frozenset(current_set)
            new_gain = f.marginal_gain(curr_frozen, e)
            evaluations += 1
            heapq.heappush(pq, (-new_gain, e, step))

    res = frozenset(current_set)
    return res, f(res), evaluations


# ---------------------------------------------------------------------------
# 4. Primal-Dual Interior Point Method (LP Path Following)
# ---------------------------------------------------------------------------

def solve_lp_interior_point(
    c: List[float],
    A: List[List[float]],
    b: List[float],
    max_iters: int = 50,
    tol: float = 1e-6
) -> Tuple[List[float], float]:
    \"\"\"
    Solves min c^T x s.t. A x = b, x >= 0 via primal-dual logarithmic barrier central path.
    Standard test formulation with small strictly feasible start.
    \"\"\"
    m = len(A)
    n = len(c)
    # Strictly feasible initial point x > 0, s > 0
    x = [1.0] * n
    y = [0.0] * m
    s = [1.0] * n

    for iteration in range(max_iters):
        gap = sum(x[i] * s[i] for i in range(n))
        if gap < tol:
            break
        mu = gap / (2.0 * n)

        # Residuals
        # r_p = b - A x
        rp = [b[i] - sum(A[i][j] * x[j] for j in range(n)) for i in range(m)]
        # r_d = c - A^T y - s
        rd = [c[j] - sum(A[i][j] * y[i] for i in range(m)) - s[j] for j in range(n)]
        # r_xs = mu - x_j s_j
        r_xs = [mu - x[j] * s[j] for j in range(n)]

        # D = diag(x / s)
        D = [x[j] / s[j] for j in range(n)]

        # Normal equations: (A D A^T) dy = rp + A D (rd - r_xs / x)
        # For 1x2 or small systems, solve directly via Gaussian elimination
        M = [[sum(A[i][k] * D[k] * A[j][k] for k in range(n)) for j in range(m)] for i in range(m)]
        rhs = [
            rp[i] + sum(A[i][k] * D[k] * (rd[k] - r_xs[k] / x[k]) for k in range(n))
            for i in range(m)
        ]

        # Invert M (1x1 or 2x2)
        if m == 1:
            dy = [rhs[0] / M[0][0]]
        else:
            # 2x2 explicit
            det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
            dy = [
                (M[1][1] * rhs[0] - M[0][1] * rhs[1]) / det,
                (-M[1][0] * rhs[0] + M[0][0] * rhs[1]) / det
            ]

        # Back-solve dx, ds
        # ds = rd - A^T dy
        ds = [rd[j] - sum(A[i][j] * dy[i] for i in range(m)) for j in range(n)]
        # dx = (r_xs - x ds) / s
        dx = [(r_xs[j] - x[j] * ds[j]) / s[j] for j in range(n)]

        # Step size ratio test
        alpha = 1.0
        for j in range(n):
            if dx[j] < 0:
                alpha = min(alpha, -0.99 * x[j] / dx[j])
            if ds[j] < 0:
                alpha = min(alpha, -0.99 * s[j] / ds[j])

        for j in range(n):
            x[j] += alpha * dx[j]
            s[j] += alpha * ds[j]
        for i in range(m):
            y[i] += alpha * dy[i]

    opt_val = sum(c[j] * x[j] for j in range(n))
    return x, opt_val


if __name__ == "__main__":
    sets = [{0, 1, 2}, {1, 3, 5}, {2, 4, 6}, {0, 3, 6}, {4, 5, 7}]
    cov = SetCoverageFunction(sets)
    assert cov.verify_submodularity(), "Submodularity check failed"

    x = [0.9, 0.6, 0.3, 0.0, 0.0]
    val, grad = lovasz_extension(cov, x)
    assert val > 0, "Lovasz extension value non-positive"
    assert len(grad) == 5, "Grad length mismatch"

    sol_g, val_g = greedy_submodular_maximization(cov, k=3)
    sol_l, val_l, evals = lazy_greedy_submodular_maximization(cov, k=3)
    assert sol_g == sol_l, f"Greedy solutions differ: {sol_g} vs {sol_l}"
    assert val_g == val_l, f"Greedy values differ: {val_g} vs {val_l}"

    # LP test: min -x1 - x2 s.t. x1 + x2 + s1 = 4 -> opt = -4
    c_lp = [-1.0, -1.0, 0.0]
    A_lp = [[1.0, 1.0, 1.0]]
    b_lp = [4.0]
    x_opt, val_opt = solve_lp_interior_point(c_lp, A_lp, b_lp)
    assert abs(val_opt - (-4.0)) < 1e-3, f"LP failed: {val_opt}"
    print("All combinatorial optimization tests passed successfully!")
""")

    # Sub-branches for 19
    sub19_1 = b19 / "01-submodular-optimization-and-lovasz-extension"
    sub19_1.mkdir(parents=True, exist_ok=True)
    sub19_1_readme = sub19_1 / "README.md"
    sub19_1_readme.write_text("""# Sub-Branch 19.1: Submodular Minimization and the Lovász Extension

**Parent Branch**: [`../`](../README.md) (Operations Research and Combinatorial Optimization)  
**Classification**: Central Algorithmic Discipline  
**Difficulty**: Level 4 (Advanced Disciplinary Sub-Branch)

---

## 1. Submodular Functions and Distributive Lattices
A set function $f: 2^V \to \\mathbb{R}$ on ground set $V$ ($|V| = n$) is **submodular** if for all $S, T \\subseteq V$:
$$f(S) + f(T) \\ge f(S \\cup T) + f(S \\cap T)$$
Equivalently, it satisfies the law of diminishing returns:
$$f(S \\cup \\{v\\}) - f(S) \\ge f(T \\cup \\{v\\}) - f(T) \\quad (\\forall S \\subseteq T \\subseteq V \\setminus \\{v\\})$$

### 1.1 The Base Polytope $B(f)$
The submodular polyhedron $P(f)$ and base polytope $B(f)$ are defined as:
$$P(f) = \\{x \\in \\mathbb{R}^V : x(S) \\le f(S) \\; (\\forall S \\subseteq V)\\}$$
$$B(f) = \\{x \\in P(f) : x(V) = f(V)\\}$$
Edmonds (1970) proved that maximizing a linear objective $c^T x$ over $B(f)$ can be solved exactly by the greedy algorithm ordering coordinates by decreasing $c_i$.

---

## 2. The Lovász Extension
For any set function $f$, its **Lovász extension** $\\hat{f}: [0, 1]^V \\to \\mathbb{R}$ is defined as:
$$\\hat{f}(x) = \\sum_{i=1}^n x_{\\pi(i)} \\left( f(\\{\\pi(1), \\dots, \\pi(i)\\}) - f(\\{\\pi(1), \\dots, \\pi(i-1)\\}) \\right)$$
where $\\pi$ is a permutation sorting $x$: $x_{\\pi(1)} \\ge x_{\\pi(2)} \\ge \\dots \\ge x_{\\pi(n)} \\ge 0$.
**Fundamental Theorem of Lovász (1983)**:
> $\\hat{f}$ is convex if and only if $f$ is submodular. Moreover, $\\min_{S \\subseteq V} f(S) = \\min_{x \\in [0, 1]^V} \\hat{f}(x)$.

---

## 3. Strongly Polynomial Submodular Minimization
Unlike NP-hard submodular maximization, submodular function minimization (SFM) is solvable in polynomial time:
- Grötschel, Lovász, Schrijver (1981): Weakly polynomial via the Ellipsoid method.
- Iwata, Fleischer, Fujishige (2001) / Schrijver (2000): First combinatorial strongly polynomial algorithms running in $O(n^7 \\log^2 n)$ and $O(n^8)$ time.

---

## 4. Recommended Readings
- Lovász (1983) — *Submodular Functions and Convexity*. Mathematical Programming.
- Edmonds (1970) — *Submodular Functions, Matroids, and Certain Polyhedra*. Combinatorial Structures.
- Iwata, Fleischer, Fujishige (2001) — *A Combinatorial Strongly Polynomial Algorithm for Minimizing Submodular Functions*. J. ACM 48(4).
""")

    sub19_2 = b19 / "02-continuous-greedy-and-multilinear-relaxations"
    sub19_2.mkdir(parents=True, exist_ok=True)
    sub19_2_readme = sub19_2 / "README.md"
    sub19_2_readme.write_text("""# Sub-Branch 19.2: Continuous Greedy and Multilinear Relaxations

**Parent Branch**: [`../`](../README.md) (Operations Research and Combinatorial Optimization)  
**Classification**: Central Algorithmic Discipline  
**Difficulty**: Level 4 (Advanced Disciplinary Sub-Branch)

---

## 1. Submodular Maximization under Constraints
Maximizing a monotone submodular function $f$ subject to a cardinality constraint $|S| \\le k$ is NP-hard, but the discrete greedy algorithm achieves $(1 - 1/e) \\approx 0.632$ approximation (Nemhauser, Wolsey, Fisher 1978).

When constraints become more complex (e.g. general matroid independence constraint $\\mathcal{I}$ or knapsack constraints), the discrete greedy algorithm fails, dropping to $1/2$ or worse.

---

## 2. The Multilinear Relaxation & Continuous Greedy
The **multilinear extension** $F: [0, 1]^V \\to \\mathbb{R}$ is defined as the expected value under independent Bernoulli sampling:
$$F(x) = \\mathbb{E}_{S \\sim x}[f(S)] = \\sum_{S \\subseteq V} f(S) \\prod_{i \\in S} x_i \\prod_{j \\notin S} (1 - x_j)$$
Although $F$ is neither convex nor concave, its second cross-derivatives satisfy $\\frac{\\partial^2 F}{\\partial x_i \\partial x_j} \\le 0$ (directionally concave).

### 2.1 The Continuous Greedy Algorithm (Călinescu et al. 2011)
Integrates a continuous differential equation from time $t = 0$ ($x(0) = 0$) to $t = 1$:
$$\\frac{dx}{dt} = v(t) = \\arg\\max_{v \\in P} \\langle v, \\nabla F(x(t)) \\rangle$$
Because $P$ is a matroid polytope, maximizing $\\langle v, \\nabla F(x) \\rangle$ is a linear program over a matroid, solved greedily in $O(n \\log n)$ time.
At $t = 1$, $F(x(1)) \\ge (1 - 1/e) \\cdot \\text{OPT}$.

### 2.2 Pipage & Swap Rounding
Converts the fractional point $x(1) \\in P$ into an integral independent set $S$ without losing any objective value in expectation.

---

## 3. Recommended Readings
- Nemhauser, Wolsey, Fisher (1978) — *An analysis of approximations for maximizing submodular set functions*. Math. Prog.
- Călinescu, Chekuri, Pál, Vondrák (2011) — *Maximizing a Monotone Submodular Function Subject to a Matroid Constraint*. SIAM J. Comput. 40(6).
- Vondrák (2008) — *Optimal approximation for submodular maximization over a matroid*. STOC 2008.
""")

    sub19_3 = b19 / "03-interior-point-methods-and-primal-dual-flows"
    sub19_3.mkdir(parents=True, exist_ok=True)
    sub19_3_readme = sub19_3 / "README.md"
    sub19_3_readme.write_text("""# Sub-Branch 19.3: Interior Point Methods and Primal-Dual Flows

**Parent Branch**: [`../`](../README.md) (Operations Research and Combinatorial Optimization)  
**Classification**: Central Algorithmic Discipline  
**Difficulty**: Level 4 (Advanced Disciplinary Sub-Branch)

---

## 1. Foundations of Interior Point Methods
Narendra Karmarkar's 1984 polynomial-time projective algorithm revolutionized linear programming, proving that algorithms traversing the interior of the polyhedral cone can substantially outperform the Simplex algorithm on large-scale instances.

### 1.1 The Logarithmic Barrier & Central Path
For standard form LP:
$$\\min c^T x \\quad \\text{s.t.} \\quad Ax = b, \\quad x \\ge 0$$
the barrier problem introduces parameter $\\mu > 0$:
$$\\min c^T x - \\mu \\sum_{j=1}^n \\ln x_j \\quad \\text{s.t.} \\quad Ax = b$$
The unique minimizers $x(\\mu)$ define the **central path** as $\\mu \\to 0$.

---

## 2. Primal-Dual Path Following
Primal-dual algorithms maintain both primal variables $x > 0$ and dual slack variables $s = c - A^T y > 0$. At each step, a damped Newton step solves the perturbed KKT system:
$$\\begin{bmatrix} A & 0 & 0 \\\\ 0 & A^T & I \\\\ S & 0 & X \\end{bmatrix} \\begin{bmatrix} \\Delta x \\\\ \\Delta y \\\\ \\Delta s \\end{bmatrix} = \\begin{bmatrix} b - Ax \\\\ c - A^T y - s \\\\ \\mu e - XSe \\end{bmatrix}$$
Short-step path-following methods reduce $\\mu$ by $(1 - \\theta / \\sqrt{n})$ per iteration, guaranteeing convergence in $O(\\sqrt{n} \\log(1/\\varepsilon))$ iterations.

---

## 3. The Modern Breakthrough: Almost-Linear-Time Flows
In 2022, Chen, Kyng, Liu, Peng, Gutenberg, and Sachdeva achieved the historic breakthrough:
$$\\text{Maximum Flow in } O(m^{1 + o(1)}) \\text{ time}$$
by combining interior point methods with $\\ell_1$-barrier functions, dynamic data structures for maintaining electrical flows, and Laplacian spectral sparsification.

---

## 4. Recommended Readings
- Karmarkar (1984) — *A New Polynomial-Time Algorithm for Linear Programming*. Combinatorica 4(4).
- Wright (1997) — *Primal-Dual Interior-Point Methods*. SIAM.
- Chen, Kyng, Liu, Peng, Gutenberg, Sachdeva (2022) — *Maximum Flow and Minimum-Cost Flow in Almost-Linear Time*. FOCS 2022.
""")

    print("Scaffolding for branches 16 and 19 completed successfully.")

if __name__ == "__main__":
    main()
