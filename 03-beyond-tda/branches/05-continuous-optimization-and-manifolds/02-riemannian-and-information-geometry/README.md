# Sub-Branch 05.2: Riemannian and Information Geometry

**Parent Branch**: [`../`](../README.md) (Continuous Optimization and Manifolds)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Many modern optimization problems feature intrinsic geometric constraints that cannot be naturally treated in Euclidean space:
- Orthogonality constraints: $X \in \mathbb{R}^{n \times p}$ with $X^\top X = I_p$ (the **Stiefel manifold** $\text{St}(p, n)$).
- Subspace invariance: sets of $p$-dimensional linear subspaces of $\mathbb{R}^n$ (the **Grassmann manifold** $\text{Gr}(p, n)$).
- Symmetric positive-definite matrices: covariance estimation on the SPD cone under affine-invariant metrics.
- Probability density estimation: families of probability distributions under the Fisher-Rao information metric.

---

## 2. Mathematical Formalization

### 2.1 Riemannian Gradient Descent (RGD)
Let $(\mathcal{M}, g)$ be a smooth Riemannian manifold with Riemannian metric $g_x(u, v) = \langle u, v \rangle_x$.
For a smooth objective $f: \mathcal{M} \to \mathbb{R}$:
1. The **Riemannian gradient** $\text{grad} f(x) \in T_x \mathcal{M}$ is the unique tangent vector satisfying:
   $$\langle \text{grad} f(x), \xi \rangle_x = D f(x)[\xi] \quad \forall \xi \in T_x \mathcal{M}$$
2. A **retraction** $R_x: T_x \mathcal{M} \to \mathcal{M}$ maps a tangent step back onto the manifold surface, smoothly approximating the geodesic exponential map $\text{Exp}_x$:
   $$R_x(0) = x, \quad D R_x(0) = \text{id}_{T_x \mathcal{M}}$$
3. The RGD update is:
   $$x_{k+1} = R_{x_k}(-\eta \cdot \text{grad} f(x_k))$$

For the Stiefel manifold $\text{St}(p, n)$, a standard retraction is the matrix polar decomposition: $R_X(V) = (X + V)(I + V^\top V)^{-1/2}$, or via thin QR decomposition: $R_X(V) = \text{qf}(X + V)$.

### 2.2 Information Geometry & Amari's Natural Gradient
Let $\{p_\theta : \theta \in \Theta\}$ be a parametric statistical family. The Fisher Information Matrix is:
$$F(\theta) = \mathbb{E}_{x \sim p_\theta} \left[ \nabla_\theta \ln p_\theta(x) \, (\nabla_\theta \ln p_\theta(x))^\top \right]$$
Amari proved that $F(\theta)$ is the unique Riemannian metric on the space of probability distributions that is invariant under coordinate reparameterizations.
The **Natural Gradient** step is:
$$\tilde{\nabla}_\theta \mathcal{L}(\theta) = F(\theta)^{-1} \nabla_\theta \mathcal{L}(\theta)$$
which optimizes along the path of steepest descent in distribution space (measured by Kullback-Leibler divergence), invariant to parameter scaling.

---

## 3. Enterprise Applications

- **Computer Vision & 3D Pose Estimation**: SLAM algorithms optimizing rotations on the Lie group $\text{SO}(3)$ and rigid motions on $\text{SE}(3)$.
- **Reinforcement Learning Policy Gradients (TRPO / Natural Actor-Critic)**: Constraining policy updates via Fisher information to prevent catastrophic policy collapse.
