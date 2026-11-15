# Sub-Branch 17.1: Configuration Spaces and Exact Planning

> **Parent Treatise**: [Branch 17 Monograph](../../17-algorithmic-robotics-and-motion-planning.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`robotics_motion_planning.py`](../robotics_motion_planning.py) (`minkowski_sum_2d`, `ExactCellDecomposition`)  
> **Exercise Suite**: [`problems.md`](../exercises/problems.md) (Exercises 1, 2) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition: Shrinking Robots to Points

In everyday life, moving a large sofa through a narrow staircase or maneuvering an articulated excavator arm requires constantly checking whether any part of the physical object collides with the walls. The geometric interaction between a complex moving shape and a set of static obstacles seems hopelessly complicated.

The fundamental insight of **Configuration Space ($\mathcal{C}$-space)**—introduced by Lozano-Pérez (1983)—is that we can transform this problem:
1. By "growing" every obstacle by the geometry of the robot (using the mathematical operation of the **Minkowski difference**), we construct the **obstacle configuration space ($\mathcal{C}_{\text{obs}}$)**.
2. The robot itself is correspondingly shrunk down to an infinitesimal **point**.
3. Path planning for an arbitrary geometric body amidst physical obstacles is transformed into pure **point-robot pathfinding** inside the collision-free configuration manifold $\mathcal{C}_{\text{free}} = \mathcal{C} \setminus \mathcal{C}_{\text{obs}}$.

For robots with few degrees of freedom (e.g. 2D translational robots), we can construct exact geometric roadmaps or cell decompositions that guarantee finding a path if one exists, or provably asserting that no path is possible.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathcal{W} \subset \mathbb{R}^d$ | Physical workspace ($d \in \{2, 3\}$). |
| $\mathcal{A}(q) \subset \mathcal{W}$ | Geometry of the robot occupying workspace when configured at state $q \in \mathcal{C}$. |
| $\mathcal{B} \subset \mathcal{W}$ | Static obstacle in workspace. |
| $\mathcal{C}_{\text{obs}}(\mathcal{B}) = \{q \in \mathcal{C} : \mathcal{A}(q) \cap \mathcal{B} \ne \emptyset\}$ | $\mathcal{C}$-space obstacle corresponding to workspace obstacle $\mathcal{B}$. |
| $\mathcal{P} \oplus \mathcal{Q} = \{p + q : p \in \mathcal{P}, q \in \mathcal{Q}\}$ | Minkowski sum of two geometric sets. |
| $-\mathcal{A} = \{-a : a \in \mathcal{A}\}$ | Inverted robot geometry reflected across its coordinate origin. |
| $\mathcal{C}_{\text{free}} = \mathcal{C} \setminus \mathcal{C}_{\text{obs}}$ | Open, collision-free configuration manifold. |
| $\mathrm{SE}(d) = \mathbb{R}^d \rtimes \mathrm{SO}(d)$ | Special Euclidean group of rigid body translations and rotations. |

### The Minkowski Difference Formulation
For a purely translating robot $\mathcal{A}(q) = \mathcal{A} + q$ (where $q \in \mathbb{R}^d$), collision occurs if and only if $(\mathcal{A} + q) \cap \mathcal{B} \ne \emptyset$.  
This is mathematically equivalent to:
$$\exists a \in \mathcal{A}, b \in \mathcal{B} \quad \text{such that} \quad a + q = b \iff q = b - a.$$
Therefore, the configuration space obstacle is the exact Minkowski sum of $\mathcal{B}$ and $-\mathcal{A}$:
$$\mathcal{C}_{\text{obs}}(\mathcal{B}) = \mathcal{B} \oplus (-\mathcal{A}).$$

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### Theorem 1 (Complexity of 2D Convex Minkowski Sum)
Let $\mathcal{A}$ and $\mathcal{B}$ be convex polygons in $\mathbb{R}^2$ with $n$ and $m$ vertices, respectively. The Minkowski sum $\mathcal{A} \oplus \mathcal{B}$ is a convex polygon with at most $n + m$ vertices, computable in $O(n + m)$ time.

**Step-by-Step Proof**:
1. *External Normal Vectors*: Each edge of a convex polygon has an outward pointing normal vector. The sequence of outward normals around a convex polygon turns counterclockwise from $0$ to $2\pi$.
2. *Extreme Points*: An extreme point of $\mathcal{A} \oplus \mathcal{B}$ in direction $\mathbf{v}$ is the sum of the extreme point of $\mathcal{A}$ in direction $\mathbf{v}$ and the extreme point of $\mathcal{B}$ in direction $\mathbf{v}$:
   $$\operatorname{argmax}_{x \in \mathcal{A} \oplus \mathcal{B}} \langle x, \mathbf{v} \rangle = \operatorname{argmax}_{a \in \mathcal{A}} \langle a, \mathbf{v} \rangle + \operatorname{argmax}_{b \in \mathcal{B}} \langle b, \mathbf{v} \rangle.$$
3. *Angular Merging*: The edges of $\mathcal{A} \oplus \mathcal{B}$ correspond directly to the edges of $\mathcal{A}$ and $\mathcal{B}$ ordered by their outward normal angles in $[0, 2\pi)$.
4. *Linear-Time Scan*: Since both polygons already have their edges sorted cyclically, merging the two cyclic sequences takes $O(n + m)$ time via standard two-finger angular merging. The resulting polygon has at most $n + m$ edges. $\blacksquare$

### Theorem 2 (Canny's Silhouette Roadmap Single-Exponential Bound)
For a semi-algebraic configuration space defined by $m$ polynomial constraints of degree at most $d$ in $k$ dimensions, an exact connected 1-dimensional roadmap can be computed in $(m \cdot d)^{O(k)}$ time.

---

## 4. Worked Numerical Trace: Convex Minkowski Difference

Let workspace obstacle $\mathcal{B}$ be a rectangle:
$$\mathcal{B} = \operatorname{conv}\big( (1, 1), (4, 1), (4, 3), (1, 3) \big).$$
Let robot $\mathcal{A}$ be a horizontal bar centered at origin:
$$\mathcal{A} = \operatorname{conv}\big( (-1, 0), (1, 0) \big).$$

### Step 1: Compute $-\mathcal{A}$
Reflect $\mathcal{A}$ across the origin:
$$-\mathcal{A} = \{-a : a \in \mathcal{A}\} = \operatorname{conv}\big( (1, 0), (-1, 0) \big) = \mathcal{A}.$$

### Step 2: Compute Vertices of $\mathcal{C}_{\text{obs}} = \mathcal{B} \oplus (-\mathcal{A})$
Add each vertex of $-\mathcal{A} \in \{(-1, 0), (1, 0)\}$ to each vertex of $\mathcal{B}$:
- From $(1, 1)$: $(1-1, 1) = (0, 1)$ and $(1+1, 1) = (2, 1)$.
- From $(4, 1)$: $(4-1, 1) = (3, 1)$ and $(4+1, 1) = (5, 1)$.
- From $(4, 3)$: $(4-1, 3) = (3, 3)$ and $(4+1, 3) = (5, 3)$.
- From $(1, 3)$: $(1-1, 3) = (0, 3)$ and $(1+1, 3) = (2, 3)$.

### Step 3: Convex Hull of Candidates
Taking the outer envelope yields the expanded rectangle:
$$\mathcal{C}_{\text{obs}} = \operatorname{conv}\big( (0, 1), (5, 1), (5, 3), (0, 3) \big).$$
The obstacle expanded horizontally by $1.0$ unit on the left and $1.0$ unit on the right, exactly matching the robot's width! A point robot at $(x, y)$ is collision-free if and only if $(x, y) \notin [0, 5] \times [1, 3]$.

---

## 5. Complexity Comparison Table

| Method | Dimension $k$ | Obstacle Type | Time Complexity | Completeness |
| :--- | :--- | :--- | :--- | :--- |
| **Visibility Graph** | $k = 2$ | 2D Polygons ($N$ vertices) | $O(N^2 \log N)$ or $O(N^2)$ | Exact Shortest Path |
| **Trapezoidal Cell Decomposition** | $k = 2$ | 2D Polygons ($N$ vertices) | $O(N \log N)$ | Exact Complete |
| **Cylindrical Algebraic Decomposition** | Arbitrary $k$ | Semi-algebraic polynomials | $2^{2^{O(k)}}$ (doubly exponential) | Exact Complete |
| **Canny's Silhouette Roadmap** | Arbitrary $k$ | Semi-algebraic polynomials | $(nd)^{O(k)}$ (single exponential) | Exact Complete |
| **Sampling-Based (PRM/RRT)** | Arbitrary $k$ | Black-box collision checks | $O(N \log N)$ iterations | Probabilistically Complete |

---

## 6. Pseudocode with Invariant Assertions

```python
def compute_minkowski_sum_2d(poly_a: list[Point], poly_b: list[Point]) -> list[Point]:
    """Compute Minkowski sum of two convex polygons in O(|A| + |B|) time.
    
    Precondition: poly_a and poly_b are convex with vertices sorted CCW.
    Invariant: Two-finger scan merges edges ordered by normal angles in [0, 2pi).
    Postcondition: Returns convex polygon vertices of A (+) B.
    """
    normals_a = get_outward_normals(poly_a)
    normals_b = get_outward_normals(poly_b)
    
    i, j = 0, 0
    merged_vertices = []
    
    while i < len(poly_a) or j < len(poly_b):
        # Current extreme vertex is sum of current vertices
        curr_pt = Point(poly_a[i % len(poly_a)].x + poly_b[j % len(poly_b)].x,
                        poly_a[i % len(poly_a)].y + poly_b[j % len(poly_b)].y)
        merged_vertices.append(curr_pt)
        
        # Advance the pointer whose edge normal angle is smaller
        if angle(normals_a[i % len(poly_a)]) < angle(normals_b[j % len(poly_b)]):
            i += 1
        elif angle(normals_a[i % len(poly_a)]) > angle(normals_b[j % len(poly_b)]):
            j += 1
        else:
            i += 1
            j += 1
            
    return prune_collinear(merged_vertices)
```

---

## 7. Edge Cases, Pathologies & Counterexamples

1. **Non-Convex Minkowski Explosion**: If $\mathcal{A}$ has $n$ vertices and $\mathcal{B}$ has $m$ vertices but either is non-convex, their Minkowski sum can have $\Theta(n^2 m^2)$ complexity and contain multiple internal holes. Standard algorithms decompose non-convex shapes into convex pieces, compute pairwise sums, and perform polygon union.
2. **Touch-at-a-Point Singularity**: When $\mathcal{C}_{\text{free}}$ has isolated points or zero-clearance bottlenecks, exact algorithms can find paths that are physically infeasible due to infinitesimal sensor/actuator uncertainty.

---

## 8. Verified Primary Bibliography

1. **Reif, J. H.** (1979). *Complexity of the mover's problem and generalizations*. In Proc. 20th IEEE Annual Symposium on Foundations of Computer Science (FOCS 1979), 421–427. DOI: `10.1109/SFCS.1979.10`.
2. **Schwartz, J. T., & Sharir, M.** (1983). *On the "Piano Movers" problem. II. General techniques for computing topological properties of real algebraic manifolds*. Advances in Applied Mathematics, 4(3), 298–351. DOI: `10.1016/0196-8858(83)90014-3`.
3. **Canny, J.** (1988). *The Complexity of Robot Motion Planning*. MIT Press, Cambridge, MA. ISBN: `9780262031363`.
