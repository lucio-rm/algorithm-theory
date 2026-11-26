# Branch 13: Cognitive Science and Reinforcement Learning

**Disciplinary Code**: `03.13`  
**Parent Stage**: Stage 03 (Beyond Theory of Algorithms & The Multiverse)  
**Divergence Origin**: Core TDA Topic `01.04` (Dynamic Programming / Bellman Equations) and Stage 02 Topic `02.06` (Online & Learning-Augmented Algorithms)  
**Companion Implementation**: [`cognitive_and_rl.py`](cognitive_and_rl.py)

---

## 1. Plain-Language Overview & Epistemological Motivation

In classical dynamic programming, state transition probabilities and reward matrices are assumed to be known in advance. In **Reinforcement Learning (RL) and Cognitive Science**, an agent interacts sequentially with an unknown stochastic environment, learning an optimal policy purely from evaluative trial-and-error rewards without an explicit environment model.

The three intellectual axes of this branch:
1. **Theoretical Reinforcement Learning & Bandits**: Exploration vs exploitation tradeoffs (UCB1, EXP3, Thompson Sampling), Markov Decision Processes (MDPs), Bellman contraction mappings, and PAC-MDP sample complexity bounds.
2. **Neural Associative Memories & Energy Landscapes**: Hopfield networks, attractor dynamics, and the Ramsauer et al. (2020) theorem proving that the modern continuous Hopfield update is mathematically identical to the attention mechanism of the Transformer architecture.
3. **Multi-Agent Learning, Game Dynamics & Inverse RL**: Reconstructing reward functions from expert demonstrations (MaxEnt IRL), Whittle indexability for restless bandits, and convergence of multi-agent policy gradients.

---

## 2. Mathematical Foundations, Formal Definitions & Landmark Theorems

### 2.1 Multi-Armed Bandits & Minimax Regret
In a $K$-armed bandit over $T$ rounds, the cumulative regret is:
$$R(T) = T \cdot \max_{i} \mu_i - \sum_{t=1}^T \mathbb{E}[r_t]$$
- **Stochastic Bandits (UCB1, Auer et al. 2002)**: Select arm $i$ maximizing $\hat{\mu}_i + \sqrt{\frac{2 \ln t}{T_i(t)}}$. Achieves optimal logarithmic regret $O\left( \sum_{i: \Delta_i > 0} \frac{\ln T}{\Delta_i} \right)$ matching the Lai-Robbins lower bound.
- **Adversarial Bandits (EXP3, Auer et al. 2002)**: Exponential-weight algorithm with exploration probability $\gamma = \sqrt{\frac{K \ln K}{(e - 1) T}}$. Achieves minimax optimal regret $O(\sqrt{K T \ln K})$.

### 2.2 Bellman Contraction Mapping & Dynamic Programming
An MDP is a 5-tuple $(S, A, P, R, \gamma)$ with discount factor $\gamma \in [0, 1)$.
The Bellman Optimality Operator $T^*: \mathbb{R}^{|S|} \to \mathbb{R}^{|S|}$ is:
$$(T^* V)(s) = \max_{a \in A} \left[ R(s, a) + \gamma \sum_{s' \in S} P(s' \mid s, a) V(s') \right]$$

**Theorem 2.1 (Banach Fixed-Point Contraction).** For any two value functions $U, V \in \mathbb{R}^{|S|}$, the Bellman operator is a $\gamma$-contraction in the supremum norm:
$$\|T^* U - T^* V\|_\infty \le \gamma \|U - V\|_\infty$$
By the Banach Fixed-Point Theorem, $T^*$ has a unique fixed point $V^*$, and Value Iteration $V_{k+1} = T^* V_k$ converges linearly at rate $\gamma^k$ to the unique optimal value function $V^*$.

### 2.3 Hopfield Attractors & The Transformer Attention Equivalence
A classical Hopfield network (1982) with binary spins $s \in \{-1, +1\}^N$ minimizes the quadratic Lyapunov energy $E(s) = -\frac{1}{2} s^\top W s$. It has an associative memory storage capacity limit $\alpha_c \approx 0.14 N$.

Modern continuous Hopfield networks (Krotov-Hopfield 2016, Demircigil et al. 2017) introduce continuous state vectors $\xi \in \mathbb{R}^d$ and exponential energy functions:
$$E(\xi) = - \frac{1}{\beta} \ln\left( \sum_{i=1}^M \exp(\beta X_i^\top \xi) \right) + \frac{1}{2} \|\xi\|^2$$
The storage capacity scales exponentially: $M = O(2^{d/2})$.

**Theorem 2.2 (Ramsauer et al. 2020 Equivalence Theorem).** Applying concave-convex procedure (CCCP) energy minimization to the continuous Hopfield energy function yields the discrete one-step update rule:
$$\xi^{\text{new}} = X^\top \text{softmax}(\beta X \xi)$$
This update is mathematically identical to the **Scaled Dot-Product Attention** mechanism of the Transformer architecture ($A = \text{softmax}(Q K^\top / \sqrt{d_k}) V$ with $\beta = 1/\sqrt{d_k}$)! Consequently, Transformer self-attention is an associative memory attractor retrieval process.

---

## 3. Sub-Branches and Specialized Leaf Topics

1. [`01-markov-decision-processes-and-rl/`](01-markov-decision-processes-and-rl/)
   - Stochastic and adversarial bandits: UCB1, EXP3, Thompson Sampling, LinUCB.
   - MDPs, Bellman expectation and optimality equations, contraction proofs.
   - Value Iteration, Policy Iteration, Q-learning, TD($\lambda$), Policy Gradient Theorem, PPO.
   - PAC-MDP sample complexity bounds (E3, R-MAX).
2. [`02-neural-associative-memories-and-energy/`](02-neural-associative-memories-and-energy/)
   - Classical Hopfield networks, Hebbian learning, spurious states, spin-glass limits.
   - Continuous Hopfield networks and exponential storage capacity.
   - The Ramsauer et al. mathematical equivalence to Transformer attention.
   - Boltzmann machines, energy-based models, and contrastive divergence.
3. [`03-multi-agent-learning-and-game-dynamics/`](03-multi-agent-learning-and-game-dynamics/)
   - Inverse Reinforcement Learning (IRL): Ng-Russell linear programming, Maximum Entropy IRL (Ziebart).
   - Restless Multi-Armed Bandits (RMAB): Whittle indexability, priority scheduling.
   - Multi-agent policy gradient dynamics, Nash equilibrium convergence, Markov games.

---

## 4. Multi-Level Progressive Curriculum (Levels 0–5)

- **Level 0 (Intuition)**: The multi-armed bandit casino problem; Pavlovian conditioning vs operant learning; Pavlov associative memory.
- **Level 1 (Bandits & Bellman Basics)**: Implementing $\varepsilon$-greedy and UCB1 in Python; evaluating gridworld MDPs via value iteration.
- **Level 2 (Contraction Proofs & Attractors)**: Proving the Bellman operator is a supremum norm contraction; simulating classical binary Hopfield memory recall.
- **Level 3 (Algorithmic Implementations)**: Building EXP3 adversarial bandit with importance weighting; implementing continuous modern Hopfield networks in Python.
- **Level 4 (Doctoral Advanced Topics)**: PAC-MDP sample complexity proofs; proving the Ramsauer attention equivalence via CCCP; Whittle indexability conditions.
- **Level 5 (Frontier Doctoral Research)**: Minimax regret lower bounds for offline RL under partial coverage; sample complexity in non-linear partially observable MDPs (POMDPs).

---

## 5. Level 6 Open Research Challenges

- **Challenge 6.1 (Sample Complexity in Non-Linear POMDPs)**: Deriving tight polynomial sample complexity bounds for reinforcement learning with general non-linear neural function approximation in Partially Observable MDPs without structural low-rank assumptions.
- **Challenge 6.2 (Offline RL Minimax Bounds without Density Ratio Boundedness)**: Establishing minimax optimal offline RL policy guarantees in continuous state spaces when the data collection distribution has partial coverage.

---

## 6. Documented Historical Enterprise Optimization Use Cases

1. **YouTube / Netflix Recommendation Systems**:
   - *Problem*: Recommending personalized video content to hundreds of millions of users in real time under shifting user preferences.
   - *Mechanism*: Contextual multi-armed bandits (LinUCB / Thompson Sampling) balancing exploration of newly uploaded videos with exploitation of proven hits.
2. **Anthropic / OpenAI Alignment (RLHF & DPO)**:
   - *Problem*: Aligning large language model generation with human values and instruction following without reward hacking.
   - *Mechanism*: Reinforcement Learning from Human Feedback using PPO and Direct Preference Optimization (DPO) derived from Bradley-Terry preference models.
3. **Google DeepMind AlphaChip (Semiconductor Floorplanning)**:
   - *Problem*: Placing tens of thousands of macros and standard cells on Google TPU v5/v6 microprocessors in hours rather than weeks of human engineering.
   - *Mechanism*: Deep reinforcement learning policy networks placing macros sequentially while optimizing wirelength, routing congestion, and thermal density.

---

## 6.5 Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from Dynamic Programming (`01.04`) and Randomized/Online Algorithms (`01.09`, `02.06`) when an agent learns policies sequentially under unknown transition kernels, bandit feedback, or associative energy landscapes.
2. **What Is Genuinely Algorithmic**: Bellman $\gamma$-contraction fixed-point proofs for Value/Policy Iteration, UCB1 $O(\sqrt{KT\ln T})$ and EXP3 adversarial bandit regret bounds, modern dense Hopfield / attention energy convergence (`Ramsauer et al.`), MaxEnt IRL convex duals, and Whittle indexability in restless bandits.
3. **Required Mathematical Foundations**: Banach fixed-point theorem in $\|\cdot\|_\infty$ (`00.1`), Hoeffding/Azuma concentration inequalities (`00.1`, `01.09`), convex conjugates and KL regularization (`03.05`, `03.08`).
4. **Topics Belonging to a Separate Discipline**: Wet-lab neurophysiology (patch-clamp electrophysiology, fMRI neuroimaging protocols), clinical cognitive psychology, and neural-network engineering frameworks lacking regret or convergence guarantees belong outside TDA.
5. **Cross-Branch Knowledge Transfer**: Shares Multiplicative Weights / EXP3 with Algorithmic Game Theory (`03.02`) and Online Learning (`02.06`), spin-glass energy landscapes with Statistical Physics (`03.11`), and feeds directly into the monographs [`stochastic-control-and-restless-bandits.md`](../../other-fields/stochastic-control-and-restless-bandits.md) and [`inverse-reinforcement-learning-and-maxent.md`](../../other-fields/inverse-reinforcement-learning-and-maxent.md).
6. **What a Student Should Learn**: Prove Bellman optimality via $\|\cdot\|_\infty$ contraction, derive UCB1 and EXP3 minimax regret bounds, verify Hopfield/attention Lyapunov energy descent, and test agents in [`cognitive_and_rl.py`](cognitive_and_rl.py).

---

## 7. Verified Scientific Bibliography

1. **Sutton, R. S., & Barto, A. G. (2018)**. *Reinforcement Learning: An Introduction*. **MIT Press**, 2nd Edition.
2. **Auer, P., Cesa-Bianchi, N., & Fischer, P. (2002)**. *Finite-time analysis of the multiarmed bandit problem*. **Machine Learning**, 47(2), 235–256. [DOI: 10.1023/A:1013689704352]
3. **Hopfield, J. J. (1982)**. *Neural networks and physical systems with emergent collective computational abilities*. **Proceedings of the National Academy of Sciences**, 79(8), 2554–2558. [DOI: 10.1073/pnas.79.8.2554]
4. **Ramsauer, H. et al. (2020)**. *Hopfield networks is all you need*. **ICLR 2021**, arXiv:2008.02217.
5. **Ziebart, B. D., Maas, A. L., Bagnell, J. A., & Dey, A. K. (2008)**. *Maximum entropy inverse reinforcement learning*. **AAAI 2008**, 1433–1438.
6. **Whittle, P. (1988)**. *Restless bandits: Activity allocation in a changing world*. **Journal of Applied Probability**, 25(A), 287–298. [DOI: 10.2307/3214163]

---

## 8. Mastery Verification Checklist

- [ ] Can prove that the Bellman optimality operator $\mathcal{T}^*$ is a $\gamma$-contraction in $\|\cdot\|_\infty$ and deduce Value/Policy Iteration convergence.
- [ ] Can derive the $O(\sqrt{KT \ln T})$ UCB1 stochastic regret bound via Hoeffding's inequality and the $O(\sqrt{KT \ln K})$ EXP3 adversarial regret bound.
- [ ] Can verify Lyapunov energy descent for classical binary Hopfield networks and trace the CCCP equivalence between dense modern Hopfield updates and Transformer attention.
- [ ] Can formulate MaxEnt Inverse Reinforcement Learning as convex dual feature-expectation matching and verify Whittle indexability conditions.
- [ ] Solved all 7 exercises in [`exercises/problems.md`](exercises/problems.md) against [`exercises/solutions.md`](exercises/solutions.md) and verified [`cognitive_and_rl.py`](cognitive_and_rl.py).
