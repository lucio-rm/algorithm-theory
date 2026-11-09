# Exercises: Cognitive Science and Reinforcement Learning (Stage 03 — Branch 13)

Welcome to the exercise suite for **Cognitive Science and Reinforcement Learning**. This curriculum covers associative cognitive memories, Bellman contraction operators, adversarial multi-armed bandits, continuous modern Hopfield networks and transformer self-attention equivalence, maximum entropy inverse RL, and sample-efficient POMDP learning.

---

### Exercise 1 (Level 0 - Intuitive Introduction): Discrete Hopfield Networks and Lyapunov Energy
Let a discrete Hopfield network have $N$ bipolar neurons $s_i \in \{-1, +1\}$ with symmetric connection weights $W_{ij} = W_{ji}$ and zero self-connections $W_{ii} = 0$.
The asynchronous update rule selects neuron $i$ and updates its state according to the local field $h_i = \sum_{j=1}^N W_{ij} s_j$:
$$s_i \leftarrow \begin{cases} +1 & \text{if } h_i \ge 0 \\ -1 & \text{if } h_i < 0 \end{cases}$$
1. Formulate the Lyapunov energy function:
   $$E(s) = -\frac{1}{2} \sum_{i=1}^N \sum_{j=1}^N W_{ij} s_i s_j$$
2. Prove that on any asynchronous update of neuron $i$, the change in energy satisfies:
   $$\Delta E = -\Delta s_i \cdot h_i \le 0$$
   proving that the energy decreases monotonically and the network must reach a stable local attractor in finite steps.
3. Implement `HopfieldNetwork`, store orthogonal patterns, and verify error-correcting retrieval from noisy initial states.

---

### Exercise 2 (Level 1 - Formal Foundations): The Bellman Optimality Operator and Banach Contraction
Let $M = (\mathcal{S}, \mathcal{A}, P, R, \gamma)$ be a discounted Markov Decision Process with discount factor $\gamma \in [0, 1)$.
The Bellman optimality operator $T: \mathbb{R}^{|\mathcal{S}|} \to \mathbb{R}^{|\mathcal{S}|}$ is defined by:
$$(T V)(s) = \max_{a \in \mathcal{A}} \left[ R(s, a) + \gamma \sum_{s' \in \mathcal{S}} P(s' \mid s, a) V(s') \right]$$
1. Prove that $T$ is a $\gamma$-contraction mapping with respect to the infinity norm:
   $$\|T V_1 - T V_2\|_\infty \le \gamma \|V_1 - V_2\|_\infty \quad \forall V_1, V_2 \in \mathbb{R}^{|\mathcal{S}|}$$
2. By the Banach Fixed-Point Theorem, deduce that $T$ possesses a unique fixed point $V^*$ satisfying $T V^* = V^*$, and value iteration converges at geometric rate $\|V_k - V^*\|_\infty \le \gamma^k \|V_0 - V^*\|_\infty$.
3. Implement `BellmanContractionSolver` and verify the empirical contraction inequality across successive value iterations.

---

### Exercise 3 (Level 2 - Theoretical Analysis): The EXP3 Adversarial Multi-Armed Bandit
In the adversarial multi-armed bandit problem, an adversary chooses payoffs $x_{i,t} \in [0, 1]$ for $K$ arms at each round $t \in [T]$. The player chooses arm $I_t \in [K]$ according to distribution $p_t$ and observes only $x_{I_t, t}$.
1. Define the importance-weighted unbiased payoff estimator:
   $$\hat{x}_{i,t} = \begin{cases} \frac{x_{i,t}}{p_{i,t}} & \text{if } I_t = i \\ 0 & \text{otherwise} \end{cases}$$
   Prove that $\mathbb{E}_{I_t \sim p_t}[\hat{x}_{i,t} \mid \mathcal{F}_{t-1}] = x_{i,t}$.
2. Formulate the EXP3 algorithm weight update $w_{i,t+1} = w_{i,t} \exp\left(\frac{\gamma \hat{x}_{i,t}}{K}\right)$.
3. Prove that for exploration parameter $\gamma = \min\left(1, \sqrt{\frac{K \ln K}{(e - 1) T}}\right)$, the expected regret against the best single arm in hindsight satisfies:
   $$\mathbb{E}[R_T] = \max_{i \in [K]} \sum_{t=1}^T x_{i,t} - \mathbb{E}\left[\sum_{t=1}^T x_{I_t, t}\right] \le 2 \sqrt{e - 1} \sqrt{T K \ln K} = O(\sqrt{T K \log K})$$
4. Implement `EXP3AdversarialBandit` and verify sublinear regret against an adversarial switching payoff schedule.

---

### Exercise 4 (Level 3 - Algorithmic Implementation): Modern Hopfield Networks and Transformer Attention
Continuous Modern Hopfield Networks (Krotov & Hopfield 2016, Ramsauer et al. 2020) extend associative memory to continuous state spaces $s \in \mathbb{R}^d$ with stored continuous pattern matrix $X = [x_1, \dots, x_M] \in \mathbb{R}^{d \times M}$.
1. Formulate the continuous Lyapunov energy function:
   $$E(s) = -\frac{1}{\beta} \mathrm{lse}(\beta X^T s) + \frac{1}{2} \|s\|^2$$
   where $\mathrm{lse}(z) = \ln \left(\sum_{m=1}^M \exp(z_m)\right)$.
2. Prove that gradient descent on $E(s)$ with step size 1 yields the synchronous update rule:
   $$s^{(t+1)} = X \cdot \mathrm{softmax}(\beta X^T s^{(t)})$$
3. Prove that this update is mathematically identical to the scaled dot-product attention mechanism in Transformers:
   $$\mathrm{Attention}(Q, K, V) = \mathrm{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V$$
   where query is $s$, keys and values are $X$, and $\beta = 1/\sqrt{d_k}$.
4. Implement `ContinuousModernHopfield` and verify one-step retrieval of continuous stored patterns.

---

### Exercise 5 (Level 4 - Practical / Applied): Tabular Q-Learning Convergence
Tabular Q-learning (Watkins & Dayan 1992) learns the optimal state-action value function $Q^*(s, a)$ without transition model knowledge via temporal difference (TD) updates:
$$Q_{t+1}(s_t, a_t) = Q_t(s_t, a_t) + \alpha_t(s_t, a_t) \left[ R_{t+1} + \gamma \max_{a'} Q_t(s_{t+1}, a') - Q_t(s_t, a_t) \right]$$
1. State the Robbins-Monro conditions for step-size sequences: $\sum_{t=0}^\infty \alpha_t(s, a) = \infty$ and $\sum_{t=0}^\infty \alpha_t^2(s, a) < \infty$.
2. Formulate Jaakkola, Jordan, and Singh's (1994) stochastic approximation theorem and prove that $Q_t \to Q^*$ almost surely under infinity-norm contraction of the Bellman operator.
3. Implement tabular Q-learning on a stochastic chain MDP and verify that the learned $Q$-table converges to the exact analytical values computed via linear system inversion.

---

### Exercise 6 (Level 5 - Research Frontier & Rigorous Proofs): Maximum Entropy Inverse Reinforcement Learning
In Inverse Reinforcement Learning (IRL), an agent observes expert demonstrations $\mathcal{D} = \{\tau_1, \dots, \tau_m\}$ and seeks to recover the latent reward function $R_\theta(s) = \theta^T \phi(s)$ explaining the expert's behavior.
1. Formulate Ziebart et al.'s (2008) Maximum Causal Entropy principle:
   $$\max_\theta H(\pi_\theta) \quad \text{subject to} \quad \mathbb{E}_{\tau \sim \pi_\theta} [\mu_\tau] = \hat{\mu}_{\mathcal{D}}$$
   where $\mu_\tau = \sum_{t=0}^T \phi(s_t)$ is the trajectory feature count.
2. Prove that the trajectory probability distribution under maximum entropy has Gibbs form:
   $$P(\tau \mid \theta) = \frac{1}{Z(\theta)} \exp\left(\sum_{t=0}^T \theta^T \phi(s_t)\right)$$
3. Derive the gradient of the log-likelihood with respect to reward parameters $\theta$:
   $$\nabla_\theta \ln P(\mathcal{D} \mid \theta) = \hat{\mu}_{\mathcal{D}} - \mathbb{E}_{\tau \sim P(\cdot \mid \theta)} [\mu_\tau]$$
   proving that likelihood maximization matches empirical expert feature expectations with model expectations.
4. Implement numerical feature expectation matching on a small MDP and verify reward recovery.

---

### Exercise 7 (Level 6 - Frontier Research Challenge): Sample-Efficient Learning in Observable POMDPs
In Partially Observable Markov Decision Processes (POMDPs), the true state $s \in \mathcal{S}$ is hidden and the agent observes noisy emissions $o \in \mathcal{O}$ generated by emission matrix $O(o \mid s)$.
1. Explain why general POMDP policy optimization is PSPACE-hard and requires memory exponential in horizon $H$.
2. Formulate the $\alpha$-observability condition of Jin, Kakade, Krishnamurthy, Liu (2020): the emission matrix $O \in \mathbb{R}^{|\mathcal{O}| \times |\mathcal{S}|}$ has full column rank with minimum singular value $\sigma_{\min}(O) \ge \alpha > 0$.
3. Prove how observable operator models allow expressing multi-step transition-observation dynamics through observable predictive state representations without explicit belief state estimation.
4. Survey the frontier open questions: minimax sample complexity lower bounds $\Omega\left(\frac{|\mathcal{S}| |\mathcal{A}| H^3}{\alpha^2 \varepsilon^2}\right)$ and polynomial-time PAC bounds for non-tabular continuous-state observable POMDPs.
