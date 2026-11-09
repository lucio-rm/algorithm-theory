# Hints: Cognitive Science and Reinforcement Learning (Stage 03 — Branch 13)

---

### Exercise 1: Discrete Hopfield Networks and Lyapunov Energy
- **Hint 1 (Structural Insight)**: The energy change caused by flipping $s_i \to s_i'$ is $\Delta E = E(s') - E(s) = -\sum_{j \ne i} W_{ij} (s_i' - s_i) s_j = -(s_i' - s_i) h_i$.
- **Hint 2 (Sign Verification)**: If $h_i \ge 0$, then $s_i' = +1$, so $\Delta s_i = (1 - s_i) \ge 0$. Hence $\Delta E = -(1 - s_i) h_i \le 0$. If $h_i < 0$, then $s_i' = -1$, so $\Delta s_i = (-1 - s_i) \le 0$. Hence $\Delta E = -(-1 - s_i) h_i \le 0$.
- **Hint 3 (Hebbian Storage)**: When memory vectors $\xi^\mu$ are mutually orthogonal ($\sum_i \xi_i^\mu \xi_i^\nu = 0$ for $\mu \ne \nu$), the local field at memory state $\xi^\mu$ is $h_i = \xi_i^\mu$, making every stored pattern an exact fixed point.

---

### Exercise 2: The Bellman Optimality Operator and Banach Contraction
- **Hint 1 (Structural Insight)**: For any functions $f, g$, $|\max_a f(a) - \max_a g(a)| \le \max_a |f(a) - g(a)|$.
- **Hint 2 (Infinity Norm Bound)**:
  $|(T V_1)(s) - (T V_2)(s)| \le \max_a \gamma \sum_{s'} P(s' \mid s, a) |V_1(s') - V_2(s')| \le \gamma \|V_1 - V_2\|_\infty \sum_{s'} P(s' \mid s, a) = \gamma \|V_1 - V_2\|_\infty$.
- **Hint 3 (Geometric Convergence)**: Taking the supremum over $s \in \mathcal{S}$ proves $\|T V_1 - T V_2\|_\infty \le \gamma \|V_1 - V_2\|_\infty$. Since $\gamma < 1$, the Banach Fixed-Point Theorem guarantees geometric convergence of value iteration.

---

### Exercise 3: The EXP3 Adversarial Multi-Armed Bandit
- **Hint 1 (Structural Insight)**: Conditioning on history $\mathcal{F}_{t-1}$, $\mathbb{E}[\hat{x}_{i,t}] = p_{i,t} \cdot \frac{x_{i,t}}{p_{i,t}} + (1 - p_{i,t}) \cdot 0 = x_{i,t}$, proving the estimator is strictly unbiased.
- **Hint 2 (Potential Function)**: Track the potential $W_t = \sum_{i=1}^K w_{i,t}$. Expand $W_{t+1} / W_t = \sum_i \frac{w_{i,t}}{W_t} \exp(\frac{\gamma \hat{x}_{i,t}}{K}) \le 1 + \frac{\gamma}{K} \sum_i p_{i,t} \hat{x}_{i,t} + \frac{(e-2)\gamma^2}{K^2} \sum_i p_{i,t} \hat{x}_{i,t}^2$.
- **Hint 3 (Regret Bound)**: Taking logarithms and telescoping from $t=1$ to $T$ bounds $\sum_t \hat{x}_{i,t} - \sum_t \sum_j p_{j,t} \hat{x}_{j,t}$. Optimizing $\gamma = \sqrt{\frac{K \ln K}{(e-1)T}}$ yields $O(\sqrt{T K \ln K})$ expected regret.

---

### Exercise 4: Modern Hopfield Networks and Transformer Attention
- **Hint 1 (Structural Insight)**: The gradient of the log-sum-exp term is $\nabla_s \mathrm{lse}(\beta X^T s) = \beta X \cdot \mathrm{softmax}(\beta X^T s)$.
- **Hint 2 (Gradient Step)**: Setting the updated state to the unnormalized gradient $s^{(t+1)} = \frac{1}{\beta} \nabla_s \mathrm{lse}(\beta X^T s)$ directly recovers the update $s^{(t+1)} = X \cdot \mathrm{softmax}(\beta X^T s^{(t)})$.
- **Hint 3 (Attention Correspondence)**: In self-attention, for a query token $q_i$, $\mathrm{Attention}(q_i, K, V) = \sum_j \mathrm{softmax}\left(\frac{q_i k_j^T}{\sqrt{d}}\right) v_j$. Setting $K = V = X^T$ and $q_i = s^T$ with $\beta = 1/\sqrt{d}$ shows exact structural identity.

---

### Exercise 5: Tabular Q-Learning Convergence
- **Hint 1 (Structural Insight)**: Write the TD-update as $Q_{t+1}(s, a) = (1 - \alpha_t) Q_t(s, a) + \alpha_t [R + \gamma \max_{a'} Q_t(s', a')]$. This is a convex combination of the current estimate and a noisy Bellman sample.
- **Hint 2 (Stochastic Contraction)**: Define error $\Delta_t(s, a) = Q_t(s, a) - Q^*(s, a)$. The noise term $w_t = R + \gamma \max_{a'} Q_t(s', a') - (T Q_t)(s, a)$ has zero mean conditioned on $\mathcal{F}_t$.
- **Hint 3 (Robbins-Monro Lemma)**: Because the underlying operator $T$ is a $\gamma$-contraction and variance is bounded, the Robbins-Monro conditions guarantee $\lim_{t \to \infty} \|\Delta_t\|_\infty = 0$ almost surely.

---

### Exercise 6: Maximum Entropy Inverse Reinforcement Learning
- **Hint 1 (Structural Insight)**: The Lagrangian of the constrained optimization problem is:
  $\mathcal{L}(\theta) = -\sum_\tau P(\tau) \ln P(\tau) + \theta^T \left( \hat{\mu}_{\mathcal{D}} - \sum_\tau P(\tau) \mu_\tau \right) - \lambda \left(\sum_\tau P(\tau) - 1\right)$.
- **Hint 2 (Gibbs Form)**: Setting $\frac{\partial \mathcal{L}}{\partial P(\tau)} = -\ln P(\tau) - 1 - \theta^T \mu_\tau - \lambda = 0$ yields $P(\tau) \propto \exp(\theta^T \mu_\tau) = \exp(\sum_t R_\theta(s_t))$.
- **Hint 3 (Gradient Computation)**: Differentiating the log-likelihood $\ln P(\mathcal{D} \mid \theta) = \sum_{\tau \in \mathcal{D}} \theta^T \mu_\tau - |\mathcal{D}| \ln Z(\theta)$ directly gives $\hat{\mu}_{\mathcal{D}} - \mathbb{E}[\mu_\tau]$.

---

### Exercise 7: Sample-Efficient Learning in Observable POMDPs
- **Hint 1 (Structural Insight)**: In an observable POMDP, future observation distributions conditioned on history depend only on the underlying latent state through full-rank emission matrix $O$.
- **Hint 2 (Invertibility)**: Because $O \in \mathbb{R}^{|\mathcal{O}| \times |\mathcal{S}|}$ has $\sigma_{\min}(O) \ge \alpha > 0$, the pseudo-inverse $O^\dagger = (O^T O)^{-1} O^T$ stably recovers latent state expectations from observable emission frequencies.
- **Hint 3 (Operator View)**: Observable Operator Models (OOMs) replace belief states with normalized observable vectors $v_t \in \mathbb{R}^{|\mathcal{S}|}$, enabling spectral learning algorithms with polynomial sample complexity.
