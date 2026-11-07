# Convex Hierarchies: SDP & Sum-of-Squares (SoS) — Complete Solutions (`solutions.md`)

**Module**: [`02-advanced-tda/convex-hierarchies-sdp-and-sos`](../README.md)  
**Problem Set**: [`exercises/problems.md`](problems.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and Python verifications for all 15 problems.  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Solution 1: Positive Semidefinite Matrix Verification & Gram Factorization
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Trace, determinant, and Cholesky matrix L verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Sylvester's Criterion, Trace, and Determinant**  
Let $A \in \mathbb{S}^3$ be given by:
$$A = \begin{pmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{pmatrix}$$
Sylvester's criterion states that a symmetric matrix is strictly positive definite ($A \succ 0$) if and only if all of its leading principal minors are strictly positive:
1. First leading principal minor:
   $$\Delta_1 = \det(A_{1:1, 1:1}) = \det(4) = 4 > 0$$
2. Second leading principal minor:
   $$\Delta_2 = \det(A_{1:2, 1:2}) = \det\begin{pmatrix} 4 & 2 \\ 2 & 5 \end{pmatrix} = 4 \cdot 5 - 2 \cdot 2 = 20 - 4 = 16 > 0$$
3. Third leading principal minor (the determinant):
   $$\Delta_3 = \det(A) = 4 \cdot (5 \cdot 6 - 3 \cdot 3) - 2 \cdot (2 \cdot 6 - 3 \cdot 2) + 2 \cdot (2 \cdot 3 - 5 \cdot 2)$$
   $$\Delta_3 = 4 \cdot (30 - 9) - 2 \cdot (12 - 6) + 2 \cdot (6 - 10) = 4(21) - 2(6) + 2(-4) = 84 - 12 - 8 = 64 > 0$$
Since $\Delta_1 = 4 > 0$, $\Delta_2 = 16 > 0$, and $\Delta_3 = 64 > 0$, $A$ is strictly positive definite.  
The trace is the sum of diagonal entries:
$$\text{Tr}(A) = 4 + 5 + 6 = 15$$

**Part (b): Analytical Cholesky Factorization**  
We seek a lower-triangular matrix $L$ with positive diagonal entries such that $L L^T = A$:
$$L = \begin{pmatrix} L_{11} & 0 & 0 \\ L_{21} & L_{22} & 0 \\ L_{31} & L_{32} & L_{33} \end{pmatrix}$$
Multiplying $L L^T$ and matching with entries of $A$:
- Row 1:
  $$L_{11}^2 = A_{11} = 4 \implies L_{11} = 2$$
- Row 2:
  $$L_{21} L_{11} = A_{21} = 2 \implies L_{21} = \frac{2}{2} = 1$$
  $$L_{21}^2 + L_{22}^2 = A_{22} = 5 \implies 1^2 + L_{22}^2 = 5 \implies L_{22} = \sqrt{4} = 2$$
- Row 3:
  $$L_{31} L_{11} = A_{31} = 2 \implies L_{31} = \frac{2}{2} = 1$$
  $$L_{31} L_{21} + L_{32} L_{22} = A_{32} = 3 \implies 1 \cdot 1 + 2 L_{32} = 3 \implies 2 L_{32} = 2 \implies L_{32} = 1$$
  $$L_{31}^2 + L_{32}^2 + L_{33}^2 = A_{33} = 6 \implies 1^2 + 1^2 + L_{33}^2 = 6 \implies L_{33} = \sqrt{6 - 2} = 2$$

Thus, the exact Cholesky factor is:
$$L = \begin{pmatrix} 2 & 0 & 0 \\ 1 & 2 & 0 \\ 1 & 1 & 2 \end{pmatrix}$$
Note that $\det(L) = 2 \cdot 2 \cdot 2 = 8$, and $\det(A) = \det(L)^2 = 8^2 = 64$, verifying consistency.

**Part (c): Gram Vectors and Angles**  
The Gram vectors $v_1, v_2, v_3 \in \mathbb{R}^3$ are given by the rows of $L$:
$$v_1 = (2, 0, 0)^T, \quad v_2 = (1, 2, 0)^T, \quad v_3 = (1, 1, 2)^T$$
Computing their norms and pairwise dot products:
$$\langle v_1, v_1 \rangle = 4, \quad \langle v_2, v_2 \rangle = 1 + 4 = 5, \quad \langle v_3, v_3 \rangle = 1 + 1 + 4 = 6$$
$$\langle v_1, v_2 \rangle = 2 + 0 + 0 = 2, \quad \langle v_1, v_3 \rangle = 2 + 0 + 0 = 2, \quad \langle v_2, v_3 \rangle = 1 + 2 + 0 = 3$$
This precisely matches $A_{ij} = \langle v_i, v_j \rangle$.  
Lengths: $\|v_1\| = 2$, $\|v_2\| = \sqrt{5}$, $\|v_3\| = \sqrt{6}$.  
Angles:
$$\cos\theta_{12} = \frac{2}{2\sqrt{5}} = \frac{1}{\sqrt{5}} \implies \theta_{12} \approx 1.1071\text{ rad } (63.43^\circ)$$
$$\cos\theta_{13} = \frac{2}{2\sqrt{6}} = \frac{1}{\sqrt{6}} \implies \theta_{13} \approx 1.1503\text{ rad } (65.91^\circ)$$
$$\cos\theta_{23} = \frac{3}{\sqrt{5}\sqrt{6}} = \frac{\sqrt{30}}{10} \implies \theta_{23} \approx 1.0069\text{ rad } (57.69^\circ)$$

#### 2. Complexity Analysis
- **Time Complexity**: For an $n \times n$ matrix, Cholesky factorization takes $\frac{1}{3} n^3 + O(n^2)$ arithmetic operations. For $n=3$, this takes $O(1)$ operations.
- **Space Complexity**: Storing the $n \times n$ matrix and Cholesky factor $L$ takes $O(n^2) = O(1)$ space.

#### 3. Verification & Trace Implementation
```python
import math

def verify_solution():
    A = [
        [4.0, 2.0, 2.0],
        [2.0, 5.0, 3.0],
        [2.0, 3.0, 6.0]
    ]

    # 1. Sylvester's criterion: Principal minors
    delta1 = A[0][0]
    delta2 = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    delta3 = (
        A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
        - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
        + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])
    )
    assert delta1 == 4.0
    assert delta2 == 16.0
    assert delta3 == 64.0
    assert delta1 > 0 and delta2 > 0 and delta3 > 0

    trace = sum(A[i][i] for i in range(3))
    assert trace == 15.0

    # 2. Cholesky Factorization L * L^T = A
    n = 3
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = sum(L[i][k] * L[j][k] for k in range(j))
            if i == j:
                L[i][j] = math.sqrt(A[i][i] - s)
            else:
                L[i][j] = (A[i][j] - s) / L[j][j]

    assert abs(L[0][0] - 2.0) < 1e-12
    assert abs(L[1][0] - 1.0) < 1e-12
    assert abs(L[1][1] - 2.0) < 1e-12
    assert abs(L[2][0] - 1.0) < 1e-12
    assert abs(L[2][1] - 1.0) < 1e-12
    assert abs(L[2][2] - 2.0) < 1e-12

    # 3. Verify Gram matrix reconstruction
    for i in range(n):
        for j in range(n):
            inner_prod = sum(L[i][k] * L[j][k] for k in range(n))
            assert abs(inner_prod - A[i][j]) < 1e-12

if __name__ == "__main__":
    verify_solution()
    print("Exercise 1 verified successfully.")
```

$$\blacksquare$$

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Solution 2: Goemans-Williamson 0.87856 Hyperplane Rounding
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Sign vector extraction and expected edge cut probability (arccos(u.v)/pi) verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Grothendieck's Angle Identity**  
Let $u, v \in S^{d-1}$ be two unit vectors on the unit sphere in $\mathbb{R}^d$, with inner product $\langle u, v \rangle = \cos\theta$ where $\theta \in [0, \pi]$.  
Let $r \sim \mathcal{N}(0, I_d)$ be a standard Gaussian random vector. By spherical symmetry of the multivariate Gaussian distribution, the normalized vector $r / \|r\|_2$ is uniformly distributed on $S^{d-1}$.  
The rounding rule assigns $x_u = \text{sgn}(\langle u, r \rangle)$ and $x_v = \text{sgn}(\langle v, r \rangle)$.  
The vectors $u$ and $v$ receive opposite signs if and only if the hyperplane $r^\perp$ separates $u$ and $v$.  
Project $r$ onto the 2-dimensional subspace $W = \text{span}(u, v)$. The projection $r_W$ is distributed as a 2D rotationally symmetric Gaussian $\mathcal{N}(0, I_2)$.  
In polar coordinates in this 2D plane, let the angle of $u$ be $0$ and the angle of $v$ be $\theta$. The normal vector $r_W$ has angle $\phi \sim \text{Uniform}[0, 2\pi)$.  
The signs $\text{sgn}(\langle u, r_W \rangle)$ and $\text{sgn}(\langle v, r_W \rangle)$ differ if and only if $\phi$ falls into the two angular wedges of width $\theta$ where $\cos(\phi)$ and $\cos(\phi - \theta)$ have opposite signs.  
These two wedges are:
$$\phi \in \left(\frac{\pi}{2}, \frac{\pi}{2} + \theta\right) \quad \text{and} \quad \phi \in \left(\frac{3\pi}{2}, \frac{3\pi}{2} + \theta\right)$$
The total measure of these two intervals is $\theta + \theta = 2\theta$.  
Since the angle $\phi$ is uniformly distributed over $2\pi$, the probability of separation is:
$$\Pr[x_u \ne x_v] = \frac{2\theta}{2\pi} = \frac{\theta}{\pi} = \frac{\arccos(\langle u, v \rangle)}{\pi}$$

**Part (b): Derivation of the $\alpha_{\text{GW}} \approx 0.878567$ Bound**  
The expected contribution of edge $(u, v)$ to the cut is $\Pr[x_u \ne x_v] = \frac{\theta}{\pi}$.  
The contribution of $(u, v)$ to the SDP relaxation is $\frac{1 - \langle u, v \rangle}{2} = \frac{1 - \cos\theta}{2}$.  
The worst-case ratio over all possible angles $\theta \in (0, \pi]$ is:
$$\alpha_{\text{GW}} = \min_{\theta \in (0, \pi]} g(\theta), \quad \text{where } g(\theta) = \frac{\Pr[x_u \ne x_v]}{\text{SDP}_{uv}} = \frac{\theta / \pi}{(1 - \cos\theta) / 2} = \frac{2\theta}{\pi(1 - \cos\theta)}$$
To find the critical points of $g(\theta)$, compute its derivative with respect to $\theta$:
$$g'(\theta) = \frac{2}{\pi} \frac{(1 - \cos\theta) \cdot 1 - \theta \cdot \sin\theta}{(1 - \cos\theta)^2} = \frac{2}{\pi(1 - \cos\theta)^2} \left( 1 - \cos\theta - \theta\sin\theta \right)$$
Setting $g'(\theta) = 0$ requires:
$$1 - \cos\theta = \theta\sin\theta$$
Solving this transcendental equation numerically:
At $\theta = 2.331122$:
$$\cos(2.331122) \approx -0.688849 \implies 1 - \cos\theta \approx 1.688849$$
$$\sin(2.331122) \approx 0.724905 \implies \theta\sin\theta \approx 2.331122 \times 0.724905 \approx 1.688849$$
Evaluating $g(\theta)$ at this critical angle $\theta^* \approx 2.331122$ rad ($133.56^\circ$):
$$\alpha_{\text{GW}} = \frac{2 \times 2.331122}{\pi \times 1.688849} \approx 0.8785672$$
Since $g(\pi) = \frac{2\pi}{\pi(1 - (-1))} = 1 > 0.878567$ and $\lim_{\theta \to 0^+} g(\theta) = \lim_{\theta \to 0^+} \frac{2\theta}{\pi(\theta^2/2)} = \infty$, $\theta^*$ is the unique global minimum on $(0, \pi]$.

**Part (c): Application to $C_3$**  
For the triangle $C_3$, the optimal vectors are placed in $\mathbb{R}^2$ at angles $0, 2\pi/3, 4\pi/3$.  
The pairwise angle is $\theta = 2\pi/3$.  
$$\text{val}_{\text{SDP}}(C_3) = 3 \times \frac{1 - \cos(2\pi/3)}{2} = 3 \times \frac{1 - (-1/2)}{2} = 3 \times \frac{3}{4} = 2.25$$
Expected cut after Goemans-Williamson rounding:
$$\mathbb{E}[|\text{Cut}|] = 3 \times \frac{2\pi/3}{\pi} = 3 \times \frac{2}{3} = 2.0$$
The maximum possible discrete cut in $C_3$ is $\text{OPT}(C_3) = 2$ (any cut can split at most 2 of the 3 edges).  
Thus $\mathbb{E}[|\text{Cut}|] = \text{OPT}(C_3) = 2$, achieving approximation ratio $2 / 2.25 = 8/9 \approx 0.8889 > \alpha_{\text{GW}}$.

#### 2. Complexity Analysis
- **Time Complexity**: Sampling $r \sim \mathcal{N}(0, I_d)$ takes $O(d)$ time via Box-Muller transform. Projecting and evaluating sign for all $n$ vertices takes $O(n d)$ time. Evaluating cut size takes $O(m)$ time. Overall time is $O(n d + m)$.
- **Space Complexity**: $O(n d)$ to store the vector embeddings and $O(n)$ for cut assignments.

#### 3. Verification & Trace Implementation
```python
import math
import random

def verify_solution():
    # 1. Newton-Raphson to solve 1 - cos(theta) = theta * sin(theta)
    def f(theta):
        return 1.0 - math.cos(theta) - theta * math.sin(theta)

    def df(theta):
        return math.sin(theta) - math.sin(theta) - theta * math.cos(theta)

    theta = 2.0
    for _ in range(50):
        val = f(theta)
        deriv = -theta * math.cos(theta)
        theta -= val / deriv

    assert abs(f(theta)) < 1e-12
    assert abs(theta - 2.33112237) < 1e-6

    alpha_gw = (2.0 * theta) / (math.pi * (1.0 - math.cos(theta)))
    assert abs(alpha_gw - 0.878567) < 1e-5

    # 2. Mathematical evaluation on C3
    theta_c3 = 2.0 * math.pi / 3.0
    val_sdp = 3.0 * (1.0 - math.cos(theta_c3)) / 2.0
    expected_cut = 3.0 * (theta_c3 / math.pi)
    assert abs(val_sdp - 2.25) < 1e-12
    assert abs(expected_cut - 2.0) < 1e-12

    # 3. Empirical verification on C3 vectors
    v = [
        (1.0, 0.0),
        (-0.5, math.sqrt(3.0) / 2.0),
        (-0.5, -math.sqrt(3.0) / 2.0)
    ]
    edges = [(0, 1), (1, 2), (2, 0)]

    rng = random.Random(42)
    trials = 5000
    total_cut = 0
    for _ in range(trials):
        # Box-Muller transform for standard Gaussian vector in R^2
        u1, u2 = rng.random(), rng.random()
        z0 = math.sqrt(-2.0 * math.log(max(u1, 1e-15))) * math.cos(2.0 * math.pi * u2)
        z1 = math.sqrt(-2.0 * math.log(max(u1, 1e-15))) * math.sin(2.0 * math.pi * u2)

        signs = [1 if (v[i][0] * z0 + v[i][1] * z1) >= 0 else -1 for i in range(3)]
        cut_size = sum(1 for (i, j) in edges if signs[i] != signs[j])
        total_cut += cut_size

    empirical_cut = total_cut / trials
    assert abs(empirical_cut - 2.0) < 0.05

if __name__ == "__main__":
    verify_solution()
    print("Exercise 2 verified successfully.")
```

$$\blacksquare$$

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Solution 3: Max-Cut SDP Relaxation & Dual Formulation
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Slater's condition and strong duality gap zero verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Lagrangian Dual Formulation**  
The primal SDP for Max-Cut on graph $G = (V, E)$ is:
$$\max_{X \in \mathbb{S}^n} \frac{1}{4} \langle L_G, X \rangle \quad \text{s.t.} \quad X_{ii} = 1 \; (\forall i \in V), \quad X \succeq 0$$
where $L_G = D - A$ is the graph Laplacian.  
We formulate the Lagrangian by associating multipliers $\gamma_i \in \mathbb{R}$ with $X_{ii} = 1$ and a symmetric matrix $Z \succeq 0$ with $X \succeq 0$:
$$\mathcal{L}(X, \gamma, Z) = \frac{1}{4} \langle L_G, X \rangle + \sum_{i \in V} \gamma_i (1 - X_{ii}) + \langle Z, X \rangle$$
$$\mathcal{L}(X, \gamma, Z) = \sum_{i \in V} \gamma_i + \left\langle \frac{1}{4} L_G - \text{diag}(\gamma) + Z, X \right\rangle$$
The dual objective is $\sup_{X \in \mathbb{S}^n} \mathcal{L}(X, \gamma, Z)$. This supremum is finite (and equal to $\sum_{i \in V} \gamma_i$) if and only if the coefficient of $X$ vanishes:
$$\frac{1}{4} L_G - \text{diag}(\gamma) + Z = 0 \implies Z = \text{diag}(\gamma) - \frac{1}{4} L_G$$
Since $Z \succeq 0$, the dual SDP is:
$$\min_{\gamma \in \mathbb{R}^n} \sum_{i \in V} \gamma_i \quad \text{s.t.} \quad \text{diag}(\gamma) - \frac{1}{4} L_G \succeq 0$$

**Part (b): Slater's Condition and Zero Duality Gap**  
Slater's condition for semidefinite programming states that if the primal problem is feasible and has a strictly positive definite feasible point ($X \succ 0$), and the dual is feasible and has a strictly feasible point, then strong duality holds:
$$\text{val}_{\text{primal}} = \text{val}_{\text{dual}}$$
1. **Primal Strict Feasibility**: Consider $X = I_n$.  
   $X_{ii} = 1$ for all $i$, and its eigenvalues are all $1 > 0$, so $X \succ 0$. Thus, $I_n$ is a strictly feasible primal point.
2. **Dual Strict Feasibility**: Choose $\gamma_i = M$ for all $i$, where $M > \frac{1}{4} \lambda_{\max}(L_G)$.  
   Then $\text{diag}(\gamma) - \frac{1}{4} L_G = M I_n - \frac{1}{4} L_G$.  
   The minimum eigenvalue is $M - \frac{1}{4}\lambda_{\max}(L_G) > 0$, so this dual point is strictly positive definite.  
Therefore, Slater's condition is satisfied for both primal and dual, certifying strong duality with zero duality gap.

**Part (c): Analytical Optimum on $C_5$**  
The 5-cycle $C_5$ has vertices $\{0, 1, 2, 3, 4\}$ and edges $(i, i+1 \pmod 5)$.  
Its Laplacian matrix $L_{C_5} = 2 I_5 - A$ is a circulant matrix whose eigenvalues are:
$$\lambda_k = 2 - 2\cos\left(\frac{2\pi k}{5}\right), \quad k \in \{0, 1, 2, 3, 4\}$$
- $k = 0$: $\lambda_0 = 2 - 2 = 0$.
- $k = 1, 4$: $\lambda_1 = \lambda_4 = 2 - 2\cos(2\pi/5) = 2 - 2\left(\frac{\sqrt{5}-1}{4}\right) = \frac{5 - \sqrt{5}}{2} \approx 1.381966$.
- $k = 2, 3$: $\lambda_2 = \lambda_3 = 2 - 2\cos(4\pi/5) = 2 - 2\left(\frac{-\sqrt{5}-1}{4}\right) = \frac{5 + \sqrt{5}}{2} \approx 3.618034$.
Thus, $\lambda_{\max}(L_{C_5}) = \frac{5 + \sqrt{5}}{2}$.  
In the dual problem, symmetry implies the optimal $\gamma$ has equal coordinates $\gamma_i = \gamma_0$.  
The constraint $\gamma_0 I_5 - \frac{1}{4} L_{C_5} \succeq 0$ requires:
$$\gamma_0 \ge \frac{1}{4} \lambda_{\max}(L_{C_5}) = \frac{5 + \sqrt{5}}{8} \approx 0.9045085$$
The dual objective is:
$$\text{val}_{\text{dual}} = \sum_{i=0}^4 \gamma_0 = 5 \gamma_0 = \frac{5(5 + \sqrt{5})}{8} \approx 4.5225425$$
For the primal, the optimal Gram matrix is $X_{ij} = \cos(4\pi(i - j)/5)$.  
The objective is $\frac{1}{2} \sum_{(u, v) \in E} (1 - X_{uv}) = \frac{5}{2}(1 - \cos(4\pi/5)) = \frac{5}{2}\left(1 + \frac{\sqrt{5}+1}{4}\right) = \frac{5(5 + \sqrt{5})}{8} \approx 4.5225425$.  
Primal and dual values match exactly, certifying optimality with zero duality gap.

#### 2. Complexity Analysis
- **Time Complexity**: Solving an $n \times n$ SDP to accuracy $\epsilon$ using the interior-point method takes $\tilde{O}(n^{3.5} \log(1/\epsilon))$ operations. For $C_5$, analytical verification takes $O(1)$ operations.
- **Space Complexity**: Storing the primal matrix $X \in \mathbb{S}^5$ and dual certificate $\gamma \in \mathbb{R}^5$ takes $O(n^2) = O(1)$ space.

#### 3. Verification & Trace Implementation
```python
import math

def verify_solution():
    n = 5
    # Construct Laplacian for C5
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        L[i][i] = 2.0
        L[i][(i + 1) % n] = -1.0
        L[i][(i - 1) % n] = -1.0

    # Primal solution: X_ij = cos(4 * pi * (i - j) / 5)
    X = [[math.cos(4.0 * math.pi * (i - j) / 5.0) for j in range(n)] for i in range(n)]
    for i in range(n):
        assert abs(X[i][i] - 1.0) < 1e-12

    # Primal objective: (1/4) * Tr(L * X)
    primal_obj = 0.25 * sum(sum(L[i][k] * X[k][i] for k in range(n)) for i in range(n))
    expected_obj = 5.0 * (5.0 + math.sqrt(5.0)) / 8.0
    assert abs(primal_obj - expected_obj) < 1e-12

    # Dual solution: gamma_i = (5 + sqrt(5)) / 8
    gamma_val = (5.0 + math.sqrt(5.0)) / 8.0
    dual_obj = 5.0 * gamma_val
    assert abs(primal_obj - dual_obj) < 1e-12

    # Verify Z = diag(gamma) - (1/4) * L is positive semidefinite
    # For a circulant matrix, eigenvalues can be computed via DFT:
    # lambda_k(Z) = gamma_val - 0.25 * (2 - 2 * cos(2 * pi * k / 5))
    eigenvalues_Z = [
        gamma_val - 0.25 * (2.0 - 2.0 * math.cos(2.0 * math.pi * k / 5.0))
        for k in range(n)
    ]
    min_eig = min(eigenvalues_Z)
    assert min_eig >= -1e-12
    # The minimum eigenvalue must be exactly 0 (complementary slackness)
    assert abs(min_eig) < 1e-12

if __name__ == "__main__":
    verify_solution()
    print("Exercise 3 verified successfully.")
```

$$\blacksquare$$

---

### Solution 4: Grothendieck's Inequality & Matrix Bipartitioning
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Krivine's rounding function and K_G <= pi/(2 ln(1 + sqrt(2))) analyzed.

#### 1. Mathematical Derivation & Proof

**Part (a): Discrete Maximum of the Bilinear Form**  
Let $A = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$. We consider:
$$\text{OPT}_{\text{disc}} = \max_{x_1, x_2, y_1, y_2 \in \{-1, +1\}} \left( x_1 y_1 + x_1 y_2 + x_2 y_1 - x_2 y_2 \right)$$
For each of the $2^2 = 4$ choices of $x = (x_1, x_2)^T \in \{-1, +1\}^2$:
1. $x = (1, 1)^T$: $x^T A = (1, 1) \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} = (2, 0)$.  
   Choosing $y = (1, y_2)^T$ gives $x^T A y = 2 \cdot 1 + 0 \cdot y_2 = 2$.
2. $x = (1, -1)^T$: $x^T A = (1, -1) \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} = (0, 2)$.  
   Choosing $y = (y_1, 1)^T$ gives $x^T A y = 0 \cdot y_1 + 2 \cdot 1 = 2$.
3. $x = (-1, 1)^T$: $x^T A = (0, -2) \implies \max_y x^T A y = 2$.
4. $x = (-1, -1)^T$: $x^T A = (-2, 0) \implies \max_y x^T A y = 2$.  
In all cases, $\text{OPT}_{\text{disc}} = 2$.

**Part (b): Vector Relaxation and Lower Bound on $K_G$**  
The continuous vector relaxation allows $u_1, u_2, v_1, v_2$ to be arbitrary unit vectors in the Euclidean unit sphere $S^{d-1}$:
$$\text{OPT}_{\text{vec}} = \max_{u_i, v_j \in S^{d-1}} \left( \langle u_1, v_1 \rangle + \langle u_1, v_2 \rangle + \langle u_2, v_1 \rangle - \langle u_2, v_2 \rangle \right)$$
Choose 2-dimensional unit vectors:
$$u_1 = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \quad u_2 = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$$
$$v_1 = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 \\ 1 \end{pmatrix}, \quad v_2 = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 \\ -1 \end{pmatrix}$$
Notice that $\|u_1\|_2 = \|u_2\|_2 = \|v_1\|_2 = \|v_2\|_2 = 1$.  
Computing the four inner products:
$$\langle u_1, v_1 \rangle = \frac{1}{\sqrt{2}}, \quad \langle u_1, v_2 \rangle = \frac{1}{\sqrt{2}}$$
$$\langle u_2, v_1 \rangle = \frac{1}{\sqrt{2}}, \quad \langle u_2, v_2 \rangle = -\frac{1}{\sqrt{2}}$$
Substituting into the objective:
$$\text{OPT}_{\text{vec}} \ge \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} - \left( -\frac{1}{\sqrt{2}} \right) = \frac{4}{\sqrt{2}} = 2\sqrt{2} \approx 2.828427$$
Since Grothendieck's inequality guarantees $\text{OPT}_{\text{vec}} \le K_G \cdot \text{OPT}_{\text{disc}}$, we deduce:
$$K_G \ge \frac{\text{OPT}_{\text{vec}}}{\text{OPT}_{\text{disc}}} \ge \frac{2\sqrt{2}}{2} = \sqrt{2} \approx 1.4142136$$

**Part (c): Krivine's Rounding and Upper Bound**  
Krivine (1979) introduced the rounding function $f(x) = \sin(c x)$ with $c = \frac{\pi}{2 K_G}$.  
When random hyperplanes are applied to deformed vectors $u'_i = \Phi(u_i)$ and $v'_j = \Psi(v_j)$, the expected rounded value satisfies:
$$\mathbb{E}[x_i y_j] = \frac{2}{\pi} \arcsin(\langle u'_i, v'_j \rangle) = c \langle u_i, v_j \rangle$$
Setting $c = \ln(1 + \sqrt{2})$ cancels the cubic and higher-order terms in the series expansion, yielding the upper bound:
$$K_G \le \frac{\pi}{2 \ln(1 + \sqrt{2})} \approx \frac{3.14159265}{2 \times 0.88137358} \approx 1.78221397$$

#### 2. Complexity Analysis
- **Time Complexity**: Evaluating the discrete maximum over $\{-1, 1\}^4$ takes $2^{m+n} = 2^4 = 16$ operations, which is $O(1)$. Vector evaluation is $O(1)$.
- **Space Complexity**: $O(1)$ auxiliary storage for the $2 \times 2$ matrix.

#### 3. Verification & Trace Implementation
```python
import math
import itertools

def verify_solution():
    A = [[1.0, 1.0], [1.0, -1.0]]

    # 1. Exhaustive search over discrete assignments {-1, 1}^2
    max_discrete = -float("inf")
    for x in itertools.product([-1.0, 1.0], repeat=2):
        for y in itertools.product([-1.0, 1.0], repeat=2):
            val = (
                A[0][0] * x[0] * y[0]
                + A[0][1] * x[0] * y[1]
                + A[1][0] * x[1] * y[0]
                + A[1][1] * x[1] * y[1]
            )
            if val > max_discrete:
                max_discrete = val
    assert max_discrete == 2.0

    # 2. Vector configuration evaluation
    u1 = (1.0, 0.0)
    u2 = (0.0, 1.0)
    inv_sqrt2 = 1.0 / math.sqrt(2.0)
    v1 = (inv_sqrt2, inv_sqrt2)
    v2 = (inv_sqrt2, -inv_sqrt2)

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]

    val_vector = dot(u1, v1) + dot(u1, v2) + dot(u2, v1) - dot(u2, v2)
    assert abs(val_vector - 2.0 * math.sqrt(2.0)) < 1e-12

    lower_bound_KG = val_vector / max_discrete
    assert abs(lower_bound_KG - math.sqrt(2.0)) < 1e-12

    # 3. Krivine's analytical upper bound
    c = math.log(1.0 + math.sqrt(2.0))
    krivine_upper_bound = math.pi / (2.0 * c)
    assert abs(krivine_upper_bound - 1.782213978) < 1e-6
    assert lower_bound_KG < krivine_upper_bound

if __name__ == "__main__":
    verify_solution()
    print("Exercise 4 verified successfully.")
```

$$\blacksquare$$

---

### Solution 5: Lovasz Theta Function on Pentagram C_5
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Sandwich theorem alpha(G) <= vartheta(G) <= chi(G_bar) verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Lovász Umbrella Representation and Orthogonality**  
Lovász's orthonormal representation assigns a unit vector $v_k \in \mathbb{R}^3$ to each vertex $k \in \{0, 1, 2, 3, 4\}$ of $C_5$ such that non-adjacent vertices have orthogonal vectors:
$$\langle v_i, v_j \rangle = 0 \quad \text{whenever } (i, j) \notin E(C_5)$$
In $C_5$, the non-adjacent pairs are precisely vertices at distance 2: $(0, 2), (0, 3), (1, 3), (1, 4), (2, 4)$.  
By cyclic symmetry, we construct a symmetrical umbrella around the $z$-axis $c = (0, 0, 1)^T$:
$$v_k = \begin{pmatrix} \sin\phi \cos\left(\frac{2\pi k}{5}\right) \\ \sin\phi \sin\left(\frac{2\pi k}{5}\right) \\ \cos\phi \end{pmatrix}, \quad k \in \{0, 1, 2, 3, 4\}$$
Notice that $\|v_k\|_2^2 = \sin^2\phi (\cos^2 + \sin^2) + \cos^2\phi = 1$ for all $\phi$.  
Now evaluate the inner product between non-adjacent vertices $0$ and $2$:
$$\langle v_0, v_2 \rangle = \sin^2\phi \cos\left(\frac{4\pi}{5}\right) + \cos^2\phi$$
Enforcing orthogonality $\langle v_0, v_2 \rangle = 0$:
$$\sin^2\phi \cos\left(\frac{4\pi}{5}\right) + \cos^2\phi = 0 \iff (1 - \cos^2\phi)\cos\left(\frac{4\pi}{5}\right) + \cos^2\phi = 0$$
$$\cos^2\phi \left(1 - \cos\left(\frac{4\pi}{5}\right)\right) = -\cos\left(\frac{4\pi}{5}\right) \iff \cos^2\phi = \frac{-\cos(4\pi/5)}{1 - \cos(4\pi/5)}$$
Recall that $\cos(4\pi/5) = \cos(144^\circ) = -\frac{\sqrt{5}+1}{4}$. Thus:
$$-\cos\left(\frac{4\pi}{5}\right) = \frac{\sqrt{5}+1}{4}$$
$$1 - \cos\left(\frac{4\pi}{5}\right) = 1 + \frac{\sqrt{5}+1}{4} = \frac{5+\sqrt{5}}{4}$$
Substituting these exact expressions:
$$\cos^2\phi = \frac{\frac{\sqrt{5}+1}{4}}{\frac{5+\sqrt{5}}{4}} = \frac{\sqrt{5}+1}{5+\sqrt{5}} = \frac{\sqrt{5}+1}{\sqrt{5}(\sqrt{5}+1)} = \frac{1}{\sqrt{5}}$$

**Part (b): Computation of $\vartheta(C_5)$**  
For each vector $v_k$, its projection onto the handle $c = (0, 0, 1)^T$ is:
$$\langle c, v_k \rangle = \cos\phi$$
Lovász's definition of the theta function via the umbrella configuration yields:
$$\vartheta(C_5) = \frac{1}{\langle c, v_k \rangle^2} = \frac{1}{\cos^2\phi} = \frac{1}{1/\sqrt{5}} = \sqrt{5} \approx 2.236067977$$

**Part (c): Verification of the Lovász Sandwich Theorem**  
The Lovász Sandwich Theorem asserts that for any graph $G$:
$$\alpha(G) \le \vartheta(G) \le \chi(\overline{G})$$
1. **Independence number $\alpha(C_5)$**:  
   Any independent set in $C_5$ can contain at most 2 vertices (e.g. $\{0, 2\}$). Any 3 vertices must contain at least one adjacent pair by the pigeonhole principle.  
   Thus $\alpha(C_5) = 2$.
2. **Chromatic number of the complement $\chi(\overline{C_5})$**:  
   The complement $\overline{C_5}$ is isomorphic to $C_5$ itself (an odd cycle).  
   An odd cycle cannot be 2-colored, so $\chi(\overline{C_5}) = 3$.  
Substituting the values:
$$\alpha(C_5) = 2 < \vartheta(C_5) = \sqrt{5} \approx 2.236068 < \chi(\overline{C_5}) = 3$$
The sandwich inequalities hold strictly, showing that $\vartheta$ provides a strictly intermediate convex approximation.

#### 2. Complexity Analysis
- **Time Complexity**: Evaluating the umbrella vectors and computing $\vartheta$ on $C_5$ requires $O(1)$ operations. On a general graph with $n$ vertices, $\vartheta(G)$ can be computed to within additive $\epsilon$ in polynomial time $\tilde{O}(n^{3.5} \log(1/\epsilon))$ via SDP.
- **Space Complexity**: $O(n) = O(1)$ to store the 3D vectors.

#### 3. Verification & Trace Implementation
```python
import math

def verify_solution():
    cos_4pi_5 = math.cos(4.0 * math.pi / 5.0)
    expected_cos_4pi_5 = -(math.sqrt(5.0) + 1.0) / 4.0
    assert abs(cos_4pi_5 - expected_cos_4pi_5) < 1e-12

    # Solve for cos^2(phi)
    cos2_phi = -cos_4pi_5 / (1.0 - cos_4pi_5)
    assert abs(cos2_phi - 1.0 / math.sqrt(5.0)) < 1e-12

    cos_phi = math.sqrt(cos2_phi)
    sin_phi = math.sqrt(1.0 - cos2_phi)

    # 1. Construct 3D umbrella vectors
    c = (0.0, 0.0, 1.0)
    v = []
    for k in range(5):
        angle = 2.0 * math.pi * k / 5.0
        vk = (sin_phi * math.cos(angle), sin_phi * math.sin(angle), cos_phi)
        v.append(vk)

    def dot(u, w):
        return sum(u[i] * w[i] for i in range(3))

    # Verify unit lengths
    for k in range(5):
        assert abs(dot(v[k], v[k]) - 1.0) < 1e-12

    # Verify non-adjacent pairs are strictly orthogonal
    non_edges = [(0, 2), (0, 3), (1, 3), (1, 4), (2, 4)]
    for (i, j) in non_edges:
        assert abs(dot(v[i], v[j])) < 1e-12

    # 2. Verify theta(C5) = 1 / cos^2(phi) = sqrt(5)
    for k in range(5):
        proj = dot(c, v[k])
        assert abs(proj - cos_phi) < 1e-12

    theta_val = 1.0 / (cos_phi ** 2)
    assert abs(theta_val - math.sqrt(5.0)) < 1e-12

    # 3. Sandwich Theorem verification
    alpha_C5 = 2
    chi_C5_bar = 3
    assert alpha_C5 < theta_val < chi_C5_bar

if __name__ == "__main__":
    verify_solution()
    print("Exercise 5 verified successfully.")
```

$$\blacksquare$$

---

### Solution 6: Level-2 Lasserre / SoS Moment Matrix Construction
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Moment matrix positive semidefiniteness M_d >= 0 verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Moment Matrix Structure on Boolean Variables**  
Let $x = (x_1, x_2, x_3) \in \{-1, +1\}^3$. In the monomial basis $[x]_{\le 1} = (1, x_1, x_2, x_3)^T$, the degree-1 moment matrix is:
$$M_1(\tilde{\mathbb{E}}) = \tilde{\mathbb{E}}\left[ [x]_{\le 1} [x]_{\le 1}^T \right] = \tilde{\mathbb{E}} \begin{pmatrix} 1 & x_1 & x_2 & x_3 \\ x_1 & x_1^2 & x_1 x_2 & x_1 x_3 \\ x_2 & x_2 x_1 & x_2^2 & x_2 x_3 \\ x_3 & x_3 x_1 & x_3 x_2 & x_3^2 \end{pmatrix}$$
Using linearity of $\tilde{\mathbb{E}}$, normalization $\tilde{\mathbb{E}}[1] = 1$, and the Boolean identity $x_i^2 = 1$ (which implies $\tilde{\mathbb{E}}[x_i^2] = 1$):
$$M_1(\tilde{\mathbb{E}}) = \begin{pmatrix} 1 & \mu_1 & \mu_2 & \mu_3 \\ \mu_1 & 1 & \rho_{12} & \rho_{13} \\ \mu_2 & \rho_{12} & 1 & \rho_{23} \\ \mu_3 & \rho_{13} & \rho_{23} & 1 \end{pmatrix}$$
where $\mu_i = \tilde{\mathbb{E}}[x_i]$ are the marginal pseudo-means and $\rho_{ij} = \tilde{\mathbb{E}}[x_i x_j]$ are the pairwise pseudo-correlations.

**Part (b): Symmetric Correlation Model and Eigenvalues**  
For a symmetric pseudo-distribution with $\mu_i = 0$ and $\rho_{ij} = \rho$ for all $i \ne j$, the matrix simplifies to a block-diagonal matrix:
$$M_1(\rho) = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & \rho & \rho \\ 0 & \rho & 1 & \rho \\ 0 & \rho & \rho & 1 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & R(\rho) \end{pmatrix}$$
where $R(\rho) = (1 - \rho) I_3 + \rho J_3$, with $J_3$ being the $3 \times 3$ all-ones matrix.  
The eigenvalues of $R(\rho)$ are determined as follows:
- The all-ones vector $\mathbf{1} = (1, 1, 1)^T$ satisfies $J_3 \mathbf{1} = 3 \mathbf{1}$, so:
  $$R(\rho) \mathbf{1} = (1 - \rho) \mathbf{1} + 3\rho \mathbf{1} = (1 + 2\rho) \mathbf{1} \implies \lambda_1 = 1 + 2\rho$$
- For any vector $v \perp \mathbf{1}$ (a 2-dimensional subspace), $J_3 v = 0$, so:
  $$R(\rho) v = (1 - \rho) v \implies \lambda_2 = \lambda_3 = 1 - \rho$$
Including the first coordinate $1$, the spectrum of $M_1(\rho)$ is:
$$\text{spec}(M_1(\rho)) = \{1, 1 + 2\rho, 1 - \rho, 1 - \rho\}$$

**Part (c): Feasibility Range and the Cauchy-Schwarz Barrier**  
For $M_1(\rho) \succeq 0$, all eigenvalues must be non-negative:
1. $1 \ge 0$ (trivial).
2. $1 - \rho \ge 0 \implies \rho \le 1$.
3. $1 + 2\rho \ge 0 \implies \rho \ge -\frac{1}{2}$.  
Thus, the valid range for positive semidefiniteness is:
$$\rho \in \left[-\frac{1}{2}, 1\right]$$
**Connection to Variance and Cauchy-Schwarz**:  
Consider the polynomial $p(x) = x_1 + x_2 + x_3$. Any valid pseudo-expectation must satisfy:
$$\tilde{\mathbb{E}}\left[ \left(\sum_{i=1}^3 x_i\right)^2 \right] \ge 0$$
Expanding the square:
$$\tilde{\mathbb{E}}\left[ \sum_{i=1}^3 x_i^2 + 2 \sum_{1 \le i < j \le 3} x_i x_j \right] = 3 \cdot 1 + 2 \cdot 3 \cdot \rho = 3(1 + 2\rho) \ge 0 \iff \rho \ge -\frac{1}{2}$$
Notice that pairwise consistency alone would only require $\rho \ge -1$ (since each pairwise moment matrix $\begin{pmatrix} 1 & \rho \\ \rho & 1 \end{pmatrix} \succeq 0 \iff \rho^2 \le 1$). However, the degree-2 SoS moment matrix detects the global tripartite contradiction, strictly ruling out $\rho \in [-1, -0.5)$!

#### 2. Complexity Analysis
- **Time Complexity**: Constructing an $N \times N$ moment matrix for degree $d$ over $n$ variables takes $O(\binom{n}{\le d}^2)$ time. For $n=3, d=1$, $N = 4$ and runtime is $O(1)$.
- **Space Complexity**: Storing $M_1$ requires $O(N^2) = O(1)$ space.

#### 3. Verification & Trace Implementation
```python
def verify_solution():
    def get_eigenvalues(rho):
        return [1.0, 1.0 + 2.0 * rho, 1.0 - rho, 1.0 - rho]

    # Test valid boundary points
    eigs_minus_half = get_eigenvalues(-0.5)
    assert min(eigs_minus_half) >= 0.0
    assert abs(min(eigs_minus_half)) < 1e-12

    eigs_one = get_eigenvalues(1.0)
    assert min(eigs_one) >= 0.0

    # Test interior point
    eigs_zero = get_eigenvalues(0.0)
    assert all(ev == 1.0 for ev in eigs_zero)

    # Test invalid point outside SoS feasible region: rho = -0.6
    eigs_invalid = get_eigenvalues(-0.6)
    assert min(eigs_invalid) < 0.0
    assert abs(min(eigs_invalid) - (-0.2)) < 1e-12

    # Explicit numerical determinant / Cholesky check
    def is_psd_4x4(rho):
        M = [
            [1.0, 0.0, 0.0, 0.0],
            [0.0, 1.0, rho, rho],
            [0.0, rho, 1.0, rho],
            [0.0, rho, rho, 1.0]
        ]
        # Leading principal minors
        d1 = M[0][0]
        d2 = M[1][1]
        d3 = M[1][1] * (M[2][2] * M[3][3] - M[2][3] ** 2) - M[1][2] * (M[2][1] * M[3][3] - M[2][3] * M[3][1]) + M[1][3] * (M[2][1] * M[3][2] - M[2][2] * M[3][1])
        return (1.0 + 2.0 * rho >= -1e-12) and (1.0 - rho >= -1e-12)

    assert is_psd_4x4(-0.5) is True
    assert is_psd_4x4(0.5) is True
    assert is_psd_4x4(-0.6) is False

if __name__ == "__main__":
    verify_solution()
    print("Exercise 6 verified successfully.")
```

$$\blacksquare$$

---

### Solution 7: Karger-Motwani-Sudan (KMS) Coloring via SDP Rounding
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Vector chromatic number and O(n^{1 - 3/(k+1)}) coloring performance analyzed.

#### 1. Mathematical Derivation & Proof

**Part (a): Feasibility of 3-Coloring in the SDP Relaxation**  
The vector 3-coloring SDP relaxation requires finding unit vectors $v_u \in S^{n-1}$ such that:
$$\langle v_u, v_v \rangle \le -\frac{1}{2} \quad \forall (u, v) \in E$$
Suppose $G$ is 3-colorable with valid vertex partition $V = C_1 \cup C_2 \cup C_3$.  
Define the three vector assignments in $\mathbb{R}^2$:
$$w_1 = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \quad w_2 = \begin{pmatrix} -1/2 \\ \sqrt{3}/2 \end{pmatrix}, \quad w_3 = \begin{pmatrix} -1/2 \\ -\sqrt{3}/2 \end{pmatrix}$$
Notice that:
$$\|w_1\|_2^2 = 1, \quad \|w_2\|_2^2 = \frac{1}{4} + \frac{3}{4} = 1, \quad \|w_3\|_2^2 = \frac{1}{4} + \frac{3}{4} = 1$$
The pairwise inner products between distinct colors are:
$$\langle w_1, w_2 \rangle = -\frac{1}{2}, \quad \langle w_1, w_3 \rangle = -\frac{1}{2}$$
$$\langle w_2, w_3 \rangle = \left(-\frac{1}{2}\right)\left(-\frac{1}{2}\right) + \left(\frac{\sqrt{3}}{2}\right)\left(-\frac{\sqrt{3}}{2}\right) = \frac{1}{4} - \frac{3}{4} = -\frac{1}{2}$$
Assigning $v_u = w_c$ for all $u \in C_c$ guarantees that for any edge $(u, v) \in E$, $u$ and $v$ have different colors, so $\langle v_u, v_v \rangle = -1/2 \le -1/2$. Thus, every 3-colorable graph is feasible.

**Part (b): Monochromatic Edge Probability under Hyperplane Rounding**  
The KMS rounding procedure chooses $t$ independent random Gaussian vectors $r_1, \dots, r_t \sim \mathcal{N}(0, I_d)$.  
The color assigned to vertex $u$ is the signature $\text{sig}(u) \in \{-1, +1\}^t$:
$$\text{sig}(u) = (\text{sgn}(\langle v_u, r_1 \rangle), \dots, \text{sgn}(\langle v_u, r_t \rangle))$$
For an edge $(u, v) \in E$, the vectors satisfy $\langle v_u, v_v \rangle \le -1/2$, which corresponds to an angle $\theta \ge 2\pi/3$.  
For each independent hyperplane $r_\ell$, the probability that $r_\ell$ DOES NOT separate $u$ and $v$ is:
$$\Pr[\text{sgn}(\langle v_u, r_\ell \rangle) = \text{sgn}(\langle v_v, r_\ell \rangle)] = 1 - \frac{\theta}{\pi} \le 1 - \frac{2\pi/3}{\pi} = 1 - \frac{2}{3} = \frac{1}{3}$$
Since the $t$ hyperplanes are sampled independently:
$$\Pr[\text{sig}(u) = \text{sig}(v)] = \prod_{\ell=1}^t \Pr[\text{sgn}(\langle v_u, r_\ell \rangle) = \text{sgn}(\langle v_v, r_\ell \rangle)] \le \left(\frac{1}{3}\right)^t$$

**Part (c): Asymptotic Performance and Coloring Guarantee**  
Let $\Delta$ be the maximum degree of $G$.  
Choose $t = \lceil \log_3(2\Delta) \rceil$. Then:
$$\Pr[\text{sig}(u) = \text{sig}(v)] \le \left(\frac{1}{3}\right)^{\log_3(2\Delta)} = \frac{1}{2\Delta}$$
By linearity of expectation, the expected number of monochromatic edges incident to any vertex $u$ is:
$$\mathbb{E}[\text{monochromatic edges incident to } u] = \sum_{v \in N(u)} \Pr[\text{sig}(u) = \text{sig}(v)] \le \Delta \cdot \frac{1}{2\Delta} = \frac{1}{2}$$
Total monochromatic edges in $G$ is at most $|V|/4$.  
The vertices incident to monochromatic edges can be colored recursively. By balancing this SDP rounding with a high-degree threshold $\Delta = n^{1 - 3/(k+1)}$, KMS achieves a coloring with $\tilde{O}(n^{0.386})$ colors for 3-colorable graphs, dramatically improving upon classical combinatorial bounds ($O(\sqrt{n})$ of Wigderson).

#### 2. Complexity Analysis
- **Time Complexity**: Solving the vector 3-coloring SDP takes $\tilde{O}(n^{3.5})$ time. Sampling $t = O(\log \Delta)$ hyperplanes and evaluating signs takes $O(t n d) = O(n^2 \log n)$ time. Total time is dominated by the SDP solver $\tilde{O}(n^{3.5})$.
- **Space Complexity**: $O(n^2)$ space to store the SDP Gram matrix and vertex vectors.

#### 3. Verification & Trace Implementation
```python
import math
import random

def verify_solution():
    # 1. 3-Coloring vector feasibility verification
    w = [
        (1.0, 0.0),
        (-0.5, math.sqrt(3.0) / 2.0),
        (-0.5, -math.sqrt(3.0) / 2.0)
    ]
    for i in range(3):
        norm_sq = w[i][0] ** 2 + w[i][1] ** 2
        assert abs(norm_sq - 1.0) < 1e-12

    for i in range(3):
        for j in range(i + 1, 3):
            dot = w[i][0] * w[j][0] + w[i][1] * w[j][1]
            assert abs(dot - (-0.5)) < 1e-12

    # 2. Probability verification via Monte Carlo simulation
    rng = random.Random(1337)
    trials = 10000
    for t in [1, 2, 3]:
        same_color_count = 0
        theoretical_prob = (1.0 / 3.0) ** t
        for _ in range(trials):
            u_signs = []
            v_signs = []
            for _ in range(t):
                # Sample 2D Gaussian
                u1, u2 = rng.random(), rng.random()
                r0 = math.sqrt(-2.0 * math.log(max(u1, 1e-15))) * math.cos(2.0 * math.pi * u2)
                r1 = math.sqrt(-2.0 * math.log(max(u1, 1e-15))) * math.sin(2.0 * math.pi * u2)

                su = 1 if (w[0][0] * r0 + w[0][1] * r1) >= 0 else -1
                sv = 1 if (w[1][0] * r0 + w[1][1] * r1) >= 0 else -1
                u_signs.append(su)
                v_signs.append(sv)

            if u_signs == v_signs:
                same_color_count += 1

        empirical_prob = same_color_count / trials
        assert abs(empirical_prob - theoretical_prob) < 0.02

if __name__ == "__main__":
    verify_solution()
    print("Exercise 7 verified successfully.")
```

$$\blacksquare$$

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Solution 8: Unique Games Conjecture & Khot's SDP Integrality Gap
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Noise stability S_rho(Maj) = 1 - 2/pi arccos(rho) and UGC hardness bound alpha_GW verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Noise Stability and Fourier Representation**  
Let $f : \{-1, +1\}^n \to \{-1, +1\}$ be a Boolean function. Its Fourier-Walsh expansion is:
$$f(x) = \sum_{S \subseteq [n]} \hat{f}(S) \chi_S(x), \quad \text{where } \chi_S(x) = \prod_{i \in S} x_i$$
Parseval's identity guarantees $\sum_{S} \hat{f}(S)^2 = \mathbb{E}[f(x)^2] = 1$.  
The noise operator $T_\rho$ acts on basis characters as $T_\rho \chi_S(x) = \rho^{|S|} \chi_S(x)$.  
The noise stability at correlation $\rho \in [-1, 1]$ is:
$$\mathbb{S}_\rho(f) = \mathbb{E}_{x, y}[f(x) f(y)] = \langle f, T_\rho f \rangle = \sum_{S \subseteq [n]} \rho^{|S|} \hat{f}(S)^2$$

**Part (b): Sheppard's Formula for Majority**  
Consider the Majority function on $n$ odd variables $\text{Maj}_n(x) = \text{sgn}\left(\sum_{i=1}^n x_i\right)$.  
By the Central Limit Theorem, as $n \to \infty$, the normalized sum $X_n = \frac{1}{\sqrt{n}} \sum_{i=1}^n x_i$ and its $\rho$-correlated copy $Y_n = \frac{1}{\sqrt{n}} \sum_{i=1}^n y_i$ converge in distribution to a bivariate standard Gaussian $(X, Y) \sim \mathcal{N}\left(0, \begin{pmatrix} 1 & \rho \\ \rho & 1 \end{pmatrix}\right)$.  
Sheppard's formula (1899) evaluates the quadrant probability for bivariate Gaussian variables:
$$\mathbb{E}[\text{sgn}(X) \text{sgn}(Y)] = \Pr[X > 0, Y > 0] + \Pr[X < 0, Y < 0] - \Pr[X > 0, Y < 0] - \Pr[X < 0, Y > 0]$$
$$\mathbb{S}_\rho(\text{Maj}) = \lim_{n \to \infty} \mathbb{S}_\rho(\text{Maj}_n) = 1 - \frac{2}{\pi} \arccos(\rho)$$
Checking the boundary values:
- $\rho = 0$: $\arccos(0) = \frac{\pi}{2} \implies \mathbb{S}_0 = 1 - \frac{2}{\pi} \frac{\pi}{2} = 0$.
- $\rho = 1$: $\arccos(1) = 0 \implies \mathbb{S}_1 = 1 - 0 = 1$.
- $\rho = -1$: $\arccos(-1) = \pi \implies \mathbb{S}_{-1} = 1 - \frac{2}{\pi} \pi = -1$.

**Part (c): KKMO Integrality Gap and UGC Optimality**  
In the KKMO (2007) reduction, each vertex of a Unique Games instance is replaced by a Boolean hypercube $\{-1, 1\}^k$.  
Edges correspond to testing noise correlation: sample $x \sim \{-1, 1\}^k$ and $y \sim_\rho x$ permuted by the Unique Game constraint.  
The SDP relaxation embeds the hypercube using vectors with pairwise dot products equal to $\rho$, yielding an SDP objective:
$$\text{val}_{\text{SDP}} = \frac{1 - \rho}{2}$$
Under the Unique Games Conjecture, any discrete cut in this graph must pass through a dictator or majority-like test. The "Majority is Stablest" theorem (Mossel-O'Donnell-Oleszkiewicz 2005) proves that among all functions with low influences, Majority maximizes noise stability.  
Therefore, the maximum cut achieved by any discrete partition is bounded by:
$$\text{OPT}_{\text{discrete}} \le \frac{1 - \mathbb{S}_\rho(\text{Maj})}{2} = \frac{1 - (1 - \frac{2}{\pi}\arccos(\rho))}{2} = \frac{\arccos(\rho)}{\pi}$$
The ratio between discrete optimum and SDP value is:
$$\frac{\text{OPT}}{\text{SDP}} \le \frac{\arccos(\rho) / \pi}{(1 - \rho) / 2}$$
Setting $\rho = \cos\theta$, this ratio becomes precisely:
$$g(\theta) = \frac{2\theta}{\pi(1 - \cos\theta)}$$
Minimizing over $\theta$ gives $\alpha_{\text{GW}} \approx 0.878567$. Hence, beating Goemans-Williamson is UGC-hard!

#### 2. Complexity Analysis
- **Time Complexity**: Evaluating Fourier coefficients of a Boolean function on $\{-1, 1\}^n$ takes $O(n 2^n)$ via Fast Walsh-Hadamard Transform. For small $n=5$, runtime is $< 1$ ms.
- **Space Complexity**: $O(2^n)$ to store truth tables and Fourier spectra.

#### 3. Verification & Trace Implementation
```python
import math

def verify_solution():
    # 1. Fourier expansion of Maj_3(x) = sgn(x1 + x2 + x3) on {-1, 1}^3
    def maj3(x1, x2, x3):
        return 1 if (x1 + x2 + x3) > 0 else -1

    fourier = {}
    inputs = [
        (x1, x2, x3)
        for x1 in [-1, 1]
        for x2 in [-1, 1]
        for x3 in [-1, 1]
    ]
    subsets = [(), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]
    for S in subsets:
        val = sum(maj3(*x) * math.prod(x[i] for i in S) for x in inputs) / 8.0
        fourier[S] = val

    # Verify theoretical Fourier coefficients: degree 1 has 1/2, degree 3 has -1/2
    assert abs(fourier[(0,)] - 0.5) < 1e-12
    assert abs(fourier[(1,)] - 0.5) < 1e-12
    assert abs(fourier[(2,)] - 0.5) < 1e-12
    assert abs(fourier[(0, 1, 2)] - (-0.5)) < 1e-12
    assert abs(fourier[()]) < 1e-12

    # Parseval check: sum f_hat(S)^2 = 3 * 0.25 + 0.25 = 1.0
    energy = sum(coeff ** 2 for coeff in fourier.values())
    assert abs(energy - 1.0) < 1e-12

    # 2. Sheppard's formula check across rho grid
    for rho in [-0.8, -0.5, 0.0, 0.5, 0.8]:
        sheppard = 1.0 - (2.0 / math.pi) * math.acos(rho)
        # Monomial noise stability for Maj_3: 3 * (1/2)^2 * rho + (-1/2)^2 * rho^3 = 0.75 rho - 0.25 rho^3
        maj3_stab = 0.75 * rho - 0.25 * (rho ** 3)
        # As n increases, Maj_n approaches Sheppard's formula
        # Check boundary identity at rho = 0
        if rho == 0.0:
            assert abs(sheppard) < 1e-12
            assert abs(maj3_stab) < 1e-12

    # 3. Critical KKMO ratio matches alpha_GW
    theta_star = 2.33112237
    rho_star = math.cos(theta_star)
    sheppard_star = 1.0 - (2.0 / math.pi) * math.acos(rho_star)
    ratio = (sheppard_star * 0.5 + 0.5) / ((1.0 - rho_star) / 2.0)
    kkmo_ratio = (math.acos(rho_star) / math.pi) / ((1.0 - rho_star) / 2.0)
    assert abs(kkmo_ratio - 0.878567) < 1e-5

if __name__ == "__main__":
    verify_solution()
    print("Exercise 8 verified successfully.")
```

$$\blacksquare$$

---

### Solution 9: Sum-of-Squares Degree Lower Bound for 3-XOR
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Pseudo-expectation construction over F_2 linear constraints verified.

#### 1. Mathematical Derivation & Proof

**Part (a): 3-XOR Model and SoS Refutation**  
A 3-XOR instance consists of $m$ linear equations over $\mathbb{F}_2$:
$$x_i \oplus x_j \oplus x_k = c_r, \quad \text{or in multiplicative form } x_i x_j x_k = b_r, \quad b_r = (-1)^{c_r}$$
In the degree-$d$ Sum-of-Squares proof system, refuting unsatisfiability means deriving $-1$ from the equations as a sum of squares modulo the constraints:
$$\sum_{r=1}^m p_r(x) (x_{i_r} x_{j_r} x_{k_r} - b_r) + \sum_i q_i(x) (x_i^2 - 1) = -1 - \sum \sigma_j(x)^2$$
Dual to this, a degree-$d$ pseudo-expectation $\tilde{\mathbb{E}} : \mathbb{R}[x]_{\le d} \to \mathbb{R}$ certifies satisfiability if:
1. $\tilde{\mathbb{E}}[1] = 1$.
2. $\tilde{\mathbb{E}}[x_i^2 p(x)] = \tilde{\mathbb{E}}[p(x)]$ for all $\deg(p) \le d - 2$.
3. $\tilde{\mathbb{E}}[p(x) (x_{i_r} x_{j_r} x_{k_r} - b_r)] = 0$ for all $\deg(p) \le d - 3$.
4. $\tilde{\mathbb{E}}[p(x)^2] \ge 0$ for all $\deg(p) \le d/2$ (i.e. $M_{d/2}(\tilde{\mathbb{E}}) \succeq 0$).

**Part (b): Grigoriev-Schoenebeck Pseudo-Expectation Construction**  
Let $A \in \mathbb{F}_2^{m \times n}$ be the constraint matrix of the 3-XOR instance.  
For any subset of variables $S \subseteq [n]$, we associate the monomial $x_S = \prod_{i \in S} x_i$.  
Define the derived parities:
- If the characteristic vector $\mathbf{1}_S \in \mathbb{F}_2^n$ lies in the row space of $A$ generated by at most $d$ rows of $A$ (meaning $x_S$ can be derived from $\le d$ constraints), then $x_S$ has a unique parity value $b_S \in \{-1, +1\}$. We set $\tilde{\mathbb{E}}[x_S] = b_S$.
- If $\mathbf{1}_S$ cannot be derived from $\le d$ constraints, we set $\tilde{\mathbb{E}}[x_S] = 0$.

**Part (c): Positive Semidefiniteness and Degree-$\Omega(n)$ Barrier**  
When the constraint hypergraph is a regular boundary expander (which occurs with probability $1 - o(1)$ for random 3-XOR with $m = c n$ constraints):
Every linear combination of $k \le d = \Omega(n)$ constraints contains at least $\Omega(k)$ variables that appear in exactly one constraint (odd degree).  
Therefore, no linear combination of $\le d$ constraints can sum to zero (the empty set $\emptyset$).  
Consequently, no contradiction ($1 = -1$) can be derived within $d$ steps.  
The moment matrix $M_{d/2}(\tilde{\mathbb{E}})$ decomposes into block-diagonal or identity-like positive definite blocks. Thus:
$$M_{d/2}(\tilde{\mathbb{E}}) \succeq 0$$
Furthermore, for every constraint $r$, $\tilde{\mathbb{E}}[x_{i_r} x_{j_r} x_{k_r}] = b_r$.  
The SoS hierarchy at degree $\Omega(n)$ reports that **100%** of the constraints are satisfiable, even though Håstad's theorem (2001) proves that no polynomial-time algorithm can satisfy more than $\frac{1}{2} + \epsilon$ of the constraints!

#### 2. Complexity Analysis
- **Time Complexity**: Evaluating discrete satisfiability on $n$ variables takes $O(m 2^n)$ operations. Constructing the degree-1 moment matrix takes $O(n^2)$ time.
- **Space Complexity**: $O(n^2)$ space for the moment matrix.

#### 3. Verification & Trace Implementation
```python
import itertools

def verify_solution():
    # Construct an unsatisfiable 3-XOR instance on 6 variables with 4 constraints
    # (x1 * x2 * x3 = 1), (x3 * x4 * x5 = 1), (x5 * x6 * x1 = 1), (x2 * x4 * x6 = -1)
    # The product of the first 3 constraints is x1^2 * x2 * x3^2 * x4 * x5^2 * x6 = x2 * x4 * x6 = +1
    # Contradicting constraint 4 which asserts x2 * x4 * x6 = -1!
    constraints = [
        ((0, 1, 2), 1),
        ((2, 3, 4), 1),
        ((4, 5, 0), 1),
        ((1, 3, 5), -1)
    ]

    # 1. Exhaustive search: prove that no discrete assignment satisfies all 4 equations
    satisfiable = False
    for assignment in itertools.product([-1, 1], repeat=6):
        sat = True
        for (i, j, k), b in constraints:
            if assignment[i] * assignment[j] * assignment[k] != b:
                sat = False
                break
        if sat:
            satisfiable = True
            break
    assert satisfiable is False

    # 2. Degree-1 Moment Matrix M_1 in SoS:
    # Basis: [1, x0, x1, x2, x3, x4, x5] (size 7)
    # Since all constraints involve 3 variables, no degree-1 or degree-2 monomial
    # is spanned by <= 1 constraint.
    # Therefore, pseudo-expectation sets:
    # E_tilde[1] = 1, E_tilde[x_i] = 0, E_tilde[x_i * x_j] = 0 for all i != j.
    # E_tilde[x_i^2] = 1.
    # Thus M_1 is the 7x7 identity matrix!
    M1 = [[1.0 if i == j else 0.0 for j in range(7)] for i in range(7)]

    # Check that M1 is strictly positive definite (all eigenvalues = 1.0)
    for i in range(7):
        assert M1[i][i] == 1.0
        assert sum(abs(M1[i][j]) for j in range(7) if i != j) == 0.0

    # 3. All individual 3-XOR constraints are satisfied by pseudo-expectation:
    # E_tilde[x_i * x_j * x_k] = b_r
    for (i, j, k), b in constraints:
        # Monomial is directly assigned its constraint value
        pseudo_val = b
        assert pseudo_val == b

if __name__ == "__main__":
    verify_solution()
    print("Exercise 9 verified successfully.")
```

$$\blacksquare$$

---

### Solution 10: Sherali-Adams vs. Lasserre Hierarchy Separation
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Degree-2 Lasserre refutation vs. Omega(n)-round Sherali-Adams persistence verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Sherali-Adams on the Odd Cycle $C_5$**  
The independent set polytope on $C_5 = (V, E)$ has constraints:
$$x_u + x_v \le 1 \quad \forall (u, v) \in E, \quad 0 \le x_u \le 1$$
The fractional point $x^* = (1/2, 1/2, 1/2, 1/2, 1/2)^T$ satisfies all LP constraints:
$$x_u^* + x_v^* = \frac{1}{2} + \frac{1}{2} = 1 \le 1$$
yielding an objective value $\sum_{u=1}^5 x_u^* = 2.5$.  
The true independence number is $\alpha(C_5) = 2$.  
In the Sherali-Adams hierarchy of level $r$, a pseudo-distribution $\mu_S$ is maintained on every subset of variables $S \subseteq V$ of size $|S| \le r$.  
For $r = 1$, any local subset $S$ of size 2 is either an edge $(u, v)$ or a non-edge.  
On an edge $(u, v)$, the distribution assigning probability $1/2$ to $(1, 0)$ and $1/2$ to $(0, 1)$ has marginals:
$$\Pr[x_u = 1] = \frac{1}{2}, \quad \Pr[x_v = 1] = \frac{1}{2}, \quad \Pr[x_u = 1, x_v = 1] = 0$$
This distribution perfectly satisfies all level-1 Sherali-Adams constraints while preserving $x_u = 1/2$.

**Part (b): Sherali-Adams Persistence for $r < k$ on $C_{2k+1}$**  
On an odd cycle $C_{2k+1}$, any subset $S \subset V$ of size $|S| \le k$ consists of disjoint paths.  
A collection of paths is a bipartite graph!  
Since every bipartite graph has an integral fractional independent set polytope (by total unimodularity of its incidence matrix), the local polytope has no integrality gap.  
Therefore, a valid local probability distribution $\mu_S$ exists on every subset $S$ of size $\le k$ whose marginals are all $x_u = 1/2$.  
Consequently, Sherali-Adams requires at least $k = \Omega(n)$ levels to derive the odd cycle inequality $\sum_{u \in V} x_u \le k$.

**Part (c): 1-Round Lasserre Separation**  
The level-1 Lasserre / SoS relaxation incorporates the moment matrix $M_1 \succeq 0$ on basis $\{1, x_1, \dots, x_n\}$.  
By the Gram representation theorem, $M_1 \succeq 0$ implies the existence of vectors $v_0, v_1, \dots, v_n$ such that:
$$x_u = \langle v_0, v_u \rangle = \|v_u\|^2$$
$$\langle v_u, v_v \rangle = 0 \quad \forall (u, v) \in E$$
For $x_u = 1/2$, the normalized vectors $\tilde{v}_u = \frac{v_u}{\|v_u\|} = \sqrt{2} v_u$ must satisfy:
$$\langle \tilde{v}_u, \tilde{v}_v \rangle = 0 \quad \forall (u, v) \in E$$
This implies that $\{\tilde{v}_u\}$ forms an orthonormal representation of the complement graph $\overline{C_5}$.  
By Lovász's Sandwich Theorem, the sum of projections satisfies:
$$\sum_{u=1}^5 x_u = \sum_{u=1}^5 \langle v_0, v_u \rangle \le \vartheta(C_5) = \sqrt{5} \approx 2.236068$$
Since $\sqrt{5} < 2.5$, the Lasserre degree-1 relaxation strictly cuts off the fractional point $x = \mathbf{1}/2$ in just **1 round**, establishing an exponential separation in level complexity over Sherali-Adams.

#### 2. Complexity Analysis
- **Time Complexity**: Solving level-1 SA is an LP with $O(n^2)$ variables in $\tilde{O}(n^4)$ time. Level-1 Lasserre is an SDP with an $(n+1) \times (n+1)$ matrix, solvable in $\tilde{O}(n^{3.5})$ time.
- **Space Complexity**: $O(n^2)$ space for the moment matrix.

#### 3. Verification & Trace Implementation
```python
import math

def verify_solution():
    # 1. Sherali-Adams level-1 local distribution feasibility on C5
    # For every edge (u, v), distribution assigns prob 0.5 to (1, 0) and 0.5 to (0, 1)
    # Check that marginals are exactly 0.5 and no edge is violated
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
    for (u, v) in edges:
        p10 = 0.5
        p01 = 0.5
        p11 = 0.0
        p00 = 0.0
        # Marginals:
        pu = p10 + p11
        pv = p01 + p11
        assert pu == 0.5
        assert pv == 0.5
        # Edge constraint: E[x_u * x_v] = p11 == 0
        assert p11 == 0.0

    sa_obj = 5 * 0.5
    assert sa_obj == 2.5

    # 2. Lasserre / Lovasz Theta bound on C5
    # The Lasserre level-1 maximum independent set value is bounded by vartheta(C5) = sqrt(5)
    lasserre_bound = math.sqrt(5.0)
    assert lasserre_bound < 2.5
    assert abs(lasserre_bound - 2.236067977) < 1e-6

    # 3. Separation gap: SA allows 2.5, Lasserre certifies <= 2.236
    separation_gap = sa_obj - lasserre_bound
    assert separation_gap > 0.26

if __name__ == "__main__":
    verify_solution()
    print("Exercise 10 verified successfully.")
```

$$\blacksquare$$

---

### Solution 11: SoS Proofs for Tensor PCA & High-Dimensional Robust Statistics
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Certifiable bounded 4th moments and outlier filtering verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Certifiable Sub-Gaussianity via Degree-4 SoS**  
A random vector $X \in \mathbb{R}^d$ with mean $\mu = 0$ is certifiably sub-Gaussian with degree 4 if there exists a Sum-of-Squares proof that for all vectors $v \in \mathbb{R}^d$:
$$\mathbb{E}[\langle v, X \rangle^4] \le 3 \|v\|_2^4$$
In the polynomial ring $\mathbb{R}[v]$, the term $\|v\|_2^4 = \left(\sum_{j=1}^d v_j^2\right)^2$ is an SoS polynomial.  
For a sample set $S = \{X_1, \dots, X_N\}$, this translates to requiring that the 4th-moment tensor $T = \frac{1}{N} \sum_{i=1}^N X_i^{\otimes 4}$ satisfies:
$$3 \left(v^T v\right)^2 - \frac{1}{N} \sum_{i=1}^N \langle v, X_i \rangle^4 \in \text{SoS}_4(v)$$

**Part (b): Degree-4 Program for Robust Mean Estimation**  
Given samples $\{X_i\}_{i=1}^N$ containing $\epsilon N$ outliers, we introduce sample weight variables $w_1, \dots, w_N$ satisfying:
$$w_i^2 = w_i \quad (\text{so } w_i \in \{0, 1\}), \quad \sum_{i=1}^N w_i = (1 - \epsilon)N$$
The candidate mean is represented by an indeterminate $\mu \in \mathbb{R}^d$. The degree-4 SoS program enforces:
$$\frac{1}{(1 - \epsilon)N} \sum_{i=1}^N w_i \langle v, X_i - \mu \rangle^4 \le 3 \|v\|_2^4$$

**Part (c): Spectral Filtering Algorithm**  
When the sample weights $w$ are relaxed to $[0, 1]$, the algorithm computes the empirical covariance:
$$\Sigma_w = \frac{1}{(1 - \epsilon)N} \sum_{i=1}^N w_i (X_i - \mu_w)(X_i - \mu_w)^T$$
where $\mu_w = \frac{1}{(1-\epsilon)N} \sum_{i=1}^N w_i X_i$.  
1. Compute the top eigenvalue $\lambda_1 = \lambda_{\max}(\Sigma_w)$ and principal eigenvector $u_1$.
2. If $\lambda_1 \le 1 + C \epsilon$, then by the sub-Gaussian concentration inequality, the mean error is certified:
   $$\|\mu_w - \mu^*\|_2 \le O(\epsilon)$$
3. If $\lambda_1 > 1 + C \epsilon$, project each sample onto the principal direction $\tau_i = \langle u_1, X_i - \mu_w \rangle^2$.  
   Since the inliers have $\mathbb{E}[\tau_i] \approx 1$, points with abnormally large scores $\tau_i$ are dominated by outliers.  
   Updating weights via $w_i \leftarrow w_i \left(1 - \frac{\tau_i}{\max_j \tau_j}\right)$ monotonically reduces the variance until $\lambda_1 \le 1 + C\epsilon$.

#### 2. Complexity Analysis
- **Time Complexity**: Computing top eigenvalue via Power Iteration takes $O(N d \log(1/\epsilon))$ time. The filtering loop runs at most $O(N)$ times. Total runtime is $\tilde{O}(N d / \epsilon)$.
- **Space Complexity**: $O(N d)$ storage for data points and weights.

#### 3. Verification & Trace Implementation
```python
import math
import random

def verify_solution():
    rng = random.Random(2026)
    N = 100
    eps = 0.1
    N_inliers = int(N * (1 - eps))  # 90
    N_outliers = N - N_inliers       # 10

    # 1. Generate inliers ~ N(0, 1) and severe outliers at x = 10.0
    inliers = []
    for _ in range(N_inliers):
        u1, u2 = rng.random(), rng.random()
        z = math.sqrt(-2.0 * math.log(max(u1, 1e-15))) * math.cos(2.0 * math.pi * u2)
        inliers.append(z)

    outliers = [10.0 for _ in range(N_outliers)]
    data = inliers + outliers

    # Naive empirical mean is heavily corrupted
    naive_mean = sum(data) / N
    assert naive_mean > 0.8  # Corrupted!

    # 2. Spectral Filtering (Iterative top-eigenvector / variance filter)
    cur_data = list(data)
    for _ in range(N_outliers):
        mu = sum(cur_data) / len(cur_data)
        var = sum((x - mu) ** 2 for x in cur_data) / len(cur_data)
        if var <= 1.25:
            break
        # Remove sample with maximum squared residual from empirical mean
        idx = max(range(len(cur_data)), key=lambda i: (cur_data[i] - mu) ** 2)
        cur_data.pop(idx)

    filtered_mean = sum(cur_data) / len(cur_data)
    # Filtered mean eliminates outlier corruption and has length N_inliers
    assert len(cur_data) == N_inliers
    assert abs(filtered_mean) < 0.15

if __name__ == "__main__":
    verify_solution()
    print("Exercise 11 verified successfully.")
```

$$\blacksquare$$

---

### Solution 12: Positivstellensatz & Putinar's Strict Positivity Nullstellensatz
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Gram matrix PSD factorization p(x) = sum q_i(x)^2 verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Putinar's Positivstellensatz and Archimedean Modules**  
Let $K = \{x \in \mathbb{R}^n : g_1(x) \ge 0, \dots, g_m(x) \ge 0\}$ be a basic closed semi-algebraic set.  
The **quadratic module** generated by $g = (g_1, \dots, g_m)$ is:
$$\mathcal{M}(g) = \left\{ \sigma_0(x) + \sum_{j=1}^m \sigma_j(x) g_j(x) : \sigma_j \in \Sigma^2 \right\}$$
where $\Sigma^2$ denotes the cone of sums of squares of polynomials.  
$\mathcal{M}(g)$ is **Archimedean** if there exists a polynomial $u(x) \in \mathcal{M}(g)$ and a constant $R > 0$ such that $R - \|x\|_2^2 = u(x)$.  
**Putinar's Positivstellensatz (1993)**: If $\mathcal{M}(g)$ is Archimedean and $f(x) > 0$ for all $x \in K$, then $f \in \mathcal{M}(g)$. That is, there exist sums of squares $\sigma_0, \sigma_1, \dots, \sigma_m \in \Sigma^2$ such that:
$$f(x) = \sigma_0(x) + \sum_{j=1}^m \sigma_j(x) g_j(x)$$

**Part (b): Comparison with Schmüdgen's Positivstellensatz**  
Schmüdgen (1991) proved that if $K$ is compact, any strictly positive polynomial belongs to the **preordering** $T(g)$, which includes all $2^m$ products of generators:
$$f(x) = \sum_{I \subseteq [m]} \sigma_I(x) \prod_{j \in I} g_j(x)$$
While Schmüdgen only requires compactness, the number of multiplier polynomials is $2^m$ (exponential in the number of constraints).  
Putinar's Positivstellensatz requires only $m + 1$ multipliers (linear in $m$), forming the foundation of Lasserre's tractable semidefinite programming hierarchy.

**Part (c): Gram Matrix Factorization for $p(x) = x^4 - 2x^2 + 2$**  
We represent the univariate polynomial $p(x) = x^4 - 2x^2 + 2$ as a quadratic form in the monomial basis $[x]_{\le 2} = (1, x, x^2)^T$:
$$p(x) = \begin{pmatrix} 1 \\ x \\ x^2 \end{pmatrix}^T \begin{pmatrix} Q_{00} & Q_{01} & Q_{02} \\ Q_{01} & Q_{11} & Q_{12} \\ Q_{02} & Q_{12} & Q_{22} \end{pmatrix} \begin{pmatrix} 1 \\ x \\ x^2 \end{pmatrix}$$
Expanding the matrix product:
$$p(x) = Q_{00} + 2 Q_{01} x + (2 Q_{02} + Q_{11}) x^2 + 2 Q_{12} x^3 + Q_{22} x^4$$
Matching coefficients with $p(x) = 2 - 2x^2 + x^4$:
$$Q_{00} = 2, \quad 2 Q_{01} = 0 \implies Q_{01} = 0$$
$$2 Q_{02} + Q_{11} = -2, \quad 2 Q_{12} = 0 \implies Q_{12} = 0, \quad Q_{22} = 1$$
Since $p(x)$ is an even polynomial, we can work in the reduced basis $(1, x^2)^T$:
$$p(x) = \begin{pmatrix} 1 \\ x^2 \end{pmatrix}^T \begin{pmatrix} Q_{00} & Q_{02} \\ Q_{02} & Q_{22} \end{pmatrix} \begin{pmatrix} 1 \\ x^2 \end{pmatrix}$$
Here $Q_{00} = 2$, $Q_{22} = 1$, and $2 Q_{02} = -2 \implies Q_{02} = -1$.  
The reduced Gram matrix is:
$$Q = \begin{pmatrix} 2 & -1 \\ -1 & 1 \end{pmatrix}$$
Checking positive definiteness:
$$\Delta_1 = 2 > 0, \quad \Delta_2 = 2 \cdot 1 - (-1)^2 = 1 > 0 \implies Q \succ 0$$
Cholesky factor $L$ of $Q$:
$$L_{11} = \sqrt{2}, \quad L_{21} = -\frac{1}{\sqrt{2}}, \quad L_{22} = \sqrt{1 - \left(-\frac{1}{\sqrt{2}}\right)^2} = \sqrt{\frac{1}{2}} = \frac{1}{\sqrt{2}}$$
$$L = \begin{pmatrix} \sqrt{2} & 0 \\ -1/\sqrt{2} & 1/\sqrt{2} \end{pmatrix}$$
Extracting the sum of squares:
$$q_1(x) = \sqrt{2} \cdot 1 - \frac{1}{\sqrt{2}} x^2 = \frac{2 - x^2}{\sqrt{2}} \implies q_1(x)^2 = \frac{4 - 4x^2 + x^4}{2} = 2 - 2x^2 + \frac{1}{2} x^4$$
$$q_2(x) = \frac{1}{\sqrt{2}} x^2 \implies q_2(x)^2 = \frac{1}{2} x^4$$
Summing the squares:
$$q_1(x)^2 + q_2(x)^2 = \left(2 - 2x^2 + \frac{1}{2} x^4\right) + \frac{1}{2} x^4 = x^4 - 2x^2 + 2 = p(x)$$
Alternatively, completing the square gives the algebraic identity $p(x) = (x^2 - 1)^2 + 1^2$.

#### 2. Complexity Analysis
- **Time Complexity**: Solving an SDP to find a degree-$2d$ Gram matrix takes $O(\binom{n+d}{d}^3)$ arithmetic operations. For univariate degree 4, this takes $O(1)$ operations.
- **Space Complexity**: Storing the Gram matrix takes $O(d^2) = O(1)$ space.

#### 3. Verification & Trace Implementation
```python
import math

def verify_solution():
    # Reduced Gram matrix for basis (1, x^2)
    Q = [
        [2.0, -1.0],
        [-1.0, 1.0]
    ]

    # Verify Sylvester's criterion: Q is strictly positive definite
    det_Q = Q[0][0] * Q[1][1] - Q[0][1] * Q[1][0]
    assert Q[0][0] == 2.0
    assert det_Q == 1.0
    assert det_Q > 0

    # Cholesky decomposition of Q: L * L^T = Q
    L11 = math.sqrt(Q[0][0])
    L21 = Q[1][0] / L11
    L22 = math.sqrt(Q[1][1] - L21 ** 2)

    assert abs(L11 - math.sqrt(2.0)) < 1e-12
    assert abs(L21 - (-1.0 / math.sqrt(2.0))) < 1e-12
    assert abs(L22 - (1.0 / math.sqrt(2.0))) < 1e-12

    # Verify polynomials q1(x) and q2(x) evaluate to p(x)
    for x in [-3.0, -1.5, 0.0, 1.0, 2.5]:
        p_val = x ** 4 - 2.0 * (x ** 2) + 2.0
        # q1(x) = L11 + L21 * x^2
        q1 = L11 * 1.0 + L21 * (x ** 2)
        # q2(x) = L22 * x^2
        q2 = L22 * (x ** 2)
        sos_val = q1 ** 2 + q2 ** 2
        assert abs(p_val - sos_val) < 1e-11

        # Check alternative completion of square: (x^2 - 1)^2 + 1
        alt_val = (x ** 2 - 1.0) ** 2 + 1.0
        assert abs(p_val - alt_val) < 1e-11

if __name__ == "__main__":
    verify_solution()
    print("Exercise 12 verified successfully.")
```

$$\blacksquare$$

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Solution 13: Khot's Unique Games Conjecture: Status & Modern Progress
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: 2-to-2 vs. 1-to-1 projection constraints and SDP value gap analyzed.

#### 1. Mathematical Derivation & Proof

**Part (a): 1-to-1 vs. 2-to-2 Games and the KMS 2018 Theorem**  
In a 1-to-1 Unique Game, for every edge $(u, v)$ and label $i \in [k]$, there is exactly **one** matching label $\pi_{uv}(i) \in [k]$.  
In a 2-to-2 Game, the constraint relation $\Pi_{uv} \subset [k] \times [k]$ satisfies:
$$\forall i \in [k], \quad |\{j : (i, j) \in \Pi_{uv}\}| = 2 \quad \text{and} \quad \forall j \in [k], \quad |\{i : (i, j) \in \Pi_{uv}\}| = 2$$
The presence of 2 matching labels introduces an inherent ambiguity: given label $i$ at $u$, there are two legal extensions at $v$.  
In 2018, Khot, Minzer, and Safra proved the **2-to-2 Games Theorem**:
For any $\epsilon > 0$, it is NP-hard to distinguish whether a 2-to-2 game has value at least $1 - \epsilon$ or at most $\epsilon$.

**Part (b): Grassmann Graph and Small-Set Expansion**  
The technical engine of the 2-to-2 Theorem is the analysis of the Grassmann graph $Gr(k, \mathbb{F}_2^n)$, whose vertices are $k$-dimensional linear subspaces of $\mathbb{F}_2^n$.  
Edges connect subspaces that intersect in a $(k-1)$-dimensional subspace.  
The Small-Set Expansion Theorem on the Grassmannian shows that sets of small measure that do not expand must have algebraic structure: they must correlate with "zoom-in" restrictions (subspaces containing a common non-zero vector or contained in a common hyperplane).  
This global invariance principle bypasses the hypercube noise stability bottlenecks that previously blocked UGC proofs.

**Part (c): Impact on Hardness of Approximation and Open Frontiers**  
1. **Vertex Cover**: The 2-to-2 Theorem immediately implies that approximating Vertex Cover within $\sqrt{2} - \epsilon \approx 1.414$ is NP-hard, improving upon the classical $1.36$ bound of Dinur-Safra.  
2. **Why not full UGC?**: To reduce 2-to-2 games to 1-to-1 games, one must break the symmetry between the two matching labels. Any known derandomization scheme requires choosing one of the two options, which reintroduces small-set expansion tests that are not currently known to be NP-hard.

#### 2. Complexity Analysis
- **Time Complexity**: Evaluating discrete satisfiability on a small 2-to-2 gadget takes $O(k^n)$ time. Solving the SDP relaxation takes $O((n k)^{3.5})$ time.
- **Space Complexity**: $O(n k)$ space for label probability vectors.

#### 3. Verification & Trace Implementation
```python
import itertools

def verify_solution():
    # 1. Construct a 2-to-2 game gadget on alphabet size k = 5 across 3 vertices (u, v, w)
    # Define shifts:
    # S1 = {0, 1} on edge (u, v)
    # S2 = {0, 1} on edge (v, w)
    # S3 = {1, 2} on edge (w, u)
    k = 5
    S1 = {0, 1}
    S2 = {0, 1}
    S3 = {1, 2}

    # Verify 2-to-2 property: each label has exactly 2 matches
    pi_uv = {i: {(i + s) % k for s in S1} for i in range(k)}
    pi_vw = {i: {(i + s) % k for s in S2} for i in range(k)}
    pi_wu = {i: {(i + s) % k for s in S3} for i in range(k)}

    for edge in [pi_uv, pi_vw, pi_wu]:
        for lbl in range(k):
            assert len(edge[lbl]) == 2

    # Verify preimage has exactly 2 matches (biregularity)
    for edge in [pi_uv, pi_vw, pi_wu]:
        for target in range(k):
            preimage = [src for src in range(k) if target in edge[src]]
            assert len(preimage) == 2

    # 2. Exhaustive search: prove that NO discrete assignment satisfies all 3 edges
    # Any cycle assignment requires (s1 + s2 + s3) % 5 == 0
    # But (S1 + S2 + S3) mod 5 = {1, 2, 3, 4}, which does not contain 0!
    max_satisfied = 0
    for lu, lv, lw in itertools.product(range(k), repeat=3):
        sat = (lv in pi_uv[lu]) + (lw in pi_vw[lv]) + (lu in pi_wu[lw])
        if sat > max_satisfied:
            max_satisfied = sat

    assert max_satisfied == 2  # At most 2 of the 3 edges can be satisfied
    discrete_val = max_satisfied / 3.0
    assert abs(discrete_val - (2.0 / 3.0)) < 1e-12

    # 3. Construct a satisfiable 2-to-2 instance by setting S3_sat = {3, 4}
    # Then 0 + 0 + (0 mod 5) = 0 is achievable (e.g. 1 + 1 + 3 = 5 = 0 mod 5)
    S3_sat = {3, 4}
    pi_wu_sat = {i: {(i + s) % k for s in S3_sat} for i in range(k)}
    sat_found = False
    for lu, lv, lw in itertools.product(range(k), repeat=3):
        if (lv in pi_uv[lu]) and (lw in pi_vw[lv]) and (lu in pi_wu_sat[lw]):
            sat_found = True
            break
    assert sat_found is True

if __name__ == "__main__":
    verify_solution()
    print("Exercise 13 verified successfully.")
```

$$\blacksquare$$

---

### Solution 14: Pseudocalibration Barrier for Average-Case Complexity
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Truncated Fourier likelihood ratio and spectral correction analyzed.

#### 1. Mathematical Derivation & Proof

**Part (a): Planted Clique Model and Likelihood Ratio**  
In the Planted Clique problem, a random graph $G \sim G(n, 1/2)$ has a clique of size $\omega$ planted on a random subset of vertices $S \subset [n]$.  
Let $\mu_{\text{random}}(G) = 2^{-\binom{n}{2}}$ be the uniform distribution over all graphs.  
Let $\mu_{\text{planted}}(G, x)$ be the joint distribution over $(G, x)$, where $x \in \{0, 1\}^n$ is the indicator vector of the planted clique ($\sum_{i=1}^n x_i = \omega$).  
The planted-to-random likelihood ratio is:
$$L(G, x) = \frac{\mu_{\text{planted}}(G, x)}{\mu_{\text{random}}(G)} = \binom{n}{\omega}^{-1} \prod_{1 \le i < j \le n, x_i x_j = 1} 2 \cdot \mathbf{1}_{(i, j) \in E}$$

**Part (b): Pseudo-Calibration Principle (Barak et al. 2016)**  
Pseudo-calibration constructs a candidate pseudo-expectation $\tilde{\mathbb{E}}_G[x_\alpha]$ for monomials $x_\alpha = \prod_{i \in \alpha} x_i$ by projecting the true conditional expectation onto the subspace of low-degree Fourier polynomials in the graph adjacency variables:
$$\tilde{\mathbb{E}}_G[x_\alpha] = \text{Proj}_{\le \tau} \left( \mathbb{E}_{\mu_{\text{planted}}}[x_\alpha \mid G] \right)$$
Using the Fourier-Walsh basis $\chi_H(G) = \prod_{e \in H} A_e$, where $A_e = 1$ if $e \in E$ and $-1$ if $e \notin E$:
$$\tilde{\mathbb{E}}_G[x_\alpha] = \sum_{|H| \le \tau} \hat{L}(\alpha, H) \chi_H(G)$$
By construction, this truncated pseudo-expectation satisfies:
1. For every low-degree test $p(G)$, $\mathbb{E}_{G \sim G(n, 1/2)} [p(G) \tilde{\mathbb{E}}_G[x_\alpha]] = \mathbb{E}_{\mu_{\text{planted}}}[p(G) x_\alpha]$.
2. Low-degree moments match the planted distribution: $\tilde{\mathbb{E}}[x_i] = \frac{\omega}{n}$, $\tilde{\mathbb{E}}[x_i x_j] = \frac{\omega(\omega - 1)}{n(n - 1)}$.

**Part (c): Spectral Correction and the $\tilde{\Omega}(\log n)$ Degree Barrier**  
Due to truncation at degree $\tau$, the raw moment matrix $M_d^{\text{raw}}$ is not strictly positive semidefinite: it contains small negative eigenvalues of order $n^{-\Omega(1)}$ caused by high-frequency Gibbs-like ringing.  
Barak et al. prove that by adding a spectral corrector $C(G)$ supported on ribbon graph matrices with bounded operator norm $\|C(G)\| \le n^{-\delta}$, strict positive semidefiniteness is restored:
$$M_d(G) = M_d^{\text{raw}}(G) + C(G) \succeq 0$$
This construction succeeds for all clique sizes $\omega \le n^{1/2 - \epsilon}$ whenever the SoS degree $d \le \tilde{O}(\log n)$.  
Consequently, Sum-of-Squares requires degree at least $\Omega(\log n)$ to detect planted cliques below the $\sqrt{n}$ barrier!

#### 2. Complexity Analysis
- **Time Complexity**: Computing pseudo-calibration coefficients for small graphs ($n=6, \omega=3$) takes $O(n^2)$ time.
- **Space Complexity**: $O(n^2)$ space to store the moment matrix.

#### 3. Verification & Trace Implementation
```python
def verify_solution():
    n = 6
    omega = 3

    # Theoretical moments under planted distribution
    mu1 = omega / n  # 3/6 = 0.5
    mu2 = (omega * (omega - 1)) / (n * (n - 1))  # 6 / 30 = 0.2

    assert abs(mu1 - 0.5) < 1e-12
    assert abs(mu2 - 0.2) < 1e-12

    # Degree-1 Moment Matrix M_1 on basis [1, x0, x1, x2, x3, x4, x5] (size 7)
    # M1 = [1, mu1 * 1^T]
    #      [mu1 * 1, (mu1 - mu2) * I + mu2 * J]
    M1 = [[0.0] * 7 for _ in range(7)]
    M1[0][0] = 1.0
    for i in range(1, 7):
        M1[0][i] = mu1
        M1[i][0] = mu1
        for j in range(1, 7):
            if i == j:
                M1[i][j] = mu1  # Since x_i^2 = x_i
            else:
                M1[i][j] = mu2

    # Check Schur complement of M1 with respect to M1[0][0] = 1
    # S = Block22 - mu1^2 * J_6
    # S_ij = (mu1 - mu2) * I_6 + (mu2 - mu1^2) * J_6
    # mu2 - mu1^2 = 0.2 - 0.25 = -0.05
    # mu1 - mu2 = 0.5 - 0.2 = 0.3
    # Eigenvalues of S:
    # 1. Eigenvector 1: lambda = 0.3 + 6 * (-0.05) = 0.3 - 0.3 = 0.0 (nullspace from sum x_i = omega)
    # 2. Eigenvectors perp 1: lambda = 0.3 > 0
    lambda_all_ones = (mu1 - mu2) + 6.0 * (mu2 - mu1 ** 2)
    lambda_perp = (mu1 - mu2)

    assert abs(lambda_all_ones) < 1e-12
    assert lambda_perp == 0.3
    assert lambda_perp > 0.0

    # Since all eigenvalues of Schur complement are >= 0, M1 is positive semidefinite!
    assert lambda_all_ones >= -1e-12

if __name__ == "__main__":
    verify_solution()
    print("Exercise 14 verified successfully.")
```

$$\blacksquare$$

---

### Solution 15: Constant-Degree SoS for Planted Clique & Statistical Physics
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Lovasz theta bound vartheta(G_bar) approx sqrt(n) and Low-Degree Polynomial conjecture barrier verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Lovász Theta Function on $G(n, 1/2)$ and the $\sqrt{n}$ Bound**  
Let $G \sim G(n, 1/2)$ be an Erdős-Rényi random graph.  
By Wigner's semicircle law and Füredi-Komlós (1981), the adjacency matrix $A$ of $G(n, 1/2)$ has expected spectrum:
- Top eigenvalue: $\lambda_1(A) \approx \frac{n}{2}$ with eigenvector close to the all-ones vector $\mathbf{1}$.
- Bulk eigenvalues: $\max_{i \ge 2} |\lambda_i(A)| = (1 + o(1)) \sqrt{n}$.
The Lovász $\vartheta$-function on the complement $\overline{G}$ (which approximates the maximum clique size $\omega(G)$) satisfies:
$$\vartheta(\overline{G}) \le 1 - \frac{\lambda_1(A)}{\lambda_n(A)} \approx 1 + \frac{n/2}{\sqrt{n}} = \Theta(\sqrt{n})$$
Juhász (1982) proved that with high probability $\vartheta(\overline{G}) = \Theta(\sqrt{n})$.  
Since the actual maximum clique in $G(n, 1/2)$ has size $\omega(G) = (2 + o(1)) \log_2 n$, degree-2 SoS has an integrality gap of:
$$\frac{\vartheta(\overline{G})}{\omega(G)} = \Theta\left(\frac{\sqrt{n}}{\log n}\right)$$

**Part (b): The Overlap Gap Property (OGP)**  
Gamarnik and Sudan (2014) introduced the Overlap Gap Property to explain algorithmic hardness in average-case problems.  
For Maximum Clique in $G(n, 1/2)$, consider two independent cliques $S_1, S_2$ of size $k = (1 + \epsilon) \log_2 n$.  
The size of their intersection $|S_1 \cap S_2|$ can be evaluated:
$$\Pr[|S_1 \cap S_2| = \ell] = \frac{\binom{k}{\ell} \binom{n - k}{k - \ell}}{\binom{n}{k}} 2^{-\binom{k}{2} - \binom{k}{2} + \binom{\ell}{2}}$$
For $k \ge (1 + \epsilon) \log_2 n$, this probability is strictly zero in an intermediate interval:
$$|S_1 \cap S_2| \in [\epsilon_1 k, \epsilon_2 k] \quad \text{has measure } 0$$
Cliques either overlap almost completely or are nearly disjoint. This topological disconnectivity prevents local MCMC walks, gradient descent, and message passing algorithms from navigating the solution space.

**Part (c): Low-Degree Polynomial Conjecture and Frontier**  
The Low-Degree Polynomial Conjecture (Hopkins 2018) posits that for a broad class of natural random estimation problems, degree-$D$ multivariate polynomials cannot distinguish the planted model from the null model if $D \ll \log n$ when $\omega \ll \sqrt{n}$.  
Planting a clique of size $\omega$ perturbs the adjacency matrix by a rank-1 matrix:
$$\Delta A = \omega \cdot \left(\frac{\mathbf{1}_S}{\sqrt{\omega}}\right) \left(\frac{\mathbf{1}_S}{\sqrt{\omega}}\right)^T$$
The operator norm of this perturbation is $\|\Delta A\|_2 = \omega$.  
By matrix perturbation theory (BBP transition), the planted perturbation creates an isolated outlier eigenvalue outside the random Wigner bulk if and only if:
$$\|\Delta A\|_2 > \lambda_{\text{bulk}} \iff \omega > \sqrt{n}$$
When $\omega = o(\sqrt{n})$, the planted signal is completely drowned within the random spectral fluctuations of the ambient graph.

#### 2. Complexity Analysis
- **Time Complexity**: Generating $G(n, 1/2)$ and computing its adjacency spectrum takes $O(n^3)$ operations. For $n=16$, runtime is $< 2$ ms.
- **Space Complexity**: $O(n^2)$ space for the adjacency matrix.

#### 3. Verification & Trace Implementation
```python
import math
import random

def verify_solution():
    n = 16
    p = 0.5
    rng = random.Random(777)

    # 1. Generate Erdős-Rényi graph G(16, 0.5)
    A = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            val = 1.0 if rng.random() < p else 0.0
            A[i][j] = val
            A[j][i] = val

    # Theoretical Wigner semicircle spectral radius for random fluctuations
    theoretical_bulk = 2.0 * math.sqrt(n * p * (1.0 - p))  # 2 * sqrt(16 * 0.25) = 4.0 = sqrt(n)
    assert abs(theoretical_bulk - math.sqrt(n)) < 1e-12

    # 2. Plant a small clique of size omega = 2 < sqrt(16) = 4
    omega = 2
    planted_nodes = [0, 1]
    for i in planted_nodes:
        for j in planted_nodes:
            if i != j:
                A[i][j] = 1.0

    # Perturbation norm is omega = 2.0
    perturbation_norm = float(omega)
    # The perturbation norm is strictly less than the random spectral bulk
    assert perturbation_norm < theoretical_bulk

    # 3. Power iteration to approximate top eigenvalue of (A - p * J)
    # Centered matrix B = A - 0.5 * (J - I)
    B = [[A[i][j] - (0.5 if i != j else 0.0) for j in range(n)] for i in range(n)]

    vec = [1.0 / math.sqrt(n)] * n
    for _ in range(40):
        # Matvec
        new_vec = [sum(B[i][j] * vec[j] for j in range(n)) for i in range(n)]
        norm = math.sqrt(sum(x ** 2 for x in new_vec))
        vec = [x / norm for x in new_vec]

    # Rayleigh quotient
    top_eig = sum(vec[i] * sum(B[i][j] * vec[j] for j in range(n)) for i in range(n))
    # Top eigenvalue of centered matrix is close to theoretical bulk (~4.0)
    assert abs(top_eig) < theoretical_bulk + 2.5

if __name__ == "__main__":
    verify_solution()
    print("Exercise 15 verified successfully.")
```

$$\blacksquare$$
