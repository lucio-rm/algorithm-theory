# Sub-Branch 19.3: Interior Point Methods and Primal-Dual Flows

**Parent Branch**: [`../`](../README.md) (Operations Research and Combinatorial Optimization)  
**Classification**: Central Algorithmic Discipline  
**Difficulty**: Level 4 (Advanced Disciplinary Sub-Branch)

---

## 1. Foundations of Interior Point Methods
Narendra Karmarkar's 1984 polynomial-time projective algorithm revolutionized linear programming, proving that algorithms traversing the interior of the polyhedral cone can substantially outperform the Simplex algorithm on large-scale instances.

### 1.1 The Logarithmic Barrier & Central Path
For standard form LP:
$$\min c^T x \quad \text{s.t.} \quad Ax = b, \quad x \ge 0$$
the barrier problem introduces parameter $\mu > 0$:
$$\min c^T x - \mu \sum_{j=1}^n \ln x_j \quad \text{s.t.} \quad Ax = b$$
The unique minimizers $x(\mu)$ define the **central path** as $\mu \to 0$.

---

## 2. Primal-Dual Path Following
Primal-dual algorithms maintain both primal variables $x > 0$ and dual slack variables $s = c - A^T y > 0$. At each step, a damped Newton step solves the perturbed KKT system:
$$\begin{bmatrix} A & 0 & 0 \\ 0 & A^T & I \\ S & 0 & X \end{bmatrix} \begin{bmatrix} \Delta x \\ \Delta y \\ \Delta s \end{bmatrix} = \begin{bmatrix} b - Ax \\ c - A^T y - s \\ \mu e - XSe \end{bmatrix}$$
Short-step path-following methods reduce $\mu$ by $(1 - \theta / \sqrt{n})$ per iteration, guaranteeing convergence in $O(\sqrt{n} \log(1/\varepsilon))$ iterations.

---

## 3. The Modern Breakthrough: Almost-Linear-Time Flows
In 2022, Chen, Kyng, Liu, Peng, Gutenberg, and Sachdeva achieved the historic breakthrough:
$$\text{Maximum Flow in } O(m^{1 + o(1)}) \text{ time}$$
by combining interior point methods with $\ell_1$-barrier functions, dynamic data structures for maintaining electrical flows, and Laplacian spectral sparsification.

---

## 4. Recommended Readings
- Karmarkar (1984) — *A New Polynomial-Time Algorithm for Linear Programming*. Combinatorica 4(4).
- Wright (1997) — *Primal-Dual Interior-Point Methods*. SIAM.
- Chen, Kyng, Liu, Peng, Gutenberg, Sachdeva (2022) — *Maximum Flow and Minimum-Cost Flow in Almost-Linear Time*. FOCS 2022.
