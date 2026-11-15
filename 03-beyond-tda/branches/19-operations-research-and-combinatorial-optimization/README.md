# Branch 19: Algorithmic Operations Research & Combinatorial Optimization

> **Disciplinary Code**: `03.19`  
> **Parent Stage**: Stage 03 (Beyond Theory of Algorithms & The Multiverse)  
> **Classification**: Central Algorithmic Discipline  
> **Divergence Origin**: Core TDA Topic `01.02` (Greedy Algorithms & Matroids), `01.05` (Linear Programming & Polyhedral Duality), and Stage 02 `02.01` (Matroids & Submodular Optimization)  
> **Primary Treatise**: [`../19-operations-research-and-combinatorial-optimization.md`](../19-operations-research-and-combinatorial-optimization.md)  
> **Companion Implementation**: [`submodular_optimization.py`](submodular_optimization.py)  
> **Verification Suite**: `tests/test_all_algorithms.py::TestStage03BeyondTDA::test_submodular_optimization`

---

## 1. Disciplinary Overview & Pedagogical Architecture

Branch 19 investigates the unified continuum connecting continuous mathematical programming (Linear Programming, Interior Point Methods, Polyhedral Duality) and discrete combinatorial optimization (Matroids, Submodular Functions, Network Flows).

The central mathematical unifying principle is **Submodularity**—the discrete analog of convexity:
$$\forall A \subseteq B \subset V, \; \forall e \in V \setminus B: \quad f(A \cup \{e\}) - f(A) \ge f(B \cup \{e\}) - f(B).$$
Submodularity enables two foundational algorithmic regimes:
1. **Submodular Function Minimization (SFM)**: Solvable in **strongly polynomial time** (Schrijver 2000; Iwata-Fleischer-Fujishige 2001) via the **Lovász Extension** $\hat{f}(x)$, which bridges discrete set functions to continuous convex minimization.
2. **Submodular Function Maximization**: While NP-hard, discrete forward greedy achieves a tight $(1 - 1/e) \approx 0.632$ approximation under cardinality constraints (Nemhauser, Wolsey, Fisher 1978). Under arbitrary matroids, the **Continuous Greedy Algorithm** (Vondrák 2008; Călinescu et al. 2011) restores the $(1 - 1/e)$ bound using multilinear relaxations and Pipage rounding.

```mermaid
flowchart TD
    Submodularity["Submodular Optimization: Discrete Convexity"]
    
    subgraph Minimization ["Submodular Minimization (P)"]
        Lovasz["Lovász Extension: Convex Relaxation on [0, 1]^n"]
        BasePolytope["Base Polytope B(f) & Extreme Points"]
        MinNorm["Fujishige's Min-Norm Point Algorithm"]
        StronglyPoly["Strongly Polynomial Time: O(n^7 log^2 n)"]
    end
    
    subgraph Maximization ["Submodular Maximization (NP-hard)"]
        Greedy["Nemhauser-Wolsey Greedy: (1 - 1/e)-Approximation"]
        Lazy["Minoux Lazy Greedy: Max-Heap Acceleration"]
        ContinuousGreedy["Continuous Greedy on Multilinear Extension F(x)"]
        FeigeBarrier["Feige's (1 - 1/e) Hardness Barrier under P != NP"]
    end

    Submodularity --> Minimization
    Submodularity --> Maximization
```

---

## 2. Sub-Branches Directory & Study Roadmap

The study of Operations Research & Combinatorial Optimization is structured into three progressive sub-branches:

| Sub-Branch | Directory | Core Mathematical Objects | Flagship Theorems & Algorithms |
| :--- | :--- | :--- | :--- |
| **19.1 Submodular Optimization & Lovász Extension** | [`01-submodular-optimization-and-lovasz-extension/`](01-submodular-optimization-and-lovasz-extension/README.md) | Base Polytope $B(f)$, Lovász Extension $\hat{f}(x)$ | Lovász convexity equivalence, Minoux Lazy Greedy, strongly polynomial SFM |
| **19.2 Continuous Greedy & Multilinear Relaxations** | [`02-continuous-greedy-and-multilinear-relaxations/`](02-continuous-greedy-and-multilinear-relaxations/README.md) | Multilinear Extension $F(x)$, Matroid Polytope $P(\mathcal{M})$ | Vondrák $(1 - 1/e)$ ODE integration, Pipage / Swap rounding |
| **19.3 Interior Point Methods & Primal-Dual Flows** | [`03-interior-point-methods-and-primal-dual-flows/`](03-interior-point-methods-and-primal-dual-flows/README.md) | Logarithmic barrier, Central Path, Newton decrement | $\tilde{O}(\sqrt{n} \log(1/\varepsilon))$ IPM iterations, almost-linear flow connections |

---

## 3. Companion Implementation & Benchmark Harness

The companion module [`submodular_optimization.py`](submodular_optimization.py) provides verified pure Python standard-library implementations:
- **`MinouxLazyGreedy`**: Priority queue acceleration storing marginal gains and iteration timestamps, dynamically verifying heap top freshness via submodular diminishing returns.
- **`LovaszExtension`**: Exact computation of the piecewise-linear convex extension $\hat{f}(x)$ and subgradient vector generation via Edmonds' sorting permutation.
- **`ContinuousGreedy`**: Numerical ODE integration over the multilinear extension $F(x)$ with simulated sampling of $\nabla F(x)$ and matroid linear optimization.
- **`PrimalDualInteriorPoint`**: Self-contained barrier interior point solver implementing Newton steps and central path following.

Run the test suite:
```bash
python3 -m unittest tests/test_all_algorithms.py -k test_submodular_optimization -v
```

---

## 4. Multi-Level Exercise Curriculum

The branch includes a dedicated multi-level exercise suite spanning Levels 0 through 5:
- **Problem Statements**: [`exercises/problems.md`](exercises/problems.md)
- **Progressive Hints**: [`exercises/hints.md`](exercises/hints.md)
- **Complete Verified Solutions**: [`exercises/solutions.md`](exercises/solutions.md)
- **Student Workspace**: [`workspace/my-solutions/03-beyond-tda/03.19-operations-research-and-combinatorial-optimization.md`](../../../workspace/my-solutions/03-beyond-tda/03.19-operations-research-and-combinatorial-optimization.md)
