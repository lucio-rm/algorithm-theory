# Sub-Branch 17.2: Sampling-Based Motion Planning (PRM, RRT, RRT*)

> **Parent Treatise**: [Branch 17 Monograph](../../17-algorithmic-robotics-and-motion-planning.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`robotics_motion_planning.py`](../robotics_motion_planning.py) (`RRT`, `RRTStar`, `KDTree`)  
> **Exercise Suite**: [`problems.md`](../exercises/problems.md) (Exercises 3, 4, 5) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition: The Power of Voronoi Bias

When a robot has 6, 7, or 14 degrees of freedom (such as an articulated robotic arm or a humanoid), computing exact algebraic boundaries of obstacles in $\mathcal{C}$-space is impossible. **Sampling-based motion planning** abandons the attempt to construct the obstacle space explicitly. Instead, it treats configuration space as a black box:
1. The algorithm generates random configurations $q_{\text{rand}} \in \mathcal{C}$ uniformly at random.
2. A collision checker (e.g. bounding volume hierarchies or Gilbert–Johnson–Keerthi distance algorithms) answers a simple boolean question: *Is this point or segment collision-free?*
3. The algorithm connects collision-free samples into a search tree or roadmap.

The secret to the rapid success of **Rapidly-exploring Random Trees (RRT)** is **Voronoi bias**:
- In any point set, each vertex $v$ owns a Voronoi cell $\operatorname{Vor}(v)$ consisting of all points closer to $v$ than to any other vertex.
- Vertices on the frontier of the tree facing large unexplored empty spaces have enormous Voronoi cells.
- When $q_{\text{rand}}$ is sampled uniformly, the probability that vertex $v$ is chosen as the nearest neighbor is exactly proportional to the volume of $\operatorname{Vor}(v)$.
- As a result, the tree is automatically "pulled" into large unexplored regions without any explicit frontier tracking!

While standard RRT rapidly finds *some* path, **Karaman & Frazzoli (2011)** proved that standard RRT almost surely converges to a strictly suboptimal path. They introduced **RRT\***, which incorporates a local rewiring step inside a shrinking logarithmic ball, guaranteeing almost-sure convergence to the globally optimal shortest trajectory.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathcal{C}_{\text{free}} \subset \mathbb{R}^d$ | Open collision-free configuration manifold with Lebesgue measure $\mu(\mathcal{C}_{\text{free}})$. |
| $V_n, E_n$ | Vertex and edge sets of the search tree at iteration $n$. |
| $\eta > 0$ | Maximum steering step size: $\operatorname{steer}(u, v, \eta) = u + \min(\eta, \|v-u\|) \frac{v-u}{\|v-u\|}$. |
| $\operatorname{Vor}(v)$ | Voronoi cell of vertex $v \in V_n$: $\{x \in \mathcal{C} : \|x - v\| \le \|x - u\| \; \forall u \in V_n\}$. |
| $r_n = \gamma \left(\frac{\log n}{n}\right)^{1/d}$ | RRT* connection ball radius at iteration $n$. |
| $\gamma^* = 2 \left(1 + \frac{1}{d}\right)^{1/d} \left(\frac{\mu(\mathcal{C}_{\text{free}})}{\zeta_d}\right)^{1/d}$ | Optimal connection threshold constant ($\zeta_d$ is the volume of unit ball in $\mathbb{R}^d$). |
| $c(v)$ | Minimum cost-to-come from $q_{\text{start}}$ to node $v$ along tree paths. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### Theorem 1 (Voronoi Bias Exploration Property of RRT)
Let $V_n$ be the vertex set of an RRT after $n$ iterations, and let $q_{\text{rand}} \sim \operatorname{Uniform}(\mathcal{C})$. The probability that vertex $v \in V_n$ is selected as the nearest neighbor for expansion is:
$$\mathbb{P}(q_{\text{near}} = v) = \frac{\mu(\operatorname{Vor}(v) \cap \mathcal{C})}{\mu(\mathcal{C})}.$$

**Proof**: By definition, $q_{\text{near}} = \operatorname{argmin}_{u \in V_n} \|u - q_{\text{rand}}\|$. A point $q_{\text{rand}}$ has nearest neighbor $v$ if and only if $q_{\text{rand}} \in \operatorname{Vor}(v)$. Integrating the uniform probability density function $f(x) = 1/\mu(\mathcal{C})$ over $\operatorname{Vor}(v) \cap \mathcal{C}$ yields the claim. $\blacksquare$

### Theorem 2 (Asymptotic Optimality of RRT*)
If the connection radius satisfies $r_n \ge \gamma^* (\frac{\log n}{n})^{1/d}$, then for any robustly solvable planning problem with optimal cost $c^*$, the RRT* path cost $c_n$ converges almost surely to $c^*$:
$$\mathbb{P}\left(\lim_{n \to \infty} c_n = c^*\right) = 1.$$

**Step-by-Step Proof**:
1. *Sequence of Covering Balls*: Cover the optimal path $\sigma^*$ with $m_n = \Theta(1/r_n)$ balls of radius $\beta r_n$ ($\beta < 1/4$).
2. *Sampling Inside Every Ball*: By Poisson point process concentration and the choice of $\gamma > \gamma^*$, the probability that any ball lacks a sample decays as $O(n^{-(1+\varepsilon)})$.
3. *Borel-Cantelli Lemma*: Since $\sum_{n=1}^\infty n^{-(1+\varepsilon)} < \infty$, the First Borel-Cantelli Lemma guarantees that with probability 1, all balls contain samples for all sufficiently large $n$.
4. *Inductive Rewiring*: Since the distance between consecutive ball samples is $\le 2\beta r_n + \alpha r_n \le r_n$, rewiring connects them. The path length satisfies $c_n \le (1 + 2\beta) c^* \to c^*$ as $\beta \to 0$. $\blacksquare$

---

## 4. Worked Numerical Trace: RRT* Parent Choice & Rewire

Let $\mathcal{C} = [0, 10]^2$, $\eta = 2.0$, $r_n = 3.0$.  
Current tree:
- $q_0 = (0, 0)$, $c(q_0) = 0$
- $q_1 = (2, 0)$, $c(q_1) = 2.0$, parent $q_0$
- $q_2 = (2, 2)$, $c(q_2) = 4.0$, parent $q_1$

Draw sample $q_{\text{rand}} = (1, 1)$.
1. **Nearest Neighbor**:
   - $\text{dist}(q_0, q_{\text{rand}}) = \sqrt{1^2 + 1^2} = 1.414 \le \eta = 2.0$.
   - $\text{dist}(q_1, q_{\text{rand}}) = \sqrt{(-1)^2 + 1^2} = 1.414$.
   - $\text{dist}(q_2, q_{\text{rand}}) = \sqrt{(-1)^2 + (-1)^2} = 1.414$.
   Ties broken arbitrarily: $q_{\text{near}} = q_0$, $q_{\text{new}} = (1, 1)$.
2. **Choose Best Parent in $X_{\text{near}} = \{q_0, q_1, q_2\}$**:
   - Via $q_0$: $c(q_0) + \text{dist}(q_0, q_{\text{new}}) = 0.0 + 1.414 = 1.414$.
   - Via $q_1$: $c(q_1) + \text{dist}(q_1, q_{\text{new}}) = 2.0 + 1.414 = 3.414$.
   - Via $q_2$: $c(q_2) + \text{dist}(q_2, q_{\text{new}}) = 4.0 + 1.414 = 5.414$.
   Set parent of $q_{\text{new}}$ to $q_0$, cost $c(q_{\text{new}}) = 1.414$.
3. **Rewire Neighbors**:
   - Check $q_1$: $c(q_{\text{new}}) + \text{dist}(q_{\text{new}}, q_1) = 1.414 + 1.414 = 2.828 > c(q_1) = 2.0$ $\implies$ No change.
   - Check $q_2$: $c(q_{\text{new}}) + \text{dist}(q_{\text{new}}, q_2) = 1.414 + 1.414 = 2.828 < c(q_2) = 4.0$ $\implies$ **REWIRE**!
   Set parent of $q_2$ to $q_{\text{new}}$. Path cost to $q_2$ drops from $4.0$ to $2.828$.

---

## 5. Complexity Comparison Table

| Algorithm | Query Regime | Nearest-Neighbor Search | Collision Checks per Iteration | Optimality Guarantee |
| :--- | :--- | :--- | :--- | :--- |
| **PRM** | Multi-Query | $O(\log N)$ | $k_{\text{near}}$ checks | Suboptimal |
| **PRM\*** | Multi-Query | $O(\log N)$ | $O(\log N)$ checks | Asymptotically Optimal |
| **RRT** | Single-Query | $O(\log N)$ | $1$ segment check | Strictly Suboptimal (w.p. 1) |
| **RRT\*** | Single-Query | $O(\log N)$ | $O(\log N)$ checks | Asymptotically Optimal |
| **Informed RRT\*** | Single-Query | $O(\log N)$ (in ellipse) | $O(\log N)$ checks | Asymptotically Optimal (Accelerated) |

---

## 6. Pseudocode with Invariant Assertions

```python
def rrt_star(q_start: Point, q_goal: Point, max_iter: int, eta: float, gamma: float) -> list[Point]:
    """Execute optimal sampling-based motion planning via RRT*.
    
    Invariant: At the start of iteration n, tree T maintains minimum cost-to-come
    for all nodes relative to the current local connection graph.
    Postcondition: Returns trajectory whose cost converges almost surely to c*.
    """
    tree = {q_start: None}
    cost = {q_start: 0.0}
    
    for n in range(1, max_iter + 1):
        q_rand = sample_uniform(p_goal=0.05, goal=q_goal)
        q_near = nearest_neighbor(tree.keys(), q_rand)
        q_new = steer(q_near, q_rand, eta)
        
        if not is_collision_free(q_near, q_new):
            continue
            
        r_n = min(eta, gamma * (math.log(n) / n) ** (1 / d))
        neighbors = find_near_neighbors(tree.keys(), q_new, r_n)
        
        # Invariant: Select neighbor yielding strictly minimal cost-to-come
        best_parent = q_near
        min_cost = cost[q_near] + dist(q_near, q_new)
        for u in neighbors:
            if cost[u] + dist(u, q_new) < min_cost:
                if is_collision_free(u, q_new):
                    best_parent = u
                    min_cost = cost[u] + dist(u, q_new)
                    
        tree[q_new] = best_parent
        cost[q_new] = min_cost
        
        # Rewire: update neighbors if routing through q_new lowers cost
        for u in neighbors:
            if cost[q_new] + dist(q_new, u) < cost[u]:
                if is_collision_free(q_new, u):
                    tree[u] = q_new
                    cost[u] = cost[q_new] + dist(q_new, u)
                    propagate_cost_reduction(u, tree, cost)
                    
    return extract_path(tree, q_goal)
```

---

## 7. Edge Cases, Pathologies & Counterexamples

1. **Suboptimality of Standard RRT**: Standard RRT never rewires existing branches. If an early iteration commits to a wide detour around an obstacle, no amount of subsequent sampling will ever straighten the path.
2. **Narrow Passage Bottleneck**: If the entrance to a goal room has cross-sectional clearance $\varepsilon$, uniform sampling requires $O(1/\varepsilon^{d-1})$ samples to hit the passage. Bridge tests and Medial Axis sampling mitigate this issue.

---

## 8. Verified Primary Bibliography

1. **Kavraki, L. E., Švestka, P., Latombe, J.-C., & Overmars, M. H.** (1996). *Probabilistic roadmaps for path planning in high-dimensional configuration spaces*. IEEE Transactions on Robotics and Automation, 12(4), 566–580. DOI: `10.1109/70.508439`.
2. **LaValle, S. M., & Kuffner, J. J.** (2001). *Randomized kinodynamic planning*. International Journal of Robotics Research, 20(5), 378–400. DOI: `10.1177/02783640122067453`.
3. **Karaman, S., & Frazzoli, E.** (2011). *Sampling-based algorithms for optimal motion planning*. International Journal of Robotics Research, 30(7), 846–894. DOI: `10.1177/0278364911406761`.
4. **Gammell, J. D., Srinivasa, S. S., & Barfoot, T. D.** (2014). *Informed RRT\*: Optimal sampling-based path planning focused via an admissible ellipsoidal heuristic*. In Proc. IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS 2014), 2997–3004. DOI: `10.1109/IROS.2014.6942976`.
