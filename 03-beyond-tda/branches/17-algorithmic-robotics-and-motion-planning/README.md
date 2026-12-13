# Branch 17: Algorithmic Robotics & Motion Planning

> **Disciplinary Code**: `03.17`  
> **Parent Stage**: Stage 03 (Beyond Theory of Algorithms & The Multiverse)  
> **Classification**: Algorithmic Intensive Neighbor  
> **Divergence Origin**: Core TDA Topic `01.07` (Randomized Algorithms) and Stage 02 `02.08` (Computational Geometry & Topological Data Analysis)  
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

---

## Stage A — Plain-Language Intuition: The Geometry of Physical Agency

In classical computer science, shortest-path algorithms operate on discrete graphs where states and edges are predefined: Dijkstra's algorithm finds an optimal route on a road network in $O(|E| + |V| \log |V|)$ time. A physical robot, however, does not inhabit a discrete graph. An autonomous aerial drone, a multi-jointed surgical manipulator, or a self-driving vehicle operates in a continuous physical world governed by geometry, kinematics, and differential constraints.

The fundamental dilemma of robotic motion planning arises from the dichotomy between workspace and configuration space:
1. **Physical Workspace ($\mathcal{W} \subset \mathbb{R}^2$ or $\mathbb{R}^3$)**: The physical environment where obstacles exist as simple geometric solids (boxes, spheres, polygons).
2. **Configuration Space ($\mathcal{C}$-Space)**: The abstract topological manifold of all possible poses of the robot. For a rigid body translating and rotating in 3D, $\mathcal{C} = \mathrm{SE}(3) \cong \mathbb{R}^3 \times \mathrm{SO}(3)$ (6 dimensions). For an articulated industrial arm with $k$ revolute joints, $\mathcal{C} = \mathbb{T}^k = S^1 \times \dots \times S^1$ (the $k$-dimensional torus).

In configuration space, even simple convex workspace obstacles transform into astronomically complex, non-linear semi-algebraic geometric manifolds ($\mathcal{C}_{\text{obs}}$). **Exact motion planning is PSPACE-hard** (Reif 1979). Calculating the explicit boundaries of $\mathcal{C}_{\text{obs}}$ requires Cylindrical Algebraic Decomposition (CAD) taking $(nd)^{O(k)}$ time (Canny 1988), which is computationally intractable for $k \ge 5$ degrees of freedom.

To escape this exponential curse of dimensionality, modern algorithmic robotics replaces explicit geometric construction with **sampling-based motion planning** (PRM, RRT, RRT*). Instead of calculating algebraic boundaries, algorithms probe $\mathcal{C}_{\text{free}}$ using an implicit black-box collision checker. By exploiting random sampling and geometric rewiring, **RRT\*** achieves almost-sure asymptotic convergence to the globally optimal collision-free trajectory without ever constructing the explicit obstacle manifold.

---

## Stage B — Historical Genesis & Intellectual Lineage

Algorithmic motion planning developed across four distinct theoretical epochs:

- **1979–1983 (The PSPACE-Hardness Barrier)**: John H. Reif (FOCS 1979) proved that the general Generalized Mover's Problem (moving an articulated linkage through 3D obstacles) is PSPACE-hard. Jacob T. Schwartz and Micha Sharir (1983) initiated the rigorous mathematical formulation of the "Piano Movers' Problem" using classical algebraic topology and Collins' cylindrical algebraic decomposition, proving decidability in doubly exponential time $2^{2^{O(k)}}$.
- **1987–1988 (Single-Exponential Exact Planning)**: John Canny (FOCS 1987; MIT Press 1988) achieved a landmark breakthrough by constructing a 1-dimensional connected algebraic roadmap through semi-algebraic obstacle boundaries, reducing the time complexity to single-exponential $(nd)^{O(k)}$. Canny's roadmap established the theoretical lower-upper envelope for exact planning.
- **1996–2001 (The Sampling Revolution)**: Lydia Kavraki, Petr Švestka, Jean-Claude Latombe, and Mark Overmars (1996) introduced **Probabilistic Roadmaps (PRM)** for multi-query planning. Steven M. LaValle and James J. Kuffner Jr. (2000, 2001) invented **Rapidly-exploring Random Trees (RRT)**, proving that uniform sampling in $\mathcal{C}$-space induces a powerful **Voronoi bias** that rapidly expands trees into unexplored regions without precomputing roadmaps.
- **2011–2016 (Asymptotic Optimality & Kinodynamics)**: Sertac Karaman and Emilio Frazzoli (IJRR 2011) proved a shocking negative result: standard RRT converges to a strictly suboptimal path with probability 1. They introduced **RRT\*** and **PRM\***, proving that by connecting new samples to neighbors within a logarithmic shrinking ball $r_n = \gamma (\frac{\log n}{n})^{1/d}$ and rewiring local trees, the path cost converges almost surely to the true optimum $c^*$.
- **2016–2026 (Optimization, Learning & Certifiable Safety)**: Modern robotics integrates continuous trajectory optimization (CHOMP, TrajOpt by Schulman et al.) with sampling planners, alongside neural motion planning (MPNet) combined with formal Hamilton-Jacobi reachability safety filters.

---

## Stage C — Concrete Motivating Problems & Worked Numerical Traces

### Worked Trace 1: Exact Minkowski Difference in 2D
Let workspace obstacle $\mathcal{B}$ be a convex square with vertices $(2, 2), (4, 2), (4, 4), (2, 4)$.  
Let robot $\mathcal{A}$ be a convex triangle centered at the origin with vertices $(-1, -0.5), (1, -0.5), (0, 1)$.  
To compute the $\mathcal{C}$-space obstacle $\mathcal{C}_{\text{obs}} = \mathcal{B} \oplus (-\mathcal{A})$:
1. Invert the robot polygon: $-\mathcal{A} = \{-a : a \in \mathcal{A}\}$ has vertices $(1, 0.5), (-1, 0.5), (0, -1)$.
2. Take the Minkowski sum of $\mathcal{B}$ and $-\mathcal{A}$ by sorting external normal vectors:
   - Adding $(1, 0.5)$ to $\mathcal{B}$ shifts the square right by $1$ and up by $0.5$.
   - Adding $(-1, 0.5)$ shifts it left by $1$ and up by $0.5$.
   - Adding $(0, -1)$ shifts it down by $1$.
3. The resulting convex polygon $\mathcal{C}_{\text{obs}}$ has 6 vertices:
   $$(1, 1), (5, 1), (5, 4.5), (4, 5), (2, 5), (1, 4.5).$$
4. A point robot at $(x, y)$ collides with square $\mathcal{B}$ if and only if $(x, y) \in \mathcal{C}_{\text{obs}}$. Planning for an extended triangle is now reduced to exact point-robot pathfinding!

---

### Worked Trace 2: RRT* Exact Metric Steering and Rewiring Step
Consider a 2D configuration space $\mathcal{C} = [0, 10] \times [0, 10]$ with step size $\eta = 2.0$.  
Existing tree vertices and cost-to-come:
- $q_0 = (1.0, 1.0)$, $c(q_0) = 0.0$ (Root)
- $q_1 = (3.0, 1.0)$, $c(q_1) = 2.0$ (Parent: $q_0$)
- $q_2 = (3.0, 3.0)$, $c(q_2) = 4.0$ (Parent: $q_1$)

Now a new random sample $q_{\text{rand}} = (2.5, 2.5)$ is drawn.
1. **Nearest Neighbor**:
   - $\text{dist}(q_0, q_{\text{rand}}) = \sqrt{1.5^2 + 1.5^2} = \sqrt{4.5} \approx 2.121$
   - $\text{dist}(q_1, q_{\text{rand}}) = \sqrt{(-0.5)^2 + 1.5^2} = \sqrt{2.5} \approx 1.581$
   - $\text{dist}(q_2, q_{\text{rand}}) = \sqrt{(-0.5)^2 + (-0.5)^2} = \sqrt{0.5} \approx 0.707$
   Nearest is $q_2$ with distance $0.707 \le \eta = 2.0$. Thus $q_{\text{new}} = q_{\text{rand}} = (2.5, 2.5)$.
2. **Choose Best Parent (within connection radius $r_n = 3.0$)**:
   Neighbors within $r_n = 3.0$ are $\{q_0, q_1, q_2\}$. Check cost-to-come to $q_{\text{new}}$:
   - Via $q_0$: $c(q_0) + \text{dist}(q_0, q_{\text{new}}) = 0.0 + 2.121 = 2.121$
   - Via $q_1$: $c(q_1) + \text{dist}(q_1, q_{\text{new}}) = 2.0 + 1.581 = 3.581$
   - Via $q_2$: $c(q_2) + \text{dist}(q_2, q_{\text{new}}) = 4.0 + 0.707 = 4.707$
   Minimum cost parent is $q_0$! Set parent of $q_{\text{new}}$ to $q_0$ with cost $c(q_{\text{new}}) = 2.121$.
3. **Rewire Neighbors**:
   Check if connecting neighbors through $q_{\text{new}}$ lowers their existing cost:
   - Check $q_1$: $c(q_{\text{new}}) + \text{dist}(q_{\text{new}}, q_1) = 2.121 + 1.581 = 3.702 > c(q_1) = 2.0$ $\implies$ No change.
   - Check $q_2$: $c(q_{\text{new}}) + \text{dist}(q_{\text{new}}, q_2) = 2.121 + 0.707 = 2.828 < c(q_2) = 4.0$ $\implies$ **REWIRE**!
   Update parent of $q_2$ from $q_1$ to $q_{\text{new}}$, reducing $c(q_2)$ from $4.000$ to $2.828$ (an exact $29.3\%$ cost reduction!).

---

### Worked Trace 3: Dubins Non-Holonomic Path Selection
Consider a car-like vehicle with minimum turning radius $\rho = 1.0$.  
Initial state: $(x, y, \theta)_0 = (0, 0, 0)$. Target state: $(x, y, \theta)_1 = (0, 3, 0)$.  
Because $\dot{y} = v \sin \theta$ and $\theta = 0$, the vehicle cannot translate directly along the $y$-axis.  
Dubins proved the optimal path belongs to $\{LSL, RSR, LSR, RSL, LRL, RLR\}$.
1. Evaluate candidate **LSL** (Left turn, Straight segment, Left turn):
   - Left turn center 1: $C_{L1} = (0, 1)$. Left turn center 2: $C_{L2} = (0, 2)$.
   - Distance between centers: $\|C_{L2} - C_{L1}\| = 1.0 < 2\rho = 2.0$. Centers overlap; outer tangent fails!
2. Evaluate candidate **LSR** (Left turn, Straight, Right turn):
   - $C_{L1} = (0, 1)$, $C_{R2} = (0, 4)$.
   - Center distance $D = 3.0 \ge 2\rho = 2.0$. Valid!
   - Tangent angle $\alpha = \arcsin(2\rho / D) = \arcsin(2/3) \approx 0.7297\,\text{rad}$.
   - Arc lengths: left turn $t_1 = \pi/2 + \alpha$, straight length $s = \sqrt{D^2 - 4\rho^2} = \sqrt{9 - 4} = \sqrt{5} \approx 2.236$, right turn $t_2 = \pi/2 + \alpha$.
   - Total Dubins length: $\mathcal{L} = \rho(t_1 + t_2) + s = 2(\pi/2 + 0.7297) + 2.236 = \pi + 1.4594 + 2.236 \approx 6.837$.

---

## Stage D — Algorithmic Architecture & Pipeline Diagrams

```
                    SAMPLING-BASED MOTION PLANNING ARCHITECTURE
                    
  Continuous C-Space ────────► Uniform Random Sampler q_rand ∈ C
                                          │
                                          ▼
                               Nearest Neighbor in Tree (k-d Tree)
                                 q_near = argmin ||v - q_rand||
                                          │
                                          ▼
                                Steer Function (Step η or BVP)
                                 q_new = steer(q_near, q_rand)
                                          │
                                          ▼
                             Collision Checker (GJK / BVH)
                                  is_free(q_near, q_new)
                                     /             \
                               [Collision]       [Free]
                                   │                │
                                 Drop               ▼
                                          Find Near Neighbors in Ball
                                           X_near = {v : ||v - q_new|| ≤ r_n}
                                                    │
                                                    ▼
                                          Choose Best Parent:
                                           argmin_{v ∈ X_near} (cost[v] + dist(v, q_new))
                                                    │
                                                    ▼
                                          Add q_new & Rewire X_near:
                                           if cost[q_new] + dist(q_new, u) < cost[u]:
                                               parent[u] = q_new
```

---

## Stage E — Necessary Mathematical Foundations

### 1. Lie Groups and Rigid Body Kinematics
The configuration space of a rigid body in 3D is the Special Euclidean Group $\mathrm{SE}(3)$:
$$\mathrm{SE}(3) = \left\{ T = \begin{pmatrix} R & p \\ 0 & 1 \end{pmatrix} : R \in \mathrm{SO}(3),\, p \in \mathbb{R}^3 \right\}.$$
$\mathrm{SO}(3)$ is the group of $3 \times 3$ orthogonal matrices with $\det(R) = 1$. It is non-Euclidean, topologically homeomorphic to the real projective space $\mathbb{RP}^3$, and parameterized without singularities by unit quaternions:
$$S^3 = \big\{ \mathbf{q} = (w, x, y, z) \in \mathbb{R}^4 : w^2 + x^2 + y^2 + z^2 = 1 \big\}, \quad \mathbf{q} \sim -\mathbf{q}.$$
The Riemannian geodesic distance between two rotations $R_1, R_2$ is $d(R_1, R_2) = \|\log(R_1^T R_2)\|_F = 2 \arccos |\langle \mathbf{q}_1, \mathbf{q}_2 \rangle|$.

### 2. Differential Constraints & Pfaffian Systems
A robotic system with generalized coordinates $q \in \mathcal{C}$ subject to $m$ non-holonomic velocity constraints satisfies:
$$A(q) \dot{q} = 0, \quad \text{where } A(q) \in \mathbb{R}^{m \times d}.$$
- **Holonomic**: The constraints are integrable to position constraints $F(q) = 0$, restricting motion to a lower-dimensional submanifold of $\mathcal{C}$.
- **Non-Holonomic**: The constraints are completely non-integrable. By **Chow's Theorem** (Frobenius theorem), if the Lie bracket generated by the control vector fields spans the entire tangent space $T_q \mathcal{C}$ at every point, the system remains fully controllable—any two configurations in $\mathcal{C}_{\text{free}}$ can be connected despite velocity constraints!

---

## Stage F — Formal Problem Formulations & Symbol Definitions

| Symbol | Mathematical Definition |
| :--- | :--- |
| $\mathcal{C}$ | Configuration space: smooth $d$-dimensional Riemannian manifold. |
| $\mathcal{W}$ | Physical workspace ($\mathbb{R}^2$ or $\mathbb{R}^3$). |
| $\mathcal{A}(q) \subset \mathcal{W}$ | Compact subset occupied by the robot at configuration $q$. |
| $\mathcal{O} = \bigcup_{i=1}^m \mathcal{O}_i$ | Obstacle region in workspace. |
| $\mathcal{C}_{\text{obs}} = \{q \in \mathcal{C} : \mathcal{A}(q) \cap \mathcal{O} \ne \emptyset\}$ | Configuration space obstacle manifold. |
| $\mathcal{C}_{\text{free}} = \mathcal{C} \setminus \mathcal{C}_{\text{obs}}$ | Open, collision-free configuration manifold. |
| $q_{\text{start}}, q_{\text{goal}} \in \mathcal{C}_{\text{free}}$ | Initial and destination configurations. |
| $\sigma: [0, 1] \to \mathcal{C}_{\text{free}}$ | Continuous collision-free trajectory with $\sigma(0) = q_{\text{start}}$ and $\sigma(1) = q_{\text{goal}}$. |
| $c(\sigma) = \int_0^1 \lVert \dot{\sigma}(t) \rVert \, dt$ | Cost functional (arc length or energy). |
| $r_n = \gamma \left(\frac{\log n}{n}\right)^{1/d}$ | RRT* connection ball radius after $n$ samples. |

---

## Stage G — Complete Mathematical Theorems & Step-by-Step Proofs

### Theorem 1 (PSPACE-Hardness of the Generalized Mover's Problem; Reif 1979)
Exact motion planning for an articulated robot with an arbitrary number of degrees of freedom amidst 3D polyhedral obstacles is PSPACE-complete.

**Step-by-Step Proof Sketch**:
1. *Membership in PSPACE*: By Canny's algebraic roadmap algorithm (1988), the connectivity of semi-algebraic sets defined by $m$ polynomial inequalities of maximum degree $d$ in $k$ variables can be determined in $(md)^{O(k)}$ time, which resides in $\mathrm{PSPACE}$ since $k$ is bounded by input size and polynomial-space existential quantifier elimination applies.
2. *Hardness via Reduction from Quantified Boolean Formulas (QBF)*:
   Given a closed QBF formula $\Phi = Q_1 x_1 Q_2 x_2 \dots Q_k x_k \, \psi(x_1, \dots, x_k)$, construct an articulated robot consisting of sliding linkage bars.
   - For each existential quantifier $\exists x_i$, create a two-way choice tunnel where the robot can route a key linkage into position $x_i = 1$ or $x_i = 0$.
   - For each universal quantifier $\forall x_j$, construct a mechanical gating loop requiring the robot to traverse both branches sequentially to unlock a master gate.
   - For the CNF formula $\psi$, build a series of mechanical interlocking puzzle gates where passage requires at least one literal linkage in each clause to be set to True.
3. The robot can reach the goal if and only if the formula $\Phi$ evaluates to True. Because QBF is PSPACE-complete, exact generalized motion planning is PSPACE-complete. $\blacksquare$

---

### Theorem 2 (Karaman & Frazzoli Asymptotic Optimality of RRT*)
Let $\sigma^*$ be a robustly optimal trajectory with clearance $\delta > 0$ and cost $c^*$. If the connection radius satisfies
$$r_n \ge \gamma^* \left(\frac{\log n}{n}\right)^{1/d}, \quad \text{where } \gamma^* > 2 \left(1 + \frac{1}{d}\right)^{1/d} \left(\frac{\mu(\mathcal{C}_{\text{free}})}{\zeta_d}\right)^{1/d},$$
then the cost $c_n$ of the path computed by RRT* converges almost surely to $c^*$:
$$\mathbb{P}\left(\lim_{n \to \infty} c_n = c^*\right) = 1.$$

**Step-by-Step Proof**:
1. *Inscribed Ball Sequence*: Given clearance $\delta > 0$, construct a finite sequence of $m_n = \lceil c^* / (\alpha r_n) \rceil$ overlapping open Euclidean balls $B_1, B_2, \dots, B_{m_n}$ centered at points $p_i$ along $\sigma^*$, each with radius $\beta r_n$ ($\beta \in (0, 1/4)$).
2. *Poisson Sampling Probability*: Let $E_{n, i}$ be the event that at least one vertex of the random tree lands inside ball $B_i$ by iteration $n$. Because samples are drawn uniformly, the probability of missing ball $B_i$ across $n$ independent trials is:
   $$\mathbb{P}(E_{n, i}^c) = \left(1 - \frac{\mu(B_i)}{\mu(\mathcal{C}_{\text{free}})}\right)^n \le \exp\left(-n \frac{\zeta_d (\beta r_n)^d}{\mu(\mathcal{C}_{\text{free}})}\right) = \exp\left(-\beta^d \zeta_d \frac{\gamma^d \log n}{\mu(\mathcal{C}_{\text{free}})}\right) = n^{-\kappa},$$
   where $\kappa = \frac{\beta^d \zeta_d \gamma^d}{\mu(\mathcal{C}_{\text{free}})}$.
3. *Union Bound and Borel-Cantelli*: By choosing $\gamma > \gamma^*$, we ensure $\kappa > 1 + 1/d$. Union-bounding across all $m_n = O(n^{1/d})$ balls:
   $$\mathbb{P}\left(\bigcup_{i=1}^{m_n} E_{n, i}^c\right) \le m_n n^{-\kappa} = O(n^{1/d - \kappa}).$$
   Since $\kappa - 1/d > 1$, the sum $\sum_{n=1}^\infty n^{-( \kappa - 1/d )} < \infty$ converges. By the First Borel-Cantelli Lemma, with probability 1 there exists an iteration $N_0$ such that all balls $B_i$ contain at least one tree node for all $n \ge N_0$.
4. *Inductive Rewiring*: For two consecutive balls $B_i$ and $B_{i+1}$, the distance between any node $u \in B_i$ and $v \in B_{i+1}$ is at most $2\beta r_n + \|p_{i+1} - p_i\| \le (2\beta + \alpha) r_n \le r_n$. Since this distance is strictly within connection radius $r_n$, the RRT* rewiring step evaluates edge $(u, v)$.
5. *Cost Telescoping*: The total length of the piecewise linear path through the sampled nodes is bounded by $\sum \|v_i - v_{i-1}\| \le (1 + 2\beta) c^*$. Taking $n \to \infty$ forces $r_n \to 0$ and $\beta \to 0$, establishing $\lim_{n \to \infty} c_n = c^*$ almost surely. $\blacksquare$

---

### Theorem 3 (Asymptotic Suboptimality of Standard RRT)
Standard RRT (without rewiring) converges to a strictly suboptimal trajectory with probability 1:
$$\mathbb{P}\left(\lim_{n \to \infty} c_{\text{RRT}, n} > c^*\right) = 1.$$

**Proof**: In standard RRT, once a node $q_{\text{new}}$ is connected to $q_{\text{near}}$, that parent-child edge is permanently fixed. With positive probability, early iterations create suboptimal path deviations that bypass obstacles through long, tortuous detours. Because the tree never deletes or modifies edges, the probability that a subsequent straight-line shortcut replaces an existing tree path is zero. The path cost remains permanently bounded away from $c^*$. $\blacksquare$

---

## Stage H — Complexity Derivations & Asymptotic Bounds

| Planning Algorithm | Space Complexity | Time per Iteration | Completeness | Optimality |
| :--- | :--- | :--- | :--- | :--- |
| **Canny's Exact Roadmap** | $(nd)^{O(k)}$ | Offline Roadmap | Complete | Exact Shortest Path |
| **Probabilistic Roadmap (PRM)** | $O(N \cdot k_{\text{near}})$ | $O(\log N + k_{\text{near}} T_{\text{col}})$ | Probabilistically Complete | Suboptimal |
| **PRM\*** | $O(N \log N)$ | $O(\log N \cdot T_{\text{col}})$ | Probabilistically Complete | Asymptotically Optimal |
| **Rapidly-exploring Random Tree (RRT)** | $O(N)$ | $O(\log N + T_{\text{col}})$ | Probabilistically Complete | Suboptimal (w.p. 1) |
| **RRT\*** | $O(N)$ | $O(\log N \cdot T_{\text{col}})$ | Probabilistically Complete | Asymptotically Optimal |
| **Informed RRT\*** | $O(N)$ | $O(\log N \cdot T_{\text{col}})$ | Probabilistically Complete | Asymptotically Optimal (Faster Rate) |

---

## Stage I — Counterexamples, Pathologies & Failure Modes

1. **The Narrow Passage Trap**: If an environment requires traversing a passage of width $\varepsilon$ in dimension $d$, the volume of the passage scales as $\mu(\text{Passage}) = O(\varepsilon^{d-1})$. The probability of a uniform sample hitting the passage drops exponentially, causing standard RRT to spend $O((1/\varepsilon)^{d-1})$ iterations expanding outside.
2. **The Local Minimum Potential Field Trap**: Naive artificial potential field algorithms ($\nabla U = \nabla U_{\text{att}} + \nabla U_{\text{rep}}$) get permanently trapped in U-shaped concave obstacles where attractive and repulsive forces cancel ($\nabla U = 0$). RRT avoids this because its Voronoi bias pulls tree nodes outward into the largest unoccupied regions.
3. **Non-Holonomic Manifold Non-Equivalence**: Using standard Euclidean metric $\|q_1 - q_2\|_2$ to choose nearest neighbors for a non-holonomic vehicle (e.g. Dubins car) fails catastrophically: a state directly to the left ($\Delta y = 0.1, \Delta x = 0$) has tiny Euclidean distance, but requires a full loop of length $2\pi \rho$ to reach!

---

## Stage L — Cross-Paradigm Connections & Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from Shortest Paths (`00.3`), Randomized Algorithms (`01.09`), and Computational Geometry (`03.09`) when physical bodies move continuously through obstacle-cluttered configuration spaces $\mathcal{C}_{\text{free}}$ governed by semi-algebraic constraints and differential/non-holonomic dynamics.
2. **What Is Genuinely Algorithmic**: Exact semi-algebraic roadmaps (`Canny` $(nd)^{O(k)}$), Reif's $\text{PSPACE}$-completeness proof for generalized 3D mover's problem, probabilistic completeness of PRM/RRT, Karaman–Frazzoli asymptotic optimality of PRM\*/RRT\* via $\gamma_{\text{RRT}^*}$ connection radii, Dubins/Reeds–Shepp geodesics, and iLQR/DDP trajectory optimization.
3. **Required Mathematical Foundations**: Configuration-space topology and Euclidean/SE(3) geometry (`03.09`), A\*/Dijkstra graph search (`00.3`), probabilistic percolation/volume scaling (`01.09`), and $\text{PSPACE}$ reductions (`01.07`).
4. **Topics Belonging to a Separate Discipline**: Servo motor PID firmware, LiDAR/IMU sensor electronics, actuator mechatronics, ROS middleware packaging, and mechanical CAD design belong to Mechanical/Electrical Engineering and Robotics Systems.
5. **Cross-Branch Knowledge Transfer**:
   - *Greedy & A\* Heuristics*: Informed RRT\* restricts sampling to the prolate hyperspheroid $\{x \in \mathcal{C} : \|x - q_{\text{start}}\| + \|x - q_{\text{goal}}\| \le c_{\text{best}}\}$ as a continuous analogue of admissible heuristic pruning.
   - *Computational Geometry & Voronoi Diagrams* ([`09-computational-geometry-and-tda`](../09-computational-geometry-and-tda/README.md)): RRT's exploration bias equals the Voronoi cell volume of tree vertices; Canny's roadmap shares semi-algebraic elimination with `03.07.01`.
   - *Continuous Optimization* ([`05-continuous-optimization-and-manifolds`](../05-continuous-optimization-and-manifolds/README.md)): Trajectory optimization (CHOMP, iLQR) compiles collision avoidance into SQP and Riemannian manifold optimization.
6. **What a Student Should Learn**: Formalize $\mathcal{C}$-space obstacles via Minkowski sums, prove why naive RRT is suboptimal w.p. $1$ while RRT\* is asymptotically optimal, explain Reif's $\text{PSPACE}$ construction and the narrow-passage volume trap, and verify planners in [`robotics_motion_planning.py`](robotics_motion_planning.py).

---

## Stage M — Research Frontier & Open Problems (through November 2026)

1. **The Kinodynamic Canny-Reif Barrier**: While kinematic motion planning with static obstacles is single-exponential $(nd)^{O(k)}$, kinodynamic planning under acceleration bounds and velocity constraints remains open: whether kinodynamic planning in 3D is in PSPACE or strictly NEXPTIME remains an active open challenge.
2. **Certifiable Neural Motion Planning**: Neural policies (CVAEs, MPNet) generate paths in milliseconds but cannot provide hard collision-avoidance guarantees. Frontier research explores combining neural trajectory generators with online Hamilton-Jacobi reachability analysis and Control Barrier Functions (CBFs) to guarantee 100% collision-free certification.

---

## Stage N — Verified Primary Bibliography

1. **Reif, J. H.** (1979). *Complexity of the mover's problem and generalizations*. In Proc. 20th IEEE Annual Symposium on Foundations of Computer Science (FOCS 1979), 421–427. DOI: `10.1109/SFCS.1979.10`.
2. **Canny, J.** (1988). *The Complexity of Robot Motion Planning*. MIT Press, Cambridge, MA. ISBN: `9780262031363`.
3. **Kavraki, L. E., Švestka, P., Latombe, J.-C., & Overmars, M. H.** (1996). *Probabilistic roadmaps for path planning in high-dimensional configuration spaces*. IEEE Transactions on Robotics and Automation, 12(4), 566–580. DOI: `10.1109/70.508439`.
4. **LaValle, S. M., & Kuffner, J. J.** (2001). *Randomized kinodynamic planning*. International Journal of Robotics Research, 20(5), 378–400. DOI: `10.1177/02783640122067453`.
5. **Karaman, S., & Frazzoli, E.** (2011). *Sampling-based algorithms for optimal motion planning*. International Journal of Robotics Research, 30(7), 846–894. DOI: `10.1177/0278364911406761`.

---

## Stage O — Mastery Verification Checklist

- [ ] Formalize configuration spaces $\mathcal{C}_{\text{free}} = \mathcal{C} \setminus \bigcup_i \mathcal{C}\text{-obs}_i$ via Minkowski sums and explain why $d$ rotational/translational degrees of freedom transform obstacle geometry into $\mathbb{R}^2 \times S^1$ or $\mathrm{SE}(3)$.
- [ ] Explain Reif's PSPACE-completeness reduction for generalized 3D mover's problem and why Canny's semi-algebraic roadmap achieves $(nd)^{O(k)}$ single-exponential complexity.
- [ ] Prove why naive RRT is almost surely suboptimal ($\mathbb{P}[\text{cost} = c^*] = 0$) while $\text{RRT}^*$ achieves asymptotic optimality via connection radius $\gamma_{\text{RRT}^*} (\log n / n)^{1/d}$ and tree rewiring.
- [ ] Contrast holonomic Euclidean nearest-neighbor metrics against non-holonomic Dubins/Reeds–Shepp geodesics and diagnose the narrow-passage volume trap $\mu = O(\varepsilon^{d-1})$.
- [ ] Derive the discrete-time Riccati backward pass in finite-horizon LQR / iLQR trajectory optimization and trace how control inputs stabilize non-linear dynamics.
- [ ] Complete all 7 graded exercises in [`problems.md`](./exercises/problems.md) and verify all planners in [`robotics_motion_planning.py`](./robotics_motion_planning.py).
