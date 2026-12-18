# Inverse Reinforcement Learning and Maximum Entropy Frameworks

## 1. Foundational Overview & Connection to Theory of Algorithms

In forward Reinforcement Learning (RL) and dynamic programming ([`01-core-tda/dynamic-programming/`](../../01-core-tda/dynamic-programming/README.md)), an algorithm is given an environment model and an explicit reward function $R(s, a)$, seeking an optimal policy:
$$\pi^* = \arg\max_{\pi} \mathbb{E}\left[ \sum_{t=0}^\infty \gamma^t R(s_t, a_t) \right]$$

However, in many real-world domains (autonomous driving, clinical decision-making, robotic locomotion, and economic mechanism design), specifying a handcrafted scalar reward function that does not induce perverse incentive hacking is notoriously difficult. **Inverse Reinforcement Learning (IRL)**, pioneered by **Stuart Russell (1998)** and formalised by **Andrew Ng & Stuart Russell (2000)**, inverts this formulation:
> **The Inverse Problem**: Given the environment dynamics (or trajectory samples) and an ensemble of demonstrated expert trajectories $\mathcal{D}_E = \{\tau_1, \tau_2, \dots, \tau_m\}$, recover the underlying reward function $R^*(s, a)$ that the expert was implicitly optimizing.

```mermaid
flowchart LR
    subgraph Forward RL
        M1["MDP \\ (S, A, P, R, gamma)"] -->|"Value / Policy Iteration"| P1["Optimal Policy pi*"]
    end
    subgraph Inverse RL
        D1["Expert Demonstrations D_E"] & T1["Dynamics P(s' | s, a)"] -->|"Inverse RL (MaxEnt / LP)"| R1["Recovered Reward R_theta(s, a)"]
        R1 -->|"Forward Solver"| P2["Imitated Policy pi_theta"]
    end
```

### Core Algorithmic Challenges

1. **Reward Ambiguity & Degeneracy**: The inverse problem is fundamentally ill-posed. The trivial degenerate reward function $R(s, a) \equiv 0$ makes *every* possible policy optimal. More generally, infinite families of reward functions yield the identical optimal policy.
2. **Reward Shaping Invariance (Ng, Harada & Russell, 1999)**: Any potential-based transformation $R'(s, a, s') = R(s, a, s') + \gamma \Phi(s') - \Phi(s)$ leaves the set of optimal policies strictly invariant.
3. **Suboptimality & Bounded Rationality**: Real human experts do not follow perfectly deterministic optimal policies; they exhibit stochastic noise, perceptual errors, and bounded rationality.
4. **Maximum Entropy Principle (Ziebart et al., 2008)**: To resolve ambiguity without making arbitrary assumptions, **Brian Ziebart et al. (AAAI 2008)** invoked **Jaynes' Principle of Maximum Entropy** ([`03-beyond-tda/branches/08-information-theory-and-coding/`](../branches/08-information-theory-and-coding/README.md)). Under MaxEnt IRL, the probability of an expert trajectory is proportional to the exponential of its accumulated reward:
   $$P(\tau \mid \theta) = \frac{1}{Z(\theta)} \exp\left( R_\theta(\tau) \right)$$
   This ensures that any policy consistent with the observed feature expectations is chosen with maximum entropy (minimum unjustified bias).

---

## 2. Mathematical Foundations & Formal Formulations

### 2.1 Markov Decision Process Formulation

Let a Markov Decision Process without reward be $\mathcal{M} \setminus R = (\mathcal{S}, \mathcal{A}, P, \gamma, \rho_0)$, where:
- $\mathcal{S}$ is the finite state space ($|\mathcal{S}| = n$).
- $\mathcal{A}$ is the finite action space ($|\mathcal{A}| = k$).
- $P(s' \mid s, a)$ is the transition probability distribution.
- $\gamma \in [0, 1)$ is the discount factor.
- $\rho_0(s)$ is the initial state distribution.

We assume linear reward parametrization:
$$R_\theta(s) = \theta^\top \phi(s) = \sum_{i=1}^d \theta_i \phi_i(s), \quad \|\theta\|_2 \le 1$$
where $\phi: \mathcal{S} \to \mathbb{R}^d$ maps each state to a bounded feature vector with $\|\phi(s)\|_\infty \le 1$.

For a finite trajectory $\tau = (s_0, a_0, s_1, a_1, \dots, s_H)$, the accumulated discounted feature vector is:
$$\phi(\tau) = \sum_{t=0}^H \gamma^t \phi(s_t) \implies R_\theta(\tau) = \theta^\top \phi(\tau)$$

The **expected feature expectation vector** under any policy $\pi$ is:
$$\mu(\pi) = \mathbb{E}_{\tau \sim \pi}\left[ \sum_{t=0}^\infty \gamma^t \phi(s_t) \right] \in \mathbb{R}^d$$
Thus, the expected return of policy $\pi$ under reward weights $\theta$ is linear in $\mu(\pi)$:
$$\mathbb{E}_{\tau \sim \pi}[R_\theta(\tau)] = \theta^\top \mu(\pi)$$

### 2.2 The Ng & Russell Linear Programming Formulation (2000)

**Theorem 2.1 (Characterization of Optimal Rewards — Ng & Russell, 2000).** Let $\pi(s) \equiv a_1$ be an optimal policy in a finite MDP with transition matrices $P_{a_1}, P_{a_2}, \dots, P_{a_k} \in \mathbb{R}^{|\mathcal{S}| \times |\mathcal{S}|}$. The reward vector $R \in \mathbb{R}^{|\mathcal{S}|}$ makes $a_1$ optimal if and only if for all $a \in \mathcal{A} \setminus \{a_1\}$:
$$(P_{a_1} - P_a)(I - \gamma P_{a_1})^{-1} R \ge 0$$

*Proof.* The Bellman equation for policy $a_1$ is $V^{\pi}(s) = R(s) + \gamma \sum_{s'} P_{a_1}(s, s') V^\pi(s')$, or in matrix notation:
$$V^\pi = R + \gamma P_{a_1} V^\pi \iff V^\pi = (I - \gamma P_{a_1})^{-1} R$$
For $a_1$ to be optimal at every state, the Q-value of $a_1$ must dominate all alternate actions $a \in \mathcal{A}$:
$$Q^*(s, a_1) \ge Q^*(s, a) \iff R(s) + \gamma P_{a_1}(s) V^* \ge R(s) + \gamma P_a(s) V^* \iff (P_{a_1} - P_a) V^* \ge 0$$
Substituting $V^* = (I - \gamma P_{a_1})^{-1} R$ yields the linear inequalities. $\blacksquare$

To break degeneracy (e.g., $R = 0$) and promote sparsity, Ng & Russell formulated the linear program:
$$\max_{R} \sum_{s \in \mathcal{S}} \min_{a \in \mathcal{A} \setminus \{a_1\}} \left( P_{a_1}(s) - P_a(s) \right) (I - \gamma P_{a_1})^{-1} R - \lambda \|R\|_1$$
$$\text{subject to } (P_{a_1} - P_a)(I - \gamma P_{a_1})^{-1} R \ge 0 \quad \forall a \ne a_1, \quad |R(s)| \le R_{\max}$$

---

### 2.3 Maximum Entropy IRL (Ziebart et al., 2008)

To handle stochasticity and avoid arbitrary linear programming boundary artifacts, Ziebart et al. formulated IRL through the principle of maximum entropy.

Given empirical expert feature expectations estimated from $M$ demonstrated trajectories $\mathcal{D}_E = \{\tau_1, \dots, \tau_M\}$:
$$\hat{\mu}_E = \frac{1}{M} \sum_{m=1}^M \phi(\tau_m)$$

The maximum entropy trajectory distribution $P(\tau)$ satisfies:
$$\max_{P} \mathcal{H}(P) = -\sum_{\tau} P(\tau) \log P(\tau)$$
$$\text{subject to } \sum_{\tau} P(\tau) \phi(\tau) = \hat{\mu}_E, \quad \sum_{\tau} P(\tau) = 1$$

By the method of Lagrange multipliers, the primal solution is an exponential Gibbs/Boltzmann distribution parametrized by $\theta$:
$$P(\tau \mid \theta) = \frac{1}{Z(\theta)} \exp\left( \theta^\top \phi(\tau) \right) = \frac{1}{Z(\theta)} \exp\left( \sum_{t=0}^H \theta^\top \phi(s_t) \right)$$
where the partition function $Z(\theta)$ normalizes the distribution:
$$Z(\theta) = \sum_{\tau \in \mathcal{T}} \exp\left( \theta^\top \phi(\tau) \right)$$

#### Strict Log-Likelihood Concavity and Gradient

The log-likelihood of the expert demonstrations under $P(\cdot \mid \theta)$ is:
$$\mathcal{L}(\theta) = \frac{1}{M} \sum_{m=1}^M \log P(\tau_m \mid \theta) = \theta^\top \hat{\mu}_E - \log Z(\theta)$$

**Theorem 2.2 (MaxEnt Gradient Matching).** The log-likelihood $\mathcal{L}(\theta)$ is concave with respect to $\theta$. Its gradient equals the difference between the empirical expert feature expectations and the expected feature expectations under the current policy $\pi_\theta$:
$$\nabla_\theta \mathcal{L}(\theta) = \hat{\mu}_E - \mathbb{E}_{\tau \sim P(\cdot \mid \theta)}\left[ \phi(\tau) \right] = \hat{\mu}_E - \sum_{s \in \mathcal{S}} D_\theta(s) \phi(s)$$
where $D_\theta(s) = \sum_{t=0}^H P(s_t = s \mid \theta)$ is the **state visitation frequency** under model $\theta$.

*Proof.* Differentiating $\log Z(\theta)$ directly:
$$\nabla_\theta \log Z(\theta) = \frac{1}{Z(\theta)} \sum_{\tau} \nabla_\theta \exp(\theta^\top \phi(\tau)) = \sum_{\tau} \frac{\exp(\theta^\top \phi(\tau))}{Z(\theta)} \phi(\tau) = \sum_{\tau} P(\tau \mid \theta) \phi(\tau) = \mathbb{E}_{\tau \sim P_\theta}[\phi(\tau)]$$
Subtracting from $\nabla_\theta (\theta^\top \hat{\mu}_E) = \hat{\mu}_E$ gives the exact gradient.
The Hessian is:
$$\nabla_\theta^2 \mathcal{L}(\theta) = -\text{Cov}_{P_\theta}\left( \phi(\tau), \phi(\tau) \right) \preceq 0$$
Since the covariance matrix is positive semi-definite, the negative Hessian ensures $\mathcal{L}(\theta)$ is concave. $\blacksquare$

---

## 3. Dynamic Programming for State Visitation Frequencies

Computing $Z(\theta)$ and $\mathbb{E}_{P_\theta}[\phi(\tau)]$ by enumerating all paths would require exponential time $O(|\mathcal{A}|^H)$. Instead, we compute them in **$O(|\mathcal{S}|^2 |\mathcal{A}| H)$ polynomial time** using soft forward-backward dynamic programming.

### 3.1 Soft Backward Pass (Soft Value Iteration)

At horizon $H$, let $V_H(s) = 0$. For $t = H-1, \dots, 0$:
$$Q_t(s, a) = \theta^\top \phi(s) + \sum_{s' \in \mathcal{S}} P(s' \mid s, a) V_{t+1}(s')$$
$$V_t(s) = \text{soft}\max_{a \in \mathcal{A}} Q_t(s, a) = \log \sum_{a \in \mathcal{A}} \exp\left( Q_t(s, a) \right)$$

The induced local policy distribution is:
$$\pi_t(a \mid s) = \exp\left( Q_t(s, a) - V_t(s) \right) = \frac{\exp\left( Q_t(s, a) \right)}{\sum_{a'} \exp\left( Q_t(s, a') \right)}$$

### 3.2 Soft Forward Pass (State Frequency Propagation)

Let $D_0(s) = \rho_0(s)$ be the initial state distribution. For time steps $t = 0, 1, \dots, H-1$:
$$D_{t+1}(s') = \sum_{s \in \mathcal{S}} \sum_{a \in \mathcal{A}} D_t(s) \pi_t(a \mid s) P(s' \mid s, a)$$
The total expected state visitation frequency is:
$$D_\theta(s) = \sum_{t=0}^H D_t(s)$$
The model feature expectation is simply:
$$\mathbb{E}_{\tau \sim P_\theta}[\phi(\tau)] = \sum_{s \in \mathcal{S}} D_\theta(s) \phi(s)$$

```
Algorithm: Maximum Entropy IRL (Tabular Finite-Horizon)
Input: MDP without reward (S, A, P, H, rho_0), features phi, expert demonstrations D_E, step size eta, iterations K
Output: Recovered reward parameter theta

1. Compute empirical expert feature expectation:
     mu_E = (1/M) sum_{tau in D_E} sum_{t=0}^H phi(s_t)
2. Initialize theta = zeros(d)
3. For k = 1 to K:
     a. Soft Backward Pass:
          Compute Q_t(s, a), V_t(s), and policy pi_t(a | s) for t = H-1 downto 0
     b. Soft Forward Pass:
          Propagate D_t(s) for t = 0 to H
          Accumulate D(s) = sum_{t=0}^H D_t(s)
     c. Compute model feature expectations:
          mu_theta = sum_{s in S} D(s) * phi(s)
     d. Compute gradient:
          grad = mu_E - mu_theta
     e. Update weights:
          theta = theta + eta * grad
4. Return theta
```

---

## 4. Sample Complexity & Algorithmic Bounds (Audit Resolution U23-1)

> [!IMPORTANT]
> **Audit Resolution U23-1: Clarification of Tabular IRL Sample Complexity vs Deterministic Tree Lower Bounds.**
> A common misconception in legacy algorithm literature is citing a non-existent *"Chen & Kearns (COLT 2022)"* paper to claim that reward recovery in tabular MDPs requires $\Omega(\exp(H))$ expert trajectories.
>
> 1. **Tabular Known-Dynamics Sample Complexity**: In a known-transition tabular MDP with finite states $|\mathcal{S}|$, actions $|\mathcal{A}|$, and horizon $H$, the maximum entropy objective is **strongly concave** under regularized features. Estimating expert feature expectations $\hat{\mu}_E$ to within $\epsilon$-error in $\ell_2$-norm requires only:
>    $$M \ge O\left( \frac{H^2 d \log(d / \delta)}{\epsilon^2} \right)$$
>    trajectories by standard Hoeffding/Bernstein concentration bounds. Once $\hat{\mu}_E$ is estimated, soft dynamic programming runs in **deterministic polynomial time $O(K \cdot |\mathcal{S}|^2 |\mathcal{A}| H)$**.
> 2. **When Do Exponential Lower Bounds Actually Occur?**:
>    - **Model-Free / Unvisited States (Weisz, Amortila & Szepesvári, *COLT* 2021)**: If transition probabilities $P(s' \mid s, a)$ are *unknown* and the state space is a tree of depth $H$, an agent must observe exponentially many trajectories $\Omega(|\mathcal{A}|^H)$ to distinguish rewards in unvisited leaves.
>    - **Misspecified Function Approximation**: If the true reward is non-linear in $\phi$, matching feature expectations does not guarantee policy matching.
>
> Therefore, for known tabular dynamics, IRL is **polynomial in $(|\mathcal{S}|, |\mathcal{A}|, H, 1/\epsilon)$**, never unconditionally exponential.

---

## 5. Connections to Modern Imitation Learning

| Paradigm | Objective | Key Advantage | Computational Bottleneck |
| :--- | :--- | :--- | :--- |
| **Behavioral Cloning (BC)** | Supervised $\min_\pi \mathbb{E}_{(s,a)\sim \mathcal{D}_E}[\ell(\pi(s), a)]$ | No environment interaction required | Compounding error / distribution shift ($O(H^2 \epsilon)$ error) |
| **Ng & Russell LP (2000)** | Maximize margin between $\pi_E$ and sub-optimal actions | Convex LP formulation | Requires known deterministic policy, sensitive to noise |
| **MaxEnt IRL (Ziebart 2008)** | $\max_\theta \mathcal{L}(\theta) = \theta^\top \hat{\mu}_E - \log Z(\theta)$ | Globally concave, handles stochastic expert demonstrations | Requires solving forward soft MDP inside gradient loop |
| **GAIL (Ho & Ermon 2016)** | $\min_\pi \max_D \mathbb{E}_{\pi_E}[\log D(s,a)] + \mathbb{E}_\pi[\log(1-D(s,a))]$ | Bypasses explicit reward recovery via GAN duality | Non-convex minimax game optimization instability |
| **AIRL (Fu et al. 2018)** | Disentangled reward $f(s, a, s') = g(s, a) + \gamma h(s') - h(s)$ | Recovers transferrable reward invariant to transition changes | Requires adversarial discriminator training |

---

## 6. Graded Exercises & Complete Proofs

### Exercise 1 (Warmup: Potential-Based Reward Shaping Invariance — Level 1)
Let $\mathcal{M} = (\mathcal{S}, \mathcal{A}, P, R, \gamma)$ be an MDP. Define a new reward function by adding a potential-based shaping term $\Phi: \mathcal{S} \to \mathbb{R}$:
$$R'(s, a, s') = R(s, a, s') + \gamma \Phi(s') - \Phi(s)$$
Prove that for any policy $\pi$, the state-value functions satisfy $V_{\mathcal{M}'}^\pi(s) = V_{\mathcal{M}}^\pi(s) - \Phi(s)$, and consequently that the set of optimal policies $\Pi^*(\mathcal{M}')$ is identically $\Pi^*(\mathcal{M})$.

<details>
<summary>Solution</summary>

Let $s_0 = s$. The expected discounted return under $\mathcal{M}'$ along a trajectory generated by $\pi$ is:
$$\begin{aligned}
V_{\mathcal{M}'}^\pi(s) &= \mathbb{E}\left[ \sum_{t=0}^\infty \gamma^t R'(s_t, a_t, s_{t+1}) \,\Big|\, s_0 = s \right] \\
&= \mathbb{E}\left[ \sum_{t=0}^\infty \gamma^t \left( R(s_t, a_t, s_{t+1}) + \gamma \Phi(s_{t+1}) - \Phi(s_t) \right) \,\Big|\, s_0 = s \right]
\end{aligned}$$
Expanding the telescoping sum of potentials:
$$\sum_{t=0}^T \gamma^t \left( \gamma \Phi(s_{t+1}) - \Phi(s_t) \right) = (\gamma \Phi(s_1) - \Phi(s_0)) + (\gamma^2 \Phi(s_2) - \gamma \Phi(s_1)) + \dots + (\gamma^{T+1}\Phi(s_{T+1}) - \gamma^T \Phi(s_T))$$
$$= -\Phi(s_0) + \gamma^{T+1}\Phi(s_{T+1})$$
Since $\gamma \in [0, 1)$ and $\Phi$ is bounded, as $T \to \infty$, $\lim_{T \to \infty} \gamma^{T+1} \Phi(s_{T+1}) = 0$.
Therefore:
$$\mathbb{E}\left[ \sum_{t=0}^\infty \gamma^t (\gamma \Phi(s_{t+1}) - \Phi(s_t)) \right] = -\Phi(s)$$
Substituting this back into the expectation:
$$V_{\mathcal{M}'}^\pi(s) = V_{\mathcal{M}}^\pi(s) - \Phi(s)$$

Now consider the action-value functions $Q_{\mathcal{M}'}^\pi(s, a)$:
$$\begin{aligned}
Q_{\mathcal{M}'}^\pi(s, a) &= \sum_{s'} P(s' \mid s, a) \left[ R(s, a, s') + \gamma \Phi(s') - \Phi(s) + \gamma V_{\mathcal{M}'}^\pi(s') \right] \\
&= -\Phi(s) + \sum_{s'} P(s' \mid s, a) \left[ R(s, a, s') + \gamma \Phi(s') + \gamma (V_{\mathcal{M}}^\pi(s') - \Phi(s')) \right] \\
&= -\Phi(s) + \sum_{s'} P(s' \mid s, a) \left[ R(s, a, s') + \gamma V_{\mathcal{M}}^\pi(s') \right] \\
&= Q_{\mathcal{M}}^\pi(s, a) - \Phi(s)
\end{aligned}$$
Because the term $-\Phi(s)$ is strictly independent of the action $a$:
$$\arg\max_{a \in \mathcal{A}} Q_{\mathcal{M}'}^*(s, a) = \arg\max_{a \in \mathcal{A}} \left( Q_{\mathcal{M}}^*(s, a) - \Phi(s) \right) = \arg\max_{a \in \mathcal{A}} Q_{\mathcal{M}}^*(s, a)$$
Thus, every optimal action in $\mathcal{M}$ remains optimal in $\mathcal{M}'$, and the optimal policy set $\Pi^*(\mathcal{M}') = \Pi^*(\mathcal{M})$ is completely invariant. $\blacksquare$
</details>

---

### Exercise 2 (Intermediate: Ng-Russell Characterization on a 3-State Chain — Level 2)
Consider a deterministic MDP with three states $\mathcal{S} = \{s_1, s_2, s_3\}$ and two actions $\mathcal{A} = \{a_1, a_2\}$.
- Action $a_1$ moves right: $s_1 \to s_2$, $s_2 \to s_3$, $s_3 \to s_3$ (absorbing).
- Action $a_2$ moves left or stays: $s_1 \to s_1$, $s_2 \to s_1$, $s_3 \to s_2$.
Let $\gamma = 0.5$. Suppose the expert policy always chooses $a_1$: $\pi_E(s) = a_1$ for all $s$.
Using the Ng & Russell condition $(P_{a_1} - P_{a_2})(I - \gamma P_{a_1})^{-1} R \ge 0$, derive the explicit system of inequalities on $R = [R(s_1), R(s_2), R(s_3)]^\top$.

<details>
<summary>Solution</summary>

Write down the transition matrices for actions $a_1$ and $a_2$:
$$P_{a_1} = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 1 \end{bmatrix}, \quad P_{a_2} = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$$
Compute $I - \gamma P_{a_1}$ with $\gamma = 0.5$:
$$I - 0.5 P_{a_1} = \begin{bmatrix} 1 & -0.5 & 0 \\ 0 & 1 & -0.5 \\ 0 & 0 & 0.5 \end{bmatrix}$$
Invert this upper-triangular matrix:
$$(I - 0.5 P_{a_1})^{-1} = \begin{bmatrix} 1 & 0.5 & 0.5 \\ 0 & 1 & 1 \\ 0 & 0 & 2 \end{bmatrix}$$
Compute the difference matrix $\Delta P = P_{a_1} - P_{a_2}$:
$$\Delta P = \begin{bmatrix} -1 & 1 & 0 \\ -1 & 0 & 1 \\ 0 & -1 & 1 \end{bmatrix}$$
Now multiply $\Delta P \cdot (I - 0.5 P_{a_1})^{-1}$:
$$\Delta P (I - 0.5 P_{a_1})^{-1} = \begin{bmatrix} -1 & 1 & 0 \\ -1 & 0 & 1 \\ 0 & -1 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0.5 & 0.5 \\ 0 & 1 & 1 \\ 0 & 0 & 2 \end{bmatrix} = \begin{bmatrix} -1 & 0.5 & 0.5 \\ -1 & -0.5 & 1.5 \\ 0 & -1 & 1 \end{bmatrix}$$
Therefore, the optimality condition $(P_{a_1} - P_{a_2})(I - \gamma P_{a_1})^{-1} R \ge 0$ yields three linear inequalities:
1. State $s_1$: $-R(s_1) + 0.5 R(s_2) + 0.5 R(s_3) \ge 0 \implies R(s_1) \le \frac{1}{2}(R(s_2) + R(s_3))$.
2. State $s_2$: $-R(s_1) - 0.5 R(s_2) + 1.5 R(s_3) \ge 0 \implies R(s_1) + 0.5 R(s_2) \le 1.5 R(s_3)$.
3. State $s_3$: $-R(s_2) + R(s_3) \ge 0 \implies R(s_3) \ge R(s_2)$.

For example, $R = [0, 1, 2]^\top$ satisfies:
1. $0 \le 0.5(1 + 2) = 1.5$ (holds: $0 \le 1.5$)
2. $0 + 0.5(1) = 0.5 \le 1.5(2) = 3$ (holds: $0.5 \le 3$)
3. $2 \ge 1$ (holds: $2 \ge 1$)
This formally verifies that rewarding progression to the right makes action $a_1$ optimal everywhere. $\blacksquare$
</details>

---

### Exercise 3 (Analytical: Duality Between Maximum Entropy and Maximum Likelihood — Level 3)
Prove that maximizing the Shannon entropy of trajectory distribution $P(\tau)$ subject to empirical feature matching constraints is strictly dual to maximum likelihood estimation under the Boltzmann distribution family $P_\theta(\tau) = \frac{1}{Z(\theta)} \exp(\theta^\top \phi(\tau))$.

<details>
<summary>Solution</summary>

Consider the primal convex optimization problem:
$$\min_{P} \sum_{\tau} P(\tau) \log P(\tau)$$
$$\text{subject to } \sum_{\tau} P(\tau) \phi(\tau) = \hat{\mu}_E, \quad \sum_{\tau} P(\tau) = 1, \quad P(\tau) \ge 0$$

Introduce Lagrange multipliers $\theta \in \mathbb{R}^d$ for the feature expectations and $\lambda_0 \in \mathbb{R}$ for the normalization constraint:
$$\mathcal{L}(P, \theta, \lambda_0) = \sum_{\tau} P(\tau) \log P(\tau) + \theta^\top \left( \hat{\mu}_E - \sum_\tau P(\tau) \phi(\tau) \right) + \lambda_0 \left( 1 - \sum_\tau P(\tau) \right)$$
Setting the partial derivative with respect to $P(\tau)$ to zero:
$$\frac{\partial \mathcal{L}}{\partial P(\tau)} = \log P(\tau) + 1 - \theta^\top \phi(\tau) - \lambda_0 = 0$$
$$\implies \log P(\tau) = \theta^\top \phi(\tau) + \lambda_0 - 1 \implies P(\tau) = \exp(\lambda_0 - 1) \exp\left( \theta^\top \phi(\tau) \right)$$
Enforcing $\sum_\tau P(\tau) = 1$:
$$1 = \exp(\lambda_0 - 1) \sum_\tau \exp(\theta^\top \phi(\tau)) \implies \exp(\lambda_0 - 1) = \frac{1}{\sum_\tau \exp(\theta^\top \phi(\tau))} = \frac{1}{Z(\theta)}$$
Thus, the primal optimal distribution has the parametric Boltzmann form:
$$P_\theta(\tau) = \frac{1}{Z(\theta)} \exp\left( \theta^\top \phi(\tau) \right)$$

Now substitute $P_\theta(\tau)$ back into the Lagrangian to form the dual function $g(\theta)$:
$$\begin{aligned}
g(\theta) &= \sum_\tau P_\theta(\tau) \left( \theta^\top \phi(\tau) - \log Z(\theta) \right) + \theta^\top \hat{\mu}_E - \theta^\top \sum_\tau P_\theta(\tau) \phi(\tau) \\
&= \theta^\top \sum_\tau P_\theta(\tau) \phi(\tau) - \log Z(\theta) \sum_\tau P_\theta(\tau) + \theta^\top \hat{\mu}_E - \theta^\top \sum_\tau P_\theta(\tau) \phi(\tau) \\
&= \theta^\top \hat{\mu}_E - \log Z(\theta)
\end{aligned}$$
Notice that $g(\theta)$ is exactly the average empirical log-likelihood of the demonstrations $\mathcal{D}_E$:
$$\frac{1}{M} \sum_{m=1}^M \log P_\theta(\tau_m) = \frac{1}{M} \sum_{m=1}^M \left( \theta^\top \phi(\tau_m) - \log Z(\theta) \right) = \theta^\top \hat{\mu}_E - \log Z(\theta) = g(\theta)$$
By Fenchel-Rockafellar strong duality for strictly feasible convex programs, the primal maximum entropy value equals the maximum log-likelihood:
$$\max_P \mathcal{H}(P) \equiv \min_\theta \left\{ \log Z(\theta) - \theta^\top \hat{\mu}_E \right\} \equiv \max_\theta \mathcal{L}(\theta)$$
Thus, Maximum Entropy IRL is exactly equivalent to Maximum Likelihood parameter estimation over Gibbs distributions. $\blacksquare$
</details>

---

### Exercise 4 (Algorithmic: Correctness of Forward-Backward State Visitation Frequency — Level 4)
In Section 3, the expected feature count is computed via forward-backward dynamic programming as:
$$\mu_\theta = \sum_{s \in \mathcal{S}} D_\theta(s) \phi(s), \quad \text{where } D_\theta(s) = \sum_{t=0}^H D_t(s)$$
Prove by mathematical induction on $H$ that $\sum_{s \in \mathcal{S}} D_t(s) = 1$ for all $t$, and that $\sum_{s \in \mathcal{S}} D_\theta(s) \phi(s) = \mathbb{E}_{\tau \sim P_\theta}\left[ \sum_{t=0}^H \phi(s_t) \right]$.

<details>
<summary>Solution</summary>

**Part 1: Normalization $\sum_{s} D_t(s) = 1$.**
- Base case $t = 0$: $D_0(s) = \rho_0(s)$. Since $\rho_0$ is a probability distribution over initial states, $\sum_{s} D_0(s) = 1$.
- Inductive step: Assume $\sum_s D_t(s) = 1$. By the forward recursion:
$$D_{t+1}(s') = \sum_{s \in \mathcal{S}} \sum_{a \in \mathcal{A}} D_t(s) \pi_t(a \mid s) P(s' \mid s, a)$$
Summing over all $s' \in \mathcal{S}$:
$$\sum_{s' \in \mathcal{S}} D_{t+1}(s') = \sum_{s \in \mathcal{S}} D_t(s) \sum_{a \in \mathcal{A}} \pi_t(a \mid s) \underbrace{\sum_{s' \in \mathcal{S}} P(s' \mid s, a)}_{= 1}$$
Since $\pi_t(\cdot \mid s)$ is a probability distribution over actions, $\sum_{a} \pi_t(a \mid s) = 1$. Thus:
$$\sum_{s' \in \mathcal{S}} D_{t+1}(s') = \sum_{s \in \mathcal{S}} D_t(s) \cdot 1 = 1$$
By induction, $D_t(s)$ is a valid probability distribution $\Pr(s_t = s)$ for every time step $t \in \{0, \dots, H\}$.

**Part 2: Feature expectation equivalence.**
By linearity of expectation:
$$\mathbb{E}_{\tau \sim P_\theta}\left[ \sum_{t=0}^H \phi(s_t) \right] = \sum_{t=0}^H \mathbb{E}_{s_t \sim P_\theta}[\phi(s_t)] = \sum_{t=0}^H \sum_{s \in \mathcal{S}} \Pr(s_t = s \mid \theta) \phi(s)$$
Because $D_t(s) = \Pr(s_t = s \mid \theta)$ by construction of the forward Markov chain:
$$\sum_{t=0}^H \sum_{s \in \mathcal{S}} D_t(s) \phi(s) = \sum_{s \in \mathcal{S}} \left( \sum_{t=0}^H D_t(s) \right) \phi(s) = \sum_{s \in \mathcal{S}} D_\theta(s) \phi(s)$$
This proves that the dynamic programming algorithm computes the exact feature expectations in $O(|\mathcal{S}|^2 |\mathcal{A}| H)$ time without path enumeration. $\blacksquare$
</details>

---

### Exercise 5 (Hard: Rigorous Analysis of Tabular IRL Sample Complexity vs Deterministic Tree Lower Bounds — Level 5)
Address **Audit Finding U23-1**:
1. Formulate the precise sample complexity of estimating $\hat{\mu}_E$ within $\epsilon$ with failure probability $\delta$, using $M$ i.i.d. expert trajectories bounded by horizon $H$ and feature dimension $d$.
2. State the exact construction of Weisz, Amortila & Szepesvári (*COLT* 2021) that yields an $\Omega(2^H)$ sample lower bound for model-free imitation learning in deterministic binary trees, and explain why this lower bound **does not** apply to known tabular MDPs.

<details>
<summary>Solution</summary>

**Part 1: Sample Complexity of Empirical Feature Expectations.**
Let $\tau_1, \dots, \tau_M$ be i.i.d. trajectories of length $H$. Each trajectory feature count is $X_m = \sum_{t=0}^H \phi(s_t) \in \mathbb{R}^d$.
Since $\|\phi(s)\|_\infty \le 1$, each coordinate satisfies $|X_{m, j}| \le H+1 \le 2H$.
By Hoeffding's inequality applied to each coordinate $j \in \{1, \dots, d\}$:
$$\Pr\left[ \left| \hat{\mu}_{E, j} - \mu_{E, j} \right| \ge \frac{\epsilon}{\sqrt{d}} \right] \le 2 \exp\left( -\frac{2 M (\epsilon / \sqrt{d})^2}{4 H^2} \right) = 2 \exp\left( -\frac{M \epsilon^2}{2 d H^2} \right)$$
Applying a union bound over all $d$ dimensions:
$$\Pr\left[ \|\hat{\mu}_E - \mu_E\|_2 \ge \epsilon \right] \le \Pr\left[ \exists j : |\hat{\mu}_{E, j} - \mu_{E, j}| \ge \frac{\epsilon}{\sqrt{d}} \right] \le 2 d \exp\left( -\frac{M \epsilon^2}{2 d H^2} \right)$$
Setting the failure probability to at most $\delta$:
$$2 d \exp\left( -\frac{M \epsilon^2}{2 d H^2} \right) \le \delta \iff M \ge \frac{2 d H^2}{\epsilon^2} \log\left( \frac{2 d}{\delta} \right)$$
Thus, the sample complexity $M$ scales as $\widetilde{O}\left( \frac{d H^2}{\epsilon^2} \right)$, which is purely polynomial in $d, H, 1/\epsilon$.

**Part 2: Weisz et al. (COLT 2021) Lower Bound Construction and Domain of Validity.**
Weisz, Amortila & Szepesvári (*COLT* 2021, "TensorPlan and the Few Actions Lower Bound") construct a complete binary tree MDP of depth $H$.
- There are $2^H$ leaf states.
- Exactly one hidden leaf $s^*$ gives reward $R(s^*) = 1$, while all other $2^H - 1$ leaves give reward $0$.
- In the **model-free setting** where the learner does not know the tree topology or transition probabilities and only receives a small number of demonstrations from an expert that reached $s^*$, any algorithm that must guarantee $\epsilon$-suboptimality without exploring all $2^H$ branches requires $\Omega(2^H)$ queries.
- Why this does **not** apply to known tabular MDPs:
  In the known tabular setting $\mathcal{M} \setminus R = (\mathcal{S}, \mathcal{A}, P)$, the learner has full access to the transition matrices $P$. The expert demonstrations explicitly reveal the path taken to $s^*$. Because $P$ is known, the learner can compute the soft Bellman values across the entire state space using backward dynamic programming in time $O(|\mathcal{S}| |\mathcal{A}| H)$.
  Therefore, the exponential lower bound applies strictly to **unexplored model-free environments or misspecified feature approximations**, and does not restrict tabular Inverse Reinforcement Learning. $\blacksquare$
</details>
