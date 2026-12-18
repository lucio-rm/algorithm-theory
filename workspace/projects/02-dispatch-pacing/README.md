# Practical Project 02: Real-Time Bipartite Batch Dispatch & Dual-Pacing Marketplace Engine

**Identifier**: `dispatch-pacing-engine`  
**Project Tier**: `Foundational`  
**Difficulty**: `Level 2`  
**Estimated Hours**: `6 hours`  
**Stage / Branch Alignment**: [Stage 01 — Network Flows (`01-flows`)](../../../01-core-tda/network-flows/README.md) × [Stage 01 — Linear Programming (`01-lp`)](../../../01-core-tda/linear-programming/README.md) × [Stage 02 — Online & Learning-Augmented Algorithms (`02-online`)](../../../02-advanced-tda/online-and-learning-augmented-algorithms/README.md)  
**Two-Month Roadmap Subset**: `Included — Mandatory Core (Week 5)`  
**Language**: Pure Python 3.10+ standard library only (zero external dependencies)

---

## 1. Problem Statement & Motivation

Two-sided real-time marketplaces—such as ride-hailing dispatch systems and online ad auctions—must reconcile immediate allocation efficiency against sequential budget exhaustion:
1. **The Myopic Greedy Dispatch Dilemma**: Assigning every incoming `RiderRequest` immediately to the nearest idle `DriverSupply` locks in locally convenient pairings that starve subsequent nearby requests, inflating system-wide pickup ETAs. Grouping supply and demand into discrete 2–5 second spatio-temporal cohorts enables global minimum-weight bipartite assignment via `BipartiteMinCostMatcher`.
2. **Online Budget Pacing**: Sponsored fleet campaigns (`FleetCampaign`) arrive sequentially without knowledge of future arrivals. `DualBudgetPacer` modulates effective assignment costs using primal-dual shadow discounting so budget depletion tracks the campaign horizon without premature exhaustion.

`BatchDispatchEngine` couples both mechanisms: computing Euclidean/urban ETA edge weights scaled by dual pacing multipliers, solving exact cohort assignment, and updating campaign spend.

---

## 2. Mathematical Foundations & Algorithms

1. **Hungarian / Jonker–Volgenant Dual Potential Assignment (`BipartiteMinCostMatcher`)**:
   - **Formulation**: Given $n$ riders and $m$ drivers with cost matrix $C \in \mathbb{R}^{n \times m}$, find a matching $M$ minimizing $\sum_{(i,j) \in M} C_{i,j}$ subject to dual potentials $u_i + v_j \le C_{i,j}$ (complementary slackness guarantees global optimality when $u_i + v_j = C_{i,j}$ on every matched edge).
   - **Complexity**: Runs in $O(n^2 m)$ time ($O(V^3)$ on balanced $n \times n$ cohorts) using $O(m)$ auxiliary slack arrays (`u`, `v`, `p`, `way`, `minv`, `used`) in `dispatch_pacing.py`.

2. **Primal-Dual Online AdWords Budget Pacing (`DualBudgetPacer`)**:
   - **Pacing Function**: Following Mehta, Saberi, Vazirani & Vazirani (*J. ACM* 2007), given spent budget fraction $s = \min(1, \text{spent} / \text{budget}) \in [0, 1]$, the bid/priority multiplier is:
     $$\psi(s) = 1 - e^{s - 1}.$$
   - **Theoretical Guarantee**: Weighting bids/marginal values by $\psi(s)$ balances immediate revenue against remaining budget capacity via the primal-dual online fractional-to-integral trade-off, achieving the tight optimal competitive ratio $1 - 1/e \approx 0.6321$ in the small-bids regime.
   - **Boundary Behavior**: At $0\%$ spend, $\psi(0) = 1 - e^{-1} \approx 0.6321$; at $100\%$ spend, $\psi(1) = 1 - e^0 = 0.0$ (with `BatchDispatchEngine.match_cohort` clamping denominator `max(0.1, multiplier)` to avoid division by zero while deprioritizing depleted sponsors).

---

## 3. Evidence-Backed Real-World Relevance

| Organization / System | Engineering Domain | Documented Deployment & Verifiable Public Reference |
| :--- | :--- | :--- |
| **Uber (`DISCO` Marketplace Dispatch)** | Ride-Hailing & Spatio-Temporal Mobility | Accumulates pending trip requests and idle drivers into rolling 2–5 second geographical cohorts (using `S2`/`H3` spatial indices) and solves global bipartite matching rather than myopic greedy assignment to reduce system-wide pickup ETAs; later iterations layer Reinforcement Learning MDP value estimates onto bipartite edge weights (Uber Engineering Blog). |
| **Google & Meta (AdWords / Auction Pacing)** | Online Advertising & Sponsored Auctions | Employs primal-dual budget pacing multipliers and shadow prices over remaining campaign budgets to smooth advertiser spend across auction streams, grounded in the Mehta–Saberi–Vazirani–Vazirani competitive framework (Mehta et al., *J. ACM* 2007). |
| **DoorDash Engineering (Evolution from Bipartite Matching to MIP)** | Multi-Order Food Delivery Dispatch | Documented transitioning *away* from 1-to-1 bipartite matching / Hungarian assignment toward **Mixed-Integer Programming (MIP) solved via Gurobi** specifically because 1-to-1 bipartite matching cannot express multi-order route batching (bundling 2+ deliveries per Dasher) or restaurant prep-time windows (*Next-Generation Optimization for Dasher Dispatch at DoorDash*, Feb 2020; *Using ML and Optimization to Solve DoorDash's Dispatch Problem*, Aug 2021). |

**Systems Engineering Trade-Offs**: Exact $O(V^3)$ Hungarian matching excels on 1-to-1 urban micro-cohorts ($50 \times 50$ or $100 \times 100$ in single-digit milliseconds), whereas multi-stop routing, capacity constraints, and restaurant preparation windows break pure bipartite structure and necessitate network flows or MIP solvers (`Gurobi`, `HiGHS`).

**Primary Literature**:
- Kuhn, H. W. (1955). *The Hungarian method for the assignment problem*. Naval Research Logistics Quarterly, 2(1–2), 83–97.
- Mehta, A., Saberi, A., Vazirani, U., & Vazirani, V. (2007). *AdWords and generalized online matching*. Journal of the ACM, 54(5), Article 22.
- DoorDash Engineering (2020, 2021). *Next-Generation Optimization for Dasher Dispatch at DoorDash*; *Using ML and Optimization to Solve DoorDash's Dispatch Problem*.

---

## 4. Testing Strategy

Automated verification in [`test_dispatch_pacing.py`](test_dispatch_pacing.py) (`TestDispatchPacing`) maps to the four [`integrative-project-design`](../../../.agents/skills/integrative-project-design/SKILL.md) tiers:

1. **Smoke / Minimal Inputs**: `test_batch_dispatch_cohort` validates end-to-end 2-rider $\times$ 2-driver `BatchDispatchEngine.match_cohort` execution and budget accounting (`spent_budget > 0`). *(Recommended student extension: add explicit empty rider/driver lists and asymmetric $n \ne m$ cohorts.)*
2. **Differential / Oracle Baseline Comparison**: `test_hungarian_matching_optimality` verifies `BipartiteMinCostMatcher` recovers the exact brute-force optimum (`10.0` across 3 pairs) on a non-greedy $3 \times 3$ cost matrix where greedy row-minimum selection fails.
3. **Boundary & Pathological Cases**: `test_dual_pacing_multiplier_decay` checks the boundary spend points $s = 0$ ($\psi(0) = 1 - e^{-1}$) and $s = 1$ ($\psi(1) = 0.0$); `BipartiteMinCostMatcher` handles empty matrices (`return 0.0, []`) and high-cost sentinel edges (`cost < 1e8`).
4. **Structural Invariants**: Verifies matching cardinality (`len(pairs) == min(n, m)` when costs $< 10^8$), monotonic decay of $\psi(s)$ with spend, and exact spend accumulation after cohort matching.

```bash
python3 -B -m unittest workspace/projects/02-dispatch-pacing/test_dispatch_pacing.py -v
```

---

## 5. Benchmark Protocol

[`benchmark.py`](benchmark.py) measures cohort matching wall-clock latency (`ms`) and average pickup distance (`km`) across scaling urban grid sizes $n \in \{10, 25, 50, 100\}$ inside a $10\text{ km} \times 10\text{ km}$ coordinate box (`seed=42`), checking SLA adherence ($< 100\text{ ms}$) across $O(n^3)$ Hungarian assignment.

```bash
python3 -B workspace/projects/02-dispatch-pacing/benchmark.py
```

---

## 6. Evaluation Criteria & Rubric

Passing requires **100% unit test pass rate** (`3/3` baseline tests) and a total score $\ge 80/100$:

| Criterion | Max Points | Grading Standard |
| :--- | :---: | :--- |
| **Correctness & Algorithmic Invariants** | 35 | Hungarian dual potentials satisfy $u_i + v_j \le C_{i,j}$ and exact optimum on non-greedy matrices; `DualBudgetPacer` matches $\psi(s) = 1 - e^{s-1}$; `BatchDispatchEngine` updates campaign spend cleanly. |
| **Asymptotic & Empirical Scaling** | 25 | $O(V^3)$ Hungarian runtime verified up to $100 \times 100$ cohorts well under the real-time dispatch SLA; clean benchmark execution. |
| **Mathematical Documentation & Proofs** | 20 | Accurate explanation of LP duality / complementary slackness in Hungarian matching, Mehta et al. $1 - 1/e$ competitive pacing intuition, and 1-to-1 bipartite vs. MIP expressiveness limits. |
| **Edge Cases & Pure-Python Code Quality** | 20 | Pure Python 3.10+ stdlib only, type-annotated dataclasses, clean handling of empty inputs, zero-budget campaigns (`total_budget <= 0`), and rectangular $n \ne m$ matrices. |
| **Total** | **100** | **Pass threshold: $\ge 80/100$ with zero failing tests** |

---

## 7. Deliverables

- [ ] [`dispatch_pacing.py`](dispatch_pacing.py): Complete `BipartiteMinCostMatcher`, `DualBudgetPacer`, and `BatchDispatchEngine` implementation.
- [ ] [`test_dispatch_pacing.py`](test_dispatch_pacing.py): Automated `unittest` suite verifying matching optimality, dual pacing decay, and cohort dispatch.
- [ ] [`benchmark.py`](benchmark.py): Cohort scaling output log (`10x10` through `100x100`).
- [ ] Brief design note contrasting 1-to-1 bipartite batch matching (Hungarian) vs. multi-order route batching (MIP) in delivery dispatch.

---

## 8. Skills Demonstrated

- **Algorithmic Skills**: Primal-dual minimum-cost bipartite matching (Hungarian method), online competitive analysis, shadow price modulation, spatio-temporal cohort optimization.
- **Systems Engineering Skills**: Real-time dispatch latency budgeting, stateful campaign budget accounting, geographic distance approximation, reproducible cohort simulation.
- **Related Engineering Domains**: Marketplace optimization, ad-tech auction pacing infrastructure, quantitative operations research systems.

---

## 9. Two-Month Roadmap Fit & File Organization

- **Catalog Reference**: [`docs/projects-catalog.md`](../../../docs/projects-catalog.md)
- **Two-Month Schedule Placement**: **Week 5** (`mandatory_core` across `3h`, `4h`, `5h`, and `6h` daily workload scenarios), scheduled immediately after completing `01-flows`, `01-lp`, and `02-online`.
- **Prerequisites**: [`01-core-tda/network-flows/`](../../../01-core-tda/network-flows/README.md) (`01-flows`), [`01-core-tda/linear-programming/`](../../../01-core-tda/linear-programming/README.md) (`01-lp`), [`02-advanced-tda/online-and-learning-augmented-algorithms/`](../../../02-advanced-tda/online-and-learning-augmented-algorithms/README.md) (`02-online`).

| File | Purpose |
| :--- | :--- |
| [`dispatch_pacing.py`](dispatch_pacing.py) | Core engine with `RiderRequest`, `DriverSupply`, `FleetCampaign`, `BipartiteMinCostMatcher`, `DualBudgetPacer`, and `BatchDispatchEngine`. |
| [`test_dispatch_pacing.py`](test_dispatch_pacing.py) | Unit tests verifying Hungarian optimality, Mehta et al. pacing decay, and cohort dispatch spend tracking. |
| [`benchmark.py`](benchmark.py) | Latency benchmark evaluating `10x10` to `100x100` cohort matching against real-time SLAs. |

```bash
# Execute unit tests
python3 -B -m unittest workspace/projects/02-dispatch-pacing/test_dispatch_pacing.py -v

# Execute performance benchmark
python3 -B workspace/projects/02-dispatch-pacing/benchmark.py
```
