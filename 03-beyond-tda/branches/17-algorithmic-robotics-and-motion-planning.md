# Branch 17: Algorithmic Robotics & Motion Planning

**Disciplinary Code**: `03.17`  
**Parent Stage**: Stage 03 (Beyond Theory of Algorithms & The Multiverse)  
**Classification**: Algorithmic Intensive Neighbor  
**Divergence Origin**: Core TDA Topic `01.07` (Randomized Algorithms) and Stage 02 `02.08` (Computational Geometry & Topological Data Analysis)  
**Companion Implementation**: [`robotics_motion_planning.py`](robotics_motion_planning.py)  
**Verification Suite**: `tests/test_all_algorithms.py::TestStage03BeyondTDA::test_robotics_motion_planning`

---

## 1. Stage A — Intuition & The Computational Bottleneck

### 1.1 The Curse of Dimensionality in Physical Space
In classical computer science, pathfinding on discrete graphs (such as road networks or grids) is solved via Dijkstra's algorithm in $O(|E| + |V| \log |V|)$ or A* heuristic search. However, a physical robotic system (such as an autonomous vehicle, a 7-degree-of-freedom surgical arm, or a humanoid biped) does not live on a discrete graph. It operates in a continuous, high-dimensional **Configuration Space ($\mathcal{C}$-space)**.

The fundamental dilemma of motion planning is that:
1. The robot is an articulated geometric body with $k$ degrees of freedom ($\mathcal{C} \subset \mathbb{R}^k$ or a smooth Lie manifold $\text{SE}(3) \times \mathbb{R}^p$).
2. Obstacles exist in physical workspace $\mathcal{W} \subset \mathbb{R}^3$, but the robot must plan in $\mathcal{C}$-space, where obstacles become complicated, high-degree non-linear semi-algebraic varieties ($\mathcal{C}_{\text{obs}}$).
3. **Exact motion planning is PSPACE-hard** (Reif, 1979). Constructing the explicit boundary of $\mathcal{C}_{\text{obs}}$ via Cylindrical Algebraic Decomposition (CAD) requires time $(n \cdot d)^{O(k)}$ (Canny, 1988), which becomes computationally impossible for $k \ge 5$.

### 1.2 The Core Algorithmic Idea: Sampling-Based Motion Planning
Rather than attempting to calculate the astronomical algebraic boundaries of $\mathcal{C}_{\text{obs}}$, **sampling-based algorithms** (PRM, RRT, RRT*) probe the space using a black-box collision checker:
1. **Implicit Space Representation**: The algorithm treats $\mathcal{C}$ as a continuous measure space, generating random sample points $q_{\text{rand}} \in \mathcal{C}$ and checking feasibility with ray-casting or GJK distance queries.
2. **Voronoi Bias (RRT)**: Uniform sampling naturally pulls the tree expansion towards the largest unexplored regions (the largest Voronoi cells of the tree vertices).
3. **Asymptotic Optimality (RRT*)**: By locally rewiring tree connections inside a shrinking ball $r_n = \gamma (\frac{\log n}{n})^{1/d}$, RRT* guarantees almost-sure convergence to the globally optimal shortest trajectory.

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

## 2. Stage B — Small Worked Numerical Example

Consider a point robot in a 2D configuration space $\mathcal{C} = [0, 10] \times [0, 10]$ with step size $\eta = 2.0$.
Start configuration: $q_{\text{start}} = (1, 1)$.
Goal configuration: $q_{\text{goal}} = (9, 9)$.
Circular obstacle centered at $c = (5, 5)$ with radius $r = 2.0$.

### Iteration 1: Random Sample $q_{\text{rand}} = (7, 1)$
1. Nearest neighbor in tree $\{q_{\text{start}}\}$ is $q_{\text{near}} = (1, 1)$.
2. Vector from $q_{\text{near}}$ to $q_{\text{rand}}$: $v = (7 - 1, 1 - 1) = (6, 0)$.
3. Distance $d = \|v\|_2 = 6.0 > \eta = 2.0$.
4. Steer step: $q_{\text{new}} = (1, 1) + 2.0 \cdot (1, 0) = (3, 1)$.
5. Collision check for segment $(1, 1) \to (3, 1)$: distance to center $(5, 5)$ along this segment is $\ge \sqrt{(5-3)^2 + (5-1)^2} = \sqrt{4 + 16} = \sqrt{20} \approx 4.47 > r = 2.0$. Collision-free!
6. Add $q_{\text{new}} = (3, 1)$ to tree with parent $(1, 1)$ and cost $c = 2.0$.

### Iteration 2: Random Sample $q_{\text{rand}} = (3, 5)$
1. Compare distances from $q_{\text{rand}} = (3, 5)$:
   - To $(1, 1)$: $\sqrt{(3-1)^2 + (5-1)^2} = \sqrt{4 + 16} = \sqrt{20} \approx 4.47$.
   - To $(3, 1)$: $\sqrt{(3-3)^2 + (5-1)^2} = \sqrt{16} = 4.0$.
   Nearest is $q_{\text{near}} = (3, 1)$.
2. Vector $v = (3 - 3, 5 - 1) = (0, 4)$, distance $4.0 > \eta = 2.0$.
3. Steer step: $q_{\text{new}} = (3, 1) + 2.0 \cdot (0, 1) = (3, 3)$.
4. Collision check for segment $(3, 1) \to (3, 3)$:
   Distance from center $(5, 5)$ to $(3, 3)$ is $\sqrt{(5-3)^2 + (5-3)^2} = \sqrt{8} \approx 2.828 > r = 2.0$. Collision-free!
5. Add $q_{\text{new}} = (3, 3)$ with parent $(3, 1)$ and cost $c = 2.0 + 2.0 = 4.0$.

### Iteration 3: Rewiring Step (RRT*)
Suppose a later sample $q_{\text{new}} = (2.5, 2.5)$ is added directly connected to $(1, 1)$ with cost $\text{dist}((1, 1), (2.5, 2.5)) = \sqrt{1.5^2 + 1.5^2} = \sqrt{4.5} \approx 2.12$.
Neighbor $(3, 3)$ currently has cost $4.0$ via $(3, 1)$.
Check cost through $(2.5, 2.5)$:
$$c((2.5, 2.5)) + \text{dist}((2.5, 2.5), (3, 3)) = 2.12 + \sqrt{0.5^2 + 0.5^2} = 2.12 + 0.707 = 2.827 < 4.0$$
Since $2.827 < 4.0$ and segment is collision-free, **rewire** $(3, 3)$'s parent to $(2.5, 2.5)$! The tree path cost drops from $4.0$ to $2.827$.

---

## 3. Stage C — Visual Walkthrough & State Trace

```
========================================================================================
CONFIGURATION SPACE RRT* EXPLORATION & REWIRING TRACE
========================================================================================

(10,10) ┌────────────────────────────────────────────────────────┐
        │                                                        │
        │                                          [Goal: (9,9)] │
        │                                                        │
        │                        ████████                        │
        │                      ██ Circular ██                    │
        │                      ██ Obstacle ██                    │
        │                        ████████                        │
        │                                                        │
        │                  (3,3)                                 │
        │                   ▲                                    │
        │                   │ (Rewired: 2.83)                    │
        │             (2.5, 2.5)                                 │
        │              ▲                                         │
        │             ╱                                          │
        │  (1,1) ────┴──────────► (3,1)                          │
  (0,0) └────────────────────────────────────────────────────────┘
```

---

## 4. Stage D — Necessary Mathematical Foundations

### 4.1 Topology of Configuration Spaces
Let a robot $\mathcal{A}$ be a compact rigid or articulated body in workspace $\mathcal{W} \subset \mathbb{R}^3$.
A **configuration** $q$ is a minimal specification of the position of every point on $\mathcal{A}$.
The configuration space $\mathcal{C}$ is a smooth, compact differentiable manifold, generally non-Euclidean:
$$\mathcal{C} = \mathbb{R}^3 \times \text{SO}(3) \cong \text{SE}(3) \quad (\text{for a 3D rigid body})$$
$$\mathcal{C} = \mathbb{T}^k = S^1 \times \dots \times S^1 \quad (\text{for a $k$-revolute joint arm})$$
Given obstacles $\mathcal{O}_1, \dots, \mathcal{O}_m \subset \mathcal{W}$, the **configuration obstacle space** is:
$$\mathcal{C}_{\text{obs}} = \{ q \in \mathcal{C} : \mathcal{A}(q) \cap \left( \bigcup_{i=1}^m \mathcal{O}_i \right) \ne \emptyset \}$$
The open set of collision-free configurations is $\mathcal{C}_{\text{free}} = \mathcal{C} \setminus \mathcal{C}_{\text{obs}}$.

### 4.2 Measure Theory & Probabilistic Completeness
A planning algorithm is **probabilistically complete** if for any robustly solvable problem instance (where there exists a collision-free path with clearance $\delta > 0$):
$$\lim_{n \to \infty} \mathbb{P}(\text{Algorithm finds a path after $n$ iterations}) = 1$$
It is **asymptotically optimal** if the cost of the returned path $c(\sigma_n)$ satisfies:
$$\mathbb{P}\left( \lim_{n \to \infty} c(\sigma_n) = c^* \right) = 1$$

---

## 5. Stage E — Formal Problem Model

### 5.1 Basic Path Planning Problem
Given configuration space $\mathcal{C}$, obstacle region $\mathcal{C}_{\text{obs}}$, start configuration $q_{\text{start}} \in \mathcal{C}_{\text{free}}$, and goal region $\mathcal{X}_{\text{goal}} \subset \mathcal{C}_{\text{free}}$:
Find a continuous curve $\sigma: [0, 1] \to \mathcal{C}_{\text{free}}$ such that:
$$\sigma(0) = q_{\text{start}}, \quad \sigma(1) \in \mathcal{X}_{\text{goal}}$$
minimizing path length $\mathcal{L}(\sigma) = \int_0^1 \|\dot{\sigma}(t)\|_2 \, dt$.

---

## 6. Stage F — Algorithmic Construction & Loop Invariants

### 6.1 Algorithm: Optimal Rapidly-exploring Random Tree (RRT*)
```python
def rrt_star(q_start, q_goal, max_iter, eta, gamma):
    """
    Preconditions:
      - q_start, q_goal in C_free
      - eta > 0 (step size), gamma > gamma* (connection constant)
    Postconditions:
      - Returns path sigma from q_start to q_goal
      - Cost converges almost surely to optimal path cost c* as max_iter -> inf.
    """
    V = {q_start}; E = {}
    cost[q_start] = 0.0

    for n in range(1, max_iter + 1):
        q_rand = sample_state(p_goal=0.05)
        q_near = nearest_neighbor(V, q_rand)
        q_new = steer(q_near, q_rand, eta)

        if not is_collision_free_segment(q_near, q_new):
            continue

        r_n = min(eta, gamma * (math.log(n) / n)**(1/d))
        X_near = near_neighbors(V, q_new, r_n)

        # 1. Choose Best Parent
        q_min = q_near
        c_min = cost[q_near] + dist(q_near, q_new)
        for q in X_near:
            if cost[q] + dist(q, q_new) < c_min:
                if is_collision_free_segment(q, q_new):
                    q_min = q
                    c_min = cost[q] + dist(q, q_new)

        V.add(q_new)
        E.add((q_min, q_new))
        cost[q_new] = c_min

        # 2. Rewire Tree Invariant:
        # For every neighbor q in X_near, if reaching q via q_new improves cost,
        # rewire parent of q to q_new and update downstream subtree costs.
        for q in X_near:
            if cost[q_new] + dist(q_new, q) < cost[q]:
                if is_collision_free_segment(q_new, q):
                    parent_of[q] = q_new
                    cost[q] = cost[q_new] + dist(q_new, q)
                    propagate_cost_reduction(q)
```

---

## 7. Stage G — Step-by-Step Rigorous Proofs

### Theorem 7.1 (Karaman & Frazzoli 2011 Asymptotic Optimality of RRT*)
Let $d$ be the dimension of $\mathcal{C}$-space, and let the neighborhood radius satisfy:
$$r_n \ge \gamma^* \left( \frac{\log n}{n} \right)^{1/d}, \quad \text{where } \gamma^* > 2 \left( 1 + \frac{1}{d} \right)^{1/d} \left( \frac{\mu(\mathcal{C}_{\text{free}})}{\zeta_d} \right)^{1/d}$$
where $\zeta_d$ is the volume of the unit ball in $\mathbb{R}^d$. Then the path cost $c_n$ computed by RRT* satisfies:
$$\mathbb{P}\left( \lim_{n \to \infty} c_n = c^* \right) = 1$$

*Proof Outline.*
1. **Optimal Path Regularity**: Since $\mathcal{C}_{\text{free}}$ is open and robustly feasible, there exists an optimal path $\sigma^*$ with clearance $\delta > 0$ and bounded curvature.
2. **Covering with Inscribed Balls**: Construct a sequence of $m_n$ overlapping balls $B_1, \dots, B_{m_n}$ along $\sigma^*$ of radius $\beta r_n$ ($\beta \in (0, 1/2)$).
3. **Probability of Sampling in All Balls**: By Borel-Cantelli lemma and Poisson point process properties, for $\gamma > \gamma^*$, with probability 1 there exists a large enough $n$ such that at least one vertex is sampled in each ball $B_i$.
4. **Inductive Connection via Rewiring**: For two consecutive balls $B_i$ and $B_{i+1}$, the distance between their sampled nodes is at most $2\beta r_n + \text{spacing} \le r_n$. Because $r_n$ is within the connection radius, the rewiring step evaluates the edge between them.
5. **Cost Telescoping**: The triangle inequality ensures that the piecewise linear path connecting nodes in $B_1, \dots, B_{m_n}$ has length at most $(1 + O(\beta)) c^*$. Taking $\beta \to 0$ as $n \to \infty$ establishes almost sure convergence to $c^*$. $\blacksquare$

---

## 8. Stage H — Complexity Derivations

| Planner | Query Mode | Time per Iteration | Completeness | Optimality Guarantee |
|---|---|---|---|---|
| **PRM** | Multi-query | $O(k \cdot T_{\text{col}} + \log N)$ | Probabilistic | Suboptimal |
| **PRM\*** | Multi-query | $O(\log N \cdot T_{\text{col}})$ | Probabilistic | Asymptotically Optimal |
| **RRT** | Single-query | $O(\log N + T_{\text{col}})$ | Probabilistic | Suboptimal (w.p. 1) |
| **RRT\*** | Single-query | $O(\log N \cdot T_{\text{col}})$ | Probabilistic | Asymptotically Optimal |
| **Canny CAD** | Exact | $(n \cdot d)^{O(k)}$ | Complete | Exact Shortest Path |

---

## 9. Stage I — Limitations & Pathological Counterexamples

### 9.1 The Narrow Passage Problem
When a collision-free path must traverse a narrow passage (e.g. a small doorway of width $\varepsilon \ll 1$), the volume of the passage in configuration space scales as $\varepsilon^{k}$. The probability of hitting the passage with uniform sampling drops exponentially: $\mathbb{P}(\text{sample in passage}) = O(\varepsilon^k)$. Standard RRT and PRM spend millions of iterations exploring outer open regions before finding a passage. Solutions include Gaussian sampling, medial axis sampling, and bridge tests.

### 9.2 Non-Holonomic & Kinodynamic Barriers
Car-like vehicles with Ackermann steering or quadrotors have non-integrable velocity constraints (Pfaffian constraints $\omega^T \dot{q} = 0$). Straight line steering fails because the robot cannot translate sideways. Steer functions must solve a two-point boundary value problem (BVP) using Dubins curves or Reeds-Shepp paths.

---

## 10. Stage J — Advanced Theory & Modern Research Papers (through 2026)

1. **Foundations**:
   - Kavraki, Švestka, Latombe, Overmars (*IEEE TRA 1996*): Probabilistic Roadmaps (PRM).
   - LaValle & Kuffner (*IJRR 2001*): Rapidly-exploring Random Trees (RRT).
   - Karaman & Frazzoli (*IJRR 2011*): RRT* and PRM* asymptotic optimality.
2. **Neural-Accelerated Motion Planning (2020–2026)**:
   - Ichter, Harrison, Pavone: Learned sampling distributions via conditional variational autoencoders (CVAEs).
   - Motion Planning Networks (MPNet): Neural trajectory generation with provable collision checking guarantees.

---

## 11. Stage K — Independent Mastery: Multi-Level Exercises

Refer to:
- Problem Statements: [`17-algorithmic-robotics-and-motion-planning/exercises/problems.md`](17-algorithmic-robotics-and-motion-planning/exercises/problems.md)
- Progressive Hints: [`17-algorithmic-robotics-and-motion-planning/exercises/hints.md`](17-algorithmic-robotics-and-motion-planning/exercises/hints.md)
- Complete Verified Solutions: [`17-algorithmic-robotics-and-motion-planning/exercises/solutions.md`](17-algorithmic-robotics-and-motion-planning/exercises/solutions.md)
- Student Workspace: [`workspace/my-solutions/03-beyond-tda/03.17-algorithmic-robotics-and-motion-planning.md`](../../workspace/my-solutions/03-beyond-tda/03.17-algorithmic-robotics-and-motion-planning.md)
