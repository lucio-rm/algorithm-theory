# Sub-Branch 13.3: Multi-Agent Learning and Game Dynamics

**Parent Branch**: [`../`](../README.md) (Cognitive Science and Reinforcement Learning)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

In multi-agent systems, the environment is inherently non-stationary because other agents are simultaneously learning and adapting their policies. This sub-branch studies the intersection of game theory and reinforcement learning, inverse RL (learning rewards from expert demonstrations), and restless multi-armed bandits.

---

## 2. Mathematical Formalization

### 2.1 Maximum Entropy Inverse Reinforcement Learning (Ziebart et al. 2008)
Given a set of demonstrated trajectories $\mathcal{D} = \{\zeta_1, \dots, \zeta_N\}$ from an expert policy, we wish to recover the true underlying linear reward function $R_\theta(s) = \theta^\top \phi(s)$.
Because many reward functions explain the same behavior (ill-posed problem), MaxEnt IRL resolves ambiguity by choosing the distribution over trajectories that maximizes Shannon entropy subject to matching empirical feature expectations:
$$P(\zeta \mid \theta) = \frac{1}{Z(\theta)} \exp\left( \sum_{s \in \zeta} \theta^\top \phi(s) \right)$$
The gradient of the log-likelihood is:
$$\nabla_\theta \mathcal{L}(\theta) = \tilde{\mu} - \sum_{s} D_s \phi(s)$$
where $\tilde{\mu}$ is the empirical feature count and $D_s$ is the state visitation frequency computed via soft Bellman dynamic programming.

### 2.2 Restless Multi-Armed Bandits & Whittle Index
In a Restless Bandit (RMAB), arms change state even when they are not pulled.
- **Whittle Indexability**: An arm is indexable if the set of states where it is optimal to choose the passive action increases monotonically as the passive subsidy $W$ increases.
- When indexability holds, Whittle's priority index provides an asymptotic optimal policy for multi-arm scheduling under resource constraints, solving problems where standard Gittins indices fail.

---

## 3. Enterprise Applications

- **Healthcare Patient Adherence Interventions**: Restless bandit algorithms prioritizing reminder calls to patients with chronic conditions to optimize medication compliance under limited staff budgets.
- **Autonomous Vehicle Trajectory Prediction**: Using Maximum Entropy Inverse RL to model and predict human pedestrian and driver path distributions at intersections.
