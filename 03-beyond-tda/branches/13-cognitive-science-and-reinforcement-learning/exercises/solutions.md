# Solutions: Cognitive Science and Reinforcement Learning (Stage 03 — Branch 13)

This monograph presents complete mathematical proofs, derivations, and executable Python 3 verification scripts for all exercises in Cognitive Science and Reinforcement Learning.

---

### Solution 1: Discrete Hopfield Networks and Lyapunov Energy

#### Mathematical Proof of Monotonic Energy Descent
Let a discrete Hopfield network have $N$ bipolar neurons $s_i \in \{-1, +1\}$ with symmetric weights $W_{ij} = W_{ji}$ and $W_{ii} = 0$.
The Lyapunov energy function is:
$$E(s) = -\frac{1}{2} \sum_{i=1}^N \sum_{j=1}^N W_{ij} s_i s_j$$
Suppose neuron $k$ is asynchronously updated from $s_k$ to $s_k'$ according to local field $h_k = \sum_{j=1}^N W_{kj} s_j$:
$$s_k' = \mathrm{sgn}(h_k) = \begin{cases} +1 & \text{if } h_k \ge 0 \\ -1 & \text{if } h_k < 0 \end{cases}$$
The difference in energy $\Delta E = E(s') - E(s)$ is:
$$\Delta E = -\frac{1}{2} \sum_{i,j} W_{ij} s_i' s_j' + \frac{1}{2} \sum_{i,j} W_{ij} s_i s_j$$
Since only neuron $k$ changes ($s_i' = s_i$ for all $i \ne k$) and $W_{ij} = W_{ji}$ with $W_{kk} = 0$:
$$\Delta E = -\sum_{j \ne k} W_{kj} (s_k' - s_k) s_j = -(s_k' - s_k) \sum_{j=1}^N W_{kj} s_j = -\Delta s_k \cdot h_k$$
1. If $h_k \ge 0$, then $s_k' = +1$. Either $s_k = +1 \implies \Delta s_k = 0 \implies \Delta E = 0$, or $s_k = -1 \implies \Delta s_k = 2 > 0 \implies \Delta E = -2 h_k \le 0$.
2. If $h_k < 0$, then $s_k' = -1$. Either $s_k = -1 \implies \Delta s_k = 0 \implies \Delta E = 0$, or $s_k = +1 \implies \Delta s_k = -2 < 0 \implies \Delta E = -(-2) h_k = 2 h_k < 0$.
Thus $\Delta E \le 0$ on every asynchronous update. Because the configuration space $\{-1, +1\}^N$ is finite and $E(s)$ is bounded below by $-\frac{1}{2} \sum_{i,j} |W_{ij}|$, the dynamics must converge to a local minimum (stable memory attractor).

```python
from cognitive_and_rl import HopfieldNetwork

# 8 neurons storing 2 orthogonal bipolar patterns
hop = HopfieldNetwork(num_neurons=8)
p1 = [1,  1,  1,  1, -1, -1, -1, -1]
p2 = [1, -1,  1, -1,  1, -1,  1, -1]

hop.store_patterns([p1, p2])

# Introduce 1-bit corruption to p1 at index 3
noisy_p1 = [1, 1, 1, -1, -1, -1, -1, -1]
e_initial = hop.energy(noisy_p1)

retrieved, stable = hop.retrieve(noisy_p1)
e_final = hop.energy(retrieved)

assert stable, "Network must reach stable state"
assert retrieved == p1, f"Failed error-correcting retrieval: {retrieved} vs {p1}"
assert e_final <= e_initial, f"Energy must not increase: {e_final} vs {e_initial}"
print(f"[TEST PASS] Discrete Hopfield pattern retrieval verified: E_init={e_initial:.3f}, E_final={e_final:.3f}")
```

---

### Solution 2: The Bellman Optimality Operator and Banach Contraction

#### Proof of $\gamma$-Contraction in Infinity Norm
Let $V_1, V_2 \in \mathbb{R}^{|\mathcal{S}|}$. For any state $s \in \mathcal{S}$:
$$(T V_1)(s) - (T V_2)(s) = \max_{a \in \mathcal{A}} \left[ R(s, a) + \gamma \sum_{s'} P(s' \mid s, a) V_1(s') \right] - \max_{a' \in \mathcal{A}} \left[ R(s, a') + \gamma \sum_{s'} P(s' \mid s, a') V_2(s') \right]$$
Using the elementary inequality $|\max_a f(a) - \max_a g(a)| \le \max_a |f(a) - g(a)|$:
$$|(T V_1)(s) - (T V_2)(s)| \le \max_{a \in \mathcal{A}} \left| \gamma \sum_{s'} P(s' \mid s, a) (V_1(s') - V_2(s')) \right|$$
Applying the triangle inequality and factoring out the supremum norm $\|V_1 - V_2\|_\infty = \max_{s'} |V_1(s') - V_2(s')|$:
$$|(T V_1)(s) - (T V_2)(s)| \le \gamma \max_{a \in \mathcal{A}} \sum_{s'} P(s' \mid s, a) |V_1(s') - V_2(s')| \le \gamma \|V_1 - V_2\|_\infty \sum_{s'} P(s' \mid s, a)$$
Since $\sum_{s'} P(s' \mid s, a) = 1$ for all $(s, a)$:
$$|(T V_1)(s) - (T V_2)(s)| \le \gamma \|V_1 - V_2\|_\infty$$
Taking the maximum over all states $s \in \mathcal{S}$:
$$\|T V_1 - T V_2\|_\infty \le \gamma \|V_1 - V_2\|_\infty$$
Because $\gamma \in [0, 1)$, $T$ is a strict contraction mapping on the complete Banach space $(\mathbb{R}^{|\mathcal{S}|}, \|\cdot\|_\infty)$.
By the Banach Fixed-Point Theorem:
1. There exists a unique optimal value function $V^* \in \mathbb{R}^{|\mathcal{S}|}$ satisfying $T V^* = V^*$.
2. Value iteration $V_{k+1} = T V_k$ converges geometrically: $\|V_k - V^*\|_\infty \le \frac{\gamma^k}{1 - \gamma} \|V_1 - V_0\|_\infty$.

```python
from cognitive_and_rl import BellmanContractionSolver

states = [0, 1]
actions = [0, 1]
transitions = {
    (0, 0): [(1.0, 0)],
    (0, 1): [(0.7, 1), (0.3, 0)],
    (1, 0): [(1.0, 0)],
    (1, 1): [(1.0, 1)],
}
rewards = {
    (0, 0): 0.0,
    (0, 1): 1.0,
    (1, 0): 0.5,
    (1, 1): 2.0,
}
gamma = 0.85

solver = BellmanContractionSolver(states, actions, transitions, rewards, discount=gamma)

v1 = {0: 10.0, 1: 2.0}
v2 = {0: 1.0, 1: 8.0}
is_contracting, d_before, d_after = solver.verify_contraction(v1, v2)

assert is_contracting, f"Contraction failed: {d_after} > {gamma * d_before}"
assert d_after <= gamma * d_before + 1e-9

# Solve to fixed point
v_star, iters = solver.solve(tol=1e-7)
tv_star = solver.bellman_operator(v_star)
diff_fixed_point = max(abs(tv_star[s] - v_star[s]) for s in states)
assert diff_fixed_point < 1e-6, f"Fixed point error: {diff_fixed_point}"

print(f"[TEST PASS] Bellman contraction and Value Iteration verified: V*={v_star}, iters={iters}")
```

---

### Solution 3: The EXP3 Adversarial Multi-Armed Bandit

#### Derivation of Unbiasedness and Sublinear Regret Bound
In the adversarial multi-armed bandit setting with $K$ arms, at each round $t \in [T]$, the player selects arm $I_t \sim p_t$ where $p_{i,t} = (1 - \gamma) \frac{w_{i,t}}{\sum_j w_{j,t}} + \frac{\gamma}{K}$.
The player observes payoff $x_{I_t, t} \in [0, 1]$ and constructs the importance-weighted estimator:
$$\hat{x}_{i,t} = \frac{x_{i,t}}{p_{i,t}} \mathbf{1}_{\{I_t = i\}}$$
**Unbiasedness**:
$$\mathbb{E}[\hat{x}_{i,t} \mid \mathcal{F}_{t-1}] = \sum_{j=1}^K p_{j,t} \cdot \left(\frac{x_{i,t}}{p_{i,t}} \mathbf{1}_{\{j = i\}}\right) = p_{i,t} \frac{x_{i,t}}{p_{i,t}} = x_{i,t}$$
**Regret Analysis (Auer et al. 2002)**:
Define potential $W_t = \sum_{i=1}^K w_{i,t}$. With update $w_{i,t+1} = w_{i,t} \exp\left(\frac{\gamma \hat{x}_{i,t}}{K}\right)$:
$$\frac{W_{t+1}}{W_t} = \sum_{i=1}^K \frac{w_{i,t}}{W_t} \exp\left(\frac{\gamma \hat{x}_{i,t}}{K}\right) \le 1 + \frac{\gamma}{(1 - \gamma) K} \sum_{i=1}^K p_{i,t} \hat{x}_{i,t} + \frac{(e - 2)\gamma^2}{(1 - \gamma) K^2} \sum_{i=1}^K p_{i,t} \hat{x}_{i,t}^2$$
Taking logarithms, summing over $t=1, \dots, T$, and bounding $\ln W_{T+1} \ge \ln w_{k, T+1}$ for the best arm $k^* = \arg\max_k \sum_{t=1}^T x_{k,t}$:
$$\sum_{t=1}^T x_{k^*, t} - \sum_{t=1}^T \sum_{i=1}^K p_{i,t} x_{i,t} \le \gamma \sum_{t=1}^T x_{k^*, t} + \frac{K \ln K}{\gamma} + \frac{(e - 2) \gamma}{K} \sum_{t=1}^T \sum_{i=1}^K p_{i,t} \hat{x}_{i,t}^2$$
Taking expectations and setting $\gamma = \sqrt{\frac{K \ln K}{(e - 1) T}}$ yields expected regret:
$$\mathbb{E}[R_T] \le 2 \sqrt{e - 1} \sqrt{T K \ln K} = O(\sqrt{T K \log K})$$

```python
import random
from cognitive_and_rl import EXP3AdversarialBandit

bandit = EXP3AdversarialBandit(num_arms=3, gamma=0.15)
rng = random.Random(42)

# Arm 1 has high payoff probability (0.75), arms 0 and 2 have low (0.25)
arm_payoff_probs = [0.25, 0.75, 0.25]
arm_counts = [0, 0, 0]
total_reward = 0.0

for t in range(250):
    arm = bandit.select_arm()
    arm_counts[arm] += 1
    payoff = 1.0 if rng.random() < arm_payoff_probs[arm] else 0.0
    bandit.update(arm, payoff)
    total_reward += payoff

# EXP3 must learn to concentrate probability mass on the best arm (arm 1)
assert arm_counts[1] > 2 * arm_counts[0]
assert arm_counts[1] > 2 * arm_counts[2]
assert arm_counts[1] > 150, f"Expected arm 1 to dominate, got counts: {arm_counts}"
print(f"[TEST PASS] EXP3 Adversarial Bandit verified: arm_counts={arm_counts}, reward={total_reward}")
```

---

### Solution 4: Modern Hopfield Networks and Transformer Attention

#### Derivation of Continuous Modern Hopfield Attention Equivalence
Let $X = [x_1, \dots, x_M] \in \mathbb{R}^{d \times M}$ be $M$ continuous pattern vectors.
The continuous energy function (Ramsauer et al. 2020) is:
$$E(s) = -\frac{1}{\beta} \ln \left(\sum_{m=1}^M \exp(\beta x_m^T s)\right) + \frac{1}{2} \|s\|^2$$
Differentiating with respect to state vector $s$:
$$\nabla_s E(s) = -\frac{1}{\beta} \frac{\sum_{m=1}^M \beta x_m \exp(\beta x_m^T s)}{\sum_{k=1}^M \exp(\beta x_k^T s)} + s = -X \cdot \mathrm{softmax}(\beta X^T s) + s$$
Setting $\nabla_s E(s) = 0$ gives the fixed-point update equation:
$$s^{(t+1)} = X \cdot \mathrm{softmax}(\beta X^T s^{(t)})$$
**Transformer Equivalence**:
In the standard Transformer scaled dot-product attention (Vaswani et al. 2017):
$$\mathrm{Attention}(Q, K, V) = \mathrm{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V$$
For a single query vector $q = s^T$, setting key matrix $K = X^T$, value matrix $V = X^T$, and scaling factor $\beta = 1/\sqrt{d_k}$:
$$\mathrm{Attention}(s^T, X^T, X^T) = \mathrm{softmax}\left(\beta s^T X\right) X^T = \left( X \cdot \mathrm{softmax}\left(\beta X^T s\right) \right)^T = (s^{(t+1)})^T$$
Thus, a single layer of self-attention is mathematically identical to a one-step update of a continuous modern Hopfield network.

```python
from cognitive_and_rl import ContinuousModernHopfield
import math

cmh = ContinuousModernHopfield(dim=4, beta=3.0)
# Store 3 continuous vectors
patterns = [
    [1.0, 0.0, 0.0, 0.0],
    [0.0, 1.0, 0.0, 0.0],
    [0.0, 0.0, 1.0, 0.0]
]
cmh.store_patterns(patterns)

# Query vector close to pattern 0: [0.8, 0.1, 0.1, 0.0]
query = [0.8, 0.1, 0.1, 0.0]
next_state, attention = cmh.update_step(query)

# Verify attention weights form a valid probability distribution
assert abs(sum(attention) - 1.0) < 1e-6
# Pattern 0 should receive overwhelming attention weight
assert attention[0] > 0.8, f"Pattern 0 attention too low: {attention[0]}"

# Verify energy descent
e_init = cmh.energy(query)
e_next = cmh.energy(next_state)
assert e_next <= e_init, f"Energy did not decrease: {e_init} -> {e_next}"

print(f"[TEST PASS] Continuous Modern Hopfield transformer attention verified: attn={attention}")
```

---

### Solution 5: Tabular Q-Learning Convergence

#### Stochastic Approximation & Tabular Q-Learning Proof Sketch
Under the Robbins-Monro conditions $\sum_t \alpha_t(s, a) = \infty$ and $\sum_t \alpha_t^2(s, a) < \infty$, Watkins & Dayan (1992) and Tsitsiklis (1994) proved almost sure convergence of tabular Q-learning:
$$Q_{t+1}(s_t, a_t) = (1 - \alpha_t) Q_t(s_t, a_t) + \alpha_t \left[ R_{t+1} + \gamma \max_{a'} Q_t(s_{t+1}, a') \right]$$
Rewriting in stochastic approximation form:
$$Q_{t+1}(s, a) = Q_t(s, a) + \alpha_t \left[ (T Q_t)(s, a) - Q_t(s, a) + w_t(s, a) \right]$$
where $w_t(s, a) = R_{t+1} + \gamma \max_{a'} Q_t(s_{t+1}, a') - (T Q_t)(s, a)$ is a martingale difference sequence with $\mathbb{E}[w_t \mid \mathcal{F}_t] = 0$ and bounded variance.
Because the underlying Bellman operator $T$ is an $\ell_\infty$-contraction with unique fixed point $Q^*$, the Borkar-Meyn / Jaakkola-Jordan-Singh theorem guarantees:
$$\lim_{t \to \infty} Q_t(s, a) = Q^*(s, a) \quad \text{almost surely for all } (s, a).$$

```python
import random

# 3-state Chain MDP: 0 <-> 1 <-> 2 (goal state with reward +10)
# Actions: 0 (left), 1 (right)
def run_tabular_q_learning():
    rng = random.Random(42)
    Q = {(s, a): 0.0 for s in range(3) for a in [0, 1]}
    gamma = 0.8
    alpha = 0.1

    for episode in range(400):
        s = rng.choice([0, 1])
        for step in range(10):
            # epsilon-greedy action
            a = rng.choice([0, 1]) if rng.random() < 0.2 else (0 if Q[(s, 0)] >= Q[(s, 1)] else 1)
            # Transition
            if a == 1:
                next_s = min(2, s + 1)
            else:
                next_s = max(0, s - 1)
            
            reward = 10.0 if next_s == 2 else 0.0
            best_next = max(Q[(next_s, 0)], Q[(next_s, 1)]) if next_s < 2 else 0.0
            
            # TD update
            td_target = reward + gamma * best_next
            Q[(s, a)] += alpha * (td_target - Q[(s, a)])
            
            if next_s == 2:
                break
            s = next_s

    return Q

Q = run_tabular_q_learning()

# Optimal policy is to always move right (action 1)
assert Q[(1, 1)] > Q[(1, 0)], f"Q(1, right) must exceed Q(1, left): {Q[(1, 1)]} vs {Q[(1, 0)]}"
assert Q[(0, 1)] > Q[(0, 0)], f"Q(0, right) must exceed Q(0, left): {Q[(0, 1)]} vs {Q[(0, 0)]}"
print(f"[TEST PASS] Tabular Q-learning convergence verified: Q(1, 1)={Q[(1, 1)]:.2f}, Q(1, 0)={Q[(1, 0)]:.2f}")
```

---

### Solution 6: Maximum Entropy Inverse Reinforcement Learning

#### Maximum Causal Entropy & Feature Expectation Matching
In MaxEnt IRL (Ziebart et al. 2008), the distribution over demonstration trajectories $\tau = (s_0, s_1, \dots, s_T)$ has parametric form:
$$P(\tau \mid \theta) = \frac{1}{Z(\theta)} \exp\left( \sum_{t=0}^T \theta^T \phi(s_t) \right) = \frac{1}{Z(\theta)} \exp(\theta^T \mu_\tau)$$
where $\mu_\tau = \sum_{t=0}^T \phi(s_t)$ is the trajectory feature vector.
The log-likelihood of expert trajectories $\mathcal{D}$ is:
$$\mathcal{L}(\theta) = \frac{1}{|\mathcal{D}|} \sum_{\tau \in \mathcal{D}} \ln P(\tau \mid \theta) = \theta^T \hat{\mu}_{\mathcal{D}} - \ln Z(\theta)$$
where $\hat{\mu}_{\mathcal{D}} = \frac{1}{|\mathcal{D}|} \sum_{\tau \in \mathcal{D}} \mu_\tau$ is the empirical expert feature expectation.
Differentiating with respect to $\theta$:
$$\nabla_\theta \mathcal{L}(\theta) = \hat{\mu}_{\mathcal{D}} - \frac{\nabla_\theta Z(\theta)}{Z(\theta)} = \hat{\mu}_{\mathcal{D}} - \sum_\tau P(\tau \mid \theta) \mu_\tau = \hat{\mu}_{\mathcal{D}} - \mathbb{E}_{\tau \sim P(\cdot \mid \theta)}[\mu_\tau]$$
At the maximum likelihood optimum $\nabla_\theta \mathcal{L}(\theta) = 0$:
$$\mathbb{E}_{\tau \sim P(\cdot \mid \theta)}[\mu_\tau] = \hat{\mu}_{\mathcal{D}}$$
Thus, MaxEnt IRL guarantees that the learner's expected feature counts match the expert's feature expectations while remaining maximally uncommitted (maximum entropy) regarding everything else.

```python
import math
from typing import List

# 3 discrete states with 1D feature phi(s) = [0.2, 0.6, 1.0]
phi = [0.2, 0.6, 1.0]
# Expert feature expectation: expert strongly prefers state 2
mu_expert = 0.85

theta = 0.0
learning_rate = 2.0

# Gradient ascent on log-likelihood
for it in range(150):
    weights = [math.exp(theta * f) for f in phi]
    z = sum(weights)
    probs = [w / z for w in weights]
    mu_model = sum(p * f for p, f in zip(probs, phi))
    grad = mu_expert - mu_model
    theta += learning_rate * grad

# Verify matching within tolerance
final_weights = [math.exp(theta * f) for f in phi]
final_probs = [w / sum(final_weights) for w in final_weights]
final_mu = sum(p * f for p, f in zip(final_probs, phi))

assert abs(final_mu - mu_expert) < 0.005, f"Feature matching failed: {final_mu} vs {mu_expert}"
print(f"[TEST PASS] MaxEnt IRL feature expectation matching verified: theta={theta:.3f}, mu_model={final_mu:.3f}")
```

---

### Solution 7: Sample-Efficient Learning in Observable POMDPs

#### Invertibility of Observation Operators in POMDPs
In an observable POMDP, let $\mathcal{S}$ be the hidden state space ($|\mathcal{S}| = d$) and $\mathcal{O}$ the observation space ($|\mathcal{O}| = m \ge d$).
The emission operator is represented as matrix $O \in \mathbb{R}^{m \times d}$ where $O_{o, s} = \Pr[O_t = o \mid S_t = s]$.
**Condition ($\alpha$-Observability, Jin et al. 2020)**:
$$\sigma_{\min}(O) \ge \alpha > 0$$
When this condition holds, $O$ has full column rank. The Moore-Penrose pseudo-inverse:
$$O^\dagger = (O^T O)^{-1} O^T \in \mathbb{R}^{d \times m}$$
satisfies $O^\dagger O = I_d$.
For any latent state probability vector $p_s \in \Delta^{d-1}$, the expected emission observation vector is $p_o = O p_s$.
Applying $O^\dagger$ directly reconstructs the hidden state distribution:
$$O^\dagger p_o = O^\dagger (O p_s) = (O^\dagger O) p_s = p_s$$
This invertibility allows observable operator models (OOMs) to bound predictive estimation errors stably by $\|O^\dagger\|_2 \le 1/\alpha$, avoiding the exponential history blowup $O(|\mathcal{A}|^H)$ and providing polynomial sample complexity $\mathrm{poly}(|\mathcal{S}|, |\mathcal{A}|, |\mathcal{O}|, H, 1/\alpha, 1/\varepsilon)$.

```python
from typing import List

# Emission matrix O for 2 latent states and 3 observations
# O has full column rank (singular values strictly positive)
O: List[List[float]] = [
    [0.7, 0.1],  # obs 0
    [0.2, 0.2],  # obs 1
    [0.1, 0.7]   # obs 2
]

# Compute O^T * O (2 x 2)
OT_O = [
    [sum(O[k][i] * O[k][j] for k in range(3)) for j in range(2)]
    for i in range(2)
]

# Invert 2x2 matrix OT_O
det = OT_O[0][0] * OT_O[1][1] - OT_O[0][1] * OT_O[1][0]
assert det > 1e-4, f"Matrix is singular: det={det}"

inv_OT_O = [
    [ OT_O[1][1] / det, -OT_O[0][1] / det],
    [-OT_O[1][0] / det,  OT_O[0][0] / det]
]

# Compute O_dagger = inv(OT_O) * O^T (2 x 3)
O_dagger = [
    [sum(inv_OT_O[i][k] * O[j][k] for k in range(2)) for j in range(3)]
    for i in range(2)
]

# Verify O_dagger * O == I_2
I_prod = [
    [sum(O_dagger[i][k] * O[k][j] for k in range(3)) for j in range(2)]
    for i in range(2)
]

assert abs(I_prod[0][0] - 1.0) < 1e-6 and abs(I_prod[1][1] - 1.0) < 1e-6
assert abs(I_prod[0][1]) < 1e-6 and abs(I_prod[1][0]) < 1e-6

print("[TEST PASS] Observable POMDP operator invertibility and Moore-Penrose recovery verified.")
```
