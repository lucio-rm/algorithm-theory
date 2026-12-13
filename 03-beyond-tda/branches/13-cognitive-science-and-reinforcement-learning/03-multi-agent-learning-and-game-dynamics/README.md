# Sub-Branch 13.3 — Multi-Agent Learning and Game Dynamics

> **Parent Branch**: [Cognitive Science and Reinforcement Learning](../README.md)  
> **Companion Module**: [`cognitive_and_rl.py`](../cognitive_and_rl.py) (`EXP3AdversarialBandit`, `BellmanContractionSolver`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Standard reinforcement learning assumes a stationary world—like playing against a fixed physics engine. Yet in robotics crowds, financial markets, or autonomous driving intersections, *the environment is full of other intelligent agents simultaneously adapting to you!* Two key questions emerge:
1. **Inverse Reinforcement Learning (MaxEnt IRL)**: Instead of hand-coding a brittle reward function (which agents notoriously game), how can we infer the hidden reward function driving an expert human's demonstrations? **Maximum Entropy IRL** picks the unique Boltzmann trajectory distribution matching observed expert feature averages without adding spurious bias.
2. **Restless Multi-Armed Bandits (RMABs)**: When $N$ evolving stochastic processes (machines degrading, patients needing outreach) continue changing state even when *not* selected, **Whittle's Index** decouples an exponentially coupled $N$-arm POMDP into $N$ independent 1-arm calibration subproblems!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\zeta = (s_0, a_0, \dots, s_T)$ | Trajectory through MDP $(\mathcal{S}, \mathcal{A})$; $\phi(\zeta) = \sum_{t=0}^T \phi(s_t) \in \mathbb{R}^d$ is feature count vector. |
| $\tilde{\mu} = \frac{1}{N} \sum_{i=1}^N \phi(\zeta_i)$ | Empirical average feature expectation across $N$ expert demonstrations. |
| $P_\theta(\zeta) = \frac{1}{Z(\theta)} \exp(\theta^T \phi(\zeta))$ | Exponential-family MaxEnt trajectory distribution with partition function $Z(\theta) = \sum_\zeta e^{\theta^T \phi(\zeta)}$. |
| $W \in \mathbb{R}$ | Passive subsidy (virtual reward for *not* pulling an arm) in a Restless Bandit problem. |
| $W_i^*(s)$ | **Whittle Index** of arm $i$ in state $s$: minimum subsidy $W$ making passive ($a=0$) at least as good as active ($a=1$). |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Maximum Entropy IRL Convexity & Feature-Matching Gradient (Ziebart et al., 2008)
Given expert feature expectation $\tilde{\mu} \in \mathbb{R}^d$, consider the primal maximum-entropy optimization over trajectory distributions $P \in \Delta(\mathcal{Z})$:
$$\max_{P \ge 0} \; H(P) = -\sum_{\zeta} P(\zeta) \ln P(\zeta) \quad \text{s.t.} \quad \sum_{\zeta} P(\zeta) \phi(\zeta) = \tilde{\mu}, \quad \sum_\zeta P(\zeta) = 1.$$

**Theorem 3.1 (Ziebart, Maas, Bagnell & Dey, *AAAI* 2008).** *The unique primal solution is the exponential Boltzmann distribution $P_\theta(\zeta) = \frac{1}{Z(\theta)} \exp(\theta^T \phi(\zeta))$, and its convex dual maximizes log-likelihood $\mathcal{L}(\theta) = \theta^T \tilde{\mu} - \ln Z(\theta)$, whose exact gradient is the feature-expectation discrepancy:*
$$\nabla_\theta \mathcal{L}(\theta) = \tilde{\mu} - \mathbb{E}_{\zeta \sim P_\theta}[\phi(\zeta)] = \tilde{\mu} - \sum_{s \in \mathcal{S}} D_s(\theta) \phi(s).$$

*Proof (Step-by-Step via Lagrangian & Log-Partition Differentiation).*
1. Form the Lagrangian with multipliers $\theta \in \mathbb{R}^d$ and $\lambda_0 \in \mathbb{R}$:
   $$\Lambda(P, \theta, \lambda_0) = -\sum_\zeta P(\zeta) \ln P(\zeta) + \theta^T \left(\sum_\zeta P(\zeta)\phi(\zeta) - \tilde{\mu}\right) + \lambda_0 \left(\sum_\zeta P(\zeta) - 1\right).$$
2. Setting $\frac{\partial \Lambda}{\partial P(\zeta)} = -(1 + \ln P(\zeta)) + \theta^T \phi(\zeta) + \lambda_0 = 0$ yields $P_\theta(\zeta) = \frac{1}{Z(\theta)} \exp(\theta^T \phi(\zeta))$ where $Z(\theta) = \sum_{\zeta'} \exp(\theta^T \phi(\zeta'))$ enforces $\sum P_\theta(\zeta) = 1$.
3. Substituting $P_\theta$ back gives the unconstrained convex dual objective $\min_\theta (\ln Z(\theta) - \theta^T \tilde{\mu})$ (equivalently maximizing $\mathcal{L}(\theta) = \theta^T \tilde{\mu} - \ln Z(\theta)$). Differentiating $\ln Z(\theta)$ directly:
   $$\nabla_\theta \ln Z(\theta) = \frac{1}{Z(\theta)} \sum_\zeta \exp(\theta^T \phi(\zeta)) \phi(\zeta) = \sum_\zeta P_\theta(\zeta) \phi(\zeta) = \mathbb{E}_{P_\theta}[\phi(\zeta)].$$
4. Thus $\nabla_\theta \mathcal{L}(\theta) = \tilde{\mu} - \mathbb{E}_{P_\theta}[\phi(\zeta)]$, and because $\phi(\zeta) = \sum_s \mathbf{1}[s \in \zeta] \phi(s)$, grouping by state yields $\sum_{s \in \mathcal{S}} D_s(\theta) \phi(s)$ where $D_s(\theta)$ is the expected state visitation frequency computed via forward-backward soft Bellman DP! Since the Hessian $-\nabla_\theta^2 \mathcal{L}(\theta) = \operatorname{Cov}_{P_\theta}(\phi(\zeta)) \succeq 0$, $\mathcal{L}(\theta)$ is globally concave! $\blacksquare$

### B. Whittle Indexability & Weber–Weiss Asymptotic Optimality (1990)
In an $N$-arm Restless Bandit where at most $M = \alpha N$ arms can be activated per step, solving the coupled MDP requires exponential $O(|\mathcal{S}|^N)$ space. Whittle (1988) relaxed the hard per-step budget $\sum_{i=1}^N a_i(t) \le M$ to a long-run expected budget via a single Lagrange multiplier $W$ (passive subsidy), decomposing the problem into $N$ independent 1-arm MDPs!
- An arm is **Whittle indexable** if the passive-optimal state set $\mathcal{P}(W) = \{s \in \mathcal{S} : a^*(s; W) = 0\}$ grows monotonically ($\mathcal{P}(W_1) \subseteq \mathcal{P}(W_2)$ for $W_1 \le W_2$) from $\emptyset$ to $\mathcal{S}$.
- **Weber & Weiss (1990)** proved that under indexability and an ergodic global-attractor condition, activating the $M$ arms with the **highest** current Whittle indices $W_i^*(s_i)$ is asymptotically optimal as $N, M \to \infty$ with $M/N = \alpha$ fixed!

---

## 4. Worked Numerical Trace

1. **MaxEnt IRL Feature-Matching Gradient Check**:
   Consider a 2-state deterministic trajectory space $\mathcal{Z} = \{\zeta_A, \zeta_B\}$ with $\phi(\zeta_A) = (1, 0)^T$, $\phi(\zeta_B) = (0, 1)^T$, and expert demonstrations choosing $\zeta_A$ $75\%$ of the time ($\tilde{\mu} = (0.75, 0.25)^T$):
   - At current parameter $\theta^{(0)} = (0, 0)^T$: $Z(0) = e^0 + e^0 = 2$, so $P_0 = (0.5, 0.5)$ and expected features $\mathbb{E}_{P_0}[\phi] = (0.5, 0.5)^T$.
   - Exact gradient: $\nabla_\theta \mathcal{L}(0) = (0.75, 0.25)^T - (0.5, 0.5)^T = (+0.25, -0.25)^T$ (raises reward on $\zeta_A$, lowers on $\zeta_B$!).
   - Exact optimum $\nabla_\theta \mathcal{L}(\theta^*) = 0$ solves $\frac{e^{\theta_1^*}}{e^{\theta_1^*} + e^{\theta_2^*}} = 0.75 \implies \theta_1^* - \theta_2^* = \ln(3) \approx \mathbf{1.0986}$!
2. **Whittle Index Calculation on a 2-State Arm** ($\mathcal{S} = \{0, 1\}$, $\gamma = 0.8$):
   - Suppose passive ($a=0$) earns $R(s, 0) + W$ and transitions $1 \to 0$ w.p. $0.5$, while active ($a=1$) earns $R(s, 1)$ and resets to $1$.
   - Solving $Q(s, a=0; W) = Q(s, a=1; W)$ as linear equations in $W$ yields the exact threshold $W^*(s)$ where active and passive break even (for state $0$ vs. state $1$, e.g., $W^*(0) = -0.780$ and $W^*(1) = 3.571$ in our workspace unit test suite!).

---

## 5. Complexity Comparison Table

| Multi-Agent / IRL Method | Problem Solved | Complexity | Limitation / Assumption |
| :--- | :--- | :--- | :--- |
| **MaxEnt IRL (Ziebart 2008)** | Reward recovery from demos | $O(\lvert \mathcal{S} \rvert^2 \lvert \mathcal{A} \rvert H)$ per grad step | Requires partition $Z(\theta)$ (intractable in huge continuous $\mathcal{S}$) |
| **Whittle Index RMAB** | $N$-arm coupled restless scheduling | $O(N \cdot \text{poly}(\lvert \mathcal{S} \rvert))$ offline + $O(N\log N)$ online | Requires **indexability**; non-indexable arms can fail |
| **Multi-Agent No-Regret (MWU/CFR)** | Repeated game learning | $O(1/\sqrt{T})$ to CCE / Nash (2p0s) | General-sum converges to CCE, *not* Nash |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Reward Ambiguity & Unidentifiability in IRL**: Adding any constant or potential shaping $R'(s, a, s') = R(s, a) + \gamma \Phi(s') - \Phi(s)$ leaves the optimal policy completely unchanged! MaxEnt IRL only pins down rewards up to potential shaping / scaling, and requires diverse demonstrations covering state transitions.
2. **Non-Indexable Restless Bandits**: Not every RMAB satisfies Whittle indexability ($\mathcal{P}(W)$ monotone in $W$); on non-indexable arms, myopic Whittle priority can underperform LP-index / fluid-relaxation heuristics (e.g., LP-priority index of Verloop 2016).
3. **Python Implementation Walkthrough ([`cognitive_and_rl.py`](../cognitive_and_rl.py))**:
   - Inspect soft Bellman / RL solvers and multi-agent dynamics in [`cognitive_and_rl.py`](../cognitive_and_rl.py), and compare with the MaxEnt IRL & Whittle Index verifications in [`other-fields/inverse-reinforcement-learning-and-maxent.md`](../../../other-fields/inverse-reinforcement-learning-and-maxent.md) and [`other-fields/stochastic-control-and-restless-bandits.md`](../../../other-fields/stochastic-control-and-restless-bandits.md).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`strategic-games-and-equilibria`](../../02-algorithmic-game-theory/01-strategic-games-and-equilibria/README.md) | [`markov-decision-processes-and-rl`](../01-markov-decision-processes-and-rl/README.md).
- **Verified References**: Ziebart, Maas, Bagnell & Dey (2008, *AAAI*); Whittle (1988, *J. Appl. Probab.*); Weber & Weiss (1990, *J. Appl. Probab.*).
- **Mastery Check**:
  - [ ] Derive $P_\theta(\zeta) = \frac{1}{Z(\theta)} \exp(\theta^T \phi(\zeta))$ and $\nabla_\theta \mathcal{L}(\theta) = \tilde{\mu} - \mathbb{E}_{P_\theta}[\phi(\zeta)]$ from Maximum Entropy duality.
  - [ ] Explain why potential-based reward shaping $R + \gamma\Phi(s') - \Phi(s)$ preserves optimal policies yet creates IRL ambiguity.
  - [ ] Define Whittle indexability and compute the exact break-even subsidy $W^*(s)$ on a 2-state restless arm.
  - [ ] Contrast multi-agent no-regret convergence (CCE) with non-stationary Q-learning instability.
