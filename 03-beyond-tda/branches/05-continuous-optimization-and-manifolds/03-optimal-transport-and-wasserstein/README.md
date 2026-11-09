# Sub-Branch 05.3: Optimal Transport and Wasserstein Spaces

**Parent Branch**: [`../`](../README.md) (Continuous Optimization and Manifolds)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Optimal transport (OT) studies the geometry of probability distributions. Originally formulated by Gaspard Monge in 1781 to minimize the physical effort of moving earth ("déblais et remblais"), Leonid Kantorovich (1942) relaxed the problem into a convex linear program over joint probability couplings. OT defines the **Wasserstein distance** (earth mover's distance), which captures geometric shifts and metric differences between distributions where standard divergences (e.g. KL divergence or Total Variation) fail or yield infinite values.

---

## 2. Mathematical Formalization

### 2.1 Kantorovich Duality
Let $\mu$ and $\nu$ be probability measures on metric spaces $\mathcal{X}, \mathcal{Y}$, and $c(x, y)$ the transport cost.
The primal problem is:
$$W_c(\mu, \nu) = \inf_{\pi \in \Pi(\mu, \nu)} \int_{\mathcal{X} \times \mathcal{Y}} c(x, y) \, d\pi(x, y)$$
where $\Pi(\mu, \nu)$ is the set of couplings with marginals $\mu$ and $\nu$.

**Theorem (Kantorovich Duality).**
$$W_c(\mu, \nu) = \sup_{(\phi, \psi) \in \Phi_c} \left\{ \int_{\mathcal{X}} \phi(x) \, d\mu(x) + \int_{\mathcal{Y}} \psi(y) \, d\nu(y) \right\}$$
where $\Phi_c = \{(\phi, \psi) : \phi(x) + \psi(y) \le c(x, y) \; \forall x, y\}$.
When $c(x, y) = \|x - y\|$, Kantorovich-Rubinstein duality implies:
$$W_1(\mu, \nu) = \sup_{\|\phi\|_{\text{Lip}} \le 1} \int (\phi(x) \, d\mu(x) - \phi(y) \, d\nu(y))$$

### 2.2 Sinkhorn's Algorithm (Cuturi 2013)
Adding entropy regularization $\gamma H(P)$ leads to:
$$\min_{P \in U(\mu, \nu)} \langle P, C \rangle - \gamma H(P) = \min_{P \in U(\mu, \nu)} \gamma D_{\text{KL}}(P \parallel \exp(-C / \gamma))$$
The solution has the factorized form $P^* = \text{diag}(u) K \text{diag}(v)$ with Gibbs kernel $K = \exp(-C / \gamma)$.
The scaling vectors are updated via alternating projections:
$$u \leftarrow \frac{\mu}{K v}, \quad v \leftarrow \frac{\nu}{K^\top u}$$
Sinkhorn iterations are parallelizable on GPUs and converge at a geometric rate $O(\log(1/\varepsilon))$ to an approximate transport coupling.

### 2.3 Wasserstein Gradient Flows (JKO Scheme)
Jordan, Kinderlehrer, and Otto (1998) showed that the Fokker-Planck equation $\partial_t \rho = \nabla \cdot (\rho \nabla V) + \beta^{-1} \Delta \rho$ is mathematically equivalent to the steepest descent gradient flow of the free energy functional $\mathcal{F}(\rho) = \int V \rho + \beta^{-1} \int \rho \ln \rho$ on the metric space of probability distributions endowed with the $W_2$ Wasserstein metric!

---

## 3. Enterprise Applications

- **Single-Cell Developmental Biology (Waddington-OT)**: Reconstructing cell fate differentiation trajectories across temporal timepoints using entropic optimal transport.
- **Generative AI & Image Synthesis (Wasserstein GANs & Diffusion Models)**: Minimizing 1-Wasserstein distances between generated and ground-truth data distributions to avoid mode collapse.
