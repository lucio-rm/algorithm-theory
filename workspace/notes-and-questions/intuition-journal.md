# Mathematical Intuitions Journal (`workspace/notes-and-questions/intuition-journal.md`)

Use this space to explain algorithmic principles in your own words. When you can describe an algorithm geometrically, physically, or intuitively without looking at formulas, you truly understand it.

---

## 1. Geometric & Physical Analogies

### Duality in Linear Programming
- *Physical Analogy*: Think of a polyhedron as a mechanical container holding a particle pulled by a gravitational field in direction $c$. The optimal point $x^*$ is where the particle comes to rest against the boundary walls. The dual variables $y_i^*$ represent the physical normal reaction forces exerted by the constraining walls on the particle to balance gravity ($\sum y_i A_i = c$). By Complementary Slackness, if a wall does not touch the particle ($a_i^T x^* < b_i$), it exerts zero force ($y_i^* = 0$).

### Residual Graphs in Network Flows
- *Economic Analogy*: A forward edge $(u, v)$ with residual capacity $c(u, v) - f(u, v)$ represents available surplus transmission bandwidth. A backward edge $(v, u)$ with residual capacity $f(u, v)$ represents the ability to *cancel* previously routed flow and reassign it to a different consumer without violating conservation. Augmenting along a backward edge is economically equivalent to a multilateral trade swap.

### Dynamic Programming as Shortest Path in a DAG
- *Topological Analogy*: Every discrete dynamic programming problem with optimal substructure and acyclic state transitions is mathematically isomorphic to finding the shortest (or longest) path in a Directed Acyclic Graph (DAG) whose vertices are states and whose edges are valid transitions. The topological ordering guarantees that when computing state $S$, all predecessor states have already achieved their exact optimal cost.

---

## 2. Personal Notes & Breakthroughs

*(Add your own reflections below as you study each module!)*

### [Note 1] Date: 
- **Paradigm**: 
- **My Intuition**: 
