# Practical Project 2: Real-Time Bipartite Batch Dispatch & Dual-Pacing Marketplace Engine

**Identifier**: `dispatch-pacing-engine`  
**Paradigms**: Minimum Weight Bipartite Matching, Primal-Dual Linear Programming, Online Budget Pacing, Cohort Queueing  
**Standard**: AGENTS.md Rules 3, 10 & integrative-project-design Protocol  
**Language**: Pure Python 3 standard library (zero external dependencies)

---

## 1. Problem Statement & Motivation

Industrial multi-sided marketplaces (such as ride-hailing dispatch at Uber or ad auctions at Google/Meta) must solve two tightly coupled allocation problems in real time:
1. **Batch Bipartite Matching**: Overcoming the "myopic greedy dispatch dilemma" by accumulating riders and drivers into discrete 2–5 second cohorts and finding the global minimum-weight bipartite matching via the Hungarian algorithm.
2. **Primal-Dual Budget Pacing**: Throttling fleet campaign expenditure using shadow prices ($\lambda_j$) from the dual LP, achieving the optimal $1 - 1/e \approx 0.632$ competitive ratio established by Mehta et al. (2007).

---

## 2. Verified Industrial Systems Deployments

| Organization / System | Engineering Domain | Algorithmic Deployment & Verified Public Reference |
| :--- | :--- | :--- |
| **Uber (Marketplace Dynamic Dispatch)** | Ride-Hailing & Mobility Allocation | Replaced greedy first-come-first-served dispatch with 2–5 second spatio-temporal batch matching using minimum-cost bipartite graph algorithms to maximize global network efficiency and reduce wait times (Uber Engineering Blog 2018/2021). |
| **Google & Meta (AdWords / Sponsored Search)** | Digital Advertising Marketplaces | Utilizes primal-dual online budget pacing to dynamically modulate bid multipliers based on remaining advertiser campaign budgets, achieving the optimal $1 - 1/e \approx 0.632$ competitive ratio (Mehta et al., *J. ACM* 2007). |
| **DoorDash & Deliveroo (On-Demand Delivery)** | Logistics Batching & Courier Assignment | Evaluates multi-order pickup and dropoff bundles in rolling batch intervals, solving min-cost bipartite matchings to minimize food delivery transit times. |

## 3. Engineering Roles & Core Technical Skills

- **Target Engineering Roles**: Marketplace Optimization Engineer, Quantitative Operations Research Scientist, Ad Auction Infrastructure Engineer.
- **Required Core Technical Skills**: Primal-Dual Linear Programming, Hungarian / Kuhn-Munkres Bipartite Matching, Competitive Analysis, Shadow Price Extraction, Real-Time SLA Budgeting, Low-Latency Graph Construction.

---

## 4. File Organization

| File | Purpose |
| :--- | :--- |
| [`dispatch_pacing.py`](dispatch_pacing.py) | Core engine with `BipartiteMinCostMatcher`, `DualBudgetPacer`, and `BatchDispatchEngine`. |
| [`test_dispatch_pacing.py`](test_dispatch_pacing.py) | Unit tests verifying matching optimality and pacing multipliers. |
| [`benchmark.py`](benchmark.py) | Latency benchmark evaluating 10x10 to 100x100 cohort matching against the production SLA. |

---

## 5. Running Tests and Benchmarks

```bash
# Execute unit tests
python3 -m unittest workspace/projects/02-dispatch-pacing/test_dispatch_pacing.py

# Execute performance benchmark
python3 workspace/projects/02-dispatch-pacing/benchmark.py
```
