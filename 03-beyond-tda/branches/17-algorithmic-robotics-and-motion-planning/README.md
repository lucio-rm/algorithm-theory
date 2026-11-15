# Branch 17: Algorithmic Robotics & Motion Planning

> **Disciplinary Code**: `03.17`  
> **Parent Stage**: Stage 03 (Beyond Theory of Algorithms & The Multiverse)  
> **Classification**: Algorithmic Intensive Neighbor  
> **Divergence Origin**: Core TDA Topic `01.07` (Randomized Algorithms) and Stage 02 `02.08` (Computational Geometry & Topological Data Analysis)  
> **Primary Treatise**: [`../17-algorithmic-robotics-and-motion-planning.md`](../17-algorithmic-robotics-and-motion-planning.md)  
> **Companion Implementation**: [`robotics_motion_planning.py`](robotics_motion_planning.py)  
> **Verification Suite**: `tests/test_all_algorithms.py::TestStage03BeyondTDA::test_robotics_motion_planning`

---

## 1. Disciplinary Overview & Pedagogical Architecture

Branch 17 explores the theoretical foundations and practical algorithmic machinery of motion planning for autonomous physical agents operating in continuous geometric configuration spaces ($\mathcal{C}$-spaces). While classical graph algorithms (such as Dijkstra or A*) solve discrete pathfinding, physical robots face the curse of dimensionality: exact motion planning is PSPACE-hard (Reif 1979), and algebraic boundary calculations require single-exponential $(nd)^{O(k)}$ time via Cylindrical Algebraic Decomposition (Canny 1988).

Modern robotics overcomes this bottleneck through **sampling-based motion planning** (PRM, RRT, RRT*), replacing explicit boundary representations with implicit black-box collision queries and asymptotic geometric rewiring.

```mermaid
flowchart TD
    Init["Start State q_start in C_free"] --> Sample["1. Sample Random State q_rand in C"]
    Sample --> Nearest["2. Nearest Neighbor: q_near = argmin ||v - q_rand||"]
    Nearest --> Steer["3. Bounded Step: q_new = steer(q_near, q_rand, eta)"]
    Steer --> CollCheck{"4. Collision Check (q_near, q_new)?"}
    CollCheck -- Collision --> Sample
    CollCheck -- Free --> NearNeighbors["5. Find Near Neighbors within r_n"]
    NearNeighbors --> ChooseParent["6. Choose Best Parent (Min Cost-to-Come)"]
    ChooseParent --> AddNode["7. Add q_new to Tree"]
    AddNode --> Rewire["8. Rewire Neighbors through q_new"]
    Rewire --> GoalCheck{"Goal Reached?"}
    GoalCheck -- No --> Sample
    GoalCheck -- Yes --> Optimize["Continue Sampling (RRT* Cost Reduction)"]
```

---

## 2. Sub-Branches Directory & Study Roadmap

The study of Algorithmic Robotics is structured into three progressive sub-branches:

| Sub-Branch | Directory | Core Mathematical Objects | Flagship Theorems & Algorithms |
| :--- | :--- | :--- | :--- |
| **17.1 Configuration Spaces & Exact Planning** | [`01-configuration-spaces-and-exact-planning/`](01-configuration-spaces-and-exact-planning/README.md) | Minkowski difference $\mathcal{B} \oplus (-\mathcal{A})$, Lie group $\mathrm{SE}(3)$, semi-algebraic obstacles | Reif's PSPACE-hardness, Canny's $(nd)^{O(k)}$ algebraic silhouette roadmap, exact cell decomposition |
| **17.2 Sampling-Based Motion Planning** | [`02-sampling-based-motion-planning/`](02-sampling-based-motion-planning/README.md) | Voronoi bias, shrinking ball $r_n$, nearest-neighbor $k$-d trees | Probabilistic completeness of RRT, Karaman-Frazzoli asymptotic optimality of RRT* & PRM* |
| **17.3 Kinodynamic Planning & Trajectory Optimization** | [`03-kinodynamic-planning-and-trajectory-optimization/`](03-kinodynamic-planning-and-trajectory-optimization/README.md) | Non-holonomic Pfaffian constraints, Dubins curves, signed distance fields | Chow's Controllability Theorem, Dubins minimal path classification, CHOMP/TrajOpt SQP |

---

## 3. Companion Implementation & Benchmark Harness

The companion module [`robotics_motion_planning.py`](robotics_motion_planning.py) provides verified pure Python standard-library implementations:
- **`RRT` & `RRTStar`**: Sampling-based tree expansion with dynamic $k$-d tree nearest neighbor lookups, metric steering, and local ball rewiring with recursive cost propagation.
- **`DubinsAirplane` / `DubinsCar`**: Analytical computation of canonical Dubins curves (LSL, RSR, LSR, RSL, LRL, RLR) under minimum turning radius constraints.
- **`ExactCellDecomposition`**: 2D polygon Minkowski sum calculation and visibility graph search.

Run the test suite:
```bash
python3 -m unittest tests/test_all_algorithms.py -k test_robotics_motion_planning -v
```

---

## 4. Multi-Level Exercise Curriculum

The branch includes a dedicated multi-level exercise suite spanning Levels 0 through 5:
- **Problem Statements**: [`exercises/problems.md`](exercises/problems.md)
- **Progressive Hints**: [`exercises/hints.md`](exercises/hints.md)
- **Complete Verified Solutions**: [`exercises/solutions.md`](exercises/solutions.md)
- **Student Workspace**: [`workspace/my-solutions/03-beyond-tda/03.17-algorithmic-robotics-and-motion-planning.md`](../../../workspace/my-solutions/03-beyond-tda/03.17-algorithmic-robotics-and-motion-planning.md)
