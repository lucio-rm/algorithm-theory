# Student Exercise Workspace: Continuous Optimization & Information Geometry

**Branch**: Multiverse Branch 11 (`OPT`)  
**Primary Monograph**: [`11-continuous-optimization-and-information-geometry.md`](../../../03-beyond-tda/branches/11-continuous-optimization-and-information-geometry.md)  
**Nexus Point on Sacred Spine**: Stage 01, Topic 05 (Linear Programming & Polyhedra)  
**Status**: Ready for Student Work  

---

## Instructions
Work through each of the 6 graded exercises below in your personal study notebook or directly in this file. Write out your Hessian evaluations, Riemannian gradient derivations, and Wasserstein gradient flow proofs. Once completed, compare your derivations against Section 7 of [`11-continuous-optimization-and-information-geometry.md`](../../../03-beyond-tda/branches/11-continuous-optimization-and-information-geometry.md).

---

## Exercise 1 (Level 0 — Warmup: Verification of Self-Concordance for Logarithmic Barrier)
*Topic: Nesterov-Nemirovski Interior-Point Foundations*

### Problem Statement
Let $Q = \{x \in \mathbb{R}^n : a_i^T x < b_i, i = 1, \dots, m\}$. Define $F(x) = -\sum_{i=1}^m \ln(b_i - a_i^T x)$.
1. Compute the gradient $\nabla F(x)$ and Hessian $\nabla^2 F(x)$.
2. Prove that $F$ is a standard self-concordant barrier parameter $\nu = m$:
   $$|D^3 F(x)[h, h, h]| \le 2 \|h\|_{\nabla^2 F(x)}^3$$

### My Derivation & Proof Scratchpad
```markdown
[Write your directional derivative calculations and Cauchy-Schwarz bound here]
```

---

## Exercise 2 (Level 1 — Foundational: Damped Newton Step Contraction)
*Topic: Affine-Invariant Newton Decrement & Quadratic Convergence*

### Problem Statement
Let $\lambda(x) = \sqrt{\nabla f(x)^T [\nabla^2 f(x)]^{-1} \nabla f(x)}$ be the Newton decrement of a self-concordant function $f$.
Define the damped Newton step $x_+ = x - \frac{1}{1 + \lambda(x)} [\nabla^2 f(x)]^{-1} \nabla f(x)$.
1. Prove that $f(x_+) \le f(x) - \omega(\lambda(x))$ where $\omega(t) = t - \ln(1 + t)$.
2. Conclude quadratic convergence $\lambda(x_+) \le 2 \lambda(x)^2$ when $\lambda(x) < 1/4$.

### My Derivation & Proof Scratchpad
```markdown
[Write your integral bound and quadratic contraction proof here]
```

---

## Exercise 3 (Level 2 — Application: Riemannian Gradient and QR Retraction on the Stiefel Manifold)
*Topic: Optimization on Smooth Matrix Manifolds*

### Problem Statement
Consider the Stiefel manifold $\mathrm{St}(p, n) = \{X \in \mathbb{R}^{n \times p} : X^T X = I_p\}$ under canonical inner product $\langle A, B \rangle = \operatorname{tr}(A^T B)$.
1. Formulate the tangent space $T_X \mathrm{St}(p, n)$ and show the orthogonal projection $\mathcal{P}_X(Z) = Z - X \operatorname{sym}(X^T Z)$.
2. Derive the Riemannian gradient $\operatorname{grad} f(X)$ in terms of the Euclidean gradient $\nabla f(X)$.
3. Formulate the QR retraction $R_X(\xi) = \mathrm{qf}(X + \xi)$.

### My Derivation & Proof Scratchpad
```markdown
[Write your tangent space projection and QR retraction formula here]
```

---

## Exercise 4 (Level 3 — Analysis: Mirror Descent via the Bregman Three-Point Identity)
*Topic: Non-Euclidean First-Order Methods*

### Problem Statement
Let $D_\psi(x, y) = \psi(x) - \psi(y) - \langle \nabla \psi(y), x - y \rangle$ be the Bregman divergence.
1. State and prove the Bregman Three-Point Identity:
   $$D_\psi(x, y) + D_\psi(y, z) - D_\psi(x, z) = \langle \nabla \psi(z) - \nabla \psi(y), x - y \rangle$$
2. Prove the $O(1/\sqrt{T})$ convergence rate of Mirror Descent on non-smooth convex objectives.

### My Derivation & Proof Scratchpad
```markdown
[Write your telescoping proof and convergence bound here]
```

---

## Exercise 5 (Level 4 — Synthesis: Natural Gradient as Steepest Descent under Infinitesimal KL Divergence)
*Topic: Amari Information Geometry & Fisher Information Metric*

### Problem Statement
Let $\mathcal{S} = \{p_\theta : \theta \in \Theta\}$ be a parametric statistical manifold.
1. Prove that the second-order Taylor expansion of $D_{\mathrm{KL}}(p_\theta \| p_{\theta + d\theta}) = \frac{1}{2} d\theta^T I(\theta) d\theta + O(\|d\theta\|^3)$ where $I(\theta)$ is the Fisher Information Matrix.
2. Prove that the steepest descent direction under constraint $D_{\mathrm{KL}}(p_\theta \| p_{\theta + d\theta}) = \epsilon$ is proportional to $\tilde{\nabla} \mathcal{L}(\theta) = I(\theta)^{-1} \nabla \mathcal{L}(\theta)$.

### My Derivation & Proof Scratchpad
```markdown
[Write your Fisher matrix expansion and Lagrange multiplier derivation here]
```

---

## Exercise 6 (Level 5 — Research Frontier: Fokker–Planck as the $W_2$-Wasserstein Gradient Flow of Free Energy)
*Topic: Otto Calculus & Jordan-Kinderlehrer-Otto (JKO) Scheme*

### Problem Statement
Endow the space of probability distributions $\mathcal{P}_2(\mathbb{R}^d)$ with the 2-Wasserstein metric $W_2$.
Define the free energy functional $\mathcal{F}(\rho) = \int \rho(x) V(x) dx + \sigma^2 \int \rho(x) \ln \rho(x) dx$.
1. Show that the first variation is $\frac{\delta \mathcal{F}}{\delta \rho} = V(x) + \sigma^2 (\ln \rho(x) + 1)$.
2. Prove via the continuity equation $\partial_t \rho - \nabla \cdot (\rho v) = 0$ that the Wasserstein gradient flow $\partial_t \rho = \nabla \cdot (\rho \nabla \frac{\delta \mathcal{F}}{\delta \rho})$ recovers the Fokker-Planck equation:
   $$\partial_t \rho = \nabla \cdot (\rho \nabla V) + \sigma^2 \Delta \rho$$

### My Derivation & Proof Scratchpad
```markdown
[Write your Otto calculus derivation and continuity equation connection here]
```
