# Sub-Branch 19.3: Interior Point Methods and Primal-Dual Flows

> **Parent Treatise**: [Branch 19 Monograph](../../19-operations-research-and-combinatorial-optimization.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`submodular_optimization.py`](../submodular_optimization.py) (`PrimalDualInteriorPoint`)  
> **Exercise Suite**: [`problems.md`](../exercises/problems.md) (Exercises 6, 7) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition: Tunneling Through the Polytope

For over thirty years following George Dantzig's invention of the **Simplex algorithm** (1947), linear programming was solved by traversing the external vertices and edges of a polyhedral polytope. While Simplex is empirically fast on average instances, **Klee and Minty (1972)** constructed a famous perturbed hypercube on which Simplex visits all $2^n$ vertices, taking exponential time in the worst case!

In 1984, **Narendra Karmarkar** astonished the scientific world by introducing **Interior Point Methods (IPMs)**:
1. Instead of crawling along the exterior boundary edges of the polytope, an interior point method tunnels directly through the **interior** of the feasible region.
2. It introduces a smooth **logarithmic barrier function** that repels the search iterate away from the polyhedral boundary walls.
3. As the barrier penalty parameter $\mu \to 0$, the trajectory of unconstrained minimizers traces a smooth, elegant curve called the **Central Path**.
4. By following the central path using damped **Newton-Raphson steps**, modern primal-dual path-following algorithms reach an $\varepsilon$-optimal solution in strictly polynomial time—requiring only $O(\sqrt{n} \log(1/\varepsilon))$ iterations!

In 2022, **Chen et al.** connected interior point methods directly to network flows, achieving the historic breakthrough of **Maximum Flow and Minimum-Cost Flow in $m^{1+o(1)}$ almost-linear time** by coupling $\ell_1$-interior point methods with dynamic data structures for maintaining electrical flows.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\min c^T x \quad \text{s.t.} \quad A x = b, \; x \ge 0$ | Primal standard-form Linear Program ($A \in \mathbb{R}^{m \times n}, c, x \in \mathbb{R}^n, b \in \mathbb{R}^m$). |
| $\max b^T y \quad \text{s.t.} \quad A^T y + s = c, \; s \ge 0$ | Dual standard-form Linear Program ($y \in \mathbb{R}^m, s \in \mathbb{R}^n$). |
| $\Phi(x) = -\sum_{j=1}^n \ln x_j$ | Standard logarithmic barrier function on positive orthant $\mathbb{R}_{++}^n$. |
| $\mu > 0$ | Barrier penalty parameter governing distance to boundary. |
| $\mathcal{C} = \{(x(\mu), y(\mu), s(\mu)) : \mu > 0\}$ | The continuous Central Path of primal-dual analytic centers. |
| $x^T s = \sum_{j=1}^n x_j s_j = n\mu$ | Exact duality gap between primal and dual objective values along central path. |
| $X = \operatorname{diag}(x), \; S = \operatorname{diag}(s)$ | Diagonal scaling matrices of primal iterates and dual slack variables. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### Theorem 1 (Convergence of Short-Step Path-Following IPM; Wright 1997)
Let $(x^0, y^0, s^0)$ be an initial strictly feasible primal-dual point in the 2-norm neighborhood of the central path:
$$\mathcal{N}_2(\theta) = \left\{ (x, y, s) \in \mathcal{F}^o : \|X S \mathbf{1} - \mu \mathbf{1}\|_2 \le \theta \mu \right\}, \quad \text{with } \theta = 0.4.$$
By updating barrier parameter $\mu_{k+1} = (1 - \sigma / \sqrt{n}) \mu_k$ (where $\sigma = 0.4$) and taking a single Newton step, the iterate $(x^{k+1}, y^{k+1}, s^{k+1})$ remains within $\mathcal{N}_2(\theta)$. The algorithm reaches an $\varepsilon$-accurate solution in:
$$N_{\text{iter}} = O\left(\sqrt{n} \log \frac{n \mu_0}{\varepsilon}\right) \text{ Newton iterations}.$$

**Step-by-Step Proof**:
1. *Perturbed KKT System*: Along the central path, the Karush-Kuhn-Tucker conditions are:
   $$A x = b, \quad A^T y + s = c, \quad X S \mathbf{1} = \mu \mathbf{1}, \quad x > 0, \; s > 0.$$
2. *Linearized Newton Step*: Given current iterate $(x, y, s)$, the Newton direction $(\Delta x, \Delta y, \Delta s)$ solves:
   $$\begin{pmatrix} A & 0 & 0 \\ 0 & A^T & I \\ S & 0 & X \end{pmatrix} \begin{pmatrix} \Delta x \\ \Delta y \\ \Delta s \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ \mu \mathbf{1} - X S \mathbf{1} \end{pmatrix}.$$
3. *Orthogonality of Primal and Dual Steps*:
   From row 1, $A \Delta x = 0 \implies \Delta x \in \operatorname{null}(A)$.  
   From row 2, $\Delta s = -A^T \Delta y \implies \Delta s \in \operatorname{range}(A^T) = (\operatorname{null}(A))^\perp$.  
   Therefore, $\Delta x$ and $\Delta s$ are strictly orthogonal: $\langle \Delta x, \Delta s \rangle = \Delta x^T \Delta s = 0$!
4. *Duality Gap Evolution*:
   $$\begin{aligned}
   (x + \Delta x)^T (s + \Delta s) &= x^T s + x^T \Delta s + s^T \Delta x + \Delta x^T \Delta s \\
   &= x^T s + \mathbf{1}^T (X \Delta s + S \Delta x) + 0 \\
   &= x^T s + \mathbf{1}^T (\mu \mathbf{1} - X S \mathbf{1}) = x^T s + n\mu - x^T s = n\mu.
   \end{aligned}$$
   The duality gap contracts exactly to $n\mu$!
5. *Quadratic Convergence of Centrality Residual*:
   Evaluating the new centrality vector:
   $$X_{k+1} S_{k+1} \mathbf{1} - \mu \mathbf{1} = \Delta X \Delta S \mathbf{1}.$$
   Using the self-concordance bound and orthogonality: $\|\Delta X \Delta S \mathbf{1}\|_2 \le \frac{1}{\sqrt{8}} \|X^{-1/2} S^{-1/2}(\mu \mathbf{1} - X S \mathbf{1})\|_2^2 \le \theta \mu$. The iterate remains strictly inside $\mathcal{N}_2(\theta)$.
6. *Linear Convergence Rate*: Because $\mu_k = (1 - \sigma / \sqrt{n})^k \mu_0 \le e^{-k\sigma / \sqrt{n}} \mu_0$, driving $\mu_k \le \varepsilon / n$ requires $k = O(\sqrt{n} \ln(n\mu_0 / \varepsilon))$ steps. $\blacksquare$

---

## 4. Worked Numerical Trace: 1D Primal-Dual Newton Step

Consider the 1D barrier LP:
$$\min 2x \quad \text{s.t.} \quad x \ge 0, \quad \text{barrier objective } \min 2x - \mu \ln x.$$
Dual problem: $s = 2$. Central path condition: $x \cdot s = \mu \implies x(\mu) = \mu / 2$.  
Let current iterate be $x = 1.0, s = 1.0$ (duality gap $x s = 1.0$).  
Target barrier parameter $\mu = 0.5$ (aiming to reduce duality gap from $1.0$ down to $0.5$).

### Step 1: Compute Residuals
- Dual slack condition: $s = c = 2 \implies r_d = c - s = 2 - 1 = 1.0$.
- Centrality condition: $r_{xs} = \mu - xs = 0.5 - 1.0(1.0) = -0.5$.

### Step 2: Newton Equation
$$\begin{pmatrix} 1 & 0 \\ s & x \end{pmatrix} \begin{pmatrix} \Delta s \\ \Delta x \end{pmatrix} = \begin{pmatrix} r_d \\ r_{xs} \end{pmatrix} \implies \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix} \begin{pmatrix} \Delta s \\ \Delta x \end{pmatrix} = \begin{pmatrix} 1.0 \\ -0.5 \end{pmatrix}.$$
- From row 1: $\Delta s = 1.0$.
- From row 2: $1.0(\Delta s) + 1.0(\Delta x) = -0.5 \implies 1.0(1.0) + \Delta x = -0.5 \implies \Delta x = -1.5$.

### Step 3: Damped Step Update
Choose step length $\alpha = 0.5$ to maintain positivity $x > 0$:
$$x_{\text{new}} = x + \alpha \Delta x = 1.0 + 0.5(-1.5) = 1.0 - 0.75 = 0.25.$$
$$s_{\text{new}} = s + \alpha \Delta s = 1.0 + 0.5(1.0) = 1.0 + 0.5 = 1.5.$$
New duality gap:
$$x_{\text{new}} s_{\text{new}} = 0.25 \times 1.5 = 0.375.$$
Notice the duality gap collapsed from $1.0$ to $0.375$, driving the iterate closer to the true central path point $x(0.5) = 0.25$!

---

## 5. Complexity Comparison Table

| Paradigm | Worst-Case Iterations | Work per Iteration | Total Worst-Case Time | Practical Behaviour |
| :--- | :--- | :--- | :--- | :--- |
| **Dantzig Simplex** | $\Theta(2^n)$ (Klee-Minty) | $O(m^2)$ (tableau update) | Exponential $\Omega(2^n)$ | Fast on average |
| **Khachiyan Ellipsoid** | $O(n^2 L)$ | $O(n^2)$ | $O(n^4 L)$ (Weakly Poly) | Slow in practice |
| **Karmarkar Projective** | $O(n L)$ | $O(n^{2.5})$ | $O(n^{3.5} L)$ | Polynomial breakthrough |
| **Short-Step Primal-Dual IPM** | $O(\sqrt{n} \log(1/\varepsilon))$ | $O(n^\omega)$ (linear solve) | $O(n^{\omega + 0.5} \log(1/\varepsilon))$ | Robust & predictable |
| **Chen et al. Almost-Linear (2022)** | $\operatorname{polylog}(n)$ IPM passes | Dynamic Laplacian maintenance | $O(m^{1 + o(1)})$ | Optimal for network flows |

---

## 6. Pseudocode with Invariant Assertions

```python
def primal_dual_ipm(A, b, c, tol=1e-8, max_iter=100):
    """Solve standard-form linear program using Primal-Dual Path-Following.
    
    Invariant: At each iteration, iterates satisfy x > 0, s > 0, and
    duality gap mu = x^T s / n strictly decreases towards zero.
    """
    x, y, s = initialize_strictly_feasible(A, b, c)
    n = len(x)
    
    for _ in range(max_iter):
        mu = dot(x, s) / n
        if mu < tol:
            return x, y, s  # Converged to epsilon-optimality!
            
        # Target barrier reduction
        sigma = 0.1  # Aggressive predictor-corrector centering
        mu_target = sigma * mu
        
        # Form and solve Newton KKT system
        dx, dy, ds = solve_newton_kkt(A, b, c, x, y, s, mu_target)
        
        # Step length clipping to ensure positivity (ratio test)
        alpha_p = 0.99 * min([1.0] + [-x[i] / dx[i] for i in range(n) if dx[i] < 0])
        alpha_d = 0.99 * min([1.0] + [-s[i] / ds[i] for i in range(n) if ds[i] < 0])
        alpha = min(alpha_p, alpha_d)
        
        # Update iterates
        x = [x[i] + alpha * dx[i] for i in range(n)]
        y = [y[j] + alpha * dy[j] for j in range(len(y))]
        s = [s[i] + alpha * ds[i] for i in range(n)]
        
    return x, y, s
```

---

## 7. Edge Cases, Pathologies & Counterexamples

1. **Step-Length Clipping & Jamming**: If an iterate approaches the boundary too closely ($\min_i x_i \to 0$), the ratio test forces step size $\alpha \to 0$, causing Newton steps to jam. Predictor-corrector techniques (Mehrotra 1992) use centering steps to steer iterates back toward the analytic center of the central path.
2. **Primal-Dual Infeasibility**: If a linear program is primal infeasible or unbounded, standard central path assumptions fail. Modern production solvers implement **Homogeneous Self-Dual Embeddings** (Ye, Todd, Mizuno 1994), which detect primal infeasibility, dual infeasibility, or optimal solutions simultaneously.

---

## 8. Verified Primary Bibliography

1. **Karmarkar, N.** (1984). *A new polynomial-time algorithm for linear programming*. Combinatorica, 4(4), 373–395. DOI: `10.1007/BF02579150`.
2. **Nesterov, Y., & Nemirovski, A.** (1994). *Interior-Point Polynomial Algorithms in Convex Programming*. SIAM Studies in Applied Mathematics, Vol. 13. DOI: `10.1137/1.9781611970791`.
3. **Wright, S. J.** (1997). *Primal-Dual Interior-Point Methods*. SIAM, Philadelphia. DOI: `10.1137/1.9781611971453`.
4. **Chen, L., Kyng, R., Liu, Y. P., Peng, R., Gutenberg, M. P., & Sachdeva, S.** (2022). *Maximum flow and minimum-cost flow in almost-linear time*. In Proc. 63rd IEEE Annual Symposium on Foundations of Computer Science (FOCS 2022), 612–623. DOI: `10.1109/FOCS54457.2022.00064`.
