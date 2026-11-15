# Randomized Numerical Linear Algebra — Pedagogical Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/15-randomized-numerical-linear-algebra`  
**Problem Set**: [`problems.md`](problems.md)

---

## Hints for Exercise 1: Gaussian Random Projection Norm Preservation Trace
- **Tier 1 (Conceptual Clue)**: Each coordinate $y_i = \sum_{j} P_{ij} x_j$ is a linear combination of independent Gaussians, hence $y_i$ is normally distributed with mean 0 and variance $\|x\|_2^2 / k$.
- **Tier 2 (Structural Clue)**: The sum $k \|y\|_2^2 / \|x\|_2^2$ follows a chi-squared distribution with $k$ degrees of freedom $\chi^2(k)$.
- **Tier 3 (Analytical Clue)**: Expected value $\mathbb{E}[\|y\|_2^2] = \|x\|_2^2$. The variance decays as $2/k$.

---

## Hints for Exercise 2: Count-Sketch Streaming Operator
- **Tier 1 (Conceptual Clue)**: Expand $\langle S u, S v \rangle = \sum_{b=1}^k (S u)_b (S v)_b$.
- **Tier 2 (Structural Clue)**: $(Su)_b = \sum_{i: h(i)=b} s(i) u_i$. Multiply out $(Su)_b (Sv)_b = \sum_{i, j: h(i)=h(j)=b} s(i) s(j) u_i v_j$.
- **Tier 3 (Analytical Clue)**: If $i \ne j$, $\mathbb{E}[s(i) s(j)] = 0$. If $i = j$, $s(i)^2 = 1$. Summing over $b$ preserves diagonal terms $\sum_i u_i v_i = \langle u, v \rangle$.
