# 01.08 — Approximation Algorithms (`01-core-tda/approximation-algorithms/`)

**Module ID**: `01.08`  
**Stage**: [`01-core-tda`](../README.md)  
**Prerequisites**: [`01.02 Greedy Algorithms`](../greedy/README.md), [`01.04 Dynamic Programming`](../dynamic-programming/README.md), [`01.05 Linear Programming`](../linear-programming/README.md), [`01.07 Reductions & Complexity`](../reductions-and-complexity/README.md)  
**Unlocks**: [`01.09 Randomized Algorithms`](../randomized-algorithms/README.md), [`02.12 Parameterized Complexity & FPT`](../../02-advanced-tda/parameterized-algorithms-and-treewidth/README.md), [`04.05 Approximation Algorithms & PCP`](../../04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md)

---

## 1. Module Overview

When exact polynomial-time optimization is ruled out by NP-hardness, **approximation algorithms** provide mathematically certified polynomial-time solutions guaranteed to lie within a provable factor $\alpha$ of the optimal solution $\text{OPT}$. This module explores the foundational paradigms of approximation theory:

- **Lower Bounding Without Solving**: Decomposing unseen optima via matchings, spanning trees, average loads, and LP dual feasibility.
- **The Eight Canonical Pillars**:
  1. **Maximal Matching Vertex Cover**: Oblivious 2-approximation outperforming naive degree heuristics.
  2. **Primal-Dual Weighted Vertex Cover**: Dynamic dual variable growth and complementary slackness.
  3. **Greedy Set Cover**: Cost-effectiveness potential function and the $H_n = \ln n + 1$ harmonic bound.
  4. **Graham's Makespan Scheduling**: List scheduling $(2 - 1/m)$ and LPT $(4/3 - 1/(3m))$ rules.
  5. **Gonzalez Metric $k$-Center**: Farthest-first traversal matching the NP-hard $2 - \epsilon$ threshold.
  6. **Christofides-Serdyukov Metric TSP**: 3/2-approximation coupling MST with minimum-weight perfect matching on odd-degree vertices.
  7. **Knapsack FPTAS**: Value space discretization achieving $(1 - \epsilon) \cdot \text{OPT}$ in $O(n^3/\epsilon)$ time.
  8. **Local Search Max-Cut**: 1-flip neighborhood establishing a 1/2-approximation for maximum cuts.
- **Inapproximability & Hardness Thresholds**: The PCP Theorem, Håstad's 7/8 bound for MAX-3SAT, Dinur–Safra 1.3606 for Vertex Cover, and the Unique Games Conjecture (UGC).

```mermaid
flowchart TD
    OPT["Unseen Optimum OPT"]
    LB1["Matching Bound: |M| <= OPT_VC"]
    LB2["MST Bound: c(T) <= OPT_TSP"]
    LB3["Dual Feasible: b^T y <= OPT_LP"]
    LB4["Average Load: W/m <= OPT_Makespan"]

    LB1 --> VC["Vertex Cover\n(2-Approx)"]
    LB2 --> CHR["Christofides TSP\n(3/2-Approx)"]
    LB3 --> PD["Primal-Dual VC\n(2-Approx)"]
    LB4 --> LPT["LPT Scheduling\n(4/3-Approx)"]
```

---

## 2. File Guide

| File | Description |
| :--- | :--- |
| [`theory/fundamentals.md`](theory/fundamentals.md) | Complete 15-part theoretical treatise covering approximation ratios, classes (FPTAS, PTAS, APX, Log-APX), all 8 pillars, full mathematical proofs, tight counterexamples, and inapproximability. |
| [`exercises/problems.md`](exercises/problems.md) | 16 graded exercises spanning **Levels 0–5**, equipped with progressive `<details>` hints covering Christofides traces, LPT traces, primal-dual on paths, dual fitting, knapsack scaling derivations, and UGC. |
| [`exercises/solutions.md`](exercises/solutions.md) | Comprehensive mathematical solutions, tight ratio constructions, and proofs for all 16 exercises. |
| [`python/approximation_algorithms.py`](python/approximation_algorithms.py) | Pure-Python standard library implementations of all 8 approximation algorithms with automated self-tests. |
| [`references.md`](references.md) | Annotated bibliography of foundational papers (Graham 1966/1969, Ibarra-Kim 1975, Christofides 1976, Chvátal 1979, Goemans-Williamson 1995, Håstad 2001, Khot 2002). |
| [`gaps.md`](gaps.md) | Analysis of curriculum gaps in the undergraduate FIUBA coverage of approximation algorithms. |

---

## 3. Mastery Checklist

Before advancing to [`01.09 Randomized Algorithms`](../randomized-algorithms/README.md) or [`04.05 Approximation Algorithms & PCP`](../../04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md), verify that you can perform each of the following from memory:

- [ ] **Maximal Matching VC 2-Approximation Proof**: Explain why any vertex cover must select at least $|M|$ vertices, why picking both endpoints gives $|C| = 2|M|$, and construct the tight $K_{n, n}$ counterexample.
- [ ] **Christofides $3/2$ Derivation**: Prove $c(T) \le \text{OPT}_{\text{TSP}}$ and $c(M) \le \frac{1}{2} \text{OPT}_{\text{TSP}}$ by shortcutting $H^*$ onto the odd-degree vertices and splitting into two matchings.
- [ ] **Set Cover Cost-Sharing Lemma**: Derive $\sum_{e \in S} c_e \le c(S) H_k$ and explain how dual fitting proves the $H_n$ bound via Weak LP Duality.
- [ ] **Primal-Dual Complementary Slackness**: Formulate the Dual LP of Weighted Vertex Cover, describe how dual variables $y_e$ grow, and prove $\sum_{v \in C} w_v \le 2 \sum_e y_e$.
- [ ] **Knapsack FPTAS Error Budget**: Define $\theta = \frac{\epsilon v_{\max}}{n}$, prove $\sum_{i \in S} v_i \ge (1 - \epsilon) \text{OPT}$, and derive the $O(n^3/\epsilon)$ time complexity.
- [ ] **General TSP Inapproximability**: Prove that if General TSP (without triangle inequality) could be approximated within $f(n)$ for any computable $f$, then $\mathbf{P} = \mathbf{NP}$ via reduction from Hamiltonian Cycle.
