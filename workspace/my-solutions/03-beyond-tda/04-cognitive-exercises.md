# Student Exercise Workspace: Cognitive Science & Reinforcement Learning

**Branch**: Multiverse Branch 04 (`COG`)  
**Primary Monograph**: [`04-cognitive-science-and-reinforcement-learning.md`](../../../03-beyond-tda/branches/04-cognitive-science-and-reinforcement-learning.md)  
**Nexus Point on Sacred Spine**: Stage 01, Topic 03 (Dynamic Programming & Bellman Optimality)  
**Status**: In Progress  

---

## Instructions
Work through the 6 graded exercises below covering energy-based associative memories, Bellman value iteration, Modern Hopfield networks / Transformer attention duality, Thompson sampling regret bounds, Boltzmann machines, and Temporal Difference learning. Reference derivations are in Section 6 of [`04-cognitive-science-and-reinforcement-learning.md`](../../../03-beyond-tda/branches/04-cognitive-science-and-reinforcement-learning.md).

---

## Exercise 1 (Level 0 — Warmup: Hopfield Energy Calculation and Attractor State)
*Topic: Classical Hopfield Network & Lyapunov Stability*

### Problem Statement
Consider a 3-neuron Hopfield network with state vector $s \in \{-1, +1\}^3$, symmetric zero-diagonal weight matrix $W = \begin{pmatrix} 0 & 1 & -1 \\ 1 & 0 & 1 \\ -1 & 1 & 0 \end{pmatrix}$, and zero bias $b = 0$.
The Lyapunov energy is $E(s) = -\frac{1}{2} s^T W s$.
1. Compute the energy $E(s)$ for all $2^3 = 8$ states.
2. Identify all local minimum attractor states where every neuron satisfies $s_i = \operatorname{sgn}(\sum_j W_{ij} s_j)$.
3. Trace the asynchronous state updates starting from $s^{(0)} = (1, -1, -1)^T$.

### My Derivation & Proof Scratchpad
```markdown
[Calculate energies of all 8 states and trace convergence]
```

### Self-Check Rubric
- [ ] Evaluate $E(s)$ for $(1, 1, 1)^T$, $(1, 1, -1)^T$, etc.
- [ ] Verify that asynchronous single-bit flips strictly decrease $E(s)$ until a local minimum is reached.
- [ ] Confirm no periodic cycles of length $> 1$ exist under asynchronous dynamics.

---

## Exercise 2 (Level 1 — Foundational: Value Iteration on a 2-State Discounted MDP)
*Topic: Bellman Contraction Mapping & Fixed-Point Convergence*

### Problem Statement
Consider an infinite-horizon MDP with states $\{S_1, S_2\}$, discount factor $\gamma = 0.5$, and two actions:
- Action $a_1$: Stay in current state with probability 1. Rewards: $R(S_1, a_1) = 2$, $R(S_2, a_1) = 1$.
- Action $a_2$: Transition to other state with probability 1. Rewards: $R(S_1, a_2) = 0$, $R(S_2, a_2) = 4$.
1. Set initial value function $V^{(0)} = (0, 0)^T$. Compute $V^{(1)}$ and $V^{(2)}$ via the Bellman Optimality Operator $\mathcal{T}$.
2. Solve analytically for the exact fixed point $V^* = \mathcal{T} V^*$.
3. Compute the contractive bound $\|V^{(k)} - V^*\|_\infty \le \frac{\gamma^k}{1-\gamma} \|V^{(1)} - V^{(0)}\|_\infty$.

### My Derivation & Proof Scratchpad
```markdown
[Execute Bellman updates and solve linear system for V*]
```

### Self-Check Rubric
- [ ] $V^{(1)}(S_1) = \max(2 + 0, 0 + 0) = 2$, $V^{(1)}(S_2) = \max(1 + 0, 4 + 0) = 4$.
- [ ] Determine stationary policy: whether staying or alternating dominates asymptotically.
- [ ] Verify contraction rate $\gamma = 0.5 < 1$.

---

## Exercise 3 (Level 2 — Application: Equivalence of Modern Hopfield Step and Self-Attention)
*Topic: Continuous Associative Memory & Transformer Attention*

### Problem Statement
In Modern Hopfield Networks (Krotov & Hopfield 2016; Demircigil et al. 2017; Ramsauer et al. 2020), the energy of a query state $\xi \in \mathbb{R}^d$ given stored memory vectors $X = (x_1, \dots, x_N) \in \mathbb{R}^{d \times N}$ is:
$$E(\xi) = -\operatorname{lse}\left(\beta, X^T \xi\right) + \frac{1}{2} \|\xi\|^2$$
where $\operatorname{lse}(\beta, z) = \beta^{-1} \ln\left(\sum_{k=1}^N \exp(\beta z_k)\right)$.
1. Compute the gradient $\nabla_\xi E(\xi)$.
2. Show that applying a Concave-Convex Procedure (CCCP) update step $\xi^{(t+1)} \leftarrow \operatorname{argmin}_\xi E_{\text{convex}}(\xi) + \nabla E_{\text{concave}}(\xi^{(t)})^T \xi$ yields:
$$\xi^{(t+1)} = X \operatorname{softmax}\left(\beta X^T \xi^{(t)}\right)$$
3. Map this update rule directly to the scaled dot-product self-attention mechanism $\operatorname{Attention}(Q, K, V) = \operatorname{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V$.

### My Derivation & Proof Scratchpad
```markdown
[Differentiate the log-sum-exp energy and derive softmax attention]
```

### Self-Check Rubric
- [ ] $\nabla_\xi \operatorname{lse}(\beta, X^T \xi) = X \operatorname{softmax}(\beta X^T \xi)$.
- [ ] CCCP update sets $\xi^{(t+1)} = \nabla \operatorname{lse}(\beta, X^T \xi^{(t)})$.
- [ ] Identify $X^T$ with keys $K$, $\xi$ with query $Q$, and $X$ with values $V$.

---

## Exercise 4 (Level 3 — Analysis: Complete Regret Proof of Thompson Sampling for Bernoulli Bandits)
*Topic: Multi-Armed Bandits & Posterior Sampling*

### Problem Statement
Let $\mu_1 > \mu_2 \ge \dots \ge \mu_K$ be mean rewards of $K$ Bernoulli arms.
1. Formulate Thompson Sampling using conjugate Beta priors $\operatorname{Beta}(\alpha_i, \beta_i)$.
2. Define pseudo-regret $R(T) = T \mu_1 - \sum_{t=1}^T \mathbb{E}[\mu_{I_t}]$.
3. Outline Agrawal & Goyal's (2012) proof establishing that Thompson Sampling achieves asymptotic regret $R(T) \le (1+\epsilon) \sum_{i=2}^K \frac{\ln T}{\operatorname{KL}(\mu_i, \mu_1)} \Delta_i + O\left(\frac{K}{\epsilon^2}\right)$.

### My Derivation & Proof Scratchpad
```markdown
[Analyze Beta posterior update and arm selection decomposition]
```

### Self-Check Rubric
- [ ] Beta update: $\alpha_i \leftarrow \alpha_i + r_t$, $\beta_i \leftarrow \beta_i + (1 - r_t)$.
- [ ] Partition rounds into cases where optimal arm parameter is underestimated vs. suboptimal arm overestimated.
- [ ] Match the Lai-Robbins logarithmic lower bound asymptotically.

---

## Exercise 5 (Level 4 — Synthesis: Contrastive Divergence and Free Energy in RBMs)
*Topic: Energy-Based Probabilistic Models & MCMC Sampling*

### Problem Statement
In a Restricted Boltzmann Machine with visible units $v \in \{0, 1\}^D$ and hidden units $h \in \{0, 1\}^F$:
1. Write the joint energy $E(v, h) = -v^T W h - b^T v - c^T h$ and marginal probability $P(v) = \frac{1}{Z} \sum_h e^{-E(v, h)}$.
2. Derive the negative log-likelihood gradient $\nabla_W (-\ln P(v)) = -\mathbb{E}_{h|v}[v h^T] + \mathbb{E}_{v', h'}[v' {h'}^T]$.
3. Explain why Hinton's Contrastive Divergence with 1 step of Gibbs sampling ($\text{CD}_1$) provides an effective proxy for the intractable second term.

### My Derivation & Proof Scratchpad
```markdown
[Derive log-partition derivative and contrast data vs. model distributions]
```

### Self-Check Rubric
- [ ] Free energy formulation: $F(v) = -b^T v - \sum_j \ln(1 + e^{c_j + W_{\cdot j}^T v})$.
- [ ] Positive phase corresponds to expectation conditioned on data; negative phase to expectation over model distribution.
- [ ] Trace 1-step Gibbs chain $v^{(0)} \to h^{(0)} \to v^{(1)} \to h^{(1)}$.

---

## Exercise 6 (Level 5 — Research Frontier: Dopaminergic Temporal Difference and Off-Policy Divergence)
*Topic: Neuroscience-TDS Alignment & The Deadly Triad*

### Problem Statement
The "Deadly Triad" of reinforcement learning consists of:
1. Function approximation (linear or neural).
2. Bootstrapping (dynamic programming / TD updates).
3. Off-policy learning (behavior distribution $\ne$ target policy).
Explain:
1. Tsitsiklis and Van Roy's (1997) counterexample where TD(0) with linear function approximation diverges under off-policy sampling.
2. How Gradient TD (GTD2 / TDC) methods reformulate the objective as minimizing the Projected Bellman Error (MSPBE) to guarantee convergence.
3. How Schultz, Dayan, and Montague's (1997) dopamine hypothesis maps the reward prediction error $\delta_t = r_{t+1} + \gamma V(s_{t+1}) - V(s_t)$ to phasic firing of dopamine neurons in the substantia nigra pars compacta.

### My Derivation & Proof Scratchpad
```markdown
[Analyze off-policy divergence mechanics and dopamine prediction error alignment]
```

### Self-Check Rubric
- [ ] Show how off-policy weighting matrix $D$ destroys the non-expansiveness of the projected Bellman operator $\Pi_D \mathcal{T}^\pi$.
- [ ] Formulate MSPBE: $\|V_\theta - \Pi_D \mathcal{T}^\pi V_\theta\|_D^2$.
- [ ] Connect phasic dopamine release to positive $\delta_t$ and depression below baseline to negative $\delta_t$.
