# Sub-Branch 19.1: Submodular Minimization and the Lovász Extension

**Parent Branch**: [`../`](../README.md) (Operations Research and Combinatorial Optimization)  
**Classification**: Central Algorithmic Discipline  
**Difficulty**: Level 4 (Advanced Disciplinary Sub-Branch)

---

## 1. Submodular Functions and Distributive Lattices
A set function $f: 2^V 	o \mathbb{R}$ on ground set $V$ ($|V| = n$) is **submodular** if for all $S, T \subseteq V$:
$$f(S) + f(T) \ge f(S \cup T) + f(S \cap T)$$
Equivalently, it satisfies the law of diminishing returns:
$$f(S \cup \{v\}) - f(S) \ge f(T \cup \{v\}) - f(T) \quad (\forall S \subseteq T \subseteq V \setminus \{v\})$$

### 1.1 The Base Polytope $B(f)$
The submodular polyhedron $P(f)$ and base polytope $B(f)$ are defined as:
$$P(f) = \{x \in \mathbb{R}^V : x(S) \le f(S) \; (\forall S \subseteq V)\}$$
$$B(f) = \{x \in P(f) : x(V) = f(V)\}$$
Edmonds (1970) proved that maximizing a linear objective $c^T x$ over $B(f)$ can be solved exactly by the greedy algorithm ordering coordinates by decreasing $c_i$.

---

## 2. The Lovász Extension
For any set function $f$, its **Lovász extension** $\hat{f}: [0, 1]^V \to \mathbb{R}$ is defined as:
$$\hat{f}(x) = \sum_{i=1}^n x_{\pi(i)} \left( f(\{\pi(1), \dots, \pi(i)\}) - f(\{\pi(1), \dots, \pi(i-1)\}) \right)$$
where $\pi$ is a permutation sorting $x$: $x_{\pi(1)} \ge x_{\pi(2)} \ge \dots \ge x_{\pi(n)} \ge 0$.
**Fundamental Theorem of Lovász (1983)**:
> $\hat{f}$ is convex if and only if $f$ is submodular. Moreover, $\min_{S \subseteq V} f(S) = \min_{x \in [0, 1]^V} \hat{f}(x)$.

---

## 3. Strongly Polynomial Submodular Minimization
Unlike NP-hard submodular maximization, submodular function minimization (SFM) is solvable in polynomial time:
- Grötschel, Lovász, Schrijver (1981): Weakly polynomial via the Ellipsoid method.
- Iwata, Fleischer, Fujishige (2001) / Schrijver (2000): First combinatorial strongly polynomial algorithms running in $O(n^7 \log^2 n)$ and $O(n^8)$ time.

---

## 4. Recommended Readings
- Lovász (1983) — *Submodular Functions and Convexity*. Mathematical Programming.
- Edmonds (1970) — *Submodular Functions, Matroids, and Certain Polyhedra*. Combinatorial Structures.
- Iwata, Fleischer, Fujishige (2001) — *A Combinatorial Strongly Polynomial Algorithm for Minimizing Submodular Functions*. J. ACM 48(4).
