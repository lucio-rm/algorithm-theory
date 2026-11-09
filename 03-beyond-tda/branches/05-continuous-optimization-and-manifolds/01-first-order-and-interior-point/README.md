# Sub-Branch 05.1: First-Order and Interior-Point Methods

**Parent Branch**: [`../`](../README.md) (Continuous Optimization and Manifolds)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Continuous optimization seeks to minimize a function $f: \mathbb{R}^d \to \mathbb{R}$ subject to constraints $x \in K \subseteq \mathbb{R}^d$. The two dominant mathematical paradigms are:
1. **First-Order Methods**: Rely exclusively on function values and gradients ($\nabla f$), offering cheap iterations suitable for ultra-large scale machine learning and convex signal recovery.
2. **Interior-Point Methods (IPMs)**: Utilize second-order Hessian curvature ($\nabla^2 f$) to traverse the smooth *central path* through the interior of the feasible cone, solving LPs, QPs, and SDPs in polynomial iterations with high precision.

---

## 2. Mathematical Formalization

### 2.1 First-Order Smooth Convex Convergence
Let $f$ be convex and $L$-smooth. Standard gradient descent with step size $\eta = 1/L$:
$$x_{k+1} = x_k - \frac{1}{L} \nabla f(x_k)$$
By the descent lemma:
$$f(x_{k+1}) \le f(x_k) - \frac{1}{2L} \|\nabla f(x_k)\|^2$$
Summing across $k$ steps proves the rate $f(x_k) - f(x^*) \le \frac{2L \|x_0 - x^*\|^2}{k}$.
Nesterov's momentum adds a memory term $y_k = x_k + \beta_k (x_k - x_{k-1})$ which uses estimate sequences to prove the optimal $O(1/k^2)$ rate.

### 2.2 Interior-Point Path-Following
For a linear program $\min \langle c, x \rangle$ s.t. $A x = b, x \ge 0$, the logarithmic barrier is:
$$F_\mu(x) = \langle c, x \rangle - \mu \sum_{j=1}^n \ln x_j$$
As the barrier parameter $\mu \to 0$, the minimizers $x^*(\mu)$ trace the smooth **central path** converging to the optimal LP vertex.
Newton's method solves the perturbed KKT system:
$$\begin{pmatrix} X & 0 & S \\ A & 0 & 0 \\ 0 & A^\top & I \end{pmatrix} \begin{pmatrix} \Delta x \\ \Delta y \\ \Delta s \end{pmatrix} = \begin{pmatrix} \sigma \mu \mathbf{1} - X S \mathbf{1} \\ 0 \\ 0 \end{pmatrix}$$
where $X = \text{diag}(x)$ and $S = \text{diag}(s)$. Predictor-corrector methods (Mehrotra 1992) achieve convergence in $O(\sqrt{n} \log(1/\varepsilon))$ steps.

---

## 3. Enterprise Applications

- **Semiconductor Process Modeling**: Fast gradient-based inverse lithography adjusting photomask geometries.
- **Financial Portfolio Rebalancing**: Quadratic programming solvers (OSQP, Clarabel) executing real-time high-throughput trade execution under risk factor constraints.
