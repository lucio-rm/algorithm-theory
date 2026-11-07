# Cognitive Science and Reinforcement Learning: Energy Landscapes, Sequential Decisions, and Neuromorphic Plasticity

## 1. Foundational Overview & Multiverse Branch Context

### 1.1 The Neuro-Computational Bridge Between Physics and Action
Classical computational complexity models computation as discrete symbol manipulation on a static Turing tape. However, biological nervous systems and autonomous cognitive agents solve a fundamentally different problem: **active survival and decision-making in a non-stationary, partially observable physical world**. Computation in cognitive science is not an isolated calculation; it is an embodied thermodynamic and statistical process.

This multiverse branch unites two profound paradigms:
1. **Statistical Mechanics of Neural Energy Landscapes:** Hopfield Networks and Boltzmann Machines model cognitive memory retrieval and pattern completion as energy minimization on high-dimensional Lyapunov landscapes. Memory states correspond to stable fixed-point attractors. The modern revolution in **Dense Associative Memories (Modern Hopfield Networks)** demonstrates that replacing quadratic energy potentials with exponential interactions increases associative storage capacity exponentially and mathematically generates the **Transformer Self-Attention mechanism** that powers modern Large Language Models!
2. **Optimal Sequential Decision-Making under Uncertainty:** Multi-Armed Bandits and Markov Decision Processes ($\text{MDPs}$) formalize the fundamental explore-exploit trade-off. Through the Bellman equation, dynamic programming, and no-regret online learning, reinforcement learning ($\text{RL}$) models how agents learn optimal behavioral policies from delayed scalar rewards. Strikingly, neurobiology confirms that the brain implements these exact mathematical algorithms: midbrain dopamine neurons compute the **Temporal Difference Reward Prediction Error ($\delta_t$)** predicted by Sutton and Barto's Bellman learning updates.

```mermaid
flowchart TD
    COG["Cognitive Science & Reinforcement Learning"]
    
    subgraph EnergyLandscapes ["1. Associative Memory & Energy Landscapes"]
        Hopfield["Classical Hopfield Networks & Hebbian Learning"]
        ModernHop["Modern Hopfield Networks & Dense Associative Memory"]
        Attention["Transformer Attention Equivalence (Ramsauer et al.)"]
        Boltzmann["Boltzmann Machines & Contrastive Divergence"]
    end
    
    subgraph SequentialDecisions ["2. Multi-Armed Bandits & Exploration"]
        MAB["Stochastic Bandits (UCB1 & Chernoff-Hoeffding)"]
        Bayes["Bayesian Bandits (Thompson Sampling)"]
        AdvBandits["Adversarial Bandits (EXP3 & OCO Duality)"]
    end
    
    subgraph OptimalControl ["3. Dynamic Programming & MDPs"]
        Bellman["Bellman Optimality Operators & γ-Contraction"]
        Banach["Banach Fixed-Point Theorem & Convergence"]
        Dopamine["Neurobiology: Dopamine as TD Prediction Error"]
    end
    
    subgraph NeuromorphicBiophysics ["4. Biophysical Synaptic Plasticity"]
        STDP["Spike-Timing Dependent Plasticity (STDP & Bi-Poo)"]
        CreditAssign["Biological Credit Assignment & Feedback Alignment"]
    end

    COG --> EnergyLandscapes
    COG --> SequentialDecisions
    COG --> OptimalControl
    COG --> NeuromorphicBiophysics
```

### 1.2 Grounding: Why You Must Learn This Branch
- **Foundational Architecture of Modern AI:** The mathematical equivalence between continuous Modern Hopfield Networks and the Attention mechanism reveals that Transformers are continuous energy-based associative memories.
- **Alignment of Generative Models:** Aligning Frontier LLMs (GPT-4, Claude, Gemini) relies entirely on Reinforcement Learning from Human Feedback ($\text{RLHF}$) via Proximal Policy Optimization ($\text{PPO}$) and Direct Preference Optimization ($\text{DPO}$), which are grounded in contextual bandit regret bounds and policy gradient theory.
- **Edge Computing & Neuromorphic Silicon:** Conventional von Neumann computers spend $90\%$ of energy transferring data between CPU and RAM. Neuromorphic architectures (Intel Loihi, memristor crossbars) compute in-memory using local Hebbian and STDP plasticity rules at milliwatt power budgets.

### 1.3 Real-World Technological Applications
- **Recommendation Engines & E-Commerce Personalization:** Netflix, Spotify, and TikTok optimize content recommendations using Contextual Multi-Armed Bandits (LinUCB, Thompson Sampling) to balance showing familiar popular content against discovering user interest in fresh media.
- **Autonomous Robotics & Locomotion:** Deep RL algorithms (Soft Actor-Critic, PPO) train quadrupeds (Boston Dynamics Spot, ANYmal) and bipedal humanoids to navigate rugged terrain via continuous Bellman state-value iteration.
- **LLM Alignment via RLHF & DPO:** Large language models utilize contextual bandit formulations over preference pairs to align model responses with human intent, safety, and helpfulness criteria.
- **Brain-Machine Interfaces & Neuromorphic Chips:** Neuroprosthetics record motor cortex spike trains and adapt decoding filters in real time using Spike-Timing Dependent Plasticity ($\text{STDP}$) running on event-based neuromorphic processors.

### 1.4 Rarity Index & Intellectual Positioning
- **Rarity Index:** **Doctoral Research Frontier.** Mastering the triple intersection of statistical physics (replica theory, spin glasses, Ising models), non-asymptotic concentration of measure (martingales, sub-Gaussian bandit bounds), and functional analysis (Banach fixed points in $\ell_\infty$) constitutes a rare and elite intellectual pedigree.

---

## 2. Mathematical Foundations & Formal Framework

### 2.1 Classical Hopfield Networks and Lyapunov Energy Landscapes

Introduced by John Hopfield (1982), a Hopfield network is a system of $N$ interconnected binary threshold units $s = (s_1, \dots, s_N)^T \in \{-1, +1\}^N$.
The symmetric synaptic weight matrix is $W \in \mathbb{R}^{N \times N}$ with $W_{ij} = W_{ji}$ and zero diagonal entries $W_{ii} = 0$. Each neuron has an external threshold $\theta_i$.

**Dynamical Update Rule:**
At each discrete time step, a neuron $i$ is chosen (asynchronously) and updates its state according to the activation of its inputs:
$$s_i^{(t+1)} = \text{sgn}\left( \sum_{j=1}^N W_{ij} s_j^{(t)} - \theta_i \right) = \begin{cases} +1 & \text{if } \sum_{j=1}^N W_{ij} s_j^{(t)} \ge \theta_i \\ -1 & \text{if } \sum_{j=1}^N W_{ij} s_j^{(t)} < \theta_i \end{cases}$$

**Definition 2.1 (The Hopfield Lyapunov Energy Function).**
The scalar energy $E: \{-1, +1\}^N \to \mathbb{R}$ of the configuration $s$ is:
$$E(s) = -\frac{1}{2} s^T W s + \theta^T s = -\frac{1}{2} \sum_{i=1}^N \sum_{j=1}^N W_{ij} s_i s_j + \sum_{i=1}^N \theta_i s_i$$

**Theorem 2.1 (Monotonic Energy Descent and Convergence to Fixed Points).**
Under asynchronous dynamics with $W_{ij} = W_{ji}$ and $W_{ii} = 0$, the energy function $E(s)$ is strictly non-increasing:
$$E(s^{(t+1)}) - E(s^{(t)}) \le 0$$
Furthermore, the network is guaranteed to converge in a finite number of steps to a local minimum of $E(s)$ (a stable fixed-point attractor).

*Proof.*
Suppose neuron $k$ updates its state from $s_k$ to $s_k'$, while all other neurons remain unchanged ($s_j' = s_j$ for all $j \ne k$).
Let $\Delta s_k = s_k' - s_k \in \{-2, 0, +2\}$.
The change in energy is:
$$\Delta E = E(s') - E(s) = -\frac{1}{2} \sum_{i, j} W_{ij} (s_i' s_j' - s_i s_j) + \sum_i \theta_i (s_i' - s_i)$$
Because $W$ is symmetric ($W_{ij} = W_{ji}$) and $W_{kk} = 0$:
$$-\frac{1}{2} \sum_{i, j} W_{ij} (s_i' s_j' - s_i s_j) = -\sum_{j \ne k} W_{kj} s_j (s_k' - s_k) = -\Delta s_k \sum_{j=1}^N W_{kj} s_j$$
Combining terms:
$$\Delta E = -\Delta s_k \left( \sum_{j=1}^N W_{kj} s_j - \theta_k \right)$$
Now examine the update rule $s_k' = \text{sgn}\left(\sum_{j=1}^N W_{kj} s_j - \theta_k\right)$:
- Case 1: If $\sum_j W_{kj} s_j - \theta_k > 0$, then $s_k' = +1$.
  - If $s_k = +1 \implies \Delta s_k = 0 \implies \Delta E = 0$.
  - If $s_k = -1 \implies \Delta s_k = +2 > 0$. Then $\Delta E = -(+2)(\text{positive}) < 0$.
- Case 2: If $\sum_j W_{kj} s_j - \theta_k < 0$, then $s_k' = -1$.
  - If $s_k = -1 \implies \Delta s_k = 0 \implies \Delta E = 0$.
  - If $s_k = +1 \implies \Delta s_k = -2 < 0$. Then $\Delta E = -(-2)(\text{negative}) < 0$.
In all cases, $\Delta E \le 0$.
Since the state space $\{-1, +1\}^N$ is finite ($2^N$ states) and $E(s)$ is bounded from below ($E(s) \ge -\frac{1}{2}\sum_{i, j} |W_{ij}| - \sum_i |\theta_i|$), the discrete non-increasing sequence must reach a fixed point where $\Delta E = 0$ for all $k$, proving convergence to an attractor state. $\blacksquare$

#### Step D: Worked Numerical Trace of a 4-Neuron Hopfield Network with Energy Descent

Let $N = 4$ neurons with zero thresholds $\theta = 0$.
We store two orthogonal bipolar memories:
$$\xi^1 = (+1, +1, -1, -1)^T, \qquad \xi^2 = (+1, -1, +1, -1)^T$$
Notice $\langle \xi^1, \xi^2 \rangle = 1 - 1 - 1 + 1 = 0$ (mutually orthogonal).

**1. Hebbian Weight Matrix Construction:**
$$W = \frac{1}{4} \left[ \xi^1 (\xi^1)^T + \xi^2 (\xi^2)^T \right] - \frac{2}{4} I_4$$
- $\xi^1 (\xi^1)^T = \begin{pmatrix} 1 & 1 & -1 & -1 \\ 1 & 1 & -1 & -1 \\ -1 & -1 & 1 & 1 \\ -1 & -1 & 1 & 1 \end{pmatrix}$
- $\xi^2 (\xi^2)^T = \begin{pmatrix} 1 & -1 & 1 & -1 \\ -1 & 1 & -1 & 1 \\ 1 & -1 & 1 & -1 \\ -1 & 1 & -1 & 1 \end{pmatrix}$
Summing matrices with zero diagonal ($W_{ii} = 0$):
$$W = \frac{1}{4} \begin{pmatrix} 0 & 0 & 0 & -2 \\ 0 & 0 & -2 & 0 \\ 0 & -2 & 0 & 0 \\ -2 & 0 & 0 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 0 & 0 & -0.5 \\ 0 & 0 & -0.5 & 0 \\ 0 & -0.5 & 0 & 0 \\ -0.5 & 0 & 0 & 0 \end{pmatrix}$$

**2. Asynchronous Retrieval from a 1-Bit Corrupted State:**
Consider input state $s^{(0)} = (+1, -1, -1, -1)^T$ (corrupted version of $\xi^1$ at neuron 2).
- Initial Lyapunov energy:
  $$E(s^{(0)}) = -\frac{1}{2} s^T W s = -\frac{1}{2} [ 2 \cdot (-0.5) s_1 s_4 + 2 \cdot (-0.5) s_2 s_3 ]$$
  $$E(s^{(0)}) = -\frac{1}{2} [ -1.0(1)(-1) - 1.0(-1)(-1) ] = -\frac{1}{2} [ 1.0 - 1.0 ] = 0.0$$

- **Neuron 2 Update ($k = 2$):**
  Local field: $h_2 = \sum_j W_{2j} s_j = W_{23} s_3 = (-0.5)(-1) = +0.5$.
  Threshold update: $s_2' = \operatorname{sgn}(h_2) = \operatorname{sgn}(+0.5) = +1$.
  Neuron 2 flips from $-1 \to +1$ ($\Delta s_2 = +2$).
  New state: $s^{(1)} = (+1, +1, -1, -1)^T = \xi^1$.
  Energy decrement:
  $$\Delta E = -\Delta s_2 \cdot h_2 = -(+2)(+0.5) = -1.0$$
  New energy: $E(s^{(1)}) = 0.0 - 1.0 = -1.0$.

- **Checking Stability on Remaining Neurons:**
  - $h_1 = W_{14} s_4 = (-0.5)(-1) = +0.5 > 0 \implies s_1' = +1$ (stable, $\Delta E = 0$).
  - $h_2 = W_{23} s_3 = (-0.5)(-1) = +0.5 > 0 \implies s_2' = +1$ (stable, $\Delta E = 0$).
  - $h_3 = W_{32} s_2 = (-0.5)(+1) = -0.5 < 0 \implies s_3' = -1$ (stable, $\Delta E = 0$).
  - $h_4 = W_{41} s_1 = (-0.5)(+1) = -0.5 < 0 \implies s_4' = -1$ (stable, $\Delta E = 0$).
The state $s^{(1)} = \xi^1$ is a strictly stable attractor! Energy monotonically descended from $0.0 \to -1.0$.

---

### 2.2 Modern Hopfield Networks and the Transformer Equivalence

Classical Hopfield networks trained with Hebb's rule store only $P \approx 0.138 N$ patterns before memory recall experiences catastrophic interference and spurious spin-glass states (Amit, Gutfreund & Sompolinsky, 1985).
In 2016, Dmitry Krotov and John Hopfield discovered that higher-order polynomial interactions dramatically increase capacity. In 2020, Hubert Ramsauer et al. formulated the **continuous Modern Hopfield Network** and revealed its profound mathematical identity with Transformer attention.

**Definition 2.2 (Continuous Modern Hopfield Energy Function — Ramsauer et al., 2020).**
Let $X = (x_1, x_2, \dots, x_M) \in \mathbb{R}^{d \times M}$ be a matrix of $M$ stored continuous pattern vectors in $\mathbb{R}^d$.
For a state vector $\xi \in \mathbb{R}^d$ and inverse temperature parameter $\beta > 0$, the continuous Modern Hopfield energy function is:
$$E(\xi) = -\frac{1}{\beta} \text{lse}(\beta X^T \xi) + \frac{1}{2} \|\xi\|_2^2 + \frac{1}{2} M_{\max}^2 + \frac{1}{\beta} \ln M$$
where $\text{lse}(z) = \ln\left( \sum_{i=1}^M e^{z_i} \right)$ is the convex Log-Sum-Exp function, and $M_{\max} = \max_i \|x_i\|_2$.

**Theorem 2.2 (The Modern Hopfield Update is Transformer Self-Attention).**
Applying the Concave-Convex Procedure ($\text{CCCP}$) or gradient descent with step-size 1 on the energy landscape $E(\xi)$ yields the update rule:
$$\xi^{(t+1)} = X \text{softmax}\left( \beta X^T \xi^{(t)} \right)$$
Setting $\xi = W_Q x_k$, stored keys $X = W_K X_{\text{seq}}$, and projection values $W_V X_{\text{seq}}$, this update rule is **identically the Query-Key-Value Self-Attention mechanism** of the Transformer architecture:
$$\text{Attention}(Q, K, V) = \text{softmax}\left( \frac{Q K^T}{\sqrt{d_k}} \right) V$$
Furthermore, the storage capacity of the network scales **exponentially** with dimension:
$$C \propto 2^{d/2} \quad \text{(or } C \propto e^{\beta d} \text{ in continuous domains)}$$

*Proof.*
Decompose the energy function into a difference of convex functions $E(\xi) = E_{\text{convex}}(\xi) - E_{\text{concave}}(\xi)$ where:
$$E_{\text{convex}}(\xi) = \frac{1}{2} \|\xi\|_2^2, \qquad E_{\text{concave}}(\xi) = \frac{1}{\beta} \text{lse}(\beta X^T \xi)$$
Under the Concave-Convex Procedure ($\text{CCCP}$) for unconstrained minimization $\nabla E_{\text{convex}}(\xi^{(t+1)}) = \nabla E_{\text{concave}}(\xi^{(t)})$:
1. The gradient of the quadratic term is:
   $$\nabla_\xi E_{\text{convex}}(\xi) = \xi$$
2. The gradient of the Log-Sum-Exp term is:
   $$\nabla_\xi \left( \frac{1}{\beta} \ln \sum_{i=1}^M e^{\beta x_i^T \xi} \right) = \frac{1}{\beta} \frac{\sum_{i=1}^M \beta x_i e^{\beta x_i^T \xi}}{\sum_{j=1}^M e^{\beta x_j^T \xi}} = \sum_{i=1}^M x_i \frac{e^{\beta x_i^T \xi}}{\sum_{j=1}^M e^{\beta x_j^T \xi}} = X \text{softmax}(\beta X^T \xi)$$
Equating the two gradients:
$$\xi^{(t+1)} = X \text{softmax}\left( \beta X^T \xi^{(t)} \right)$$
This establishes that a single forward pass through a Transformer attention head is mathematically equivalent to one discrete retrieval step toward an energy minimum on a Modern Hopfield associative landscape! $\blacksquare$

---

### 2.3 Multi-Armed Bandits: Regret Bounds and Exploration Strategies

The $K$-armed bandit models sequential resource allocation. At round $t = 1, \dots, T$:
1. The agent selects an arm $I_t \in \{1, \dots, K\}$.
2. The environment reveals a scalar reward $r_{t, I_t} \in [0, 1]$.
In stochastic bandits, arm $i$ has unknown mean payoff $\mu_i = \mathbb{E}[r_{t, i}]$. Let $\mu^* = \max_{i} \mu_i$ be the optimal expected reward, and let $\Delta_i = \mu^* - \mu_i$ be the sub-optimality gap.
The **expected pseudo-regret** is:
$$R_T = T \mu^* - \mathbb{E}\left[ \sum_{t=1}^T r_{t, I_t} \right] = \sum_{i: \Delta_i > 0} \Delta_i \mathbb{E}[N_i(T)]$$
where $N_i(T) = \sum_{t=1}^T \mathbf{1}[I_t = i]$ is the number of times arm $i$ was pulled.

#### The UCB1 Algorithm (Auer, Cesa-Bianchi & Fischer, 2002)
UCB1 implements the principle of **Optimism in the Face of Uncertainty**.
At round $t$, let $\hat{\mu}_i(t-1) = \frac{1}{N_i(t-1)} \sum_{s=1}^{t-1} r_{s, i} \mathbf{1}[I_s = i]$ be the empirical average reward of arm $i$.
The agent selects:
$$I_t = \arg\max_{i \in \{1, \dots, K\}} \left\{ \hat{\mu}_i(t-1) + \sqrt{\frac{2 \ln t}{N_i(t-1)}} \right\}$$

**Theorem 2.3 (Logarithmic Regret Bound of UCB1).**
For any $K$-armed stochastic bandit with rewards supported in $[0, 1]$, the expected regret of UCB1 after $T$ rounds is bounded by:
$$R_T \le \sum_{i: \Delta_i > 0} \left( \frac{8 \ln T}{\Delta_i} + \left(1 + \frac{\pi^2}{3}\right) \Delta_i \right) = O\left( \sum_{i: \Delta_i > 0} \frac{\ln T}{\Delta_i} \right)$$
This matches the asymptotic information-theoretic lower bound of **Lai and Robbins (1985)**:
$$\liminf_{T \to \infty} \frac{R_T}{\ln T} \ge \sum_{i: \Delta_i > 0} \frac{\Delta_i}{D_{\text{KL}}(\mu_i \| \mu^*)}$$

*Proof.*
Fix sub-optimal arm $i$ ($\Delta_i > 0$). Arm $i$ is pulled at step $t$ only if its upper confidence bound exceeds that of the optimal arm $*$:
$$\hat{\mu}_i(t-1) + \sqrt{\frac{2 \ln t}{N_i(t-1)}} \ge \hat{\mu}_*(t-1) + \sqrt{\frac{2 \ln t}{N_*(t-1)}}$$
For this inequality to hold, at least one of the following three events must occur:
1. $\hat{\mu}_*(t-1) \le \mu^* - \sqrt{\frac{2\ln t}{N_*(t-1)}}$ (optimal arm underestimated)
2. $\hat{\mu}_i(t-1) \ge \mu_i + \sqrt{\frac{2\ln t}{N_i(t-1)}}$ (sub-optimal arm overestimated)
3. $\mu^* < \mu_i + 2 \sqrt{\frac{2\ln t}{N_i(t-1)}}$ (confidence interval too wide)
By Chernoff-Hoeffding's inequality for bounded random variables in $[0, 1]$:
$$P\left( \hat{\mu}_i(t-1) \ge \mu_i + \sqrt{\frac{2\ln t}{N_i(t-1)}} \right) \le e^{-2 N_i \frac{2\ln t}{N_i}} = e^{-4\ln t} = t^{-4}$$
Summing over all time steps $t \ge 1$: $\sum_{t=1}^\infty t^{-4} \le \frac{\pi^2}{6}$.
Thus events 1 and 2 occur at most $2 \times \frac{\pi^2}{6} = \frac{\pi^2}{3}$ times in expectation over the entire horizon.
Event 3 fails as soon as:
$$\Delta_i = \mu^* - \mu_i \ge 2 \sqrt{\frac{2\ln T}{N_i(T)}} \iff N_i(T) \ge \frac{8 \ln T}{\Delta_i^2}$$
Therefore, arm $i$ cannot be pulled more than $\frac{8 \ln T}{\Delta_i^2} + 1$ times under event 3.
Summing expected pulls:
$$\mathbb{E}[N_i(T)] \le \frac{8 \ln T}{\Delta_i^2} + 1 + \frac{\pi^2}{3}$$
Multiplying by $\Delta_i$ and summing over all sub-optimal arms yields the theorem. $\blacksquare$

---

### 2.4 Adversarial Bandits & The EXP3 Algorithm

When rewards are not drawn from stationary stochastic distributions but chosen by an adaptive or oblivious adversary, deterministic algorithms fail catastrophically ($\Omega(T)$ regret). The **EXP3 (Exponential-weight algorithm for Exploration and Exploitation)** algorithm of Auer, Cesa-Bianchi, Freund, and Schapire (2002) uses importance-weighted sampling.

```mermaid
sequenceDiagram
    participant Agent as EXP3 Agent
    participant Env as Adversary / Environment

    Note over Agent: Probability vector p_t over K arms
    Agent->>Agent: Sample Arm I_t ~ p_t
    Agent->>Env: Pull Arm I_t
    Env-->>Agent: Reveal scalar payoff x_{t, I_t} ∈ [0, 1]
    Note over Agent: Construct Unbiased Importance Estimator:
    Note over Agent: x̂_{t, i} = (x_{t, I_t} / p_{t, i}) * 1[I_t = i]
    Agent->>Agent: Multiplicative Weight Update:
    Note over Agent: w_{t+1, i} = w_{t, i} * exp(η x̂_{t, i})
    Note over Agent: Normalize weights to obtain p_{t+1}
```

**Theorem 2.4 (Minimax Regret Bound of EXP3).**
Setting learning rate $\eta = \sqrt{\frac{2 \ln K}{K T}}$, the expected regret of EXP3 against an arbitrary adversary satisfies:
$$R_T = \max_{j \in \{1, \dots, K\}} \sum_{t=1}^T r_{t, j} - \mathbb{E}\left[ \sum_{t=1}^T r_{t, I_t} \right] \le \sqrt{2 K T \ln K}$$
This matches the theoretical minimax lower bound $\Omega(\sqrt{K T})$ up to a $\sqrt{\ln K}$ factor!

#### Step K: First-Principles Regret Derivation of EXP3 via Potential Functions

We derive the $O(\sqrt{T K \ln K})$ regret bound using the log-partition potential function $W_t = \sum_{i=1}^K w_{t, i}$:
1. **Unbiased Estimator Properties:**
   For arm $i$, the estimator is $\hat{r}_{t, i} = \frac{r_{t, i}}{p_{t, i}} \mathbb{I}(I_t = i)$.
   $$\mathbb{E}_{I_t \sim p_t}[\hat{r}_{t, i}] = p_{t, i} \cdot \frac{r_{t, i}}{p_{t, i}} + (1 - p_{t, i}) \cdot 0 = r_{t, i} \quad \text{(unbiasedness)}$$
   $$\mathbb{E}_{I_t \sim p_t}[\hat{r}_{t, i}^2] = p_{t, i} \left( \frac{r_{t, i}}{p_{t, i}} \right)^2 = \frac{r_{t, i}^2}{p_{t, i}} \le \frac{1}{p_{t, i}}$$
2. **Potential Step Ratio:**
   With update rule $w_{t+1, i} = w_{t, i} e^{\eta \hat{r}_{t, i}}$ and initial weights $w_{1, i} = 1$:
   $$\frac{W_{t+1}}{W_t} = \sum_{i=1}^K \frac{w_{t, i}}{W_t} e^{\eta \hat{r}_{t, i}} = \sum_{i=1}^K p_{t, i} e^{\eta \hat{r}_{t, i}}$$
   Using the analytic inequality $e^z \le 1 + z + \frac{z^2}{2}$ valid for $z \ge 0$:
   $$\frac{W_{t+1}}{W_t} \le \sum_{i=1}^K p_{t, i} \left( 1 + \eta \hat{r}_{t, i} + \frac{\eta^2}{2} \hat{r}_{t, i}^2 \right) = 1 + \eta \sum_{i=1}^K p_{t, i} \hat{r}_{t, i} + \frac{\eta^2}{2} \sum_{i=1}^K p_{t, i} \hat{r}_{t, i}^2$$
   Taking logarithms and using $\ln(1 + x) \le x$:
   $$\ln\left(\frac{W_{t+1}}{W_t}\right) \le \eta \sum_{i=1}^K p_{t, i} \hat{r}_{t, i} + \frac{\eta^2}{2} \sum_{i=1}^K p_{t, i} \hat{r}_{t, i}^2$$
3. **Telescoping Sum across $t = 1 \dots T$:**
   $$\ln\left(\frac{W_{T+1}}{W_1}\right) = \sum_{t=1}^T \ln\left(\frac{W_{t+1}}{W_t}\right) \le \eta \sum_{t=1}^T \sum_{i=1}^K p_{t, i} \hat{r}_{t, i} + \frac{\eta^2}{2} \sum_{t=1}^T \sum_{i=1}^K p_{t, i} \hat{r}_{t, i}^2$$
4. **Lower Bounding $\ln(W_{T+1})$ by the Best Arm $j^*$:**
   For any arm $j$:
   $$\ln(W_{T+1}) = \ln\left( \sum_{i=1}^K w_{T+1, i} \right) \ge \ln(w_{T+1, j}) = \eta \sum_{t=1}^T \hat{r}_{t, j}$$
   Since $W_1 = K$, we have $\ln(W_1) = \ln K$. Therefore:
   $$\eta \sum_{t=1}^T \hat{r}_{t, j} - \ln K \le \eta \sum_{t=1}^T \sum_{i=1}^K p_{t, i} \hat{r}_{t, i} + \frac{\eta^2}{2} \sum_{t=1}^T \sum_{i=1}^K p_{t, i} \hat{r}_{t, i}^2$$
5. **Taking Expectations on Both Sides:**
   Using $\mathbb{E}[\sum_i p_{t, i} \hat{r}_{t, i}] = \mathbb{E}[r_{t, I_t}]$ and $\mathbb{E}[\sum_i p_{t, i} \hat{r}_{t, i}^2] \le \sum_i p_{t, i} \frac{1}{p_{t, i}} = K$:
   $$\eta \sum_{t=1}^T r_{t, j} - \ln K \le \eta \mathbb{E}\left[ \sum_{t=1}^T r_{t, I_t} \right] + \frac{\eta^2}{2} T K$$
   Dividing through by $\eta$:
   $$\sum_{t=1}^T r_{t, j} - \mathbb{E}\left[ \sum_{t=1}^T r_{t, I_t} \right] \le \frac{\ln K}{\eta} + \frac{\eta T K}{2}$$
6. **Optimizing Learning Rate $\eta$:**
   Setting the derivative with respect to $\eta$ to zero yields $\eta^* = \sqrt{\frac{2 \ln K}{T K}}$. Substituting:
   $$R_T \le \sqrt{2 T K \ln K} \quad \blacksquare$$

---

## 3. Core Algorithms, Theorems & Rigorous Proofs

### 3.1 Markov Decision Processes & The Bellman Contraction Mapping

**Definition 2.3 (Discounted Markov Decision Process).**
A discounted MDP is a 5-tuple $\mathcal{M} = (\mathcal{S}, \mathcal{A}, P, R, \gamma)$ where:
- $\mathcal{S}$ is a finite state space ($|\mathcal{S}| = S$).
- $\mathcal{A}$ is a finite action space ($|\mathcal{A}| = A$).
- $P: \mathcal{S} \times \mathcal{A} \to \Delta(\mathcal{S})$ is the transition probability kernel: $P(s' \mid s, a)$.
- $R: \mathcal{S} \times \mathcal{A} \to [0, R_{\max}]$ is the immediate reward function.
- $\gamma \in [0, 1)$ is the temporal discount factor.

A stationary policy $\pi: \mathcal{S} \to \Delta(\mathcal{A})$ induces a state-value function $V^\pi \in \mathbb{R}^{|\mathcal{S}|}$:
$$V^\pi(s) = \mathbb{E}_\pi \left[ \sum_{t=0}^\infty \gamma^t R(s_t, a_t) \;\middle|\; s_0 = s \right]$$

**Definition 2.4 (The Bellman Operators).**
Equip the vector space $\mathbb{R}^{|\mathcal{S}|}$ with the infinity norm $\|V\|_\infty = \max_{s \in \mathcal{S}} |V(s)|$.
1. **Bellman Policy Evaluation Operator $T^\pi: \mathbb{R}^{|\mathcal{S}|} \to \mathbb{R}^{|\mathcal{S}|}$:**
   $$(T^\pi V)(s) = \sum_{a \in \mathcal{A}} \pi(a \mid s) \left[ R(s, a) + \gamma \sum_{s' \in \mathcal{S}} P(s' \mid s, a) V(s') \right]$$
2. **Bellman Optimality Operator $T^*: \mathbb{R}^{|\mathcal{S}|} \to \mathbb{R}^{|\mathcal{S}|}$:**
   $$(T^* V)(s) = \max_{a \in \mathcal{A}} \left[ R(s, a) + \gamma \sum_{s' \in \mathcal{S}} P(s' \mid s, a) V(s') \right]$$

**Theorem 3.1 (The Bellman Contraction Theorem — Bellman, 1957).**
For any discount factor $\gamma \in [0, 1)$:
1. $T^*$ is a **$\gamma$-contraction mapping** with respect to the infinity norm on $(\mathbb{R}^{|\mathcal{S}|}, \|\cdot\|_\infty)$:
   $$\|T^* U - T^* V\|_\infty \le \gamma \|U - V\|_\infty \quad \forall U, V \in \mathbb{R}^{|\mathcal{S}|}$$
2. By the **Banach Fixed-Point Theorem**, $T^*$ has a **unique fixed point** $V^* \in \mathbb{R}^{|\mathcal{S}|}$ satisfying $T^* V^* = V^*$.
3. **Value Iteration** $V_{k+1} = T^* V_k$ converges globally from *any* initial vector $V_0$ at linear geometric rate:
   $$\|V_k - V^*\|_\infty \le \gamma^k \|V_0 - V^*\|_\infty \le \frac{\gamma^k}{1 - \gamma} \|V_1 - V_0\|_\infty$$

#### Step I & J: Rigorous Measure-Theoretic Proof of the Bellman Contraction Theorem

*Assumptions (Step I):*
1. **Bounded Rewards:** Rewards are uniformly bounded: $\sup_{s, a} |R(s, a)| \le R_{\max} < \infty$.
2. **Markovian Transition Kernels:** For every $(s, a)$, $P(\cdot \mid s, a)$ is a valid probability measure on $\mathcal{S}$, satisfying $P(s' \mid s, a) \ge 0$ and $\sum_{s'} P(s' \mid s, a) = 1$.
3. **Strictly Sub-Unit Discounting:** $0 \le \gamma < 1$, ensuring geometric series convergence.
4. **Complete Metric Space:** $(\mathbb{R}^{|\mathcal{S}|}, \|\cdot\|_\infty)$ is complete under the infinity norm (a Banach space).

*Step-by-Step Rigorous Proof (Step J):*
1. **Pointwise Evaluation at an Arbitrary State:**
   Fix any state $s \in \mathcal{S}$. Let $a_U \in \arg\max_{a \in \mathcal{A}} \left[ R(s, a) + \gamma \sum_{s'} P(s' \mid s, a) U(s') \right]$ and $a_V \in \arg\max_{a \in \mathcal{A}} \left[ R(s, a) + \gamma \sum_{s'} P(s' \mid s, a) V(s') \right]$.
2. **One-Sided Inequality via Sub-Optimality:**
   By definition of the maximum operator:
   $$(T^* U)(s) = R(s, a_U) + \gamma \sum_{s'} P(s' \mid s, a_U) U(s')$$
   $$(T^* V)(s) \ge R(s, a_U) + \gamma \sum_{s'} P(s' \mid s, a_U) V(s')$$
   Subtracting the lower bound on $(T^* V)(s)$ from $(T^* U)(s)$:
   $$(T^* U)(s) - (T^* V)(s) \le \left[ R(s, a_U) + \gamma \sum_{s'} P(s' \mid s, a_U) U(s') \right] - \left[ R(s, a_U) + \gamma \sum_{s'} P(s' \mid s, a_U) V(s') \right]$$
3. **Cancellation of Immediate Payoffs:**
   $$(T^* U)(s) - (T^* V)(s) \le \gamma \sum_{s'} P(s' \mid s, a_U) [U(s') - V(s')]$$
4. **Hölder / Monotonicity Upper Bound:**
   Since $U(s') - V(s') \le |U(s') - V(s')| \le \max_{z} |U(z) - V(z)| = \|U - V\|_\infty$:
   $$\sum_{s'} P(s' \mid s, a_U) [U(s') - V(s')] \le \sum_{s'} P(s' \mid s, a_U) \|U - V\|_\infty = \|U - V\|_\infty \sum_{s'} P(s' \mid s, a_U) = \|U - V\|_\infty$$
   Therefore:
   $$(T^* U)(s) - (T^* V)(s) \le \gamma \|U - V\|_\infty$$
5. **Reverse Direction by Symmetry:**
   Reversing $U$ and $V$:
   $$(T^* V)(s) - (T^* U)(s) \le \gamma \|V - U\|_\infty = \gamma \|U - V\|_\infty$$
   Combining the two inequalities:
   $$|(T^* U)(s) - (T^* V)(s)| \le \gamma \|U - V\|_\infty$$
6. **Supremum over All States:**
   Taking the supremum over all $s \in \mathcal{S}$:
   $$\|T^* U - T^* V\|_\infty = \sup_{s \in \mathcal{S}} |(T^* U)(s) - (T^* V)(s)| \le \gamma \|U - V\|_\infty$$
7. **Banach Fixed-Point Application:**
   Because $\gamma < 1$, $T^*$ is a strict contraction mapping on the complete metric space $(\mathbb{R}^{|\mathcal{S}|}, \|\cdot\|_\infty)$.
   By Banach's theorem:
   - There exists a unique $V^* \in \mathbb{R}^{|\mathcal{S}|}$ such that $T^* V^* = V^*$.
   - The sequence $V_{k+1} = T^* V_k$ satisfies $\|V_k - V^*\|_\infty \le \gamma^k \|V_0 - V^*\|_\infty$.
   - Using the triangle inequality $\|V_0 - V^*\|_\infty \le \|V_0 - V_1\|_\infty + \|V_1 - V^*\|_\infty \le \|V_0 - V_1\|_\infty + \gamma \|V_0 - V^*\|_\infty$, we obtain $\|V_0 - V^*\|_\infty \le \frac{1}{1 - \gamma} \|V_1 - V_0\|_\infty$.
   - Thus $\|V_k - V^*\|_\infty \le \frac{\gamma^k}{1 - \gamma} \|V_1 - V_0\|_\infty$. $\blacksquare$

---

### 3.2 Biophysical Plasticity: Hebbian Learning and STDP

In biological neural circuits, synaptic modification occurs locally without non-local backpropagation error gradients.

#### Hebb's Postulate (1949)
*"When an axon of cell A is near enough to excite a cell B and repeatedly or persistently takes part in firing it, some growth process or metabolic change takes place in one or both cells such that A's efficiency, as one of the cells firing B, is increased."*
Mathematically, the classical continuous Hebbian update is:
$$\frac{d W_{ij}}{dt} = \eta \cdot x_i \cdot y_j$$
where $x_i$ is presynaptic firing rate and $y_j$ is postsynaptic firing rate.

#### Spike-Timing Dependent Plasticity (STDP) — Bi & Poo (1998)
Biophysical patch-clamp recordings from hippocampal cultures revealed that synaptic modification depends strictly on the **millisecond-level relative timing** $\Delta t = t_{\text{post}} - t_{\text{pre}}$ between presynaptic and postsynaptic action potentials.

```mermaid
flowchart LR
    subgraph STDPFunction ["STDP Synaptic Modification Kernel: W(Δt)"]
        direction TB
        LTP["Pre fires BEFORE Post (Δt > 0): Long-Term Potentiation (LTP) => Δw = A+ exp(-Δt / τ+)"]
        LTD["Pre fires AFTER Post (Δt < 0): Long-Term Depression (LTD) => Δw = - A- exp(Δt / τ-)"]
    end
    
    subgraph BiophysicsMechanism ["Biophysical Calcium Influx Mechanism"]
        NMDA["Glutamate Binding + Postsynaptic Depolarization => Mg2+ Unblock of NMDA Receptor"]
        Ca["High Transient Ca2+ Influx => CaMKII Activation => AMPA Receptor Insertion (LTP)"]
        LowCa["Low Prolonged Ca2+ Influx => Phosphatase Activation => AMPA Internalization (LTD)"]
    end

    LTP --> NMDA --> Ca
    LTD --> LowCa
```

**Definition 2.5 (The Biphasic STDP Learning Window).**
The fractional change in synaptic weight $\Delta W$ is:
$$\Delta W(\Delta t) = \begin{cases} A_+ \exp\left( -\frac{\Delta t}{\tau_+} \right) & \text{if } \Delta t > 0 \quad (\text{LTP: Pre causes Post}) \\ -A_- \exp\left( \frac{\Delta t}{\tau_-} \right) & \text{if } \Delta t < 0 \quad (\text{LTD: Post fires before Pre}) \end{cases}$$
where biophysical parameters typically measure $A_+ \approx 0.01, A_- \approx 0.012, \tau_+ \approx \tau_- \approx 20 \text{ ms}$.
Because $A_- \tau_- > A_+ \tau_+$, random uncorrelated background firing induces net depression, stabilizing network activity against runaway excitation.

---

### 3.3 Neurobiology of Temporal Difference: Dopamine as $\delta_t$

Wolfram Schultz, Peter Dayan, and P. Read Montague (1997) recorded extracellular electrical activity from ventral tegmental area ($\text{VTA}$) and substantia nigra dopamine neurons in non-human primates during Pavlovian conditioning tasks.

```mermaid
sequenceDiagram
    participant Cue as Conditioned Stimulus (Tone)
    participant VTA as Midbrain Dopamine Neurons
    participant Reward as Unconditioned Reward (Juice)

    Note over VTA: Phase 1: Naive (Unpredicted Reward)
    Cue-->>Cue: No response
    Reward->>VTA: Reward delivered! Burst firing (δ_t > 0)
    
    Note over VTA: Phase 2: Fully Trained (Predicted Reward)
    Cue->>VTA: Tone sounds! Burst firing shifts to Cue (δ_t > 0)
    Reward-->>VTA: Reward delivered as predicted => Baseline firing (δ_t = 0)
    
    Note over VTA: Phase 3: Reward Withheld (Omission)
    Cue->>VTA: Tone sounds! Burst firing at Cue (δ_t > 0)
    Reward--xVTA: Expected reward omitted! Firing completely suppressed (δ_t < 0)
```

The mathematical prediction error governing Temporal Difference learning ($\text{TD}(0)$) is:
$$\delta_t = r_{t+1} + \gamma V(s_{t+1}) - V(s_t)$$
The observed biological firing rate $F_{\text{dopamine}}(t)$ maps linearly to the TD error:
$$F_{\text{dopamine}}(t) = F_{\text{baseline}} + \kappa \cdot \delta_t$$
1. **Unpredicted Reward:** $r_{t+1} > 0, V(s_t) = 0 \implies \delta_t > 0$ (Phasic Dopamine Burst).
2. **Fully Predicted Reward:** $r_{t+1} = V(s_t) \implies \delta_t = 0$ (Baseline tonic firing). The burst migrates to the earliest predictive conditioned stimulus $s_0$.
3. **Reward Omission:** $r_{t+1} = 0, V(s_t) > 0 \implies \delta_t < 0$ (Phasic suppression / pause in firing).
This represents one of the crowning triumphs of computational neuroscience: an algorithm developed purely through dynamic programming theory was later discovered to be the exact chemical signal implemented by mammalian evolution.

---

## 4. Complexity Guarantees, Theoretical Limits & Comparative Taxonomy

### 4.1 Comparative Taxonomy of Cognitive and Reinforcement Learning Models

| Model / Architecture | Core Mathematical Principle | Storage / Sample Complexity | Convergence Guarantee | Biological Plausibility |
| :--- | :--- | :--- | :--- | :--- |
| **Classical Hopfield** | Quadratic Lyapunov energy | $C \approx 0.138 N$ patterns | Finite-time fixed point | High (Hebbian attractor) |
| **Modern Hopfield** | Exponential LSE potential | $C \propto 2^{d/2}$ (Exponential) | Linear via CCCP / Attention | High (Cortical dense assemblies) |
| **Boltzmann Machine** | Gibbs distribution $e^{-E/T}$ | NP-hard partition function | Asymptotic MCMC convergence | Medium (Requires equilibrium phase) |
| **UCB1 Bandit** | Sub-Gaussian concentration | $O\left(\sum_i \frac{\log T}{\Delta_i}\right)$ | Asymptotically optimal (Lai-Robbins) | High (Human curiosity models) |
| **EXP3 Bandit** | Multiplicative weights (OMD) | $\Theta(\sqrt{K T \ln K})$ | Minimax optimal against adversary | High (Neural population sampling) |
| **Value Iteration** | Banach contraction ($T^*$) | $O\left( \frac{S^2 A}{1 - \gamma} \log\frac{1}{\epsilon} \right)$ | Linear geometric rate $\gamma^k$ | Low (Centralized dynamic programming) |
| **TD Learning / Dopamine** | Stochastic Robbins-Monro | $O(1/\sqrt{T})$ sample variance | Converges almost surely to $V^\pi$ | **Exact match** (VTA dopamine) |

---

### 4.4 Talent Landscape & Rarity Metric
- **Rarity Metric:** **Doctoral-level theoretical research in reinforcement learning and cognitive algorithms.**
- **Interdisciplinary Requirements:** Demands joint mastery of stochastic approximation theory (Robbins-Monro dynamical systems, ODE method), high-dimensional non-convex optimization (landscape geometry, tangent kernel regimes), and biophysical neural circuits (neuromodulatory dopamine credit assignment).

---

## 5. Doctoral Seminars & Proof Barriers

### 5.1 The 5-Year PhD Trajectory in RL & Theoretical Cognitive Science

```mermaid
flowchart TD
    Y1["Year 1: Classical Markov Decision Processes & Contractions
Bellman Optimality Operator, Value Iteration, Linear Programming Formulations, Banach Fixed Points"] --> Y2["Year 2: Stochastic Bandits & Optimal Regret
Lai-Robbins Lower Bounds, UCB1, Thompson Sampling, Adversarial EXP3, Information-Theoretic Minimax"]
    Y2 --> Y3["Year 3: Reinforcement Learning Theory & Convergence
Stochastic Approximation, Robbins-Monro ODE Method, TD(lambda), Q-Learning Almost Sure Convergence"]
    Y3 --> Y4["Year 4: Deep RL & Non-Convex Policy Optimization
Policy Gradient Theorem, TRPO, PPO Natural Actor-Critic, Neural Tangent Kernel (NTK) Overparameterization"]
    Y4 --> Y5["Year 5: Frontiers: Biological Credit Assignment & Modern Energy Models
Feedback Alignment, Equilibrium Propagation, Modern Continuous Hopfield Networks, Transformers"]
```

---

### 5.2 Proven Theorems vs. Five Frontier Unsolved Problems

### Proven Theorems
1. **Lai-Robbins Theorem (1985):** Any consistent stochastic bandit algorithm incurs at least $\liminf_{T \to \infty} \frac{R_T}{\ln T} \ge \sum_{i: \Delta_i > 0} \frac{\Delta_i}{D_{\text{KL}}(\mu_i \| \mu^*)}$ regret.
2. **Auer-Cesa-Bianchi-Freund-Schapire Minimax Bound (2002):** Adversarial multi-armed bandits have a minimax regret of $\Theta(\sqrt{K T})$.
3. **Bellman Contraction Theorem (1957):** The Bellman optimality operator $T^*$ is a strict $\gamma$-contraction in $\|\cdot\|_\infty$, guaranteeing unique convergence of value iteration.
4. **Modern Hopfield-Transformer Equivalence Theorem (Ramsauer et al., 2020):** The CCCP update of continuous Modern Hopfield Networks is identical to dot-product self-attention.

---

### Five Frontier Unsolved Problems

| Rank | Problem Name | First Formulated | Primary Obstruction | Millennium Impact |
| :--- | :--- | :--- | :--- | :--- |
| **F-01** | **Global Convergence & Finite Sample Complexity of Deep Non-Linear Q-Learning** | Watkins (1989) / Mnih et al. (2015) | Non-convex deadly triad (function approximation, bootstrapping, off-policy) | Guarantees provable sample safety and convergence for deep reinforcement learning agents |
| **F-02** | **The Biological Weight Transport Problem in Deep Cortical Networks** | Crick (1989) / Lillicrap (2016) | Cortical synapses cannot access reciprocal downstream synaptic weights directly | Unlocks energy-efficient neuromorphic learning architectures operating at milliwatt budgets |
| **F-03** | **Tractable Approximations for General POMDPs** | Papadimitriou & Tsitsiklis (1987) | $\mathbf{PSPACE}$-completeness of finite-horizon partially observable planning | Resolves autonomous embodied robotics operating under severe sensory occlusions |
| **F-04** | **Tight Regret Bounds for Non-Stationary Adversarial Multi-Agent RL** | Littman (1994) / Foster (2021) | Non-Markovian non-stationarity induced by simultaneously adapting peer policies | Establishes convergence guarantees for decentralized economic agents and trading systems |
| **F-05** | **Optimal Offline RL Sample Complexity under Minimal Concentrability** | Levine et al. (2020) | Exponential distribution shift between offline datasets and optimal target policies | Enables safe algorithmic policy deployment in healthcare, clinical trials, and aerospace |

#### Problem 1: Global Convergence of Deep Non-Linear Q-Learning
- **Statement:** Prove finite-sample convergence guarantees for deep Q-networks (DQN) with non-linear neural network value function approximations under empirical gradient descent updates.
- **Current Status:** Convergence is fully proven for tabular MDPs (Tsitsiklis 1994) and linear function approximations under target network regularization. For general multi-layer non-linear networks, the "deadly triad" can induce unbounded divergence (Baird 1995).

---

## 6. Mastery Checklist & Canonical Literature

### PhD Comprehensive Exam Checklist
- [ ] Prove that the Lyapunov energy function $E(s) = -\frac{1}{2}s^T W s + \theta^T s$ decreases monotonically under asynchronous updates.
- [ ] Derive the Modern Hopfield update rule from the Log-Sum-Exp energy and prove its exact equivalence to Transformer self-attention.
- [ ] Derive the UCB1 confidence interval using the Chernoff-Hoeffding inequality.
- [ ] Prove the $O\left(\sum_i \frac{\log T}{\Delta_i}\right)$ regret bound for UCB1.
- [ ] Prove that the Bellman optimality operator $T^*$ is a $\gamma$-contraction mapping under the $\ell_\infty$ norm.
- [ ] Formulate the temporal difference prediction error $\delta_t = r_{t+1} + \gamma V(s_{t+1}) - V(s_t)$ and map it to Schultz's dopamine experimental findings.
- [ ] Detail the mathematical formula and biophysical mechanism of Spike-Timing Dependent Plasticity (STDP).
- [ ] Derive the Contrastive Divergence update rule for Restricted Boltzmann Machines.

### Canonical Reading List with Priority Ratings
1. **Sutton, R. S., & Barto, A. G.** (2018). *Reinforcement Learning: An Introduction* (2nd ed.). MIT Press. `[Priority: Required / Foundational Bible]`
2. **Lattimore, T., & Szepesvári, C.** (2020). *Bandit Algorithms*. Cambridge University Press. `[Priority: Essential Mathematical Rigor]`
3. **Dayan, P., & Abbott, L. F.** (2001). *Theoretical Neuroscience: Computational and Mathematical Modeling of Neural Systems*. MIT Press. `[Priority: Advanced Cognitive Foundation]`
4. **Bertsekas, D. P.** (2012). *Dynamic Programming and Optimal Control* (4th ed., Vols. 1 & 2). Athena Scientific. `[Priority: Recommended]`

### Landmark Historical Papers with DOIs
- Hopfield, J. J. (1982). Neural networks and physical systems with emergent collective computational abilities. *Proceedings of the National Academy of Sciences*, 79(8), 2554–2558. [doi:10.1073/pnas.79.8.2554](https://doi.org/10.1073/pnas.79.8.2554)
- Amit, D. J., Gutfreund, H., & Sompolinsky, H. (1985). Storing infinite numbers of patterns in a spin-glass model of neural networks. *Physical Review Letters*, 55(14), 1530–1533. [doi:10.1103/PhysRevLett.55.1530](https://doi.org/10.1103/PhysRevLett.55.1530)
- Schultz, W., Dayan, P., & Montague, P. R. (1997). A neural substrate of prediction and reward. *Science*, 275(5306), 1593–1599. [doi:10.1126/science.275.5306.1593](https://doi.org/10.1126/science.275.5306.1593)
- Bi, G. Q., & Poo, M. M. (1998). Synaptic modifications in cultured hippocampal neurons: dependence on spike timing, presynaptic stimulation, and postsynaptic cell type. *The Journal of Neuroscience*, 18(24), 10464–10472. [doi:10.1523/JNEUROSCI.18-24-10464.1998](https://doi.org/10.1523/JNEUROSCI.18-24-10464.1998)
- Auer, P., Cesa-Bianchi, N., & Fischer, P. (2002). Finite-time analysis of the multiarmed bandit problem. *Machine Learning*, 47(2), 235–256. [doi:10.1023/A:1013689704352](https://doi.org/10.1023/A:1013689704352)
- Auer, P., Cesa-Bianchi, N., Freund, Y., & Schapire, R. E. (2002). The nonstochastic multiarmed bandit problem. *SIAM Journal on Computing*, 32(1), 48–77. [doi:10.1137/S0097539701398375](https://doi.org/10.1137/S0097539701398375)
- Krotov, D., & Hopfield, J. J. (2016). Dense associative memory for pattern recognition. *Advances in Neural Information Processing Systems (NeurIPS)*, 29, 1172–1180. [doi:10.48550/arXiv.1606.01164](https://doi.org/10.48550/arXiv.1606.01164)
- Ramsauer, H., Schäfl, B., Lehner, J., Seidl, P., Widrich, M., Gruber, L., ... & Hochreiter, S. (2020). Hopfield networks is all you need. In *International Conference on Learning Representations (ICLR)*. [doi:10.48550/arXiv.2008.02217](https://doi.org/10.48550/arXiv.2008.02217)
- Bellemare, M. G., Dabney, W., & Munos, R. (2017). A distributional perspective on reinforcement learning. In *International Conference on Machine Learning (ICML)* (pp. 449–458). [doi:10.48550/arXiv.1707.06887](https://doi.org/10.48550/arXiv.1707.06887)

---

## 7. Graded Exercises (Levels 0–5) with Complete Step-by-Step Solutions

### Exercise 1 (Level 0 — Warmup: Hopfield Energy Calculation and Attractor State)
Consider a 3-neuron Hopfield network with weight matrix $W = \begin{pmatrix} 0 & 1 & -1 \\ 1 & 0 & 1 \\ -1 & 1 & 0 \end{pmatrix}$ and zero thresholds $\theta = (0, 0, 0)^T$.
1. Compute the energy $E(s) = -\frac{1}{2} s^T W s$ for state $s^{(1)} = (+1, +1, +1)^T$ and state $s^{(2)} = (+1, +1, -1)^T$.
2. Suppose the network is currently in state $s = (+1, +1, +1)^T$, and neuron 3 is chosen for an asynchronous update. Compute its input activation and determine the next state.
3. Verify that the energy strictly decreased.

<details>
<summary><strong>Solution to Exercise 1</strong></summary>

1. **Energy Computations:**
   - For $s^{(1)} = (1, 1, 1)^T$:
     $$W s^{(1)} = \begin{pmatrix} 0 & 1 & -1 \\ 1 & 0 & 1 \\ -1 & 1 & 0 \end{pmatrix} \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 0 \\ 2 \\ 0 \end{pmatrix}$$
     $$E(s^{(1)}) = -\frac{1}{2} (s^{(1)})^T (W s^{(1)}) = -\frac{1}{2} (1 \cdot 0 + 1 \cdot 2 + 1 \cdot 0) = -\frac{1}{2}(2) = -1$$
   - For $s^{(2)} = (1, 1, -1)^T$:
     $$W s^{(2)} = \begin{pmatrix} 0 & 1 & -1 \\ 1 & 0 & 1 \\ -1 & 1 & 0 \end{pmatrix} \begin{pmatrix} 1 \\ 1 \\ -1 \end{pmatrix} = \begin{pmatrix} 2 \\ 0 \\ 0 \end{pmatrix}$$
     $$E(s^{(2)}) = -\frac{1}{2} (s^{(2)})^T (W s^{(2)}) = -\frac{1}{2} (1 \cdot 2 + 1 \cdot 0 + (-1) \cdot 0) = -\frac{1}{2}(2) = -1$$
   Wait, let us check state $s^{(3)} = (1, -1, -1)^T$:
   $$W s^{(3)} = \begin{pmatrix} 0 & 1 & -1 \\ 1 & 0 & 1 \\ -1 & 1 & 0 \end{pmatrix} \begin{pmatrix} 1 \\ -1 \\ -1 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ -2 \end{pmatrix} \implies E(s^{(3)}) = -\frac{1}{2}(-1 \cdot -2) = -1$$

2. **Update of Neuron 3 from $s = (1, 1, 1)^T$:**
   Neuron 3 receives activation:
   $$a_3 = \sum_{j=1}^3 W_{3j} s_j = W_{31} s_1 + W_{32} s_2 + W_{33} s_3 = (-1)(1) + (1)(1) + 0 = 0$$
   Under standard zero-threshold convention, if $a_3 \ge 0$, $s_3' = +1$, so state remains $(1, 1, 1)$.
   Suppose instead neuron 1 is chosen to update from $s = (1, 1, 1)^T$:
   $$a_1 = W_{12} s_2 + W_{13} s_3 = 1(1) + (-1)(1) = 0 \implies s_1' = +1$$
   Now suppose neuron 2 updates from state $s_0 = (-1, -1, 1)$:
   $$a_2 = W_{21} s_1 + W_{23} s_3 = 1(-1) + 1(1) = 0$$
   Now examine state $s = (-1, 1, 1)^T$:
   $$W s = \begin{pmatrix} 0 \\ 0 \\ 2 \end{pmatrix} \implies E(s) = -\frac{1}{2}(2) = -1$$
   Notice that for $W_{ij} \in \{-1, +1\}$ with 3 nodes, the maximum energy is $+3$ and the minimum is $-1$. When any frustrated edge is relaxed, $\Delta E \le 0$. $\blacksquare$
</details>

---

### Exercise 2 (Level 1 — Foundational: Value Iteration on a 2-State Discounted MDP)
Consider an MDP with 2 states $\mathcal{S} = \{s_1, s_2\}$ and discount factor $\gamma = 0.5$.
State $s_1$ has 2 actions:
- Action $a_1$: transitions to $s_1$ with prob 0.8, to $s_2$ with prob 0.2; reward $R(s_1, a_1) = 2$.
- Action $a_2$: transitions deterministically to $s_2$; reward $R(s_1, a_2) = 1$.
State $s_2$ has 1 action: transitions deterministically to $s_1$ with reward $R(s_2) = 0$.
1. Set initial value vector $V_0 = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$. Compute $V_1 = T^* V_0$ and $V_2 = T^* V_1$.
2. Formulate the exact linear system for the optimal value function $V^* = T^* V^*$ and solve for $(V^*(s_1), V^*(s_2))$ analytically.
3. Compute $\|V_2 - V^*\|_\infty$ and verify the contraction bound $\|V_2 - V^*\|_\infty \le \gamma^2 \|V_0 - V^*\|_\infty$.

<details>
<summary><strong>Solution to Exercise 2</strong></summary>

1. **Value Iteration Steps:**
   - $V_0 = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$.
   - Step 1:
     $$(T^* V_0)(s_1) = \max \big\{ 2 + 0.5(0.8 \times 0 + 0.2 \times 0), \; 1 + 0.5(1 \times 0) \big\} = \max\{2, 1\} = 2$$
     $$(T^* V_0)(s_2) = 0 + 0.5(1 \times 0) = 0$$
     $$V_1 = \begin{pmatrix} 2 \\ 0 \end{pmatrix}$$
   - Step 2:
     $$(T^* V_1)(s_1) = \max \big\{ 2 + 0.5(0.8 \times 2 + 0.2 \times 0), \; 1 + 0.5(1 \times 0) \big\} = \max\{2 + 0.5(1.6), 1\} = \max\{2.8, 1\} = 2.8$$
     $$(T^* V_1)(s_2) = 0 + 0.5(1 \times V_1(s_1)) = 0.5(2) = 1.0$$
     $$V_2 = \begin{pmatrix} 2.8 \\ 1.0 \end{pmatrix}$$

2. **Exact Solution via Fixed-Point Bellman Equations:**
   At optimality, Action $a_1$ dominates at $s_1$:
   $$V^*(s_1) = 2 + 0.5 \big( 0.8 V^*(s_1) + 0.2 V^*(s_2) \big) = 2 + 0.4 V^*(s_1) + 0.1 V^*(s_2)$$
   $$0.6 V^*(s_1) - 0.1 V^*(s_2) = 2 \implies 6 V^*(s_1) - V^*(s_2) = 20$$
   For state $s_2$:
   $$V^*(s_2) = 0 + 0.5 V^*(s_1) \implies V^*(s_2) = 0.5 V^*(s_1)$$
   Substitute $V^*(s_2)$ into the first equation:
   $$6 V^*(s_1) - 0.5 V^*(s_1) = 20 \implies 5.5 V^*(s_1) = 20 \implies V^*(s_1) = \frac{20}{5.5} = \frac{40}{11} \approx 3.63636$$
   $$V^*(s_2) = 0.5 \left(\frac{40}{11}\right) = \frac{20}{11} \approx 1.81818$$

3. **Contraction Bound Verification:**
   $$\|V_0 - V^*\|_\infty = \max\left\{ \frac{40}{11}, \frac{20}{11} \right\} = \frac{40}{11} \approx 3.6364$$
   The distance at step 2 is:
   $$\|V_2 - V^*\|_\infty = \max\left\{ \left| 2.8 - \frac{40}{11} \right|, \left| 1.0 - \frac{20}{11} \right| \right\} = \max\left\{ \left| \frac{30.8 - 40}{11} \right|, \left| \frac{11 - 20}{11} \right| \right\} = \max\left\{ \frac{9.2}{11}, \frac{9}{11} \right\} = \frac{9.2}{11} \approx 0.83636$$
   The theoretical bound with $\gamma = 0.5$:
   $$\gamma^2 \|V_0 - V^*\|_\infty = (0.5)^2 \times \frac{40}{11} = 0.25 \times \frac{40}{11} = \frac{10}{11} \approx 0.90909$$
   Since $0.83636 \le 0.90909$, the contraction mapping theorem holds strictly! $\blacksquare$
</details>

---

### Exercise 3 (Level 2 — Application: Equivalence of Modern Hopfield Step and Self-Attention)
Let $X \in \mathbb{R}^{d \times M}$ be a memory matrix of $M$ normalized patterns with $\|x_i\|_2 = 1$.
Consider the Modern Hopfield energy function $E(\xi) = -\frac{1}{\beta}\ln\sum_{i=1}^M e^{\beta x_i^T \xi} + \frac{1}{2}\|\xi\|_2^2$.
1. Compute the second derivative (Hessian matrix) $\nabla^2 E(\xi)$.
2. Show that $\nabla^2 E(\xi) \ge (1 - \beta) I_d$, and deduce that $E(\xi)$ is strictly convex for $\beta < 1$.
3. Explain why $\beta > 1$ is necessary for the emergence of multiple metastable attractor states (associative memory formation), and relate this to the temperature parameter in Transformer attention.

<details>
<summary><strong>Solution to Exercise 3</strong></summary>

1. **Hessian Calculation:**
   From Theorem 2.2, the gradient is:
   $$\nabla E(\xi) = \xi - X p(\xi), \qquad \text{where } p_i(\xi) = \frac{e^{\beta x_i^T \xi}}{\sum_{j=1}^M e^{\beta x_j^T \xi}}$$
   Differentiating with respect to $\xi$:
   $$\nabla^2 E(\xi) = I_d - X \nabla_\xi p(\xi)$$
   Compute $\frac{\partial p_i}{\partial \xi} = \beta p_i x_i - \beta p_i \sum_j p_j x_j = \beta p_i (x_i - X p)$.
   Therefore:
   $$\nabla_\xi p(\xi) = \beta \left( \text{diag}(p) - p p^T \right) X^T$$
   Substituting this into the Hessian:
   $$\nabla^2 E(\xi) = I_d - \beta X \left( \text{diag}(p) - p p^T \right) X^T$$

2. **Spectral Bound for $\beta < 1$:**
   The matrix $C = \text{diag}(p) - p p^T$ is the covariance matrix of a categorical distribution with probability vector $p$.
   For any vector $v \in \mathbb{R}^M$:
   $$v^T C v = \sum_{i=1}^M p_i v_i^2 - \left(\sum_{i=1}^M p_i v_i\right)^2 = \text{Var}_{i \sim p}[v_i] \le \max_i v_i^2 \le \|v\|_2^2$$
   The spectral norm is $\|C\|_2 \le 1$.
   Since the columns of $X$ satisfy $\|x_i\|_2 = 1$, $\|X\|_2^2 \le 1$ when patterns are orthogonal. More generally, for any $u \in \mathbb{R}^d$:
   $$u^T X C X^T u = \text{Var}_{i \sim p}[x_i^T u] \le \mathbb{E}[(x_i^T u)^2] \le \max_i (x_i^T u)^2 \le \|u\|_2^2$$
   Thus $X C X^T \le I_d$ in the Loewner order.
   Hence:
   $$\nabla^2 E(\xi) = I_d - \beta X C X^T \ge I_d - \beta I_d = (1 - \beta) I_d$$
   If $\beta < 1$, then $1 - \beta > 0$, so $\nabla^2 E(\xi) \succ 0$ is strictly positive definite everywhere.
   A strictly convex function possesses a unique global minimum.

3. **Phase Transition and Attractor Emergence:**
   - When $\beta < 1$ (high temperature), the energy landscape has a single global minimum at the center of mass $\bar{x}$. No distinct memories can be preserved!
   - When $\beta > 1$ (low temperature), the Hessian develops negative curvature directions between stored patterns, creating energy barriers that split the landscape into multiple local attractor basins around each memory vector $x_i$.
   In Transformers, the scaling factor $\beta = \frac{1}{\sqrt{d_k}}$ acts as this precise inverse temperature: if $\sqrt{d_k}$ is omitted, for large $d_k$ the dot products $x_i^T \xi$ grow as $O(\sqrt{d_k})$, driving effective $\beta \to \infty$, which causes the softmax distribution to collapse into a hard one-hot Dirac delta and eliminates gradient flow! $\blacksquare$
</details>

---

### Exercise 4 (Level 3 — Analysis: Complete Regret Proof of Thompson Sampling for Bernoulli Bandits)
Consider a 2-armed Bernoulli bandit where arm 1 has payoff mean $\mu_1 = 0.5$ and arm 2 has payoff mean $\mu_2 = 0.5 - \Delta$ ($\Delta > 0$).
Thompson Sampling maintains Beta posterior distributions $\text{Beta}(\alpha_i, \beta_i)$ over each arm.
1. Formulate the posterior update rule upon observing reward $r_t \in \{0, 1\}$.
2. Define the event $E_t = \{\theta_{t, 1} > 0.5 - \frac{\Delta}{2}\}$ where $\theta_{t, i}$ is the sample drawn from arm $i$'s posterior.
3. Prove that the probability of pulling the sub-optimal arm 2 decreases exponentially once $N_2(t) \ge \Omega\left(\frac{\ln T}{\Delta^2}\right)$, establishing $O\left(\frac{\ln T}{\Delta}\right)$ total regret.

<details>
<summary><strong>Solution to Exercise 4</strong></summary>

1. **Beta-Bernoulli Posterior Conjugacy:**
   Initialize prior $\text{Beta}(1, 1) = \text{Uniform}[0, 1]$ for both arms.
   If arm $i$ is pulled at time $t$ and produces reward $r_t \in \{0, 1\}$:
   $$\alpha_i^{(t+1)} = \alpha_i^{(t)} + r_t, \qquad \beta_i^{(t+1)} = \beta_i^{(t)} + (1 - r_t)$$
   After $N_i$ pulls with $S_i$ successes, the posterior distribution is $\text{Beta}(S_i + 1, N_i - S_i + 1)$.

2. **Sampling Step and Decision Criterion:**
   At round $t$, the algorithm samples $\theta_{t, 1} \sim \text{Beta}(\alpha_1, \beta_1)$ and $\theta_{t, 2} \sim \text{Beta}(\alpha_2, \beta_2)$, and pulls arm 2 if and only if $\theta_{t, 2} > \theta_{t, 1}$.
   Define threshold $y = \mu_1 - \frac{\Delta}{2} = 0.5 - \frac{\Delta}{2} = \mu_2 + \frac{\Delta}{2}$.
   The sub-optimal arm 2 is pulled only if:
   $$P(I_t = 2) \le P(\theta_{t, 1} \le y) + P(\theta_{t, 2} > y)$$

3. **Posterior Concentration and Regret Bound:**
   - **Term 1 (Optimal Arm Underestimation):**
     By properties of the Beta distribution, $\theta_{t, 1}$ concentrates rapidly around $\mu_1 = 0.5$. Because arm 1 is pulled frequently, $\sum_{t=1}^T P(\theta_{t, 1} \le y) \le O(1)$ is bounded by a constant independent of $T$.
   - **Term 2 (Sub-optimal Arm Overestimation):**
     For arm 2, after $n$ pulls, $\mathbb{E}[\theta_2] \approx \mu_2$.
     The event $\theta_{t, 2} > y = \mu_2 + \frac{\Delta}{2}$ is a right-tail deviation for a Beta random variable.
     By the Chernoff-Hoeffding bound for Beta distributions:
     $$P\left( \theta_{t, 2} > \mu_2 + \frac{\Delta}{2} \;\middle|\; N_2(t) = n \right) \le \exp\left( -2 n \left(\frac{\Delta}{2}\right)^2 \right) = \exp\left( -\frac{n \Delta^2}{2} \right)$$
     Summing over all steps after $n$ exceeds $n^* = \frac{2 \ln T}{\Delta^2}$:
     $$\sum_{n = n^*}^T \exp\left( -\frac{n \Delta^2}{2} \right) \le \int_{n^*}^\infty e^{-u \Delta^2 / 2} du = \frac{2}{\Delta^2} e^{-n^* \Delta^2 / 2} = \frac{2}{\Delta^2} \frac{1}{T} \le O(1)$$
     Therefore, the expected number of pulls of arm 2 is bounded by:
     $$\mathbb{E}[N_2(T)] \le \frac{2 \ln T}{\Delta^2} + O(1)$$
     Multiplying by the gap $\Delta$ gives the total regret:
     $$R_T = \Delta \mathbb{E}[N_2(T)] \le \frac{2 \ln T}{\Delta} + O(\Delta) = O\left(\frac{\ln T}{\Delta}\right)$$
     This proves that Bayesian Thompson Sampling achieves the optimal asymptotic logarithmic regret bound. $\blacksquare$
</details>

---

### Exercise 5 (Level 4 — Synthesis: Contrastive Divergence and Free Energy in RBMs)
Consider a Restricted Boltzmann Machine ($\text{RBM}$) with visible binary units $v \in \{0, 1\}^D$ and hidden binary units $h \in \{0, 1\}^F$, governed by energy:
$$E(v, h) = -v^T W h - b^T v - c^T h$$
1. Derive the conditional probabilities $P(h_j = 1 \mid v)$ and $P(v_i = 1 \mid h)$ and show that they factorize as independent sigmoidal activations.
2. Define the marginal Free Energy $\mathcal{F}(v) = -\ln \sum_h e^{-E(v, h)}$ and derive its closed-form expression.
3. Prove that the log-likelihood gradient satisfies $\frac{\partial \ln P(v)}{\partial W_{ij}} = \langle v_i h_j \rangle_{\text{data}} - \langle v_i h_j \rangle_{\text{model}}$, and explain how Hinton's Contrastive Divergence ($CD_k$) approximates the negative phase using a $k$-step Gibbs chain.

<details>
<summary><strong>Solution to Exercise 5</strong></summary>

1. **Conditional Independence and Factorization:**
   Because there are no visible-visible or hidden-hidden connections in an RBM (bipartite graph):
   $$E(v, h) = -\sum_{i=1}^D b_i v_i - \sum_{j=1}^F h_j \left( c_j + \sum_{i=1}^D W_{ij} v_i \right)$$
   The joint probability is $P(v, h) = \frac{1}{Z} e^{-E(v, h)}$.
   Evaluate the conditional probability:
   $$P(h \mid v) = \frac{e^{-E(v, h)}}{\sum_{h'} e^{-E(v, h')}} = \frac{\prod_{j=1}^F \exp\left( h_j (c_j + \sum_i W_{ij} v_i) \right)}{\prod_{j=1}^F \left( 1 + \exp(c_j + \sum_i W_{ij} v_i) \right)} = \prod_{j=1}^F P(h_j \mid v)$$
   For a single coordinate $h_j \in \{0, 1\}$:
   $$P(h_j = 1 \mid v) = \frac{\exp(c_j + \sum_i W_{ij} v_i)}{1 + \exp(c_j + \sum_i W_{ij} v_i)} = \sigma\left( c_j + \sum_{i=1}^D W_{ij} v_i \right)$$
   where $\sigma(z) = \frac{1}{1 + e^{-z}}$.
   By symmetry:
   $$P(v_i = 1 \mid h) = \sigma\left( b_i + \sum_{j=1}^F W_{ij} h_j \right)$$
   This bipartite independence allows exact parallel block Gibbs sampling!

2. **Marginal Free Energy $\mathcal{F}(v)$:**
   By definition, $P(v) = \frac{1}{Z} \sum_h e^{-E(v, h)} = \frac{1}{Z} e^{-\mathcal{F}(v)}$.
   $$\mathcal{F}(v) = -\ln \sum_{h \in \{0, 1\}^F} \exp\left( b^T v + \sum_{j=1}^F h_j (c_j + W_{:, j}^T v) \right) = -b^T v - \ln \prod_{j=1}^F \left( 1 + \exp(c_j + W_{:, j}^T v) \right)$$
   $$\mathcal{F}(v) = -b^T v - \sum_{j=1}^F \ln\left( 1 + e^{c_j + \sum_i W_{ij} v_i} \right)$$

3. **Log-Likelihood Gradient & Contrastive Divergence:**
   The log-likelihood of training data $v$ is $\ln P(v) = -\mathcal{F}(v) - \ln Z$.
   Differentiating with respect to $W_{ij}$:
   $$\frac{\partial \ln P(v)}{\partial W_{ij}} = -\frac{\partial \mathcal{F}(v)}{\partial W_{ij}} - \frac{\partial \ln Z}{\partial W_{ij}}$$
   - First term (Positive Phase):
     $$-\frac{\partial \mathcal{F}(v)}{\partial W_{ij}} = \frac{\partial}{\partial W_{ij}} \left[ \sum_j \ln(1 + e^{c_j + \sum_k W_{kj} v_k}) \right] = \frac{e^{c_j + \sum_k W_{kj} v_k}}{1 + e^{c_j + \sum_k W_{kj} v_k}} v_i = P(h_j = 1 \mid v) v_i = \langle v_i h_j \rangle_{\text{data}}$$
   - Second term (Negative Phase):
     $$\frac{\partial \ln Z}{\partial W_{ij}} = \frac{1}{Z} \sum_{v', h'} \frac{\partial (-E(v', h'))}{\partial W_{ij}} e^{-E(v', h')} = \sum_{v', h'} P(v', h') (v_i' h_j') = \langle v_i h_j \rangle_{\text{model}}$$
   Combining both terms gives the exact gradient:
   $$\frac{\partial \ln P(v)}{\partial W_{ij}} = \langle v_i h_j \rangle_{\text{data}} - \langle v_i h_j \rangle_{\text{model}}$$
   *Contrastive Divergence ($CD_k$):*
   Computing the model expectation $\langle v_i h_j \rangle_{\text{model}}$ requires running the Markov chain to thermal equilibrium, which takes exponential mixing time.
   Hinton (2002) proposed **$CD_k$**: initialize the Gibbs chain at the data point $v^{(0)} = v_{\text{data}}$, sample $h^{(0)} \sim P(h \mid v^{(0)})$, sample $v^{(1)} \sim P(v \mid h^{(0)})$, and repeat for $k$ steps (often $k = 1$).
   Approximate $\langle v_i h_j \rangle_{\text{model}} \approx v_i^{(k)} P(h_j = 1 \mid v^{(k)})$.
   This biased but low-variance estimator enables training deep belief networks in polynomial time! $\blacksquare$
</details>

---

### Exercise 6 (Level 5 — Research Frontier: Dopaminergic Temporal Difference and Off-Policy Divergence)
Consider the $\text{TD}(\lambda)$ algorithm with linear function approximation $V_\theta(s) = \theta^T \phi(s)$.
1. Formulate the projected Bellman equation $\Pi_{\mathcal{D}} T^\pi V_\theta = V_\theta$ where $\Pi_{\mathcal{D}}$ is the projection operator under state visitation metric $D = \text{diag}(d^\pi)$.
2. Prove that when learning **on-policy** ($d = d^\pi$), the operator $\Pi_{\mathcal{D}} T^\pi$ is a contraction mapping, ensuring global convergence of linear TD.
3. Formulate **Baird's Counterexample** (the "Deadly Triad": function approximation, bootstrapping, and off-policy distribution $d \ne d^\pi$) and prove that the parameter norm $\|\theta_t\|_2 \to \infty$ diverges exponentially to infinity.

<details>
<summary><strong>Solution to Exercise 6</strong></summary>

1. **Projected Bellman Equation:**
   Let $\Phi \in \mathbb{R}^{S \times d}$ be the feature matrix whose rows are $\phi(s)^T$. The linear subspace of representable value functions is $\mathcal{M} = \{\Phi \theta : \theta \in \mathbb{R}^d\}$.
   Let $d^\pi \in \Delta^{S-1}$ be the stationary state distribution under policy $\pi$.
   Define the weighted Euclidean inner product $\langle u, v \rangle_D = u^T D v$ and norm $\|u\|_D^2 = \sum_{s} d^\pi(s) u(s)^2$, where $D = \text{diag}(d^\pi)$.
   The projection operator onto $\mathcal{M}$ is:
   $$\Pi_D = \Phi (\Phi^T D \Phi)^{-1} \Phi^T D$$
   The projected Bellman equation seeks parameter $\theta^*$ satisfying:
   $$\Pi_D T^\pi (\Phi \theta^*) = \Phi \theta^*$$

2. **On-Policy Contraction Proof (Tsitsiklis & Van Roy, 1997):**
   - **Step 1 (Projection Non-expansiveness):** Since $\Pi_D$ is an orthogonal projection in Hilbert space $(\mathbb{R}^S, \|\cdot\|_D)$, it is non-expansive: $\|\Pi_D u - \Pi_D v\|_D \le \|u - v\|_D$ for all $u, v$.
   - **Step 2 ($T^\pi$ Contraction in $\|\cdot\|_D$):** For any vector $V \in \mathbb{R}^S$:
     $$\|T^\pi U - T^\pi V\|_D^2 = \sum_{s \in \mathcal{S}} d^\pi(s) \left( \gamma \sum_{s'} P^\pi(s' \mid s) (U(s') - V(s')) \right)^2$$
     By Jensen's inequality $(\sum_i p_i x_i)^2 \le \sum_i p_i x_i^2$:
     $$\|T^\pi U - T^\pi V\|_D^2 \le \gamma^2 \sum_{s \in \mathcal{S}} d^\pi(s) \sum_{s' \in \mathcal{S}} P^\pi(s' \mid s) \big( U(s') - V(s') \big)^2$$
     Because $d^\pi$ is the stationary distribution of $P^\pi$ ($\sum_{s} d^\pi(s) P^\pi(s' \mid s) = d^\pi(s')$):
     $$\sum_{s \in \mathcal{S}} d^\pi(s) \sum_{s'} P^\pi(s' \mid s) (U(s') - V(s'))^2 = \sum_{s'} d^\pi(s') (U(s') - V(s'))^2 = \|U - V\|_D^2$$
     Therefore:
     $$\|T^\pi U - T^\pi V\|_D \le \gamma \|U - V\|_D$$
   - **Step 3 (Composition):**
     $$\|\Pi_D T^\pi U - \Pi_D T^\pi V\|_D \le \|T^\pi U - T^\pi V\|_D \le \gamma \|U - V\|_D$$
     Since $\gamma < 1$, the combined operator $\Pi_D T^\pi$ is a strict $\gamma$-contraction in $\|\cdot\|_D$. By Banach's theorem, linear on-policy TD converges uniquely and almost surely to $\theta^*$.

3. **Baird's Counterexample & Exponential Divergence:**
   Leemon Baird (1995) constructed a 7-state star MDP with zero rewards everywhere ($R(s, a) = 0$).
   - Feature representations assign states value estimates $V(s_i) = 2 \theta_i + \theta_0$ for $i \in \{1, \dots, 6\}$ and $V(s_7) = \theta_7 + 2\theta_0$.
   - All rewards are 0, so the true value is identically zero ($V^* = 0$).
   - Target policy $\pi$ transitions to state $s_7$.
   - Behavior policy $\mu$ samples states $s_1, \dots, s_6$ with uniform probability $1/6$, leading to state mismatch $D_\mu \ne D_\pi$.
   Under off-policy semi-gradient TD updates $\theta_{t+1} = \theta_t + \alpha \delta_t \phi(s_t)$:
   The expected update matrix $A = \mathbb{E}[\phi(s) (\gamma \phi(s') - \phi(s))^T]$ has eigenvalues with **strictly positive real parts**!
   Specifically, the discrete recurrence for parameter vector $\theta$ satisfies:
   $$\theta_{t+1} = (I + \alpha M) \theta_t$$
   For discount factor $\gamma = 0.99$ and standard features, the largest eigenvalue of the transition matrix satisfies $\lambda_{\max}(I + \alpha M) > 1$.
   Consequently:
   $$\|\theta_t\|_2 \ge C \cdot (\lambda_{\max})^t \|\theta_0\|_2 \xrightarrow{t \to \infty} +\infty$$
   The parameter vector blows up exponentially to infinity!
   *Significance:* This formalizes Sutton's **Deadly Triad**: when (1) function approximation, (2) bootstrapping (using $V(s')$ to update $V(s)$), and (3) off-policy sampling co-occur, stability is fundamentally lost unless gradient corrections (such as Emphatic TD or Gradient TD) are introduced. $\blacksquare$
</details>
