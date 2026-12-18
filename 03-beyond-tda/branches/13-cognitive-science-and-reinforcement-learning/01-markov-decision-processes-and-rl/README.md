# Sub-Branch 13.1 — Markov Decision Processes and Reinforcement Learning

> **Parent Branch**: [Cognitive Science and Reinforcement Learning](../README.md)  
> **Companion Module**: [`cognitive_and_rl.py`](../cognitive_and_rl.py) (`BellmanContractionSolver`, `EXP3AdversarialBandit`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

How does an autonomous agent learn to act optimally when every action both earns an immediate reward *and* steers it into a brand-new state with unknown future consequences? Two pillars organize sequential decision making:
1. **Multi-Armed Bandits (Stateless Exploration vs. Exploitation)**: An agent pulls one of $K$ arms per round without state transitions. Stochastic **UCB1** constructs optimism confidence intervals ($O(\ln T)$ regret), while adversarial **EXP3** hedges probabilistically with importance-weighted rewards ($O(\sqrt{K T \ln K})$ regret).
2. **Markov Decision Processes (MDPs) & Bellman Contraction**: When actions shift states $s \xrightarrow{a} s'$ with discount $\gamma \in (0, 1)$, the Bellman operator $T^*$ is a $\gamma$-contraction in $\|\cdot\|_\infty$—guaranteeing unique optimal values $V^*$ via dynamic programming (Value/Policy Iteration) or sample-based **Q-Learning**.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $(\mathcal{S}, \mathcal{A}, P, R, \gamma)$ | MDP tuple: finite states $\mathcal{S}$, actions $\mathcal{A}$, transitions $P(s' \mid s, a)$, rewards $R(s, a) \in [0, R_{\max}]$, discount $\gamma \in [0, 1)$. |
| $\pi(a \mid s)$ | Stationary policy mapping states to action distributions; $V^\pi(s)$ is expected $\gamma$-discounted return. |
| $T^* V(s) = \max_{a \in \mathcal{A}} [R(s,a) + \gamma \sum_{s'} P(s'\mid s,a) V(s')]$ | Bellman optimality operator on $\mathbb{R}^{\lvert \mathcal{S} \rvert}$. |
| $\operatorname{Reg}(T)$ | Bandit regret: $\max_{i \in [K]} \sum_{t=1}^T r_i(t) - \mathbb{E}[\sum_{t=1}^T r_{A_t}(t)]$. |
| $\hat{r}_i(t) = \frac{r_i(t) \mathbf{1}[A_t = i]}{p_i(t)}$ | Unbiased importance-weighted reward estimator used in EXP3. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Banach Contraction Proof of Bellman Optimality (Puterman, 1994)
**Theorem 3.1 (Bellman Contraction & Value Iteration).** *For any $\gamma \in [0, 1)$, the Bellman optimality operator $T^*$ is a $\gamma$-contraction in the sup-norm $\|\cdot\|_\infty$: $\|T^* U - T^* V\|_\infty \le \gamma \|U - V\|_\infty$ for all $U, V \in \mathbb{R}^{|\mathcal{S}|}$. Consequently, $T^*$ has a unique fixed point $V^*$, and Value Iteration $V_{k+1} = T^* V_k$ satisfies $\|V_k - V^*\|_\infty \le \gamma^k \|V_0 - V^*\|_\infty$.*

*Proof (Step-by-Step).*
1. Fix an arbitrary state $s \in \mathcal{S}$. Without loss of generality assume $(T^* U)(s) \ge (T^* V)(s)$, and let $a^* \in \arg\max_{a \in \mathcal{A}} \big[R(s, a) + \gamma \sum_{s'} P(s' \mid s, a) U(s')\big]$.
2. Because $(T^* V)(s) = \max_a [\dots] \ge R(s, a^*) + \gamma \sum_{s'} P(s' \mid s, a^*) V(s')$, subtracting gives:
   $$0 \le (T^* U)(s) - (T^* V)(s) \le \gamma \sum_{s' \in \mathcal{S}} P(s' \mid s, a^*) \big(U(s') - V(s')\big).$$
3. Applying the triangle inequality and $\sum_{s'} P(s' \mid s, a^*) = 1$:
   $$|(T^* U)(s) - (T^* V)(s)| \le \gamma \sum_{s'} P(s' \mid s, a^*) |U(s') - V(s')| \le \gamma \|U - V\|_\infty \sum_{s'} P(s' \mid s, a^*) = \gamma \|U - V\|_\infty.$$
4. Taking $\max_{s \in \mathcal{S}}$ proves $\|T^* U - T^* V\|_\infty \le \gamma \|U - V\|_\infty$. By the Banach Fixed-Point Theorem on the complete metric space $(\mathbb{R}^{|\mathcal{S}|}, \|\cdot\|_\infty)$, $T^*$ admits a unique fixed point $V^*$ and $V_k \to V^*$ geometrically at rate $\gamma^k$! $\blacksquare$

### B. Unbiasedness & Second-Moment Bound in EXP3 (Auer et al., 2002)
In EXP3 with $p_i(t) = (1 - \gamma_{\text{exp}}) \frac{w_i(t)}{\sum_j w_j(t)} + \frac{\gamma_{\text{exp}}}{K}$:
- **Unbiasedness**: Conditioned on history $\mathcal{F}_{t-1}$, $\mathbb{E}[\hat{r}_i(t) \mid \mathcal{F}_{t-1}] = p_i(t) \frac{r_i(t)}{p_i(t)} + (1 - p_i(t)) \cdot 0 = r_i(t)$!
- **Bounded Second Moment**: $\mathbb{E}[\sum_{i=1}^K p_i(t) \hat{r}_i(t)^2 \mid \mathcal{F}_{t-1}] = \sum_{i=1}^K p_i(t) \cdot p_i(t) \frac{r_i(t)^2}{p_i(t)^2} = \sum_{i=1}^K r_i(t)^2 \le K$ (note the crucial cancellation of $1/p_i(t)$!). Plugging into the MWU potential $\Phi_t = \sum_i w_i(t)$ yields $\operatorname{Reg}(T) \le 2 \sqrt{(e - 1) K T \ln K} = O(\sqrt{K T \ln K})$!

---

## 4. Worked Numerical Trace

Trace **Value Iteration** on a 2-state MDP $\mathcal{S} = \{s_0, s_1\}$, $\mathcal{A} = \{\text{stay}, \text{go}\}$, $\gamma = 0.8$:
- From $s_0$: `stay` gives $R=1$, transitions $s_0$ ($p=1$); `go` gives $R=0$, transitions $s_1$ ($p=1$).
- From $s_1$: `stay` gives $R=3$, transitions $s_1$ ($p=0.5$), $s_0$ ($p=0.5$).
Start with $V_0 = (0, 0)$:
1. **Iteration 1**:
   - $V_1(s_0) = \max\big(1 + 0.8(0), \; 0 + 0.8(0)\big) = \mathbf{1.0}$.
   - $V_1(s_1) = 3 + 0.8(0.5 \cdot 0 + 0.5 \cdot 0) = \mathbf{3.0}$.
2. **Iteration 2**:
   - $V_2(s_0) = \max\big(1 + 0.8(1.0) = 1.8, \; 0 + 0.8(3.0) = 2.4\big) = \mathbf{2.4}$ (`go` now beats `stay`!).
   - $V_2(s_1) = 3 + 0.8(0.5 \cdot 1.0 + 0.5 \cdot 3.0) = 3 + 1.6 = \mathbf{4.6}$.
3. **Exact Fixed Point $V^*$** (under `go` from $s_0$): $V^*(s_0) = 0.8 V^*(s_1)$ and $V^*(s_1) = 3 + 0.4 V^*(s_0) + 0.4 V^*(s_1) \implies 0.6 V^*(s_1) - 0.4(0.8 V^*(s_1)) = 3 \implies 0.28 V^*(s_1) = 3 \implies V^*(s_1) \approx \mathbf{10.714}, \; V^*(s_0) \approx \mathbf{8.571}$! Check contraction bound: $\|V_2 - V_1\|_\infty = 1.6 \le 0.8 \|V_1 - V_0\|_\infty = 2.4$!

---

## 5. Complexity Comparison Table

| RL / Bandit Paradigm | Feedback / Model | Regret or Sample Complexity | Key Assumption |
| :--- | :--- | :--- | :--- |
| **UCB1 (Stochastic Bandits)** | Bandit (only pulled arm) | $O\big(\sum_{\Delta_i > 0} \frac{\ln T}{\Delta_i}\big)$ | Stationary i.i.d. bounded rewards |
| **EXP3 (Adversarial Bandits)** | Oblivious adversary | $O(\sqrt{K T \ln K})$ | Exploration mix $\gamma_{\text{exp}}$ prevents division by $0$ |
| **Value / Policy Iteration** | Known $(P, R)$, tabular | $O\big(\frac{\lvert \mathcal{S} \rvert^2\lvert \mathcal{A} \rvert}{1-\gamma}\ln\frac{1}{\varepsilon}\big)$ | Discounted $\gamma < 1$ contraction |
| **Model-Free Q-Learning** | Online trajectories | $\tilde{O}\big(\frac{\lvert \mathcal{S} \rvert\lvert \mathcal{A} \rvert}{(1-\gamma)^4 \varepsilon^2}\big)$ | Sufficient state-action visitation |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Deadly Triad Divergence (Function Approx + Off-Policy + Bootstrapping)**: Combining Q-learning (off-policy bootstrapping) with linear or neural function approximation $Q_\theta(s, a)$ breaks the $\|\cdot\|_\infty$ contraction property (Baird's counterexample diverges $\theta \to \infty$!). Target networks or gradient-TD methods are required to stabilize training.
2. **EXP3 Variance Explosion Without Mixing**: Setting $\gamma_{\text{exp}} = 0$ allows an arm's selection probability $p_i(t)$ to approach $10^{-12}$, exploding $\hat{r}_i(t) = r_i(t) / p_i(t)$ and destabilizing exponential weights.
3. **Python Implementation Walkthrough ([`cognitive_and_rl.py`](../cognitive_and_rl.py))**:
   - `BellmanContractionSolver`: Implements Value Iteration, verifies $\|T^* U - T^* V\|_\infty \le \gamma \|U - V\|_\infty$, and extracts optimal policies.
   - `EXP3AdversarialBandit`: Implements importance-weighted adversarial bandit updates and tracks cumulative regret against $\sqrt{KT\ln K}$.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`dynamic-programming`](../../../../01-core-tda/dynamic-programming/README.md) | [`online-and-learning-augmented-algorithms`](../../../../02-advanced-tda/online-and-learning-augmented-algorithms/README.md).
- **Verified References**: Sutton & Barto (2018, *Reinforcement Learning*, 2nd ed.); Puterman (1994, *Markov Decision Processes*); Auer, Cesa-Bianchi, Freund & Schapire (2002, *SIAM J. Comput.*).
- **Mastery Check**:
  - [ ] Prove $\|T^* U - T^* V\|_\infty \le \gamma \|U - V\|_\infty$ and deduce uniqueness + geometric convergence of Value Iteration.
  - [ ] Prove $\mathbb{E}[\hat{r}_i(t) \mid \mathcal{F}_{t-1}] = r_i(t)$ and bound the second moment in EXP3.
  - [ ] Execute 2 iterations of Value Iteration by hand on a 2-state MDP and solve its linear fixed-point system.
  - [ ] Explain Baird's Deadly Triad and why off-policy linear Q-learning can diverge.
