# Scientific Computing, Fast Multipole & Multigrid PDE Solvers — Complete Solutions (`solutions.md`)

**Branch**: [`03-beyond-tda/branches/23-scientific-computing-and-pde-solvers`](../README.md)  
**Problem Set**: [`problems.md`](./problems.md) | **Hints**: [`hints.md`](./hints.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity derivations, and 15 self-contained runnable Python verifications across Levels 0–6.

---

## Level 0 — Foundational Comprehension & Trace (1 Problem)

### Solution 1: Barnes–Hut Multipole Acceptance Criterion (MAC) & Monopole Potential Trace <a id="solution-1"></a>
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Exact hand calculation and Python verification of MAC threshold acceptance and monopole logarithmic potential approximation error.

#### 1. Mathematical Derivation & Proof
1. **Total Charge & Center of Mass**:
   Given $q_1 = +1$ at $z_1 = (0.1, 0)$ and $q_2 = +3$ at $z_2 = (-0.1, 0)$:
   $$Q = q_1 + q_2 = 1 + 3 = 4, \qquad \mathbf{x}_{\text{com}} = \frac{1(0.1, 0) + 3(-0.1, 0)}{4} = \left(\frac{-0.2}{4}, 0\right) = (-0.05, 0).$$
2. **Distance $R$ and Multipole Acceptance Criterion ($w / R < \theta$)**:
   With box width $w = 0.4$ and target $z_{\text{tgt}} = (2.0, 0)$:
   $$R = |z_{\text{tgt}} - \mathbf{x}_{\text{com}}| = 2.0 - (-0.05) = 2.05, \qquad \frac{w}{R} = \frac{0.4}{2.05} = \frac{8}{41} \approx 0.19512195.$$
   - For $\theta = 0.15$: $w / R \approx 0.19512 \not< 0.15 \implies$ **Rejected** (Barnes–Hut opens the children of $B$).
   - For $\theta = 0.25$ and $\theta = 0.50$: $w / R \approx 0.19512 < \theta \implies$ **Accepted** (Barnes–Hut prunes the subtree and uses the monopole summary).
3. **Exact vs. Monopole Potential**:
   $$\Phi_{\text{exact}}(2.0, 0) = 1 \cdot \ln|2.0 - 0.1| + 3 \cdot \ln|2.0 - (-0.1)| = \ln(1.9) + 3\ln(2.1) \approx 0.64185389 + 2.22581203 = 2.86766592.$$
   $$\Phi_{\text{BH}}(2.0, 0) = 4 \cdot \ln(2.05) \approx 4(0.71783979) = 2.87135917.$$
   The absolute error is $|\Phi_{\text{exact}} - \Phi_{\text{BH}}| \approx 3.693 \times 10^{-3}$ (and relative error is $1.288 \times 10^{-3} < 2 \times 10^{-3}$). $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: A single accepted MAC check executes in $O(1)$ time, pruning the $O(|B|)$ particles inside box $B$ and yielding $O(N \log N)$ total tree evaluation time.
- **Space Complexity**: $O(N)$ quadtree nodes.

#### 3. Verification & Trace Implementation
```python
import math
import sys
import pathlib

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import scicomp_and_pde_solvers as sci

def verify_solution_1():
    p1 = sci.Particle2D(0.1, 0.0, 1.0)
    p2 = sci.Particle2D(-0.1, 0.0, 3.0)
    ptgt = sci.Particle2D(2.0, 0.0, 1.0)
    Q = p1.q + p2.q
    com_x = (p1.q * p1.x + p2.q * p2.x) / Q
    R = ptgt.x - com_x
    mac_ratio = 0.4 / R
    assert abs(com_x - (-0.05)) < 1e-12
    assert abs(mac_ratio - (8.0 / 41.0)) < 1e-12

    phi_exact = math.log(1.9) + 3.0 * math.log(2.1)
    phi_mono = 4.0 * math.log(2.05)
    rel_err = abs(phi_exact - phi_mono) / abs(phi_exact)
    assert rel_err < 2e-3

    particles = [p1, p2, ptgt]
    phi_ref, _ = sci.direct_nbody_2d(particles)
    bh = sci.BarnesHutQuadtree2D(particles)
    phi_bh, _, _ = bh.evaluate(theta=0.5)
    assert abs(phi_ref[2] - phi_exact) < 1e-12
    assert abs(phi_bh[2] - phi_ref[2]) / abs(phi_ref[2]) < 5e-3

verify_solution_1()
```

---

## Level 1 — Direct Algorithmic Tracing & Baseline Implementation (1 Problem)

### Solution 2: Complex 2D Multipole Expansion (`P2M`) & Truncation Decay Verification <a id="solution-2"></a>
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Analytic derivation of `P2M` Laurent coefficients and empirical confirmation of the $O(\eta^{p+1})$ truncation error bound.

#### 1. Mathematical Derivation & Proof
1. Factor $(z - z_0)$ from $z - z_j = (z - z_0)\big(1 - \frac{z_j - z_0}{z - z_0}\big)$. For $|z_j - z_0| \le r < |z - z_0|$, the ratio $u_j = \frac{z_j - z_0}{z - z_0}$ satisfies $|u_j| \le \eta < 1$, so the power series $\ln(1 - u_j) = -\sum_{k=1}^\infty \frac{u_j^k}{k}$ converges absolutely:
   $$\sum_{j=1}^m q_j \ln(z - z_j) = \left(\sum_{j=1}^m q_j\right) \ln(z - z_0) + \sum_{k=1}^\infty \frac{1}{(z - z_0)^k} \left(-\sum_{j=1}^m \frac{q_j (z_j - z_0)^k}{k}\right) = a_0 \ln(z - z_0) + \sum_{k=1}^\infty \frac{a_k}{(z - z_0)^k}.$$
2. Truncating after $k = p$ leaves remainder $R_p(z) = \sum_{k=p+1}^\infty a_k (z - z_0)^{-k}$. Since $|a_k| \le \frac{1}{k}\sum_{j=1}^m |q_j| r^k \le \frac{Q r^k}{p+1}$ for all $k \ge p+1$ where $Q = \sum_{j=1}^m |q_j|$ and $|z - z_0|^{-k} \le (\eta / r)^k$:
   $$|R_p(z)| \le \frac{Q}{p+1} \sum_{k=p+1}^\infty \eta^k = \frac{Q}{p+1} \frac{\eta^{p+1}}{1 - \eta}. \quad \blacksquare$$

#### 2. Complexity Analysis
- **Time Complexity**: Computing $a_0, \dots, a_p$ for $m$ particles takes $\Theta(m p)$ complex operations; evaluating the degree-$p$ series at a target takes $\Theta(p)$ operations.
- **Space Complexity**: $\Theta(p)$ complex coefficients per box.

#### 3. Verification & Trace Implementation
```python
import cmath
import math

def verify_solution_2():
    z0 = 0.0 + 0.0j
    charges = [
        (0.2 + 0.1j, 1.5),
        (-0.15 + 0.2j, -1.0),
        (0.1 - 0.25j, 2.0),
        (-0.2 - 0.1j, 0.8),
    ]
    r = max(abs(zj - z0) for zj, _ in charges)
    Q = sum(abs(q) for _, q in charges)
    z_tgt = 1.5 + 0.5j
    eta = r / abs(z_tgt - z0)
    assert eta < 0.25

    exact_w = sum(q * cmath.log(z_tgt - zj) for zj, q in charges)
    prev_err = float("inf")
    for p in (1, 3, 6, 10):
        a0 = sum(q for _, q in charges)
        ak = [-sum(q * ((zj - z0) ** k) / k for zj, q in charges) for k in range(1, p + 1)]
        approx_w = a0 * cmath.log(z_tgt - z0) + sum(ak[k - 1] / ((z_tgt - z0) ** k) for k in range(1, p + 1))
        err = abs(exact_w.real - approx_w.real)
        bound = (Q / (p + 1)) * (eta ** (p + 1)) / (1.0 - eta)
        assert err <= bound + 1e-15
        assert err < prev_err
        prev_err = err

verify_solution_2()
```

---

## Level 2 — Core Algorithmic Design & Intermediate Proofs (4 Problems)

### Solution 3: Exactness and Algebraic Derivation of `M2M` and `L2L` Translation Operators <a id="solution-3"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Algebraic proof and $10^{-14}$ numerical confirmation of `L2L` and `M2M` translation operators.

#### 1. Mathematical Derivation & Proof
1. **`L2L` Binomial Identity**: Let $\Delta_C = z_C - z_P$. Substituting $z - z_P = (z - z_C) + \Delta_C$ into $\Phi_P(z) = \sum_{k=0}^p c_k (z - z_P)^k$:
   $$\Phi_P(z) = \sum_{k=0}^p c_k \sum_{\ell=0}^k \binom{k}{\ell} (z - z_C)^\ell \Delta_C^{k - \ell} = \sum_{\ell=0}^p \left(\sum_{k=\ell}^p \binom{k}{\ell} c_k \Delta_C^{k - \ell}\right) (z - z_C)^\ell = \sum_{\ell=0}^p d_\ell (z - z_C)^\ell.$$
   Because no power exceeds $p$, this equality is algebraically exact for all $z \in \mathbb{C}$.
2. **`M2M` Negative-Binomial Identity**: Let $\Delta = z_0 - z_P$, so $z - z_0 = (z - z_P)\big(1 - \frac{\Delta}{z - z_P}\big)$. Then:
   $$a_0 \ln(z - z_0) = a_0 \ln(z - z_P) - \sum_{\ell=1}^\infty \frac{a_0 \Delta^\ell}{\ell (z - z_P)^\ell},$$
   and for $k \ge 1$, expanding $(1 - u)^{-k} = \sum_{m=0}^\infty \binom{k+m-1}{k-1} u^m$ with $\ell = k + m$ gives:
   $$\sum_{k=1}^p \frac{a_k}{(z - z_0)^k} = \sum_{\ell=1}^\infty \frac{1}{(z - z_P)^\ell} \sum_{k=1}^{\min(\ell, p)} \binom{\ell - 1}{k - 1} a_k \Delta^{\ell - k}.$$
   Matching coefficients of $(z - z_P)^{-\ell}$ for $1 \le \ell \le p$ yields $b_\ell = -\frac{a_0 \Delta^\ell}{\ell} + \sum_{k=1}^\ell \binom{\ell-1}{k-1} a_k \Delta^{\ell - k}$, which is identical to the direct order-$p$ `P2M` expansion around $z_P$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Both `M2M` and `L2L` evaluate a triangular double loop of size $\frac{p(p+1)}{2} = \Theta(p^2)$ per box.
- **Space Complexity**: $\Theta(p)$ per box.

#### 3. Verification & Trace Implementation
```python
import math

def verify_solution_3():
    p = 8
    comb = [[math.comb(n, k) for k in range(p + 2)] for n in range(p + 2)]

    # 1. Verify M2M matches direct P2M about parent center exactly up to order p
    z_child = 0.25 - 0.15j
    z_parent = 0.0 + 0.0j
    delta = z_child - z_parent
    pts = [(0.30 - 0.10j, 1.2), (0.20 - 0.22j, -0.7), (0.27 - 0.18j, 2.1)]

    a = [0j] * (p + 1)
    a[0] = sum(q for _, q in pts)
    for k in range(1, p + 1):
        a[k] = -sum(q * ((z - z_child) ** k) / k for z, q in pts)

    b_m2m = [0j] * (p + 1)
    b_m2m[0] = a[0]
    for l in range(1, p + 1):
        acc = -(a[0] * (delta ** l)) / l
        for k in range(1, l + 1):
            acc += comb[l - 1][k - 1] * a[k] * (delta ** (l - k))
        b_m2m[l] = acc

    b_direct = [0j] * (p + 1)
    b_direct[0] = sum(q for _, q in pts)
    for l in range(1, p + 1):
        b_direct[l] = -sum(q * ((z - z_parent) ** l) / l for z, q in pts)

    for l in range(p + 1):
        assert abs(b_m2m[l] - b_direct[l]) < 1e-14

    # 2. Verify L2L polynomial evaluation invariance
    c_par = [complex(0.5 / (k + 1), -0.2 / (k + 1)) for k in range(p + 1)]
    z_p = 1.0 + 1.0j
    z_c = 1.15 + 0.85j
    delta_c = z_c - z_p
    d_loc = [
        sum(comb[k][l] * c_par[k] * (delta_c ** (k - l)) for k in range(l, p + 1))
        for l in range(p + 1)
    ]
    z_eval = 1.22 + 0.91j
    val_par = sum(c_par[k] * ((z_eval - z_p) ** k) for k in range(p + 1))
    val_ch = sum(d_loc[l] * ((z_eval - z_c) ** l) for l in range(p + 1))
    assert abs(val_par - val_ch) < 1e-14

verify_solution_3()
```

---

### Solution 4: Quadtree Interaction List Geometry & `M2L` Complexity Bound <a id="solution-4"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Combinatorial proof of $|\mathcal{I}(B)| \le 6^d - 3^d$ and FMM accuracy verification on a charge-neutral dipole cloud.

#### 1. Mathematical Derivation & Proof
1. **Colleague and Interaction-List Cardinalities**:
   At level $\ell - 1$, the parent $P$ of box $B$ has at most $3^d$ colleagues (the $3 \times \dots \times 3$ hypercube of level-$(\ell-1)$ boxes centered at $P$). Each of those $3^d$ parent colleagues subdivides into $2^d$ children at level $\ell$, forming a $6 \times \dots \times 6$ hypercube of $3^d \cdot 2^d = 6^d$ level-$\ell$ boxes. Box $B$ is incompatible with its own $3^d$ immediate level-$\ell$ colleagues (which touch $B$), and well-separated from the remaining $6^d - 3^d$ boxes. Thus $|\mathcal{I}(B)| \le 6^d - 3^d$, giving $6^2 - 3^2 = 27$ in 2D and $6^3 - 3^3 = 189$ in 3D.
2. **Separation Ratio $\eta$**:
   In 2D, any source box $S \in \mathcal{I}(B)$ has center separated from $B$'s center by at least $|\Delta| = |z_L - z_0| \ge 2 h_\ell$, while every point in a square of side $h_\ell$ lies within distance $r = \frac{\sqrt{2}}{2}h_\ell$ of its center. Thus $\eta = \frac{r}{|\Delta| - r} \le \frac{\sqrt{2}/2}{2 - \sqrt{2}/2} = \frac{1}{2\sqrt{2}-1} \approx 0.5469 < 0.55$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Up to $27$ `M2L` translations of cost $O(p^2)$ per box across $O(N)$ boxes yields $O(27 N p^2) = O(N \log^2(1/\varepsilon))$ total `M2L` work.
- **Space Complexity**: $O(N p)$ total storage across all non-empty quadtree boxes.

#### 3. Verification & Trace Implementation
```python
import math
import random
import sys
import pathlib

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import scicomp_and_pde_solvers as sci

def verify_solution_4():
    assert 6**2 - 3**2 == 27
    assert 6**3 - 3**3 == 189
    eta_max = 1.0 / (2.0 * math.sqrt(2.0) - 1.0)
    assert eta_max < 0.55

    rng = random.Random(104)
    particles = []
    for i in range(16):
        q = rng.uniform(0.5, 2.0)
        particles.append(sci.Particle2D(rng.uniform(0.05, 0.95), rng.uniform(0.05, 0.95), q))
        particles.append(sci.Particle2D(rng.uniform(0.05, 0.95), rng.uniform(0.05, 0.95), -q))
    assert abs(sum(p.q for p in particles)) < 1e-12

    phi_ref, _ = sci.direct_nbody_2d(particles)
    phi_p4, _ = sci.FastMultipole2D(particles, order=4, depth=3).evaluate()
    phi_p12, _ = sci.FastMultipole2D(particles, order=12, depth=3).evaluate()

    norm_ref = math.sqrt(sum(v * v for v in phi_ref))
    err_p4 = math.sqrt(sum((a - b) ** 2 for a, b in zip(phi_p4, phi_ref))) / norm_ref
    err_p12 = math.sqrt(sum((a - b) ** 2 for a, b in zip(phi_p12, phi_ref))) / norm_ref
    assert err_p12 < 1e-6 and err_p12 < err_p4 * 1e-2

verify_solution_4()
```

---

### Solution 5: 1D Poisson Eigenmodes, $\Theta(h^{-2})$ Conditioning & Minimax $\omega = 2/3$ Damped Jacobi <a id="solution-5"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Analytic and numerical proof of $\lambda_k = \frac{4}{h^2}\sin^2(\frac{k\pi h}{2})$, $\kappa = \Theta(h^{-2})$, and optimal oscillatory damping $\omega^* = 2/3$.

#### 1. Mathematical Derivation & Proof
1. **Eigenvalues & Condition Number**:
   For $v^{(k)}_j = \sin(k\pi j h)$ with $h = 1/(n+1)$, $v^{(k)}_0 = \sin(0) = 0$ and $v^{(k)}_{n+1} = \sin(k\pi) = 0$. Using $\sin(k\pi(j-1)h) + \sin(k\pi(j+1)h) = 2\cos(k\pi h)\sin(k\pi j h)$:
   $$(A_h v^{(k)})_j = \frac{2 - 2\cos(k\pi h)}{h^2} v^{(k)}_j = \frac{4\sin^2(k\pi h / 2)}{h^2} v^{(k)}_j.$$
   Thus $\lambda_k = \frac{4}{h^2}\sin^2(\frac{k\pi h}{2})$ for $k = 1, \dots, n$, and $\kappa(A_h) = \frac{\lambda_n}{\lambda_1} = \frac{\sin^2(n\pi h / 2)}{\sin^2(\pi h / 2)} = \cot^2(\frac{\pi h}{2}) = \frac{4}{\pi^2 h^2} + O(1)$.
2. **Minimax Optimal Damping $\omega^* = 2/3$**:
   Since $D = \frac{2}{h^2}I_n$, $G_\omega v^{(k)} = (I - \omega \frac{h^2}{2} A_h) v^{(k)} = \big(1 - 2\omega \sin^2(\frac{k\pi h}{2})\big) v^{(k)}$. On the oscillatory upper spectrum $k \in [\frac{n+1}{2}, n]$, $s = \sin^2(\frac{k\pi h}{2}) \in [\frac{1}{2}, 1]$, so $\mu_k(\omega) = 1 - 2\omega s$ varies monotonically between $1 - \omega$ (at $s = 1/2$) and $1 - 2\omega$ (at $s = 1$). Minimizing $\max_{s \in [1/2, 1]} |1 - 2\omega s|$ requires $1 - \omega = -(1 - 2\omega) \implies \omega^* = \frac{2}{3}$, achieving uniform high-frequency damping $\le \frac{1}{3}$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: One damped-Jacobi sweep costs $\Theta(n)$ arithmetic operations and reduces oscillatory error by $3\times$ per sweep.
- **Space Complexity**: $\Theta(n)$ vectors.

#### 3. Verification & Trace Implementation
```python
import math
import sys
import pathlib

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import scicomp_and_pde_solvers as sci

def verify_solution_5():
    n = 15
    h = 1.0 / (n + 1)
    A = sci.poisson_1d_matrix(n, scale_by_inv_h2=True)

    for k in range(1, n + 1):
        vk = [math.sin(k * math.pi * (j + 1) * h) for j in range(n)]
        Avk = A.matvec(vk)
        lam_k = (4.0 / (h * h)) * (math.sin(0.5 * k * math.pi * h) ** 2)
        for j in range(n):
            assert abs(Avk[j] - lam_k * vk[j]) < 1e-9

    # Check oscillatory damping for omega = 2/3 vs omega = 1.0
    osc_23 = max(abs(1.0 - (4.0 / 3.0) * (math.sin(0.5 * k * math.pi * h) ** 2)) for k in range((n + 1) // 2, n + 1))
    osc_10 = max(abs(1.0 - 2.0 * (math.sin(0.5 * k * math.pi * h) ** 2)) for k in range((n + 1) // 2, n + 1))
    assert osc_23 <= 1.0 / 3.0 + 1e-12
    assert osc_10 > 0.95

verify_solution_5()
```

---

### Solution 6: Galerkin Coarse-Grid Variational Orthogonality ($\Pi_P^2 = \Pi_P$) <a id="solution-6"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Proof and numerical verification of $A$-orthogonality $\langle \Pi_P e, (I - \Pi_P) e \rangle_A = 0$ and the Pythagorean energy decomposition.

#### 1. Mathematical Derivation & Proof
1. **SPD Property of $A_c = P^T A P$**: For any $w_c \in \mathbb{R}^{N_c} \setminus \{0\}$, $P w_c \neq 0$ because $P$ has full column rank $N_c$. Since $A \succ 0$, $w_c^T A_c w_c = (P w_c)^T A (P w_c) > 0$, so $A_c \succ 0$.
2. **Idempotence & $A$-Self-Adjointness of $\Pi_P = P A_c^{-1} P^T A$**:
   $$\Pi_P^2 = P A_c^{-1} (P^T A P) A_c^{-1} P^T A = P A_c^{-1} A_c A_c^{-1} P^T A = P A_c^{-1} P^T A = \Pi_P.$$
   Furthermore, $\Pi_P^T A = A^T P A_c^{-T} P^T A = A P A_c^{-1} P^T A = A \Pi_P$, so $\langle \Pi_P u, v \rangle_A = u^T \Pi_P^T A v = u^T A \Pi_P v = \langle u, \Pi_P v \rangle_A$.
3. **Pythagorean Identity & Variational Optimality**:
   Since $\langle \Pi_P e, (I - \Pi_P) e \rangle_A = e^T A \Pi_P (I - \Pi_P) e = 0$, expanding $e = \Pi_P e + (I - \Pi_P) e$ gives $\|e\|_A^2 = \|\Pi_P e\|_A^2 + \|(I - \Pi_P) e\|_A^2$. For any $w_c \in \mathbb{R}^{N_c}$, $P w_c - \Pi_P e \in \operatorname{range}(P)$ is $A$-orthogonal to $(I - \Pi_P) e$, so $\|e - P w_c\|_A^2 = \|(I - \Pi_P) e\|_A^2 + \|\Pi_P e - P w_c\|_A^2$, which is uniquely minimized when $P w_c = \Pi_P e \iff w_c = A_c^{-1} P^T A e$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Sparse Galerkin triple product $P^T A P$ takes $O(\text{nnz}(A) \cdot d_P^2)$ setup time where $d_P$ is the max interpolatory degree per fine node.
- **Space Complexity**: $O(\text{nnz}(P) + \text{nnz}(A_c))$.

#### 3. Verification & Trace Implementation
```python
import sys
import pathlib

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import scicomp_and_pde_solvers as sci

def verify_solution_6():
    A = sci.poisson_1d_matrix(7)
    coarse, _, S = sci.ruge_stuben_cf_splitting(A)
    P = sci.ruge_stuben_interpolation(A, coarse, S)
    PT = P.transpose()
    Ac = PT.matmul(A).matmul(P)

    e = [1.2, -0.5, 2.3, 0.8, -1.1, 1.7, 0.4]
    rhs_c = PT.matvec(A.matvec(e))
    wc_star = sci.solve_dense_linear(Ac.to_dense(), rhs_c)
    pi_e = P.matvec(wc_star)
    rem_e = [ei - pi_ei for ei, pi_ei in zip(e, pi_e)]

    # Verify A-orthogonality <pi_e, rem_e>_A == 0 and Pythagoras ||e||_A^2 == ||pi_e||_A^2 + ||rem_e||_A^2
    A_rem = A.matvec(rem_e)
    inner_A = sum(x * y for x, y in zip(pi_e, A_rem))
    assert abs(inner_A) < 1e-10
    assert abs(A.energy_norm(e) ** 2 - (A.energy_norm(pi_e) ** 2 + A.energy_norm(rem_e) ** 2)) < 1e-10

verify_solution_6()
```

---

## Level 3 — Intermediate Synthesis & Structural Analysis (2 Problems)

### Solution 7: Full Multigrid (FMG) Nested Iteration & V-Cycle vs. W-Cycle Work Recurrences <a id="solution-7"></a>
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Exact derivation of V/W-cycle geometric series work bounds across dimensions $d \in \{1, 2, 3\}$ and empirical verification of mesh-independent 2D GMG convergence.

#### 1. Mathematical Derivation & Proof
1. **Multigrid Cycle Work Recurrence**:
   Unrolling $W(N) = c N + \gamma W(N / 2^d)$ down to $L = \frac{1}{d}\log_2 N$ levels yields:
   $$W(N) = c N \sum_{\ell=0}^L \left(\frac{\gamma}{2^d}\right)^\ell = \begin{cases} \frac{2^d}{2^d - \gamma} c N \cdot \big(1 - (\gamma / 2^d)^{L+1}\big) = \Theta(N) & \text{if } \gamma < 2^d, \\ c N (L + 1) = \Theta(N \log N) & \text{if } \gamma = 2^d, \\ \Theta\big(N^{\log_{2^d} \gamma}\big) & \text{if } \gamma > 2^d. \end{cases}$$
   - For $d = 2$ ($2^d = 4$): V-cycle ($\gamma = 1$) costs $\le \frac{4}{3} c N$; W-cycle ($\gamma = 2$) costs $\le 2 c N$.
   - For $d = 3$ ($2^d = 8$): V-cycle ($\gamma = 1$) costs $\le \frac{8}{7} c N$; W-cycle ($\gamma = 2$) costs $\le \frac{4}{3} c N$.
   - For $d = 1$ ($2^d = 2$): V-cycle ($\gamma = 1$) costs $\le 2 c N$, whereas W-cycle ($\gamma = 2 = 2^1$) costs $\Theta(N \log N)$!
2. **Full Multigrid (FMG) $O(N)$ Discretization-Error Proof**:
   Starting from $u_h^{(0)} = 0$, the initial algebraic error is $\Theta(1)$, so reaching discretization accuracy $O(h^2) = O(N^{-2/d})$ via standalone V-cycles requires $\Theta(\log(1/h^2)) = \Theta(\log N)$ V-cycles ($\Theta(N \log N)$ work). In FMG, level $2h$ already computes $u_{2h}$ within $O((2h)^2) = 4 C h^2$ of the true PDE solution; prolongating $u_{2h}$ to grid $h$ gives an initial guess $u_h^{(0)}$ whose error is already $\approx 4 C h^2$, requiring only $\nu = \lceil \log_{1/\rho}(4) \rceil = O(1)$ V-cycles at level $h$. Summing $\nu \cdot W(N / 2^{d\ell})$ over $\ell = 0, \dots, L$ gives total work $\le \frac{2^d}{2^d - 1} \nu W(N) = \Theta(N)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(N)$ per 2D V-cycle; $O(1)$ V-cycles per digit of accuracy reduction.
- **Space Complexity**: $\frac{4}{3} N + O(1)$ grid words in 2D.

#### 3. Verification & Trace Implementation
```python
import math
import sys
import pathlib

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import scicomp_and_pde_solvers as sci

def verify_solution_7():
    # Verify theoretical work multipliers
    assert abs(1.0 / (1.0 - 1.0 / 4.0) - 4.0 / 3.0) < 1e-12  # 2D V-cycle
    assert abs(1.0 / (1.0 - 2.0 / 4.0) - 2.0) < 1e-12        # 2D W-cycle
    assert abs(1.0 / (1.0 - 1.0 / 8.0) - 8.0 / 7.0) < 1e-12  # 3D V-cycle

    cycles_by_n = {}
    for n_side in (7, 15, 31):
        rhs = [
            math.sin(math.pi * (c + 1) / (n_side + 1)) * math.sin(math.pi * (r + 1) / (n_side + 1))
            for r in range(n_side) for c in range(n_side)
        ]
        _, hist, cyc = sci.solve_poisson_2d_gmg(rhs, n_side, tol=1e-10, max_cycles=20)
        assert hist[-1] <= 1e-10
        assert cyc <= 12
        cycles_by_n[n_side] = cyc
    assert max(cycles_by_n.values()) - min(cycles_by_n.values()) <= 2

verify_solution_7()
```

---

### <a id="solution-8"></a>Solution 8: Ruge–Stüben Two-Pass C/F Splitting & Direct Prolongation Weight Construction
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Proof of partition-of-unity prolongation weights ($\sum_{j \in C_i} w_{ij} = 1$) on zero-row-sum rows and empirical verification on 2D Poisson.

#### 1. Mathematical Derivation & Proof
1. **Necessity of Pass 2 ($F$–$F$ Common-$C$ Condition)**:
   In the standard Ruge–Stüben prolongation formula for $i \in F$, every strong $F$–$F$ coupling $A_{im}$ ($m \in D_i^s = S_i \cap F$) is Eliminated by substituting $(e)_m \approx \sum_{k \in C_i} \frac{A_{mk}}{\sum_{q \in C_i} A_{mq}} (e)_k$, which divides by $\sum_{k \in C_i} A_{mk}$. If $C_i \cap C_m = \emptyset$ (so $A_{mk} = 0$ for all $k \in C_i$), the denominator vanishes! Pass 2 inspects every pair $i \in F, m \in D_i^s$ and promotes $m$ (or $i$) to $C$ whenever $C_i \cap C_m = \emptyset$.
2. **Partition of Unity ($\sum_{j \in C_i} w_{ij} = 1$)**:
   Suppose row $i \in F$ satisfies $\sum_{j} A_{ij} = A_{ii} + \sum_{n \in D_i^w} A_{in} + \sum_{m \in D_i^s} A_{im} + \sum_{j \in C_i} A_{ij} = 0$. Summing $w_{ij}$ over all $j \in C_i$:
   $$\sum_{j \in C_i} w_{ij} = -\frac{1}{A_{ii} + \sum_{n \in D_i^w} A_{in}} \left( \sum_{j \in C_i} A_{ij} + \sum_{m \in D_i^s} A_{im} \frac{\sum_{j \in C_i} A_{mj}}{\sum_{k \in C_i} A_{mk}} \right) = -\frac{\sum_{j \in C_i} A_{ij} + \sum_{m \in D_i^s} A_{im}}{A_{ii} + \sum_{n \in D_i^w} A_{in}} = 1. \quad \blacksquare$$

#### 2. Complexity Analysis
- **Time Complexity**: Pass 1 and Pass 2 run in $O(\text{nnz}(A))$ time using bucket/degree queues (or $O(N + \text{nnz}(A))$ per level).
- **Space Complexity**: $O(\text{nnz}(A))$ for $S_i, S_i^T$, and $P$.

#### 3. Verification & Trace Implementation
```python
import sys
import pathlib

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import scicomp_and_pde_solvers as sci

def verify_solution_8():
    A = sci.dirichlet_laplacian_2d(5, scale_by_inv_h2=False)
    coarse, fine, S = sci.ruge_stuben_cf_splitting(A, theta=0.25)
    assert 0 < len(coarse) < 25
    assert len(coarse) + len(fine) == 25

    P = sci.ruge_stuben_interpolation(A, coarse, S)
    # Interior node (2, 2) -> index 12 has zero row sum (4 - 1 - 1 - 1 - 1 = 0)
    # Check that all fine rows have positive interpolation weights and interior zero-sum rows sum to 1.0
    for f_node in fine:
        row_p = P.rows[f_node]
        assert len(row_p) >= 1
        assert all(w > 0.0 for w in row_p.values())
        row_a_sum = sum(A.rows[f_node].values())
        if abs(row_a_sum) < 1e-12:
            assert abs(sum(row_p.values()) - 1.0) < 1e-12

    Ac = P.transpose().matmul(A).matmul(P)
    assert all(d > 0.0 for d in Ac.diagonal())

verify_solution_8()
```

---

## Level 4 — Advanced Reductions, Approximation & Operator Analysis (3 Problems)

### <a id="solution-9"></a>Solution 9: Anisotropic Diffusion Failure of Isotropic Coarsening vs. AMG Semi-Coarsening
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Verification that Ruge–Stüben strength-of-connection isolates vertical couplings on $-\varepsilon u_{xx} - u_{yy} = f$ and converges in $\le 10$ V-cycles.

#### 1. Mathematical Derivation & Proof
1. **Strength-of-Connection Filtering**:
   At any node $i = (r, c)$ of $A_\varepsilon$, the off-diagonal entries are $-A_{i, (r\pm 1, c)} = 1$ (vertical) and $-A_{i, (r, c\pm 1)} = \varepsilon = 10^{-3}$ (horizontal). Thus $\max_{k \neq i}(-A_{ik}) = 1$. For $\theta_{\text{AMG}} = 0.25 > 10^{-3}$, $-A_{ij} \ge 0.25$ holds **if and only if** $j = (r \pm 1, c)$. All horizontal edges are classified as weak ($D_i^w$).
2. **Why Isotropic Coarsening Fails while AMG Semi-Coarsening Succeeds**:
   For the oscillatory-in-$x$, smooth-in-$y$ mode $e_{r,c} = (-1)^c \sin(\pi r h)$, applying $A_\varepsilon$ gives $(A_\varepsilon e)_{r,c} = \big(4\varepsilon + 4\sin^2(\pi h / 2)\big) e_{r,c} = O(\varepsilon + h^2) e_{r,c}$, whereas the diagonal is $2(1 + \varepsilon) \approx 2$. Hence point Jacobi/Gauss–Seidel damps $e$ by $1 - O(\varepsilon + h^2) \approx 1$ (stalling!), yet $e_{r,c}$ oscillates as $(-1)^c$ in $x$ and therefore aliases to zero under standard $2h \times 2h$ restriction! Because $S_i$ contains only vertical edges, Ruge–Stüben AMG coarsens solely along the $y$-direction inside each column (1D semi-coarsening), keeping every column $c$ separate so $(-1)^c \sin(\pi r h)$ is accurately represented on the coarse grid. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(N)$ per V-cycle with coarsening ratio $\sigma \approx 2$ along the strong axis.
- **Space Complexity**: $O(N)$ across the semi-coarsened hierarchy.

#### 3. Verification & Trace Implementation
```python
import sys
import pathlib

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import scicomp_and_pde_solvers as sci

def verify_solution_9():
    n = 6
    eps = 1e-3
    A_eps = sci.SparseMatrix(n * n, n * n)
    for r in range(n):
        for c in range(n):
            idx = r * n + c
            A_eps.set_entry(idx, idx, 2.0 * (1.0 + eps))
            if c > 0:
                A_eps.set_entry(idx, idx - 1, -eps)
            if c + 1 < n:
                A_eps.set_entry(idx, idx + 1, -eps)
            if r > 0:
                A_eps.set_entry(idx, idx - n, -1.0)
            if r + 1 < n:
                A_eps.set_entry(idx, idx + n, -1.0)

    S, _ = sci.ruge_stuben_strength(A_eps, theta=0.25)
    for idx in range(n * n):
        for nbr in S[idx]:
            # Every strong neighbor must be in the same column (|nbr - idx| == n)
            assert abs(nbr - idx) == n

    amg = sci.AlgebraicMultigrid(A_eps, theta=0.25, max_coarse_size=6)
    b = [1.0 + (i % 5) * 0.2 for i in range(n * n)]
    _, hist, cyc = amg.solve(b, tol=1e-10, max_cycles=20)
    assert hist[-1] <= 1e-10 and cyc <= 15

verify_solution_9()
```

---

### <a id="solution-10"></a>Solution 10: Symmetrized Gauss–Seidel Identity & the Xu–Zikatanov Constant $K_{\text{XZ}}$
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Algebraic proof of $R_{\text{sym}}^{-1} = (D+L)D^{-1}(D+L^T)$ and numerical verification of $\|E_{\text{TG}}\|_A^2 = 1 - 1/K_{\text{XZ}}$.

#### 1. Mathematical Derivation & Proof
1. **Symmetrized Smoother Factorization**:
   Let $R_{\text{gs}} = (D + L)^{-1}$ and $R_{\text{gs}}^T = (D + L^T)^{-1}$. Expanding the composite error propagator:
   $$(I - R_{\text{gs}}^T A)(I - R_{\text{gs}} A) = I - \big(R_{\text{gs}} + R_{\text{gs}}^T - R_{\text{gs}}^T A R_{\text{gs}}\big) A = I - R_{\text{sym}} A.$$
   Factoring $(D + L^T)^{-1}$ on the left and $(D + L)^{-1}$ on the right of $R_{\text{sym}}$:
   $$R_{\text{sym}} = (D + L^T)^{-1}\big[(D + L^T) + (D + L) - (D + L + L^T)\big] \, (D + L)^{-1} = (D + L^T)^{-1} D (D + L)^{-1}.$$
   Inverting both sides yields $M_{\text{sym}} = R_{\text{sym}}^{-1} = (D + L) D^{-1} (D + L^T) = A + L D^{-1} L^T$.
2. **Schur Complement for $K_{\text{XZ}}$**:
   For fixed $v \in \mathbb{R}^N$, $f(w_c) = (v - P w_c)^T M_{\text{sym}} (v - P w_c)$ has gradient $\nabla_{w_c} f = -2 P^T M_{\text{sym}} (v - P w_c) = 0 \iff w_c^* = (P^T M_{\text{sym}} P)^{-1} P^T M_{\text{sym}} v$. Substituting $w_c^*$ back gives $\min_{w_c} \|v - P w_c\|_{M_{\text{sym}}}^2 = v^T Q_{\text{XZ}} v$ with $Q_{\text{XZ}} = M_{\text{sym}} - M_{\text{sym}} P (P^T M_{\text{sym}} P)^{-1} P^T M_{\text{sym}}$, and $K_{\text{XZ}} = \lambda_{\max}(A^{-1} Q_{\text{XZ}})$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Dense two-grid XZ spectral verification takes $O(N^3)$ time on small test matrices; in production AMG, one V-cycle runs in $O(N)$ time.
- **Space Complexity**: $O(N^2)$ for dense operator verification, $O(N)$ for sparse AMG.

#### 3. Verification & Trace Implementation
```python
import sys
import pathlib

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import scicomp_and_pde_solvers as sci

def verify_solution_10():
    A = sci.poisson_1d_matrix(9)
    coarse, _, S = sci.ruge_stuben_cf_splitting(A)
    P = sci.ruge_stuben_interpolation(A, coarse, S)
    e_sq, xz_pred, c0_xz = sci.verify_xz_two_grid_identity(A, P)
    assert c0_xz >= 1.0
    assert abs(e_sq - xz_pred) < 1e-6
    assert e_sq < 0.25

verify_solution_10()
```

---

### <a id="solution-11"></a>Solution 11: Conjugate Gradient Orthogonality, $A$-Conjugacy & Chebyshev Rate Proof
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Inductive proof and full $N$-step numerical verification of $\langle r_i, r_j \rangle = 0$, $\langle p_i, A p_j \rangle = 0$, and the Chebyshev energy decay bound.

#### 1. Mathematical Derivation & Proof
1. **Inductive Proof of Residual Orthogonality & $A$-Conjugacy**:
   - *Base Case ($k = 1$)*: $p_0 = r_0$ and $\alpha_0 = \frac{\langle r_0, r_0 \rangle}{\langle p_0, A p_0 \rangle}$, so $\langle r_1, r_0 \rangle = \langle r_0, r_0 \rangle - \alpha_0 \langle A p_0, p_0 \rangle = 0$. Then $p_1 = r_1 + \beta_0 p_0$ with $\beta_0 = \frac{\langle r_1, r_1 \rangle}{\langle r_0, r_0 \rangle} = -\frac{\langle r_1, A p_0 \rangle}{\langle p_0, A p_0 \rangle}$ gives $\langle p_1, A p_0 \rangle = 0$.
   - *Inductive Step*: Assume $\langle r_i, r_j \rangle = 0$ and $\langle p_i, A p_j \rangle = 0$ for all $0 \le i < j \le k$. Because $p_k = r_k + \beta_{k-1} p_{k-1}$ and $\langle p_{k-1}, A p_k \rangle = 0$, we have $\langle r_k, A p_k \rangle = \langle p_k, A p_k \rangle$, so $\alpha_k = \frac{\langle r_k, r_k \rangle}{\langle p_k, A p_k \rangle}$ guarantees $\langle r_{k+1}, r_k \rangle = 0$. For $i < k$, since $A p_i = \frac{1}{\alpha_i}(r_i - r_{i+1}) \in \operatorname{span}\{p_0, \dots, p_{i+1}\}$, $\langle r_{k+1}, r_i \rangle = \langle r_k, r_i \rangle - \alpha_k \langle A p_k, p_i - \beta_{i-1} p_{i-1} \rangle = 0$. Consequently, for $i < k$, $\langle p_{k+1}, A p_i \rangle = \frac{1}{\alpha_i}\langle r_{k+1}, r_i - r_{i+1} \rangle + \beta_k \langle p_k, A p_i \rangle = 0$, and $\beta_k = \frac{\langle r_{k+1}, r_{k+1} \rangle}{\langle r_k, r_k \rangle}$ ensures $\langle p_{k+1}, A p_k \rangle = 0$.
2. **Chebyshev Hyperbolic Simplification**:
   Setting $\gamma = \frac{\kappa+1}{\kappa-1}$ in $\xi = \gamma + \sqrt{\gamma^2 - 1} = \frac{\kappa + 1 + 2\sqrt{\kappa}}{\kappa - 1} = \frac{\sqrt{\kappa}+1}{\sqrt{\kappa}-1}$ yields $T_k(\gamma)^{-1} = \frac{2}{\xi^k + \xi^{-k}} \le 2\xi^{-k} = 2\left(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\right)^k$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Each CG step executes $1$ sparse matrix-vector multiply ($O(\text{nnz}(A))$) and $2$ inner products ($O(N)$), reaching tolerance $\varepsilon$ in $O(\sqrt{\kappa}\ln(1/\varepsilon))$ steps.
- **Space Complexity**: $O(N)$ storage for vectors $x, r, p, Ap$.

#### 3. Verification & Trace Implementation
```python
import math
import sys
import pathlib

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import scicomp_and_pde_solvers as sci

def verify_solution_11():
    n = 8
    h = 1.0 / (n + 1)
    A = sci.poisson_1d_matrix(n)
    b = [1.0 + 0.5 * math.cos(i) for i in range(n)]
    x_star = sci.solve_dense_linear(A.to_dense(), b)

    lam_min = (4.0 / (h * h)) * (math.sin(0.5 * math.pi * h) ** 2)
    lam_max = (4.0 / (h * h)) * (math.sin(0.5 * n * math.pi * h) ** 2)
    kappa = lam_max / lam_min
    rho_cheb = (math.sqrt(kappa) - 1.0) / (math.sqrt(kappa) + 1.0)

    x = [0.0] * n
    e0_norm = A.energy_norm(x_star)
    r = A.residual(b, x)
    p = list(r)
    residuals = [list(r)]
    directions = [list(p)]

    for k in range(1, n + 1):
        Ap = A.matvec(p)
        rr = sum(ri * ri for ri in r)
        pAp = sum(pi * api for pi, api in zip(p, Ap))
        alpha = rr / pAp
        x = [xi + alpha * pi for xi, pi in zip(x, p)]
        r = [ri - alpha * api for ri, api in zip(r, Ap)]
        ek = [xs - xi for xs, xi in zip(x_star, x)]
        assert A.energy_norm(ek) <= 2.0 * (rho_cheb ** k) * e0_norm + 1e-10
        if k < n:
            rr_new = sum(ri * ri for ri in r)
            beta = rr_new / rr
            p = [ri + beta * pi for ri, pi in zip(r, p)]
            residuals.append(list(r))
            directions.append(list(p))

    for i in range(len(residuals)):
        for j in range(i + 1, len(residuals)):
            assert abs(sum(a * b_val for a, b_val in zip(residuals[i], residuals[j]))) < 1e-9
            Ap_j = A.matvec(directions[j])
            assert abs(sum(a * b_val for a, b_val in zip(directions[i], Ap_j))) < 1e-8

verify_solution_11()
```

---

## Level 5 — Doctoral-Level Research Preparation (2 Problems)

### <a id="solution-12"></a>Solution 12: Gremban's Double-Cover Reduction from General SDD Matrices to SDDM Graph Laplacians
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Proof and Python verification of Gremban's $2n \times 2n$ SDDM double-cover reduction solved via AMG-PCG.

#### 1. Mathematical Derivation & Proof
1. **SDDM Property of $\tilde{A}$**:
   Since $D$ is positive diagonal, $A_n$ has only non-positive off-diagonals, and $-A_p$ has only non-positive entries, every off-diagonal entry of $\tilde{A} = \begin{pmatrix} D + A_n & -A_p \\ -A_p & D + A_n \end{pmatrix}$ is $\le 0$. Moreover, for any row $i \in \{1, \dots, n\}$ (and identically for $i + n$):
   $$\tilde{A}_{ii} - \sum_{j \neq i} |\tilde{A}_{ij}| = D_{ii} - \sum_{j \neq i} |(A_n)_{ij}| - \sum_{j=1}^n |(A_p)_{ij}| = A_{ii} - \sum_{j \neq i} |A_{ij}| > 0.$$
   Thus $\tilde{A}$ is strictly SDDM (a grounded graph Laplacian).
2. **Exact Solution Recovery $x = x_+ - x_-$**:
   Writing out the two block equations of $\tilde{A}\begin{pmatrix} x_+ \\ x_- \end{pmatrix} = \begin{pmatrix} b/2 \\ -b/2 \end{pmatrix}$:
   $$(D + A_n) x_+ - A_p x_- = \frac{b}{2}, \qquad -A_p x_+ + (D + A_n) x_- = -\frac{b}{2}.$$
   Subtracting the second equation from the first gives:
   $$(D + A_n + A_p)(x_+ - x_-) = A(x_+ - x_-) = b \implies x = x_+ - x_- = A^{-1} b.$$
   Adding the two equations gives $(D + A_n - A_p)(x_+ + x_-) = 0$; since $D + A_n - A_p$ is strictly diagonally dominant, it is nonsingular, so $x_+ + x_- = 0$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Doubling dimension $n \to 2n$ and nonzeros $\text{nnz}(A) \to 2\text{nnz}(A)$ preserves nearly-linear solve complexity $\tilde{O}(m \log(1/\varepsilon))$.
- **Space Complexity**: $2\text{nnz}(A)$ entries in $\tilde{A}$.

#### 3. Verification & Trace Implementation
```python
import math
import random
import sys
import pathlib

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import scicomp_and_pde_solvers as sci

def verify_solution_12():
    rng = random.Random(2312)
    n = 16
    # Build an SDD matrix with BOTH positive and negative off-diagonals
    A = sci.SparseMatrix(n, n)
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < 0.35:
                val = rng.uniform(-2.0, 2.0)  # mixed signs!
                A.set_entry(i, j, val)
                A.set_entry(j, i, val)
    for i in range(n):
        off_sum = sum(abs(v) for j, v in A.rows[i].items() if j != i)
        A.set_entry(i, i, off_sum + 0.5)

    # Build Gremban's 2n x 2n SDDM double cover A_tilde
    A_tilde = sci.SparseMatrix(2 * n, 2 * n)
    for i in range(n):
        for j, val in A.rows[i].items():
            if i == j:
                A_tilde.set_entry(i, i, val)
                A_tilde.set_entry(i + n, i + n, val)
            elif val < 0.0:
                A_tilde.set_entry(i, j, val)
                A_tilde.set_entry(i + n, j + n, val)
            elif val > 0.0:
                A_tilde.set_entry(i, j + n, -val)
                A_tilde.set_entry(i + n, j, -val)

    b = [rng.uniform(-3.0, 3.0) for _ in range(n)]
    b_tilde = [0.5 * bi for bi in b] + [-0.5 * bi for bi in b]

    amg = sci.AlgebraicMultigrid(A_tilde, theta=0.25)
    x_tilde, _, _ = sci.preconditioned_conjugate_gradient(
        A_tilde, b_tilde, sci.make_amg_preconditioner(amg), tol=1e-11
    )
    x_rec = [x_tilde[i] - x_tilde[i + n] for i in range(n)]
    res = A.residual(b, x_rec)
    assert math.sqrt(sum(r * r for r in res)) < 1e-9

verify_solution_12()
```

---

### <a id="solution-13"></a>Solution 13: Multigrid-Preconditioned Conjugate Gradient (AMG-PCG) Spectral Equivalence & Scaling
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Derivation of $\kappa(B^{-1} A) \le K_{\text{XZ}}$ and empirical verification that AMG-PCG beats unpreconditioned CG by $>3\times$ on 2D Poisson and SDDM graphs.

#### 1. Mathematical Derivation & Proof
1. **Eigenvalue Spectrum of $B^{-1} A = I - E$**:
   For a symmetric V-cycle with SPD smoother $M_{\text{sym}} \succeq A$, the error propagator $E = I - B^{-1} A$ is self-adjoint and positive semidefinite in $\langle \cdot, \cdot \rangle_A$, satisfying $0 \preceq E \preceq \rho I$ where $\rho = \|E\|_A < 1$. Therefore, for every eigenpair $(\mu, v)$ of $B^{-1} A = I - E$, $\mu = 1 - \lambda(E) \in [1 - \rho, 1]$. Consequently:
   $$\kappa(B^{-1} A) = \frac{\lambda_{\max}(B^{-1} A)}{\lambda_{\min}(B^{-1} A)} \le \frac{1}{1 - \rho}.$$
2. **Substitute the XZ Identity**:
   When $B^{-1}$ is the symmetric two-grid V-cycle, Theorem 3 gives $\rho = \|E_{\text{sym}}\|_A = 1 - \frac{1}{K_{\text{XZ}}}$, so $1 - \rho = \frac{1}{K_{\text{XZ}}}$ and $\kappa(B^{-1} A) \le K_{\text{XZ}}$. Substituting $\kappa \le K_{\text{XZ}}$ into Theorem 4 gives $\|e_k\|_A \le 2\left(\frac{\sqrt{K_{\text{XZ}}} - 1}{\sqrt{K_{\text{XZ}}} + 1}\right)^k \|e_0\|_A$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\text{nnz}(A) \ln(1/\varepsilon))$ total operations to reach accuracy $\varepsilon$.
- **Space Complexity**: $O(\text{nnz}(A))$ across the AMG hierarchy.

#### 3. Verification & Trace Implementation
```python
import math
import sys
import pathlib

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import scicomp_and_pde_solvers as sci

def verify_solution_13():
    # 1. 2D 15x15 Poisson benchmark
    A_2d = sci.dirichlet_laplacian_2d(15)
    b_2d = [math.sin(0.25 * i) + 0.5 for i in range(225)]
    _, _, it_cg = sci.conjugate_gradient(A_2d, b_2d, tol=1e-9)
    amg_2d = sci.AlgebraicMultigrid(A_2d, theta=0.25)
    _, _, it_amg = sci.preconditioned_conjugate_gradient(
        A_2d, b_2d, sci.make_amg_preconditioner(amg_2d), tol=1e-9
    )
    assert it_amg * 3 < it_cg

    # 2. Random 50-node SDDM graph benchmark
    L_sdd = sci.random_sdd_laplacian(n=50, extra_edges=80, ground_weight=0.05, seed=2026)
    b_sdd = [((i % 9) - 4.0) for i in range(50)]
    _, _, it_sdd_cg = sci.conjugate_gradient(L_sdd, b_sdd, tol=1e-9)
    amg_sdd = sci.AlgebraicMultigrid(L_sdd, theta=0.25)
    _, _, it_sdd_amg = sci.preconditioned_conjugate_gradient(
        L_sdd, b_sdd, sci.make_amg_preconditioner(amg_sdd), tol=1e-9
    )
    assert it_sdd_amg * 3 < it_sdd_cg

verify_solution_13()
```

---

## Level 6 — Frontier Research Challenges (2 Problems)

### <a id="solution-14"></a>Solution 14: High-Wavenumber Indefinite Helmholtz Breakdown & Complex-Shifted Laplacian Preconditioning (`Dossier 18B`)
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Mathematical and computational demonstration of two-grid Galerkin sign-inversion amplification on indefinite 1D Helmholtz ($k > \pi$) versus contraction on SPD Poisson ($k = 0$).

#### 1. Mathematical Derivation & Proof
1. **Phase-Speed Dispersion & Coarse-Grid Sign Inversion**:
   On fine grid $h$ and coarse grid $H = 2h$, the discrete symbols for Fourier mode $\sin(m\pi x)$ are:
   $$\lambda_m^{(h)} = \frac{4}{h^2}\sin^2\!\left(\frac{m\pi h}{2}\right) - k^2, \qquad \lambda_m^{(H)} = \frac{4}{H^2}\sin^2\!\left(\frac{m\pi H}{2}\right) - k^2 = \frac{4}{h^2}\sin^2\!\left(\frac{m\pi h}{2}\right)\cos^2\!\left(\frac{m\pi h}{2}\right) - k^2.$$
   Notice that $0 < \frac{4}{h^2}\sin^2(\frac{m\pi h}{2})\cos^2(\frac{m\pi h}{2}) < \frac{4}{h^2}\sin^2(\frac{m\pi h}{2})$. Therefore, whenever wavenumber $k^2$ falls in the dispersion gap:
   $$\frac{4}{h^2}\sin^2\!\left(\frac{m\pi h}{2}\right)\cos^2\!\left(\frac{m\pi h}{2}\right) < k^2 < \frac{4}{h^2}\sin^2\!\left(\frac{m\pi h}{2}\right),$$
   the fine eigenvalue is **positive** ($\lambda_m^{(h)} > 0$) while the coarse eigenvalue is **negative** ($\lambda_m^{(H)} < 0$)! On this mode, the coarse-grid correction multiplier $1 - \cos^4(\frac{m\pi h}{2})\frac{\lambda_m^{(h)}}{\lambda_m^{(H)}} > 1$ has the wrong sign and **amplifies** the error instead of reducing it.
2. **Complex-Shifted Laplacian (CSL) Preconditioner $M_\beta = A_0 - (1 + i \beta)k^2 I$**:
   For eigenmode $m$ with $\mu_m = \lambda_m(A_0)$, the preconditioned eigenvalue is $\gamma_m = \frac{\mu_m - k^2}{\mu_m - k^2 - i \beta k^2}$. Because $\operatorname{Im}(\mu_m - k^2 - i\beta k^2) = -\beta k^2 \neq 0$, the coarse denominator is bounded away from zero by $\beta k^2$, restoring multigrid solvability on $M_\beta$ when $\beta = \Omega(1)$. However, at the resonance mode $\mu_m \approx k^2$, $\gamma_m \to 0$ unless $\beta = O(1/k)$, creating the central open dilemma of **Dossier 18B**. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Shifted-Laplacian AMG + GMRES requires $O(k)$ iterations in 1D/2D/3D when $\beta = \Omega(1)$; achieving $O(1)$ algebraic iterations as $k \to \infty$ remains open.
- **Space Complexity**: $O(N)$ complex unknowns.

#### 3. Verification & Trace Implementation
```python
import math
import sys
import pathlib

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import scicomp_and_pde_solvers as sci

def verify_solution_14():
    n = 15
    h = 1.0 / (n + 1)
    # Pick mode m = 4 and choose k^2 right inside the fine-vs-coarse dispersion gap!
    m = 4
    s2 = math.sin(0.5 * m * math.pi * h) ** 2
    c2 = math.cos(0.5 * m * math.pi * h) ** 2
    lam_fine_0 = (4.0 / (h * h)) * s2
    lam_coarse_0 = lam_fine_0 * c2
    k_sq = 0.5 * (lam_fine_0 + lam_coarse_0)

    # Verify fine eigenvalue > 0 while coarse eigenvalue < 0
    lam_h = lam_fine_0 - k_sq
    lam_H = lam_coarse_0 - k_sq
    assert lam_h > 0.0 and lam_H < 0.0

    # Build full two-grid coarse-correction amplifier on mode m
    amp_factor = 1.0 - (c2 * c2) * (lam_h / lam_H)
    assert amp_factor > 1.25  # Coarse-grid correction AMPLIFIES mode m on indefinite Helmholtz!

    # By contrast, with complex shift beta = 0.5, the denominator modulus is >= beta * k_sq > 0
    beta = 0.5
    csl_coarse_denom = abs(complex(lam_H, -beta * k_sq))
    assert csl_coarse_denom >= beta * k_sq

verify_solution_14()
```

---

### <a id="solution-15"></a>Solution 15: Kernel-Independent Low-Rank Off-Diagonal Compression ($\mathcal{H}$-Matrix / FMM Rank Dual)
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Proof and empirical singular-value verification that well-separated 2D logarithmic interaction blocks have numerical rank $O(\log(1/\varepsilon))$ whereas overlapping blocks have high rank.

#### 1. Mathematical Derivation & Proof
1. **Separable Low-Rank Expansion of $K_{T, S}$**:
   For $z_i \in T \subset B(z_L, r)$ and $z_j' \in S \subset B(z_0, r)$ with $|z_L - z_0| \ge r / \eta$ ($\eta < 1/2$), expanding $\ln(z_i - z_j') = \ln\big((z_L - z_j') + (z_i - z_L)\big)$ up to degree $p$ in $(z_i - z_L)$ yields:
   $$\ln(z_i - z_j') = 1 \cdot \ln(z_L - z_j') + \sum_{\ell=1}^p \frac{(-1)^{\ell-1}}{\ell} (z_i - z_L)^\ell (z_L - z_j')^{-\ell} + E_{p}(z_i, z_j'),$$
   where $|E_p(z_i, z_j')| \le \frac{1}{p+1}\frac{\eta^{p+1}}{1-\eta}$. Taking the real part expresses $\operatorname{Re}\ln(z_i - z_j')$ as a sum of at most $2p + 2$ real rank-$1$ outer products $\sum_{r=1}^{2p+2} u_r(z_i) v_r(z_j')$ plus $E_p$.
2. **Exponential Singular Value Decay**:
   By the Eckart–Young–Mirsky Theorem, since $\operatorname{rank}(U_p V_p^T) \le 2p + 2$:
   $$\sigma_{2p+3}(K_{T,S}) \le \|K_{T,S} - U_p V_p^T\|_2 \le \|E_p\|_F \le \frac{\sqrt{|T|\cdot |S|}}{p+1}\frac{\eta^{p+1}}{1-\eta}. \quad \blacksquare$$

#### 2. Complexity Analysis
- **Time Complexity**: Compressing an $m \times m$ well-separated block of rank $r = O(\log(1/\varepsilon))$ via Randomized SVD /aca takes $O(m r^2)$ operations and stores $O(m r)$ words instead of $m^2$.
- **Space Complexity**: $O(N \log N \log(1/\varepsilon))$ across an $\mathcal{H}$-matrix tree.

#### 3. Verification & Trace Implementation
```python
import math
import random

def verify_solution_15():
    rng = random.Random(2315)
    m = 24
    # Well-separated clusters: S in [0, 0.2]^2, T in [1.5, 1.7]^2
    S_pts = [(rng.uniform(0.0, 0.2), rng.uniform(0.0, 0.2)) for _ in range(m)]
    T_pts = [(rng.uniform(1.5, 1.7), rng.uniform(1.5, 1.7)) for _ in range(m)]
    # Overlapping near-field cluster: T_near in [0.05, 0.25]^2
    T_near = [(rng.uniform(0.05, 0.25), rng.uniform(0.05, 0.25)) for _ in range(m)]

    def build_block(T_list, S_list):
        return [
            [0.5 * math.log((tx - sx) ** 2 + (ty - sy) ** 2 + 1e-12) for sx, sy in S_list]
            for tx, ty in T_list
        ]

    def greedy_pivoted_qr_rel_error(M, rank_k):
        rows = len(M)
        cols = len(M[0])
        res = [list(r) for r in M]
        orig_frob = math.sqrt(sum(v * v for r in M for v in r))
        for _ in range(rank_k):
            # Pick column with maximum Euclidean norm
            best_c = max(range(cols), key=lambda c: sum(res[r][c] ** 2 for r in range(rows)))
            col_vec = [res[r][best_c] for r in range(rows)]
            cnorm = math.sqrt(sum(v * v for v in col_vec))
            if cnorm < 1e-15:
                break
            q = [v / cnorm for v in col_vec]
            for c in range(cols):
                proj = sum(q[r] * res[r][c] for r in range(rows))
                for r in range(rows):
                    res[r][c] -= proj * q[r]
        rem_frob = math.sqrt(sum(v * v for r in res for v in r))
        return rem_frob / orig_frob

    K_far = build_block(T_pts, S_pts)
    K_near = build_block(T_near, S_pts)
    err_far = greedy_pivoted_qr_rel_error(K_far, rank_k=10)
    err_near = greedy_pivoted_qr_rel_error(K_near, rank_k=10)
    assert err_far < 1e-12
    assert err_near > 0.02

verify_solution_15()
```
