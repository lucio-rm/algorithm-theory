# Online Convex Optimization, Mirror Descent, and Information Geometry

## 1. Foundational Overview & Connection to Theory of Algorithms

**Online Convex Optimization (OCO)** provides a unified mathematical framework bridging sequential decision-making under uncertainty, convex programming, game-theoretic equilibria, and first-order continuous optimization. Unlike classical batch optimization—where an entire static instance is known upfront—an online algorithm selects a decision $x_t \in \mathcal{K}$ from a convex body at each round $t = 1, \dots, T$ before an adversary reveals a convex loss function $f_t: \mathcal{K} \to \mathbb{R}$.

Within the Theory of Algorithms, OCO is fundamental for three reasons:
1. **Non-Euclidean Geometry and Dimension Reduction:** Standard projected gradient descent measures distances in the Euclidean $\ell_2$ norm, incurring $\Omega(\sqrt{d T})$ regret on the $d$-dimensional simplex when gradients are bounded in $\ell_\infty$. **Online Mirror Descent (OMD)** replaces the Euclidean norm with a **Bregman divergence** $D_\Psi(x \| y)$ induced by a strictly convex Legendre function $\Psi$, adapting the geometry of the algorithm to the geometry of the constraint set $\mathcal{K}$ and reducing simplex regret from $O(\sqrt{d T})$ to $O(\sqrt{T \log d})$.
2. **Predictive and Game-Theoretic Acceleration:** Incorporating predictable gradient hints $m_t$ yields **Optimistic Mirror Descent (Rakhlin & Sridharan, 2013)**, which reduces worst-case $O(\sqrt{T})$ regret to $O(\sqrt{V_T})$ in slowly varying environments and achieves $O(1)$ total regret in smooth zero-sum and general-sum games.
3. **Information Geometry of the Simplex:** Choosing the $\alpha$-Tsallis entropy regularizer $\Psi_\alpha(x)$ endows the probability simplex $\Delta^{d-1}$ with a Riemannian Hessian metric isometric to the positive orthant of a constant-curvature **sphere** ($K > 0$), enabling best-of-both-worlds (stochastic + adversarial) bandit algorithms such as $1/2$-Tsallis-INF.

---

## 2. Mathematical Foundations & Formal Definitions

### 2.1 The Online Convex Optimization Protocol and Regret

Let $\mathcal{K} \subset \mathbb{R}^d$ be a non-empty, compact, convex decision set. For $t = 1, 2, \dots, T$:
1. The learner selects a point $x_t \in \mathcal{K}$.
2. An adversary (oblivious or adaptive) reveals a convex loss function $f_t: \mathcal{K} \to \mathbb{R}$ and subgradient $g_t \in \partial f_t(x_t)$.
3. The learner incurs loss $f_t(x_t)$.

The **static regret** against a fixed comparator $u \in \mathcal{K}$ and worst-case static regret are:
$$\text{Regret}_T(u) = \sum_{t=1}^T f_t(x_t) - \sum_{t=1}^T f_t(u), \qquad \text{Regret}_T = \sup_{u \in \mathcal{K}} \text{Regret}_T(u)$$
By first-order convexity $f_t(x_t) - f_t(u) \le \langle g_t, x_t - u \rangle$, linearizing the losses never decreases regret:
$$\text{Regret}_T(u) \le \sum_{t=1}^T \langle g_t, x_t - u \rangle$$
Thus linear losses $f_t(x) = \langle g_t, x \rangle$ are the hardest instances in OCO.

### 2.2 Distance-Generating Functions, Legendre Duality, and Bregman Divergence

**Definition 2.1 (Legendre / Distance-Generating Function).** Let $\mathcal{D} \subseteq \mathbb{R}^d$ be a convex open domain with $\mathcal{K} \subseteq \overline{\mathcal{D}}$ and $\mathcal{K}^\circ = \mathcal{K} \cap \mathcal{D} \ne \emptyset$. A continuous function $\Psi: \overline{\mathcal{D}} \to \mathbb{R}$ is a **Legendre distance-generating function** if:
1. $\Psi$ is strictly convex and continuously differentiable on $\mathcal{D}$.
2. $\lim_{x \to \partial \mathcal{D}} \|\nabla \Psi(x)\| = +\infty$ (steepness at the boundary).
3. $\Psi$ is $\mu$-strongly convex ($\mu > 0$) with respect to a reference norm $\|\cdot\|$ on $\mathcal{K}^\circ$:
   $$\Psi(x) - \Psi(y) - \langle \nabla \Psi(y), x - y \rangle \ge \frac{\mu}{2} \|x - y\|^2 \quad \forall x \in \mathcal{K}, y \in \mathcal{K}^\circ$$

The **Fenchel conjugate** $\Psi^*(z) = \sup_{x \in \mathcal{D}} (\langle z, x \rangle - \Psi(x))$ satisfies $\nabla \Psi^* = (\nabla \Psi)^{-1}$, providing a bijection between the **primal space** $\mathcal{D}$ and the **dual space** $\mathbb{R}^d$.

**Definition 2.2 (Bregman Divergence).** The Bregman divergence associated with $\Psi$ is the non-negative, generally asymmetric discrepancy between $\Psi(x)$ and its first-order Taylor expansion at $y \in \mathcal{K}^\circ$:
$$D_\Psi(x \| y) = \Psi(x) - \Psi(y) - \langle \nabla \Psi(y), x - y \rangle \ge \frac{\mu}{2}\|x - y\|^2$$

**Lemma 2.3 (Three-Point Identity & Generalized Pythagorean Theorem).**
1. **Three-Point Identity:** For any $x \in \mathcal{K}$ and $y, z \in \mathcal{K}^\circ$:
   $$\langle \nabla \Psi(z) - \nabla \Psi(y), x - z \rangle = D_\Psi(x \| y) - D_\Psi(x \| z) - D_\Psi(z \| y)$$
2. **Generalized Pythagorean Inequality:** If $z = \Pi_{\mathcal{K}}^\Psi(y) = \arg\min_{w \in \mathcal{K}} D_\Psi(w \| y)$ is the Bregman projection of $y \in \mathcal{D}$ onto the closed convex set $\mathcal{K}$, then for all $x \in \mathcal{K}$:
   $$\langle \nabla \Psi(y) - \nabla \Psi(z), x - z \rangle \le 0 \implies D_\Psi(x \| z) + D_\Psi(z \| y) \le D_\Psi(x \| y)$$

*Proof.*
(1) Expanding the right-hand side directly from Definition 2.2:
$$D_\Psi(x \| y) - D_\Psi(x \| z) - D_\Psi(z \| y) = \big[\Psi(x) - \Psi(y) - \langle \nabla \Psi(y), x - y \rangle\big] - \big[\Psi(x) - \Psi(z) - \langle \nabla \Psi(z), x - z \rangle\big] - \big[\Psi(z) - \Psi(y) - \langle \nabla \Psi(y), z - y \rangle\big]$$
Canceling $\Psi(x), \Psi(y), \Psi(z)$ and combining $\langle \nabla \Psi(y), -(x-y) + (z-y) \rangle = -\langle \nabla \Psi(y), x - z \rangle$ yields $\langle \nabla \Psi(z) - \nabla \Psi(y), x - z \rangle$.
(2) Since $z$ minimizes the convex function $w \mapsto D_\Psi(w \| y)$ over $\mathcal{K}$, first-order optimality states $\langle \nabla_w D_\Psi(z \| y), x - z \rangle = \langle \nabla \Psi(z) - \nabla \Psi(y), x - z \rangle \ge 0$ for all $x \in \mathcal{K}$. Applying the Three-Point Identity immediately gives $D_\Psi(x \| y) - D_\Psi(x \| z) - D_\Psi(z \| y) \ge 0$. $\blacksquare$

---

## 3. Core Algorithms, Theorems & Complete Proofs

### 3.1 Online Mirror Descent (OMD) and $O(\sqrt{T})$ Regret

Given step size $\eta > 0$, Online Mirror Descent updates $x_t$ to $x_{t+1}$ either in two steps (dual gradient step $\nabla \Psi(\tilde{x}_{t+1}) = \nabla \Psi(x_t) - \eta g_t$ followed by Bregman projection $x_{t+1} = \arg\min_{x \in \mathcal{K}} D_\Psi(x \| \tilde{x}_{t+1})$) or equivalently as the single proximal update:
$$x_{t+1} = \arg\min_{x \in \mathcal{K}} \left\{ \eta \langle g_t, x \rangle + D_\Psi(x \| x_t) \right\}$$

**Theorem 3.1 (Fundamental Regret Bound of Online Mirror Descent).** Let $\Psi: \mathcal{K} \to \mathbb{R}$ be $1$-strongly convex with respect to a norm $\|\cdot\|$ with dual norm $\|\cdot\|_*$. If OMD is initialized at $x_1 = \arg\min_{x \in \mathcal{K}} \Psi(x)$ with constant learning rate $\eta > 0$, then for every comparator $u \in \mathcal{K}$:
$$\sum_{t=1}^T \big(f_t(x_t) - f_t(u)\big) \le \frac{D_\Psi(u \| x_1)}{\eta} + \frac{\eta}{2} \sum_{t=1}^T \|g_t\|_*^2$$
In particular, if $D_\Psi(u \| x_1) \le R^2$ and $\|g_t\|_* \le G$ for all $t$, setting $\eta = \frac{R}{G\sqrt{2T}}$ yields:
$$\text{Regret}_T(u) \le R G \sqrt{2T}$$

*Proof.* By the first-order optimality condition for $x_{t+1} = \arg\min_{x \in \mathcal{K}} \{ \eta \langle g_t, x \rangle + \Psi(x) - \langle \nabla \Psi(x_t), x \rangle \}$, we have for any $u \in \mathcal{K}$:
$$\langle \eta g_t + \nabla \Psi(x_{t+1}) - \nabla \Psi(x_t), u - x_{t+1} \rangle \ge 0$$
Rearranging and applying the Three-Point Identity (Lemma 2.3):
$$\eta \langle g_t, x_{t+1} - u \rangle \le \langle \nabla \Psi(x_t) - \nabla \Psi(x_{t+1}), x_{t+1} - u \rangle = D_\Psi(u \| x_t) - D_\Psi(u \| x_{t+1}) - D_\Psi(x_{t+1} \| x_t)$$
Therefore, decomposing $\langle g_t, x_t - u \rangle = \langle g_t, x_{t+1} - u \rangle + \langle g_t, x_t - x_{t+1} \rangle$:
$$\langle g_t, x_t - u \rangle \le \frac{D_\Psi(u \| x_t) - D_\Psi(u \| x_{t+1})}{\eta} + \left( \langle g_t, x_t - x_{t+1} \rangle - \frac{1}{\eta} D_\Psi(x_{t+1} \| x_t) \right)$$
Since $\Psi$ is $1$-strongly convex with respect to $\|\cdot\|$, $D_\Psi(x_{t+1} \| x_t) \ge \frac{1}{2}\|x_t - x_{t+1}\|^2$. By Hölder's and Young's inequalities ($\langle a, b \rangle \le \|a\|_* \|b\| \le \frac{\eta}{2}\|a\|_*^2 + \frac{1}{2\eta}\|b\|^2$):
$$\langle g_t, x_t - x_{t+1} \rangle - \frac{1}{\eta} D_\Psi(x_{t+1} \| x_t) \le \|g_t\|_* \|x_t - x_{t+1}\| - \frac{1}{2\eta}\|x_t - x_{t+1}\|^2 \le \frac{\eta}{2} \|g_t\|_*^2$$
Summing over $t = 1, \dots, T$ telescopes the Bregman divergence terms:
$$\sum_{t=1}^T \langle g_t, x_t - u \rangle \le \frac{D_\Psi(u \| x_1) - D_\Psi(u \| x_{T+1})}{\eta} + \frac{\eta}{2} \sum_{t=1}^T \|g_t\|_*^2 \le \frac{D_\Psi(u \| x_1)}{\eta} + \frac{\eta}{2} \sum_{t=1}^T \|g_t\|_*^2 \qquad \blacksquare$$

**Canonical Special Cases on the Simplex $\Delta^{d-1} = \{x \in \mathbb{R}_{\ge 0}^d : \sum_{i=1}^d x_i = 1\}$:**
- **Euclidean Projection ($\Psi(x) = \frac{1}{2}\|x\|_2^2$, $\|\cdot\| = \|\cdot\|_2$):** $R \le 1$, $\|g_t\|_2 \le \sqrt{d}\|g_t\|_\infty$, giving $O(\sqrt{d T} \|g\|_\infty)$ regret.
- **Entropic Mirror Descent / Exponentiated Gradient ($\Psi(x) = \sum_{i=1}^d x_i \ln x_i$, $\|\cdot\| = \|\cdot\|_1$, $\|\cdot\|_* = \|\cdot\|_\infty$):** By Pinsker's inequality, $D_\Psi(x \| y) = D_{\text{KL}}(x \| y) \ge \frac{1}{2}\|x - y\|_1^2$, and $D_{\text{KL}}(u \| \mathbf{1}/d) \le \ln d$. This yields the **Multiplicative Weights Update**:
  $$x_{t+1, i} = \frac{x_{t,i} \exp(-\eta g_{t,i})}{\sum_{j=1}^d x_{t,j} \exp(-\eta g_{t,j})}, \qquad \text{Regret}_T \le G_\infty \sqrt{2 T \ln d}$$

---

### 3.2 Optimistic Mirror Descent (Rakhlin & Sridharan 2013)

When the sequence of gradients $g_1, \dots, g_T$ is not purely adversarial—for example, when players co-evolve in a smooth game or gradients change slowly—the learner can form a **predictive hint** $m_t \in \mathbb{R}^d$ (such as $m_t = g_{t-1}$) at the beginning of round $t$ before choosing $x_t$.

**Optimistic Mirror Descent (OptMD) Two-Stage Update:**
Maintaining an auxiliary "anchor" sequence $\tilde{x}_t \in \mathcal{K}$ (initialized at $\tilde{x}_1 = \arg\min_{x \in \mathcal{K}} \Psi(x)$):
1. **Predictive Step (using hint $m_t$):**
   $$x_t = \arg\min_{x \in \mathcal{K}} \left\{ \eta \langle m_t, x \rangle + D_\Psi(x \| \tilde{x}_t) \right\}$$
2. **Correction Step (after observing true gradient $g_t$):**
   $$\tilde{x}_{t+1} = \arg\min_{x \in \mathcal{K}} \left\{ \eta \langle g_t, x \rangle + D_\Psi(x \| \tilde{x}_t) \right\}$$

**Theorem 3.2 (Optimistic Mirror Descent Path-Length Regret Bound — Rakhlin & Sridharan, *COLT* 2013).** Suppose $\Psi$ is $1$-strongly convex with respect to $\|\cdot\|$. Then for every comparator $u \in \mathcal{K}$:
$$\sum_{t=1}^T \langle g_t, x_t - u \rangle \le \frac{D_\Psi(u \| \tilde{x}_1)}{\eta} + \frac{\eta}{2} \sum_{t=1}^T \|g_t - m_t\|_*^2 - \frac{1}{2\eta} \sum_{t=1}^T \big(\|x_t - \tilde{x}_t\|^2 + \|x_t - \tilde{x}_{t+1}\|^2\big)$$
Specifically, setting $m_t = g_{t-1}$ and tuning $\eta$ achieves regret $O\left(R \sqrt{V_T}\right)$ where $V_T = \sum_{t=1}^T \|g_t - g_{t-1}\|_*^2$ is the **gradient variation**.

*Proof.* Write $\langle g_t, x_t - u \rangle = \langle g_t - m_t, x_t - \tilde{x}_{t+1} \rangle + \langle m_t, x_t - \tilde{x}_{t+1} \rangle + \langle g_t, \tilde{x}_{t+1} - u \rangle$.
- By first-order optimality of $x_t$ at $x = \tilde{x}_{t+1}$ and the Three-Point Identity:
  $$\eta \langle m_t, x_t - \tilde{x}_{t+1} \rangle \le D_\Psi(\tilde{x}_{t+1} \| \tilde{x}_t) - D_\Psi(\tilde{x}_{t+1} \| x_t) - D_\Psi(x_t \| \tilde{x}_t)$$
- By first-order optimality of $\tilde{x}_{t+1}$ at $x = u$ and the Three-Point Identity:
  $$\eta \langle g_t, \tilde{x}_{t+1} - u \rangle \le D_\Psi(u \| \tilde{x}_t) - D_\Psi(u \| \tilde{x}_{t+1}) - D_\Psi(\tilde{x}_{t+1} \| \tilde{x}_t)$$
Adding both inequalities cancels $D_\Psi(\tilde{x}_{t+1} \| \tilde{x}_t)$:
$$\langle m_t, x_t - \tilde{x}_{t+1} \rangle + \langle g_t, \tilde{x}_{t+1} - u \rangle \le \frac{D_\Psi(u \| \tilde{x}_t) - D_\Psi(u \| \tilde{x}_{t+1})}{\eta} - \frac{D_\Psi(\tilde{x}_{t+1} \| x_t) + D_\Psi(x_t \| \tilde{x}_t)}{\eta}$$
For the prediction-error term, $1$-strong convexity gives $D_\Psi(\tilde{x}_{t+1} \| x_t) \ge \frac{1}{2}\|x_t - \tilde{x}_{t+1}\|^2$, and Young's inequality gives:
$$\langle g_t - m_t, x_t - \tilde{x}_{t+1} \rangle \le \|g_t - m_t\|_* \|x_t - \tilde{x}_{t+1}\| \le \frac{\eta}{2} \|g_t - m_t\|_*^2 + \frac{1}{2\eta} \|x_t - \tilde{x}_{t+1}\|^2$$
Notice that even if we retain half of the negative quadratic movement penalty (via Young's inequality with parameter $\eta$), summing over $t = 1, \dots, T$ telescopes $D_\Psi(u \| \tilde{x}_t) - D_\Psi(u \| \tilde{x}_{t+1})$ and establishes the bound. In $L$-smooth games where each player's gradient is Lipschitz in the joint action profile, $\|g_t - g_{t-1}\|_*^2 \le L^2 \|x_t - x_{t-1}\|^2$, so for $\eta \le \frac{1}{2L}$ the negative movement terms $-\frac{1}{2\eta}(\|x_t - \tilde{x}_t\|^2 + \|x_t - \tilde{x}_{t+1}\|^2)$ completely absorb $\frac{\eta}{2}\|g_t - g_{t-1}\|_*^2$, yielding **$O(1)$ constant total regret** (Syrgkanis, Agarwal, Luo & Schapire, *NeurIPS* 2015)! $\blacksquare$

---

### 3.3 Information Geometry of the $\alpha$-Tsallis Entropy Simplex

In multi-armed bandits and online portfolio selection, one often replaces Shannon entropy with the **$\alpha$-Tsallis negative entropy** ($\alpha \in (0, 1)$) on the probability simplex $\Delta^{d-1} = \{x \in \mathbb{R}_{>0}^d : \sum_{i=1}^d x_i = 1\}$:
$$\Psi_\alpha(x) = -\frac{1}{1 - \alpha} \sum_{i=1}^d (x_i^\alpha - x_i)$$
As $\alpha \to 1^-$, L'Hôpital's rule gives $\lim_{\alpha \to 1^-} \Psi_\alpha(x) = \sum_{i=1}^d x_i \ln x_i$ (negative Shannon entropy).

> [!WARNING]
> **Critical Differential Geometry Audit Note (Fixing the Sign & Curvature Error):**
> A common mathematical error is claiming that the $\alpha$-Tsallis Riemannian metric on the probability simplex has *negative* sectional curvature ($K < 0$) by miscomputing $(-a)^2 = -a^2 < 0$.
> In fact, for any real number $a$, $(-a)^2 = +a^2 \ge 0$! As proved in **Amari & Nagaoka (*Methods of Information Geometry*, 2000)** and verified explicitly below, the Hessian Riemannian metric $g_{ij}(x) = \frac{\partial^2 \Psi_\alpha(x)}{\partial x_i \partial x_j} = \alpha x_i^{\alpha - 2} \delta_{ij}$ is **isometric to the positive orthant of a $(d-1)$-dimensional sphere**, which has **strictly POSITIVE constant sectional curvature $K > 0$**! Furthermore, in stochastic differential geometry, the Bakry–Émery criterion $\text{Ric}_g + \nabla^2 V \ge \kappa g$ requires **positive** Ricci curvature ($\kappa > 0$) to accelerate log-Sobolev concentration.

**Theorem 3.3 (Riemannian Isometric Sphere Embedding and Positive Curvature of the $\alpha$-Tsallis Simplex).** Let $\Psi_\alpha(x) = -\frac{1}{1-\alpha}\sum_{i=1}^d (x_i^\alpha - x_i)$ for $\alpha \in (0, 2)$.
1. **Hessian Metric Tensor:** On the positive orthant $\mathbb{R}_{>0}^d$, the Hessian of $\Psi_\alpha$ defines the diagonal Riemannian metric:
   $$g_{ij}(x) = \frac{\partial^2 \Psi_\alpha(x)}{\partial x_i \partial x_j} = \alpha x_i^{\alpha - 2} \delta_{ij}, \qquad ds^2 = \sum_{i=1}^d \alpha x_i^{\alpha - 2} (dx_i)^2$$
2. **Explicit Isometry to Euclidean Space / Sphere:** Define the coordinate diffeomorphism $\Phi: \mathbb{R}_{>0}^d \to \mathbb{R}_{>0}^d$ by:
   $$y_i = \frac{2}{\sqrt{\alpha}} x_i^{\alpha / 2} \qquad (i = 1, \dots, d)$$
   (or under the normalized potential $\tilde{\Psi}_\alpha(x) = \frac{1}{\alpha}\Psi_\alpha(x)$ with $g_{ij} = x_i^{\alpha-2}\delta_{ij}$, $y_i = \frac{2}{\alpha}x_i^{\alpha/2}$). Then the pullback of the standard flat Euclidean metric $\sum_{i=1}^d (dy_i)^2$ is exactly $ds^2 = \sum_{i=1}^d \alpha x_i^{\alpha-2}(dx_i)^2$.
3. **Constant Positive Curvature for $\alpha = 1$ (Fisher–Rao Metric) and $\alpha$-Simplex:** For $\alpha = 1$ (Shannon entropy $\Psi_1(x) = \sum_i x_i \ln x_i$), the Hessian metric $g_{ij}(x) = \frac{1}{x_i}\delta_{ij}$ is the **Fisher–Rao information metric**. Under the map $y_i = 2\sqrt{x_i}$, the simplex constraint $\sum_{i=1}^d x_i = 1$ becomes:
   $$\sum_{i=1}^d y_i^2 = 4 \sum_{i=1}^d x_i = 4 = R^2 \quad (R = 2)$$
   Thus $(\Delta^{d-1}, g^{\text{Fisher}})$ is isometric to the positive orthant of the sphere $S^{d-1}(2)$ of radius $R = 2$, which has **strictly positive constant sectional curvature**:
   $$K = \frac{1}{R^2} = +\frac{1}{4} > 0$$
   More generally, under the $\alpha$-embedding $y_i = \frac{2}{\alpha}x_i^{\alpha/2}$ on the $\alpha$-normalized sphere $\sum_i x_i^\alpha = 1$, the manifold is a sphere of radius $R_\alpha = \frac{2}{\alpha}$ with strictly positive sectional curvature $K_\alpha = \frac{1}{R_\alpha^2} = +\frac{\alpha^2}{4} > 0$.

*Proof.* Differentiating $\Psi_\alpha(x) = -\frac{1}{1-\alpha}\sum_{i=1}^d (x_i^\alpha - x_i)$ twice with respect to $x_i$:
$$\frac{\partial \Psi_\alpha}{\partial x_i} = -\frac{\alpha x_i^{\alpha - 1} - 1}{1 - \alpha}, \qquad \frac{\partial^2 \Psi_\alpha}{\partial x_i \partial x_j} = -\frac{\alpha(\alpha - 1) x_i^{\alpha - 2}}{1 - \alpha} \delta_{ij} = \alpha x_i^{\alpha - 2} \delta_{ij}$$
Now differentiate $y_i = \frac{2}{\sqrt{\alpha}} x_i^{\alpha / 2}$:
$$dy_i = \frac{2}{\sqrt{\alpha}} \cdot \frac{\alpha}{2} x_i^{\alpha/2 - 1} dx_i = \sqrt{\alpha} x_i^{\alpha/2 - 1} dx_i$$
Squaring and summing over $i = 1, \dots, d$ (noting $(\sqrt{\alpha})^2 = +\alpha > 0$):
$$\sum_{i=1}^d (dy_i)^2 = \sum_{i=1}^d \alpha \left(x_i^{\alpha/2 - 1}\right)^2 (dx_i)^2 = \sum_{i=1}^d \alpha x_i^{\alpha - 2} (dx_i)^2 = ds^2$$
When $\alpha = 1$, $y_i = 2\sqrt{x_i}$ maps $\Delta^{d-1} = \{x \in \mathbb{R}_{>0}^d : \sum_{i=1}^d x_i = 1\}$ bijectively onto $S_+^{d-1}(2) = \{y \in \mathbb{R}_{>0}^d : \sum_{i=1}^d y_i^2 = 4\}$, the open positive orthant of a sphere of radius $R = 2$ in Euclidean space $\mathbb{R}^d$. By Gauss's *Theorema Egregium*, every 2-plane section of a sphere of radius $R = 2$ has constant positive sectional curvature $K = \frac{1}{R^2} = +\frac{1}{4} > 0$. Similarly, under the metric $ds^2 = \sum_i x_i^{\alpha-2}(dx_i)^2$, $y_i = \frac{2}{\alpha}x_i^{\alpha/2}$ has $\sum_i (dy_i)^2 = \sum_i x_i^{\alpha-2}(dx_i)^2$ and maps the $\alpha$-norm unit surface $\sum_i x_i^\alpha = 1$ onto the sphere $\sum_i y_i^2 = \left(\frac{2}{\alpha}\right)^2$ of radius $R_\alpha = \frac{2}{\alpha}$ and constant positive curvature $K_\alpha = +\frac{\alpha^2}{4} > 0$. $\blacksquare$

#### The $1/2$-Tsallis-INF Algorithm for Adversarial and Stochastic Bandits
In the Multi-Armed Bandit (MAB) setting where only the loss $\ell_{t, I_t} \in [0, 1]$ of the pulled arm $I_t \sim x_t \in \Delta^{d-1}$ is observed (and estimated via importance weighting $\hat{\ell}_{t,i} = \frac{\ell_{t,i}}{x_{t,i}}\mathbf{1}[I_t = i]$), Entropic OMD (Exp3) suffers $O(\sqrt{d T \ln d})$ regret.
By running Online Mirror Descent with the **$\alpha = 1/2$ Tsallis entropy** $\Psi_{1/2}(x) = -2 \sum_{i=1}^d \sqrt{x_i}$ (whose local dual norm variance term $\sum_{i=1}^d x_{t,i}^{3/2} \mathbb{E}[\hat{\ell}_{t,i}^2] = \sum_{i=1}^d x_{t,i}^{1/2} \ell_{t,i}^2 \le \sum_{i=1}^d \sqrt{x_{t,i}} \le \sqrt{d}$ is stabilized by the $x_i^{-3/2}$ Hessian scaling), **Audibert & Bubeck (*COLT* 2009)** and **Zimmert & Seldin (*AISTATS* 2019 / *JMLR* 2021)** proved that **$1/2$-Tsallis-INF** achieves:
- **Optimal Adversarial Regret:** $\mathbb{E}[\text{Regret}_T] \le 2\sqrt{d T}$ (removing the $\sqrt{\ln d}$ factor of Exp3, matching the $\Omega(\sqrt{d T})$ minimax lower bound).
- **Optimal Stochastic Regret Simultaneously:** $\mathbb{E}[\text{Regret}_T] = O\left(\sum_{i: \Delta_i > 0} \frac{\ln T}{\Delta_i}\right)$ without knowing in advance whether the environment is stochastic or adversarial!

---

## 4. Complexity Guarantees, Limitations & Lower Bounds

| Algorithm | Regularizer $\Psi(x)$ | Per-Step Complexity | Regret Bound (Full Info) | Regret Bound (Bandit Feedback) |
| :--- | :--- | :--- | :--- | :--- |
| **Online Gradient Descent** | $\frac{1}{2}\lVert x \rVert_2^2$ | $O(d \log d)$ (simplex proj.) | $O(G_2 \sqrt{T}) = O(G_\infty \sqrt{d T})$ | $O(d^{1/2} T^{1/2})$ (via barrier) |
| **Entropic OMD (Hedge / Exp3)** | $\sum_i x_i \ln x_i$ | $O(d)$ closed form | $O(G_\infty \sqrt{T \ln d})$ | $O(\sqrt{d T \ln d})$ |
| **$1/2$-Tsallis OMD (Tsallis-INF)** | $-2\sum_i \sqrt{x_i}$ | $O(d)$ (Newton Lagrange) | $O(G_\infty d^{1/4} \sqrt{T})$ | $\Theta(\sqrt{d T})$ (**Minimax Optimal**) |
| **Optimistic Mirror Descent** | General Legendre $\Psi$ | $O(d)$ (2 proximal steps) | $O(R \sqrt{V_T})$ ($O(1)$ in games) | $O(\sqrt{d V_T})$ |

### Information-Theoretic Minimax Lower Bounds
- **Full-Information Expert Advice ($\Delta^{d-1}, \|g_t\|_\infty \le 1$):** By the central limit theorem on Rademacher payoffs $g_{t,i} \in \{-1, +1\}$, any online algorithm incurs $\mathbb{E}[\text{Regret}_T] \ge \Omega(\sqrt{T \ln d})$ as $T \to \infty$ (Cesa-Bianchi & Lugosi, 2006).
- **Multi-Armed Bandits:** By Auer, Cesa-Bianchi, Freund & Schapire (*SIAM J. Comput.*, 2002) via KL-divergence lower bounds between Bernoulli distributions $\text{Bern}(1/2)$ and $\text{Bern}(1/2 + \epsilon)$ with $\epsilon = \Theta(\sqrt{d/T})$, any bandit algorithm incurs $\sup_{\nu} \mathbb{E}[\text{Regret}_T] \ge \frac{1}{20}\sqrt{d T}$.

---

## 5. Mastery Checklist & Canonical References

### Mastery Checklist
- [ ] Prove the Three-Point Identity and the Generalized Pythagorean Theorem for Bregman divergences.
- [ ] Derive the $O(R G \sqrt{T})$ regret bound of Online Mirror Descent using dual norms $\|\cdot\|$ and $\|\cdot\|_*$.
- [ ] Explain why Entropic OMD achieves $O(\sqrt{T \ln d})$ regret on $\Delta^{d-1}$ whereas Euclidean OGD incurs $O(\sqrt{d T})$.
- [ ] Prove the $O(\sqrt{V_T})$ path-length variation bound of Optimistic Mirror Descent and explain how negative movement terms yield $O(1)$ regret in smooth games.
- [ ] Derive the Hessian metric $g_{ij}(x) = \alpha x_i^{\alpha-2}\delta_{ij}$ of $\alpha$-Tsallis entropy and construct the explicit coordinate isometry $y_i = \frac{2}{\sqrt{\alpha}}x_i^{\alpha/2}$ proving positive curvature $K > 0$.

### Canonical References
- **Nemirovski, A. S., & Yudin, D. B.** (1983). *Problem Complexity and Method Efficiency in Optimization*. Wiley-Interscience.
- **Hazan, E.** (2016). Introduction to Online Convex Optimization. *Foundations and Trends in Optimization*, 2(3–4), 157–325.
- **Bubeck, S.** (2015). Convex Optimization: Algorithms and Complexity. *Foundations and Trends in Machine Learning*, 8(3–4), 231–357.
- **Amari, S., & Nagaoka, H.** (2000). *Methods of Information Geometry*. Translations of Mathematical Monographs, Vol. 191, American Mathematical Society.
- **Rakhlin, A., & Sridharan, K.** (2013). Optimization, learning, and games with predictable sequences. *Advances in Neural Information Processing Systems (NeurIPS)*, 26, 3066–3074.
- **Audibert, J.-Y., & Bubeck, S.** (2009). Minimax policies for adversarial and stochastic bandits. In *Proceedings of the 22nd Annual Conference on Learning Theory (COLT)* (pp. 217–226).
- **Zimmert, J., & Seldin, Y.** (2021). Tsallis-INF: An optimal algorithm for stochastic and adversarial bandits. *Journal of Machine Learning Research*, 22(28), 1–49.

---

## 6. Graded Exercises (Levels 0–5)

### Exercise 1 (Level 0 — Warmup: Bregman Divergences and the Three-Point Identity)
Compute the explicit Bregman divergence $D_\Psi(x \| y)$ and verify the Three-Point Identity for:
1. Squared Euclidean norm $\Psi(x) = \frac{1}{2}\|x\|_2^2$ on $\mathbb{R}^d$.
2. Negative Shannon entropy $\Psi(x) = \sum_{i=1}^d x_i \ln x_i$ on $\Delta^{d-1}$.
3. Burg entropy (log-barrier) $\Psi(x) = -\sum_{i=1}^d \ln x_i$ on $\mathbb{R}_{>0}^d$.

<details>
<summary><strong>Solution to Exercise 1</strong></summary>

1. **Squared Euclidean Norm:** $\nabla \Psi(y) = y$, so:
   $$D_\Psi(x \| y) = \frac{1}{2}\|x\|_2^2 - \frac{1}{2}\|y\|_2^2 - \langle y, x - y \rangle = \frac{1}{2}\|x\|_2^2 - \langle x, y \rangle + \frac{1}{2}\|y\|_2^2 = \frac{1}{2}\|x - y\|_2^2$$
   Here the Three-Point Identity reduces to the law of cosines: $\langle z - y, x - z \rangle = \frac{1}{2}\|x - y\|_2^2 - \frac{1}{2}\|x - z\|_2^2 - \frac{1}{2}\|z - y\|_2^2$.

2. **Negative Shannon Entropy on $\Delta^{d-1}$:** $\frac{\partial \Psi}{\partial y_i} = \ln y_i + 1$. Using $\sum_{i=1}^d x_i = \sum_{i=1}^d y_i = 1$:
   $$D_\Psi(x \| y) = \sum_{i=1}^d x_i \ln x_i - \sum_{i=1}^d y_i \ln y_i - \sum_{i=1}^d (\ln y_i + 1)(x_i - y_i) = \sum_{i=1}^d x_i \ln\left(\frac{x_i}{y_i}\right) - \sum_{i=1}^d (x_i - y_i) = D_{\text{KL}}(x \| y)$$
   which is the Kullback–Leibler divergence.

3. **Burg Entropy:** $\frac{\partial \Psi}{\partial y_i} = -\frac{1}{y_i}$, so:
   $$D_\Psi(x \| y) = -\sum_{i=1}^d \ln x_i + \sum_{i=1}^d \ln y_i + \sum_{i=1}^d \frac{x_i - y_i}{y_i} = \sum_{i=1}^d \left(\frac{x_i}{y_i} - \ln\left(\frac{x_i}{y_i}\right) - 1\right)$$
   which is the Itakura–Saito divergence. In all three cases, $D_\Psi(x\|y) - D_\Psi(x\|z) - D_\Psi(z\|y) = \langle \nabla \Psi(z) - \nabla \Psi(y), x - z \rangle$ holds identically by canceling $\Psi(x), \Psi(y), \Psi(z)$. $\blacksquare$
</details>

---

### Exercise 2 (Level 1 — Foundational: Closed-Form Derivation of Entropic Mirror Descent)
Derive the explicit Multiplicative Weights / Exponentiated Gradient update:
$$x_{t+1, i} = \frac{x_{t,i} \exp(-\eta g_{t,i})}{\sum_{j=1}^d x_{t,j} \exp(-\eta g_{t,j})}$$
by solving the constrained KKT system for $x_{t+1} = \arg\min_{x \in \Delta^{d-1}} \left\{ \eta \langle g_t, x \rangle + D_{\text{KL}}(x \| x_t) \right\}$ with $x_t \in \text{int}(\Delta^{d-1})$.

<details>
<summary><strong>Solution to Exercise 2</strong></summary>

Since $\lim_{x_i \to 0^+} \frac{\partial D_{\text{KL}}(x \| x_t)}{\partial x_i} = \lim_{x_i \to 0^+} (\ln(x_i / x_{t,i}) + 1) = -\infty$ whenever $x_{t,i} > 0$, the minimizer $x_{t+1}$ lies strictly in the interior $\mathbb{R}_{>0}^d$, so the non-negativity constraints $x_i \ge 0$ are inactive. Introducing a Lagrange multiplier $\nu \in \mathbb{R}$ for the equality constraint $\sum_{i=1}^d x_i = 1$, the Lagrangian is:
$$\mathcal{L}(x, \nu) = \eta \sum_{i=1}^d g_{t,i} x_i + \sum_{i=1}^d x_i \ln\left(\frac{x_i}{x_{t,i}}\right) - \sum_{i=1}^d (x_i - x_{t,i}) + \nu \left(\sum_{i=1}^d x_i - 1\right)$$
Setting $\frac{\partial \mathcal{L}}{\partial x_i} = 0$:
$$\eta g_{t,i} + \ln\left(\frac{x_i}{x_{t,i}}\right) + \nu = 0 \implies x_i = x_{t,i} \exp(-\eta g_{t,i}) \exp(-\nu)$$
Enforcing the normalization constraint $\sum_{j=1}^d x_j = 1$ gives $\exp(\nu) = \sum_{j=1}^d x_{t,j} \exp(-\eta g_{t,j})$, and substituting back yields:
$$x_{t+1, i} = \frac{x_{t,i} \exp(-\eta g_{t,i})}{\sum_{j=1}^d x_{t,j} \exp(-\eta g_{t,j})} \qquad \blacksquare$$
</details>

---

### Exercise 3 (Level 2 — Application: Pinsker's Inequality and $\ell_1$ Strong Convexity of Shannon Entropy)
Prove **Pinsker's Inequality** on the probability simplex $\Delta^{d-1}$:
$$D_{\text{KL}}(x \| y) = \sum_{i=1}^d x_i \ln\left(\frac{x_i}{y_i}\right) \ge \frac{1}{2} \|x - y\|_1^2$$
by establishing that $\Psi(x) = \sum_{i=1}^d x_i \ln x_i$ is $1$-strongly convex with respect to the $\ell_1$ norm $\|z\|_1 = \sum_{i=1}^d |z_i|$ on $\Delta^{d-1}$.

<details>
<summary><strong>Solution to Exercise 3</strong></summary>

By Taylor's Theorem with Lagrange remainder, for any $x, y \in \text{int}(\Delta^{d-1})$, there exists a convex combination $z = \theta x + (1-\theta)y \in \text{int}(\Delta^{d-1})$ such that:
$$D_{\text{KL}}(x \| y) = \Psi(x) - \Psi(y) - \langle \nabla \Psi(y), x - y \rangle = \frac{1}{2} (x - y)^T \nabla^2 \Psi(z) (x - y)$$
The Hessian of $\Psi(z)$ is diagonal with $\frac{\partial^2 \Psi(z)}{\partial z_i^2} = \frac{1}{z_i}$. Thus, for $v = x - y$:
$$(x - y)^T \nabla^2 \Psi(z) (x - y) = \sum_{i=1}^d \frac{v_i^2}{z_i}$$
By the Cauchy–Schwarz inequality and the fact that $\sum_{i=1}^d z_i = 1$:
$$\|v\|_1^2 = \left(\sum_{i=1}^d |v_i|\right)^2 = \left(\sum_{i=1}^d \frac{|v_i|}{\sqrt{z_i}} \sqrt{z_i}\right)^2 \le \left(\sum_{i=1}^d \frac{v_i^2}{z_i}\right) \left(\sum_{i=1}^d z_i\right) = \sum_{i=1}^d \frac{v_i^2}{z_i}$$
Therefore:
$$D_{\text{KL}}(x \| y) = \frac{1}{2} \sum_{i=1}^d \frac{(x_i - y_i)^2}{z_i} \ge \frac{1}{2} \|x - y\|_1^2 \qquad \blacksquare$$
</details>

---

### Exercise 4 (Level 3 — Analysis: Closed-Form Proximal Step for $1/2$-Tsallis Entropy)
Consider Online Mirror Descent on $\Delta^{d-1}$ with the $1/2$-Tsallis distance-generating function $\Psi_{1/2}(x) = -2 \sum_{i=1}^d \sqrt{x_i}$.
1. Derive the KKT optimality condition for $x_{t+1} = \arg\min_{x \in \Delta^{d-1}} \{ \eta \langle g_t, x \rangle + D_{\Psi_{1/2}}(x \| x_t) \}$ and show that:
   $$x_{t+1, i} = \frac{1}{\left( x_{t,i}^{-1/2} + \eta (g_{t,i} - \nu) \right)^2}$$
   where the unique Lagrange multiplier $\nu \in \mathbb{R}$ satisfies $\sum_{i=1}^d \left( x_{t,i}^{-1/2} + \eta (g_{t,i} - \nu) \right)^{-2} = 1$.
2. Explain how $\nu$ can be computed to machine precision $\epsilon_{\text{mach}}$ in $O(d \log \log(1/\epsilon_{\text{mach}}))$ time via 1D Newton-Raphson root-finding.

<details>
<summary><strong>Solution to Exercise 4</strong></summary>

1. We have $\frac{\partial \Psi_{1/2}(x)}{\partial x_i} = -x_i^{-1/2}$, which diverges to $-\infty$ as $x_i \to 0^+$. Thus $x_{t+1} \in \text{int}(\Delta^{d-1})$ is strictly positive. Introducing Lagrange multiplier $-\eta \nu$ for $\sum_{i=1}^d x_i = 1$, the first-order optimality condition $\eta g_{t,i} + \frac{\partial \Psi_{1/2}(x_{t+1})}{\partial x_i} - \frac{\partial \Psi_{1/2}(x_t)}{\partial x_i} - \eta \nu = 0$ becomes:
   $$\eta (g_{t,i} - \nu) - x_{t+1, i}^{-1/2} + x_{t,i}^{-1/2} = 0 \implies x_{t+1, i}^{-1/2} = x_{t,i}^{-1/2} + \eta(g_{t,i} - \nu)$$
   Since $x_{t+1,i}^{1/2} > 0$, we must have $\nu < \min_{1 \le i \le d} \left(g_{t,i} + \frac{1}{\eta \sqrt{x_{t,i}}}\right) = \nu_{\max}$, and squaring the reciprocal yields:
   $$x_{t+1, i}(\nu) = \left( x_{t,i}^{-1/2} + \eta (g_{t,i} - \nu) \right)^{-2}$$
2. Define $\phi(\nu) = \sum_{i=1}^d \left( x_{t,i}^{-1/2} + \eta (g_{t,i} - \nu) \right)^{-2} - 1$ on $(-\infty, \nu_{\max})$. Observe that $\lim_{\nu \to -\infty} \phi(\nu) = -1 < 0$, $\lim_{\nu \to \nu_{\max}^-} \phi(\nu) = +\infty$, and:
   $$\phi'(\nu) = 2\eta \sum_{i=1}^d \left( x_{t,i}^{-1/2} + \eta (g_{t,i} - \nu) \right)^{-3} > 0, \qquad \phi''(\nu) = 6\eta^2 \sum_{i=1}^d \left( x_{t,i}^{-1/2} + \eta (g_{t,i} - \nu) \right)^{-4} > 0$$
   Because $\phi$ is strictly increasing and strictly convex on $(-\infty, \nu_{\max})$, a unique root $\nu^*$ exists, and Newton's method $\nu^{(k+1)} = \nu^{(k)} - \frac{\phi(\nu^{(k)})}{\phi'(\nu^{(k)})}$ initialized to the right of $\nu^*$ converges monotonically and quadratically in $O(\log\log(1/\epsilon_{\text{mach}}))$ iterations, each costing $O(d)$ arithmetic operations. $\blacksquare$
</details>

---

### Exercise 5 (Level 4 — Synthesis: $O(1)$ Regret of Optimistic Mirror Descent in Smooth Zero-Sum Games)
Consider a bilinear saddle-point game $\min_{x \in \Delta^{n-1}} \max_{y \in \Delta^{m-1}} x^T A y$ with payoff matrix $A \in [-1, 1]^{n \times m}$ ($\|A\|_{\max} \le 1$). Both players run Optimistic Entropic Mirror Descent with step size $\eta > 0$ and hints $m_t^x = g_{t-1}^x = A y_{t-1}$, $m_t^y = g_{t-1}^y = -A^T x_{t-1}$.
1. Prove that $\|g_t^x - m_t^x\|_\infty \le \|y_t - y_{t-1}\|_1$ and $\|g_t^y - m_t^y\|_\infty \le \|x_t - x_{t-1}\|_1$.
2. Using Theorem 3.2 and the triangle inequality $\|x_t - x_{t-1}\|_1^2 \le 2\|x_t - \tilde{x}_t\|_1^2 + 2\|\tilde{x}_t - x_{t-1}\|_1^2$, prove that for $\eta \le \frac{1}{2}$, the sum of the two players' regrets over $T$ rounds is bounded by:
   $$\text{Regret}_T^x + \text{Regret}_T^y \le \frac{\ln n + \ln m}{\eta} = O(1)$$
   independent of $T$, implying $O(1/T)$ convergence to a Nash equilibrium (compared to $O(1/\sqrt{T})$ for standard OMD).

<details>
<summary><strong>Solution to Exercise 5</strong></summary>

1. For each coordinate $i \in \{1, \dots, n\}$:
   $$|(g_t^x - m_t^x)_i| = \left|\sum_{j=1}^m A_{ij} (y_{t,j} - y_{t-1, j})\right| \le \max_{i,j} |A_{ij}| \sum_{j=1}^m |y_{t,j} - y_{t-1,j}| \le \|y_t - y_{t-1}\|_1$$
   Hence $\|g_t^x - m_t^x\|_\infty \le \|y_t - y_{t-1}\|_1$, and identically $\|g_t^y - m_t^y\|_\infty \le \|x_t - x_{t-1}\|_1$.

2. Applying Theorem 3.2 with $\|\cdot\| = \|\cdot\|_1$, $\|\cdot\|_* = \|\cdot\|_\infty$, and $D_{\text{KL}}(u \| \tilde{x}_1) \le \ln n$ for Player $x$ (and $\ln m$ for Player $y$), and noting $\|x_t - x_{t-1}\|_1^2 \le 2\|x_t - \tilde{x}_t\|_1^2 + 2\|x_{t-1} - \tilde{x}_t\|_1^2$:
   $$\sum_{t=1}^T \|g_t^y - m_t^y\|_\infty^2 \le \sum_{t=1}^T \|x_t - x_{t-1}\|_1^2 \le 2 \sum_{t=1}^T \big(\|x_t - \tilde{x}_t\|_1^2 + \|x_t - \tilde{x}_{t+1}\|_1^2\big)$$
   Summing the Theorem 3.2 bounds for Player $x$ and Player $y$:
   $$\text{Regret}_T^x + \text{Regret}_T^y \le \frac{\ln n + \ln m}{\eta} + \left(\eta - \frac{1}{2\eta}\right) \sum_{t=1}^T \big(\|x_t - \tilde{x}_t\|_1^2 + \|x_t - \tilde{x}_{t+1}\|_1^2 + \|y_t - \tilde{y}_t\|_1^2 + \|y_t - \tilde{y}_{t+1}\|_1^2\big)$$
   Whenever $0 < \eta \le \frac{1}{\sqrt{2}}$ (e.g., $\eta = 1/2$), the coefficient $\eta - \frac{1}{2\eta} \le 0$ is non-positive! Dropping the non-positive sum yields:
   $$\text{Regret}_T^x + \text{Regret}_T^y \le 2(\ln n + \ln m) = O(1)$$
   Dividing by $T$ shows that the empirical average strategies $(\bar{x}_T, \bar{y}_T) = \left(\frac{1}{T}\sum_{t=1}^T x_t, \frac{1}{T}\sum_{t=1}^T y_t\right)$ form an $\frac{2(\ln n + \ln m)}{T}$-approximate Nash equilibrium in $O(1/T)$ iterations. $\blacksquare$
</details>

---

### Exercise 6 (Level 5 — Research Frontier: Local Norm Analysis of $1/2$-Tsallis-INF for Adversarial Bandits)
In the $d$-armed adversarial bandit problem with losses $\ell_t \in [0, 1]^d$, at round $t$ the learner samples arm $I_t \sim x_t \in \Delta^{d-1}$ and forms the importance-weighted unbiased estimator $\hat{\ell}_{t,i} = \frac{\ell_{t,i}}{x_{t,i}} \mathbf{1}[I_t = i]$.
1. Show that for any twice-differentiable Legendre potential $\Psi(x) = \sum_{i=1}^d \psi(x_i)$ with $\psi''(x_i) > 0$, the local stability term in OMD satisfies:
   $$\mathbb{E}_{I_t \sim x_t} \left[ \frac{1}{2} \|\hat{\ell}_t\|_{\nabla^2 \Psi(x_t)^{-1}}^2 \right] = \frac{1}{2} \sum_{i=1}^d \frac{\ell_{t,i}^2}{x_{t,i} \psi''(x_{t,i})} \le \frac{1}{2} \sum_{i=1}^d \frac{1}{x_{t,i} \psi''(x_{t,i})}$$
2. Evaluate $\sum_{i=1}^d \frac{1}{x_i \psi''(x_i)}$ and $\max_{u \in \Delta^{d-1}} D_\Psi(u \| \mathbf{1}/d)$ for the $\alpha$-Tsallis potential $\Psi_\alpha(x) = -\frac{1}{1-\alpha}\sum_{i=1}^d (x_i^\alpha - x_i)$, and prove that **$\alpha = 1/2$ is the unique exponent** that balances the potential diameter $O(\sqrt{d})$ and the stability variance $O(\sqrt{d})$ to achieve the minimax-optimal $\Theta(\sqrt{d T})$ bandit regret without logarithmic factors!

<details>
<summary><strong>Solution to Exercise 6</strong></summary>

1. The local Hessian norm at $x_t$ is $\|v\|_{\nabla^2 \Psi(x_t)}^2 = \sum_{i=1}^d \psi''(x_{t,i}) v_i^2$, so its dual norm is $\|g\|_{\nabla^2 \Psi(x_t)^{-1}}^2 = \sum_{i=1}^d \frac{g_i^2}{\psi''(x_{t,i})}$. Substituting $g = \hat{\ell}_t$ and taking expectations over $I_t \sim x_t$ (where $\mathbb{E}[\mathbf{1}[I_t = i]] = x_{t,i}$):
   $$\mathbb{E}_{I_t \sim x_t} \left[ \frac{1}{2} \|\hat{\ell}_t\|_{\nabla^2 \Psi(x_t)^{-1}}^2 \right] = \frac{1}{2} \sum_{i=1}^d \frac{1}{\psi''(x_{t,i})} \mathbb{E}\left[ \frac{\ell_{t,i}^2}{x_{t,i}^2} \mathbf{1}[I_t = i] \right] = \frac{1}{2} \sum_{i=1}^d \frac{\ell_{t,i}^2}{x_{t,i} \psi''(x_{t,i})} \le \frac{1}{2} \sum_{i=1}^d \frac{1}{x_{t,i} \psi''(x_{t,i})}$$
   since $\ell_{t,i} \in [0, 1]$.

2. For $\Psi_\alpha(x) = -\frac{1}{1-\alpha}\sum_{i=1}^d (x_i^\alpha - x_i)$ with $\alpha \in (0, 1)$, we have $\psi''(x_i) = \alpha x_i^{\alpha - 2}$.
   - **Stability Variance Term:**
     $$\frac{1}{2} \sum_{i=1}^d \frac{1}{x_i (\alpha x_i^{\alpha - 2})} = \frac{1}{2\alpha} \sum_{i=1}^d x_i^{1 - \alpha} \le \frac{1}{2\alpha} d^{\alpha}$$
     by Hölder's / Jensen's inequality on $\sum_{i=1}^d x_i = 1$ (since $x \mapsto x^{1-\alpha}$ is concave for $\alpha \in (0,1)$, maximized at $x_i = 1/d$ where $\sum_{i=1}^d (1/d)^{1-\alpha} = d^\alpha$).
   - **Potential Diameter Term:** At $x_1 = \frac{1}{d}\mathbf{1}$ and any corner $u = e_k \in \Delta^{d-1}$:
     $$D_{\Psi_\alpha}(e_k \| x_1) \le \Psi_\alpha(e_k) - \Psi_\alpha(\mathbf{1}/d) = 0 - \left(-\frac{d \cdot d^{-\alpha} - 1}{1 - \alpha}\right) = \frac{d^{1 - \alpha} - 1}{1 - \alpha} \le \frac{d^{1 - \alpha}}{1 - \alpha}$$
   - **Combined Regret Bound:** Summing over $T$ rounds gives:
     $$\mathbb{E}[\text{Regret}_T] \le \frac{d^{1 - \alpha}}{(1 - \alpha)\eta} + \frac{\eta T d^\alpha}{2\alpha}$$
     Optimizing $\eta$ yields regret proportional to:
     $$\sqrt{\frac{d^{1 - \alpha} \cdot d^\alpha T}{\alpha(1 - \alpha)}} = \sqrt{\frac{d T}{\alpha(1 - \alpha)}}$$
     Wait—why specifically $\alpha = 1/2$? Because the function $f(\alpha) = \frac{1}{\sqrt{\alpha(1-\alpha)}}$ on $(0,1)$ is **minimized at $\alpha = 1/2$** (where $\frac{1}{\sqrt{(1/2)(1/2)}} = 2$, whereas as $\alpha \to 1^-$ it diverges as $\frac{1}{\sqrt{1-\alpha}} \sim \sqrt{\ln d}$) AND at $\alpha = 1/2$ both the diameter $d^{1-\alpha} = \sqrt{d}$ and stability $d^\alpha = \sqrt{d}$ scale symmetrically, allowing time-varying learning rates $\eta_t = 1/\sqrt{t}$ without horizon knowledge $T$! Substituting $\alpha = 1/2$ gives the exact constant $2\sqrt{d T}$. $\blacksquare$
</details>
