# Algorithmic Robotics & Motion Planning — Progressive Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning`  
**Problem Set**: [`problems.md`](problems.md)

---

### Hint 1: Level 0 — Exercise 1 (Collision Checking Geometry)
- For a circle of radius $r$ centered at $c$, project $c$ onto the line passing through $p_1$ and $p_2$.
- The projection parameter is $t = \frac{\langle c - p_1, p_2 - p_1 \rangle}{\|p_2 - p_1\|_2^2}$. Clamp $t$ to $[0, 1]$ to find the closest point on the segment.
- If the squared distance from $c$ to the closest point is $\le r^2$, the segment intersects the obstacle.

---

### Hint 2: Level 1 — Exercise 2 (RRT Steering Function)
- Calculate Euclidean distance $d = \text{dist}(q_{\text{near}}, q_{\text{rand}})$.
- If $d \le \eta$, return $q_{\text{rand}}$.
- Otherwise, compute angle $\theta = \text{atan2}(y_{\text{rand}} - y_{\text{near}}, x_{\text{rand}} - x_{\text{near}})$, and step $(x_{\text{near}} + \eta \cos \theta, y_{\text{near}} + \eta \sin \theta)$.

---

### Hint 3: Level 2 — Exercise 3 (RRT Trajectory Generation)
- Voronoi bias: in high dimensions, the largest unvisited regions have the largest Voronoi cells. Since random points $q_{\text{rand}}$ are drawn uniformly from $\mathcal{C}$, the probability of picking a node's Voronoi cell is proportional to its volume!
- Use a small goal bias (e.g. $p_{\text{goal}} = 0.1$) to guide the tree towards the goal without getting trapped in concave obstacle local minima.

---

### Hint 4: Level 3 — Exercise 4 (RRT* Asymptotic Optimality)
- The neighborhood radius must scale as $r_n \propto (\log n / n)^{1/d}$ where $d = 2$ in 2D space.
- In `rewire`, when an existing neighbor's parent is changed to $q_{\text{new}}$, remember to update the cost of all of its downstream descendants in the tree!

---

### Hint 5: Level 4 — Exercise 5 (Probabilistic Roadmaps PRM)
- In PRM, configurations are sampled uniformly in free space.
- For each sample, sort other samples by distance and check collision-free connection for the top $k$ neighbors.
- This produces a roadmap graph $G = (V, E)$ that can answer multiple shortest-path queries using standard A* or Dijkstra search.

---

### Hint 6: Level 5 — Exercise 6 (Piano Mover's PSPACE-Hardness)
- Reif (1979) encoded the simulation of a polynomial-space Turing machine using a linkage of 3D polyhedral rods that must navigate through a set of interlocking barriers.
- Canny's roadmap computes 1D algebraic curves (silhouettes) that connect the critical points of the configuration manifold, guaranteeing that connected components are preserved in single-exponential time.

---

### Hint 7: Level 6 — Exercise 7 (Kinodynamic Planning)
- In kinodynamic systems, states are vectors in phase space $(x, \dot{x}) \in \mathbb{R}^{2d}$.
- Straight lines in phase space violate physics (infinite acceleration). Instead, motion must follow the system ODE $\dot{s} = f(s, u)$, requiring numerical simulation via forward Euler or 4th-order Runge-Kutta.
