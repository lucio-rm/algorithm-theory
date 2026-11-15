# Database Theory & Worst-Case Optimal Joins — Progressive Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins`  
**Problem Set**: [`problems.md`](problems.md)

---

### Hint 1: Level 0 — Exercise 1 (AGM Bound for Triangle Query)
- The constraints for vertices $A, B, C$ are:
  $x_R + x_T \ge 1$ (for vertex $A$),
  $x_R + x_S \ge 1$ (for vertex $B$),
  $x_S + x_T \ge 1$ (for vertex $C$).
- Summing all three inequalities yields $2(x_R + x_S + x_T) \ge 3$, which implies $x_R + x_S + x_T \ge 3/2$.
- The symmetric point $x_R = x_S = x_T = 1/2$ achieves equality, giving AGM bound $N^{1/2} N^{1/2} N^{1/2} = N^{3/2}$.

---

### Hint 2: Level 1 — Exercise 2 (Prefix Trie Indexing & Seek)
- Use Python's built-in `bisect.bisect_left(self.keys, target, lo=self.idx)`.
- If `bisect_left` returns an index equal to `len(self.keys)`, set `self.idx = len(self.keys)` so `at_end()` returns `True`.

---

### Hint 3: Level 2 — Exercise 3 (Leapfrog Search)
- Maintain `max_key = max(it.key() for it in active)`.
- If `cur.key() < max_key`, call `cur.seek(max_key)`.
- If `cur.at_end()` is true after seeking, break immediately (no further intersection is possible).
- When all active iterators have `key() == max_key`, append `max_key` to output, advance one iterator via `next()`, and update `max_key`.

---

### Hint 4: Level 3 — Exercise 4 (Leapfrog Triejoin Engine)
- Process attributes sequentially according to the global order.
- At attribute $A_j$, find all relations whose schema contains $A_j$. Create a `LinearKeyIter` from each relation's current trie node.
- Intersect these iterators using `leapfrog_search`.
- For each matching key, step down into child nodes and recurse for attribute $A_{j+1}$.

---

### Hint 5: Level 4 — Exercise 5 (Fractional Edge Cover LP Solver)
- In the dual linear program, the constraints are $A^T y \le w$ with $y \ge 0$.
- When relations are symmetric (e.g. 4-cycle $C_4$), the fractional edge cover assigns $x_e = 1/2$ to each of the 4 edges, giving objective value $4 \times (1/2) = 2.0$.
- For cardinalities $N$, the AGM bound is $(N)^{1/2} \times (N)^{1/2} \times (N)^{1/2} \times (N)^{1/2} = N^2$.

---

### Hint 6: Level 5 — Exercise 6 (Hypertree Decompositions)
- An acyclic hypergraph (such as a tree of relations) admits a tree decomposition of width 1.
- In Yannakakis's two-pass algorithm, bottom-up semi-joins filter dangling tuples, followed by a top-down pass that computes the join with zero intermediate non-surviving tuples.

---

### Hint 7: Level 6 — Exercise 7 (Dynamic WCOJ Maintenance)
- In dynamic graphs, inserting an edge $(u, v)$ into $R$ can create $\Theta(N)$ new triangles in the worst case.
- Maintaining the prefix trie requires logarithmic dictionary or sorted list updates (`bisect.insort`).
