# Sub-Branch 13.1: Markov Decision Processes and Reinforcement Learning

**Parent Branch**: [`../`](../README.md) (Cognitive Science and Reinforcement Learning)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Sequential decision making under uncertainty models an agent interacting with an environment over discrete time steps: at state $s$, the agent selects action $a$, receives scalar feedback reward $r$, and transitions to next state $s'$. When the environment dynamics are unknown, the agent must balance exploring untested actions to discover high rewards versus exploiting known lucrative actions.

---

## 2. Mathematical Formalization

### 2.1 Multi-Armed Bandits
- **UCB1 (Auer et al. 2002)**: Selects arm $i = \arg\max_k \left( \hat{\mu}_k + \sqrt{\frac{2 \ln t}{N_k(t)}} \right)$ based on the Upper Confidence Bound derived from Chernoff-Hoeffding inequalities. Regret is bounded by $O(\ln T)$.
- **EXP3 (Adversarial Bandits)**: Maintains probability weights $w_i(t+1) = w_i(t) \exp(\eta \hat{r}_i(t))$, where $\hat{r}_i(t) = \frac{r_i(t) \mathbb{I}\{A_t = i\}}{p_i(t)}$ is the unbiased importance-weighted reward estimate. Guarantees $O(\sqrt{K T \ln K})$ minimax regret against arbitrary non-stationary adversaries.

### 2.2 MDPs and Temporal Difference Learning
- **Bellman Expectation Equations**:
  $$V^\pi(s) = \sum_{a} \pi(a \mid s) \left[ R(s, a) + \gamma \sum_{s'} P(s' \mid s, a) V^\pi(s') \right]$$
- **Q-Learning (Watkins 1989)**: Off-policy asynchronous TD update:
  $$Q(s, a) \leftarrow Q(s, a) + \alpha \left[ r + \gamma \max_{a'} Q(s', a') - Q(s, a) \right]$$
  Converges to $Q^*$ with probability 1 under Robbins-Monro conditions on the learning rate $\sum \alpha_t = \infty, \sum \alpha_t^2 < \infty$.
- **Policy Gradient Theorem (Sutton et al. 2000)**:
  $$\nabla_\theta J(\theta) = \mathbb{E}_{\pi_\theta} \left[ \nabla_\theta \ln \pi_\theta(a \mid s) \, Q^{\pi_\theta}(s, a) \right]$$

---

## 3. Enterprise Applications

- **Semiconductor Floorplanning (Google AlphaChip)**: RL agent sequentially placing macros to optimize wirelength and routing congestion on Google TPU designs.
- **Automated Algorithmic Trading**: High-frequency order execution using actor-critic policy networks to minimize trade slippage and market impact.
