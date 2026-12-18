# Algorithmic Robotics & Motion Planning — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning`  
**Companion Implementation**: `../robotics_motion_planning.py`  
**Distribution**: Exactly 7 problems across the 7-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 1, `Level 3`: 1, `Level 4`: 1, `Level 5`: 1, `Level 6`: 1).  
**Instructions**: Attempt each problem independently and record your derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Configuration Space Obstacle Collision Checking Geometry
- **Difficulty**: `Level 0`
- **Problem Focus**: Formulate exact analytical collision checks for point states and linear trajectories against circular and axis-aligned rectangular $\mathcal{C}$-obstacles.
- **Audit Criteria**: Circle containment check $(x - c_x)^2 + (y - c_y)^2 \le r^2$, segment projection parameter $t^* \in [0, 1]$, and Liang-Barsky parametric clipping.
- **Statement**:
  Let $\mathcal{C} = [0, 50] \times [0, 50]$ with circular obstacle $O_1 = (c_x=25, c_y=25, r=5)$.
  1. Derive the mathematical condition for a line segment $p_1(t) = (1-t)p_1 + t p_2$ ($t \in [0, 1]$) to intersect a circle of radius $r$ centered at $c$.
  2. Prove that the segment between $(20, 25)$ and $(30, 25)$ intersects $O_1$, whereas the segment between $(0, 0)$ and $(10, 10)$ is completely collision-free.
  3. Verify both collision checks in Python.

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: RRT Steering Function & Metric Invariant
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the bounded-step steering operator $\text{steer}(q_{\text{near}}, q_{\text{rand}}, \eta)$ and prove that $\|q_{\text{new}} - q_{\text{near}}\|_2 \le \eta$.
- **Audit Criteria**: Angular direction $\theta = \text{atan2}(\Delta y, \Delta x)$, metric clamping $\min(\eta, \text{dist})$, and tree expansion validity.
- **Statement**:
  Given tree node $q_{\text{near}} \in \mathbb{R}^2$, random target $q_{\text{rand}} \in \mathbb{R}^2$, and maximum step size $\eta = 5.0$:
  1. Define the mathematical steering operator moving from $q_{\text{near}}$ towards $q_{\text{rand}}$ by at most distance $\eta$.
  2. Prove that if $\text{dist}(q_{\text{near}}, q_{\text{rand}}) \le \eta$, $\text{steer}$ returns $q_{\text{rand}}$ exactly.
  3. Verify the steering function in Python for both short and long step instances.

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Exercise 3: Rapidly-exploring Random Tree (RRT) Trajectory Generation
- **Difficulty**: `Level 2`
- **Problem Focus**: Implement the full RRT planning loop with goal biasing $p_{\text{goal}} \in [0, 1]$ to navigate through a cluttered 2D configuration space.
- **Audit Criteria**: Voronoi bias intuition, nearest neighbor Euclidean search, collision-free segment validation, and backtrack path reconstruction.
- **Statement**:
  Consider a 2D configuration space containing an axis-aligned box obstacle $[15, 25] \times [10, 40]$:
  1. Explain why uniform random sampling in $\mathcal{C}$ biases the tree expansion towards the largest Voronoi cells of the tree vertices (Voronoi bias).
  2. Implement `RRTPlanner.plan(start, goal)` finding a collision-free path from $(5, 5)$ to $(45, 45)$.
  3. Verify that all waypoints in the extracted trajectory are collision-free.

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Exercise 4: Asymptotically Optimal RRT* (Karaman & Frazzoli 2011)
- **Difficulty**: `Level 3`
- **Problem Focus**: Implement RRT* with neighborhood selection within radius $r_n = \gamma (\frac{\log n}{n})^{1/d}$ and tree rewiring.
- **Audit Criteria**: Choose-best-parent logic, tree rewiring invariant, downstream cost propagation, and asymptotic almost-sure convergence to the optimal path.
- **Statement**:
  In contrast to standard RRT (which converges to a suboptimal path with probability 1):
  1. State the Karaman-Frazzoli neighborhood radius condition $r_n \ge \gamma (\frac{\log n}{n})^{1/d}$ ensuring almost-sure asymptotic optimality.
  2. Implement the `choose_parent` step: selecting $q_{\text{min}} \in X_{\text{near}}$ that minimizes $c(q) + \text{dist}(q, q_{\text{new}})$.
  3. Implement the `rewire` step: updating parents of neighbors in $X_{\text{near}}$ if reaching them through $q_{\text{new}}$ strictly reduces their cost-to-come.

---

## Level 4 — Advanced Reductions & Approximation Algorithms (1 Problem)

### Exercise 5: Probabilistic Roadmaps (PRM) & Multi-Query Graph Search
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate and implement the Probabilistic Roadmap (PRM, Kavraki et al. 1996) construction for multi-query motion planning.
- **Audit Criteria**: Random sampling in $\mathcal{C}_{\text{free}}$, $k$-nearest neighbor graph connectivity, local planner validation, and Dijkstra shortest path query.
- **Statement**:
  1. Differentiate single-query planners (RRT) from multi-query planners (PRM).
  2. Implement PRM preprocessing: sample $N = 30$ collision-free configurations, connect each to its $k = 4$ nearest neighbors if the connecting segment is collision-free.
  3. Verify that the roadmap graph is connected across free space.

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Exercise 6: PSPACE-Hardness of Piano Mover's Problem & Canny's Roadmap
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze Reif's (1979) PSPACE-completeness reduction from quantified boolean formulas to 3D generalized movers, and Canny's (1987) single-exponential Cylindrical Algebraic Decomposition (CAD).
- **Audit Criteria**: Configuration space manifold dimension $k$, semi-algebraic obstacle boundaries, and single-exponential upper bound $(n \cdot d)^{O(k)}$.
- **Statement**:
  1. State Reif's theorem: motion planning for a generalized articulated linkage with $k$ degrees of freedom is PSPACE-complete.
  2. Formulate Canny's roadmap algorithm running in $(n \cdot d)^{O(k)}$ time using semi-algebraic silhouette curves.
  3. Compute the algebraic complexity bound for $k = 3$ degrees of freedom and $n = 10$ obstacles.

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Exercise 7: Sampling-Based Kinodynamic Planning with Differential Constraints
- **Difficulty**: `Level 6`
- **Problem Focus**: Formulate kinodynamic motion planning under second-order differential equations $\ddot{x} = u$ with state space $X = \mathcal{C} \times \dot{\mathcal{C}}$ and control bounds $u \in \mathcal{U}$.
- **Audit Criteria**: State space trajectory integration, two-point boundary value problem (BVP) barrier, and kinodynamic RRT forward numerical integration.
- **Statement**:
  Consider a robot with double-integrator dynamics $\dot{x} = v, \dot{v} = u$ with control constraints $|u| \le u_{\text{max}}$.
  1. Explain why Euclidean distance in configuration space fails as a metric in state space $X = (x, v)$.
  2. Implement forward Euler/Runge-Kutta numerical integration for a constant acceleration control input over time step $\Delta t = 0.1$.
  3. Verify that state propagation preserves dynamic feasibility.
