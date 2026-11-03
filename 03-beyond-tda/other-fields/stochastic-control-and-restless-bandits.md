# Stochastic Control, Multi-Armed Bandits, and Restless Bandit Whittle Indexability

## 1. Foundational Overview & Connection to Theory of Algorithms

In classical dynamic programming ([`01-core-tda/dynamic-programming/`](../../01-core-tda/dynamic-programming/README.md)), an algorithm optimizes deterministic or stochastic transitions over a single centralized state space. However, when a system consists of $N$ parallel sub-processes (such as scheduling $N$ communication channels, dynamic clinical trial allocation, or server maintenance), the joint state space explodes to $|\mathcal{S}|^N$, succumbing to Bellman's **Curse of Dimensionality**.

**Multi-Armed Bandits (MAB)** and **Restless Multi-Armed Bandits (RMAB)** provide the mathematical framework for optimal stochastic control over parallel Markovian arms:
1. **Resting Bandits & Gittins Index (1979)**: In classical MAB, unplayed arms remain completely frozen ("rest"). **John Gittins (1979)** proved the remarkable Gittins Index Theorem: the $N$-dimensional stochastic scheduling problem decouples into $N$ independent 1-dimensional calibration problems, solvable in polynomial time by greedily activating the arm with the highest **Gittins index** $\nu_i(s_i)$.
2. **Restless Bandits (Whittle, 1988)**: In realistic systems, passive arms continue to evolve dynamically according to a distinct transition matrix $P^{(0)}$ (e.g., machinery wears down, disease progression continues). **Papadimitriou & Tsitsiklis (1999)** proved that optimal RMAB scheduling is **PSPACE-hard**.
3. **Whittle Indexability & Lagrangian Relaxation**: Whittle (1988) introduced a Lagrangian relaxation that relaxes the hard capacity constraint (activating exactly $m$ arms at every step) to holding only in expectation, decoupled by a subsidy $\lambda$ for passivity. An arm is **Whittle indexable** if its passive set grows monotonically with $\lambda$.
4. **Efficient Indexability Testing (Niño-Mora, 2001)**: While scheduling $N$ arms is PSPACE-hard, testing indexability and computing all Whittle indices for a **single** arm takes **$O(|\mathcal{S}|^3)$ polynomial time** via Niño-Mora's Partial Conservation Laws (PCL).

```mermaid
flowchart TD
    A["N Parallel Markov Decision Processes"] --> B{"Do passive arms change state?"}
    B -->|"No (Resting Bandits)"| C["Gittins Index Theorem (1979)<br/>Exact Optimal Policy via Independent Indices nu_i(s_i)"]
    B -->|"Yes (Restless Bandits)"| D["Papadimitriou & Tsitsiklis (1999)<br/>PSPACE-Hard in General"]
    D --> E["Whittle Lagrangian Relaxation (1988)<br/>Subsidy lambda for Passivity"]
    E --> F["Whittle Indexability Condition<br/>Passive Set P(lambda) Monotonically Expands as lambda -> infty"]
    F --> G["Nino-Mora PCL-Indexability (2001)<br/>Polynomial Time O(|S|^3) Adaptive Greedy Algorithm"]
```

---

## 2. Mathematical Foundations & Formal Definitions

### 2.1 Markov Decision Processes (MDPs)

A discrete-time, infinite-horizon discounted Markov Decision Process (MDP) for a single arm is a tuple $(\mathcal{S}, \mathcal{A}, P, R, \beta)$:
- $\mathcal{S}$ is a finite state space.
- $\mathcal{A} = \{0, 1\}$ is the binary action space ($a = 0$ passive, $a = 1$ active).
- $P = (P^{(0)}, P^{(1)})$ are the transition probability matrices, where $P_{s, s'}^{(a)} = \Pr[s_{t+1} = s' \mid s_t = s, a_t = a]$.
- $R(s, a)$ is the expected immediate reward.
- $\beta \in [0, 1)$ is the discount factor.

**Bellman Optimality Equation**:
$$V^*(s) = \max_{a \in \{0, 1\}} \left\{ R(s, a) + \beta \sum_{s' \in \mathcal{S}} P_{s, s'}^{(a)} V^*(s') \right\}$$

### 2.2 The Gittins Index Theorem for Resting Bandits

In a resting bandit, $P_{s, s'}^{(0)} = \mathbf{1}[s = s']$ (a passive arm never transitions, yielding zero reward).

**Definition 2.1 (Gittins Index — Gittins 1979).** The Gittins index $\nu(s)$ of an arm in state $s$ is the maximum expected discounted reward per unit of expected discounted time over all non-trivial stopping times $\tau \ge 1$:
$$\nu(s) = \sup_{\tau > 0} \frac{\mathbb{E}\left[ \sum_{t=0}^{\tau - 1} \beta^t R(s_t, 1) \,\Big|\, s_0 = s \right]}{\mathbb{E}\left[ \sum_{t=0}^{\tau - 1} \beta^t \,\Big|\, s_0 = s \right]}$$

**Theorem 2.2 (Gittins Index Theorem).** *For resting multi-armed bandits, the index policy that at each step activates the arm with the largest Gittins index $\arg\max_i \nu_i(s_i(t))$ is globally optimal.*

---

## 3. Restless Bandits, Whittle Indexability, and Complexity

### 3.1 Restless Bandits and Whittle's Relaxation

In a Restless Multi-Armed Bandit (RMAB), $N$ independent Markov chains evolve simultaneously. At each time step $t$, exactly $m < N$ arms must be activated:
$$\sum_{i=1}^N a_i(t) = m \quad \forall t \ge 0$$
Whittle (1988) relaxed this hard constraint to holding in expectation:
$$\mathbb{E}\left[ \sum_{t=0}^\infty \beta^t \sum_{i=1}^N a_i(t) \right] = \frac{m}{1 - \beta}$$
Introducing a Lagrange multiplier $\lambda \ge 0$ (a tax on activation, or equivalently, a **subsidy $\lambda$ for passivity**), the problem decouples into $N$ separate single-arm subproblems:
$$V(s; \lambda) = \max \left\{ R(s, 1) + \beta \sum_{s'} P_{s, s'}^{(1)} V(s'; \lambda), \quad R(s, 0) + \lambda + \beta \sum_{s'} P_{s, s'}^{(0)} V(s'; \lambda) \right\}$$

**Definition 3.1 (Passive Set $\mathcal{P}(\lambda)$).** For a given passivity subsidy $\lambda$, the passive set $\mathcal{P}(\lambda) \subseteq \mathcal{S}$ is the set of states where it is optimal to choose the passive action $a = 0$:
$$\mathcal{P}(\lambda) = \left\{ s \in \mathcal{S} : R(s, 0) + \lambda + \beta \sum_{s'} P_{s, s'}^{(0)} V(s'; \lambda) \ge R(s, 1) + \beta \sum_{s'} P_{s, s'}^{(1)} V(s'; \lambda) \right\}$$

**Definition 3.2 (Whittle Indexability).** An arm is **Whittle indexable** if its passive set $\mathcal{P}(\lambda)$ increases monotonically with the subsidy $\lambda$:
$$\lambda_1 < \lambda_2 \implies \mathcal{P}(\lambda_1) \subseteq \mathcal{P}(\lambda_2)$$
with $\mathcal{P}(-\infty) = \emptyset$ and $\mathcal{P}(+\infty) = \mathcal{S}$.
If an arm is indexable, its **Whittle index** $W(s)$ in state $s$ is the infimum subsidy $\lambda$ that makes passive and active actions equally attractive:
$$W(s) = \inf \{ \lambda \in \mathbb{R} : s \in \mathcal{P}(\lambda) \}$$

---

## 4. Forensic Mathematical Audits: Complexity & Indexability Testing

### 4.1 Audit Correction U04-1: Deduplication of PSPACE-Hardness
In legacy `unidad_04_guia`, Exercises 13 and 16 were identical duplicates asking to prove the Papadimitriou & Tsitsiklis (1999) PSPACE-hardness theorem.
- **The Theorem (Papadimitriou & Tsitsiklis, *Math. Oper. Res.* 1999)**: Computing the optimal scheduling policy for $N$ restless bandit arms with horizon $T$ is **PSPACE-hard**, even when state spaces are small and deterministic, via a reduction from Quantified Boolean Formulas (QBF).

### 4.2 Audit Correction U04-2: Refutation of Fabricated NP-Hardness of Indexability
In legacy `unidad_04_guia` Ex. 17, a fabricated *"Teorema de Inaproximabilidad de Indexabilidad de Whittle"* was invented, claiming that deciding whether a single arm is Whittle indexable is NP-hard via a 3-SAT reduction. Meanwhile, in the *very same unit* (`fundamentos` L82), it was stated that indexability testing takes $O(|\mathcal{S}|^3)$ time!
- **Complete Mathematical Disproof**:
  1. Whittle indexability is a property of a **single arm** defined by two $|\mathcal{S}| \times |\mathcal{S}|$ transition matrices $P^{(0)}, P^{(1)}$ and rewards $R$.
  2. **Niño-Mora (*Math. Oper. Res.* 2001; *Ann. Oper. Res.* 2007)** proved that Whittle indexability can be tested, and all $|\mathcal{S}|$ Whittle indices computed, in **strongly polynomial time $O(|\mathcal{S}|^3)$** using the **Adaptive Greedy Algorithm** over Partial Conservation Laws (PCL-indexability) or parametric linear programming!
  3. The legacy 3-SAT reduction never connected clause satisfaction to the monotonicity of $\mathcal{P}(\lambda)$. The fabricated NP-hardness theorem is completely eliminated.

---

## 5. Graded Exercises (Levels 0–5) with Hidden Solutions

### Exercise 1 (Level 0 — Warmup: 2-State Whittle Index Calculation)
**Statement**: Consider a 2-state machine with states $\mathcal{S} = \{0, 1\}$ (0 = broken, 1 = working).
- Active action ($a=1$, maintenance): cost 2 (reward $-2$), transitions to state 1 with probability 1: $P_{0,1}^{(1)} = P_{1,1}^{(1)} = 1$.
- Passive action ($a=0$, operating): reward $R(1, 0) = 5$, $R(0, 0) = 0$. Transition: $P_{1,0}^{(0)} = p$ (fails with prob $p$), $P_{0,0}^{(0)} = 1$ (stays broken).
Compute the Whittle index $W(0)$ in the broken state for discount factor $\beta = 0$.

<details>
<summary>Complete Solution & Proof</summary>

For myopic control ($\beta = 0$):
- In state 0:
  - Active payoff: $R(0, 1) = -2$.
  - Passive payoff with subsidy $\lambda$: $R(0, 0) + \lambda = 0 + \lambda = \lambda$.
- The threshold subsidy $\lambda$ where active and passive are equally attractive is:
  $$\lambda = -2 \implies W(0) = -2 \blacksquare$$

</details>

---

### Exercise 2 (Level 1 — Basic Application: Monotonicity of Passive Set)
**Statement**: Let an arm have 3 states $\{s_1, s_2, s_3\}$. Suppose for subsidies $\lambda \in [0, 10]$, the optimal passive sets are:
- $\lambda \in [0, 2): \mathcal{P}(\lambda) = \{s_1\}$
- $\lambda \in [2, 5): \mathcal{P}(\lambda) = \{s_1, s_2\}$
- $\lambda \in [5, \infty): \mathcal{P}(\lambda) = \{s_1, s_2, s_3\}$
Verify that the arm is Whittle indexable and determine the Whittle indices $W(s_1), W(s_2), W(s_3)$.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Check Monotonicity**:
For $\lambda_1 < \lambda_2$:
- $\lambda = 1 \implies \mathcal{P}(1) = \{s_1\}$
- $\lambda = 3 \implies \mathcal{P}(3) = \{s_1, s_2\} \supset \{s_1\}$
- $\lambda = 6 \implies \mathcal{P}(6) = \{s_1, s_2, s_3\} \supset \{s_1, s_2\}$
The passive sets satisfy $\mathcal{P}(\lambda_1) \subseteq \mathcal{P}(\lambda_2)$ for all $\lambda_1 < \lambda_2$. Thus the arm is Whittle indexable.

**Step 2: Whittle Indices**:
$W(s) = \inf \{\lambda : s \in \mathcal{P}(\lambda)\}$:
- State $s_1$ is passive for all $\lambda \ge 0$: $W(s_1) = 0$.
- State $s_2$ enters the passive set at $\lambda = 2$: $W(s_2) = 2$.
- State $s_3$ enters the passive set at $\lambda = 5$: $W(s_3) = 5$. $\blacksquare$

</details>

---

### Exercise 3 (Level 2 — Intermediate: Gittins Index vs Whittle Index)
**Statement**: Explain the mathematical breakdown that prevents Gittins' index theorem from applying to restless bandits.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: The Resting Invariant**:
In resting bandits, when arm $i$ is not played ($a_i = 0$), its state does not change: $s_i(t+1) = s_i(t)$.
Its Gittins index $\nu_i(s_i)$ remains completely constant during all steps when other arms are played!
This stationarity allows backward induction: an arm once paused can be resumed later at the exact same priority.

**Step 2: Restless Breakdown**:
In restless bandits, when arm $i$ is not played, its state transitions according to $P_i^{(0)}$: $s_i(t+1) \sim P_{s_i}^{(0)}$.
Its prospective value fluctuates while passive.
Thus, ranking arms by static priorities fails because an unchosen arm may transition to a state of extreme urgency while passive, coupling the future trajectories of all arms and necessitating PSPACE-hard joint state exploration. $\blacksquare$

</details>

---

### Exercise 4 (Level 3 — Advanced: Niño-Mora's Adaptive Greedy Algorithm)
**Statement**: Describe Niño-Mora's $O(|\mathcal{S}|^3)$ algorithm for computing Whittle indices under Partial Conservation Laws (PCL) and explain why it refutes the legacy NP-hardness claim.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Partial Conservation Laws**:
Niño-Mora (2001) established that for queueing and restless bandit arms satisfying Generalized Conservation Laws (GCL), performance measures satisfy linear polyhedral constraints.
The marginal productivity index $W(s)$ corresponds to the extreme points of this polymatroid polytope.

**Step 2: The Adaptive Greedy Algorithm**:
1. Start with full active set $S_0 = \mathcal{S}$.
2. At each iteration $k = 1, \dots, |\mathcal{S}|$:
   - For each candidate state $s \in S_{k-1}$, compute the marginal productivity rate ratio $\frac{\Delta R(s)}{\Delta T(s)}$ using matrix inversion / Gaussian elimination of size $|\mathcal{S}| \times |\mathcal{S}|$ in $O(|\mathcal{S}|^2)$ time.
   - Greedily pick $s_k = \arg\min_{s \in S_{k-1}} \frac{\Delta R(s)}{\Delta T(s)}$.
   - Set $W(s_k)$ to this minimal value and update $S_k = S_{k-1} \setminus \{s_k\}$.
3. Across $|\mathcal{S}|$ iterations, the total runtime is $O(|\mathcal{S}|^3)$.
Because this is strongly polynomial, deciding indexability and computing all indices for any single arm is in $\text{P}$, completely disproving the legacy NP-hardness fabrication. $\blacksquare$

</details>

---

### Exercise 5 (Level 5 — Grand Challenge: Papadimitriou–Tsitsiklis PSPACE-Hardness Mechanics)
**Statement**: Outline the reduction of Papadimitriou & Tsitsiklis (1999) from Quantified Boolean Formulas (QBF) to deterministic Restless Multi-Armed Bandit scheduling.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Quantified Boolean Formulas**:
In QBF (or TQBF), we are given a formula $\exists x_1 \forall x_2 \exists x_3 \dots \Phi(x_1, \dots, x_n)$. Deciding truth is PSPACE-complete.

**Step 2: Arm Construction**:
For each variable $x_i$, construct an arm with a binary tree state graph.
- An existential quantifier $\exists x_i$ corresponds to an arm where the controller has choice over which branch to activate.
- A universal quantifier $\forall x_i$ corresponds to an arm where the passive dynamics force alternating exploration of both branches through clock gadgets.
- Clauses of $\Phi$ are represented by target states with large rewards that can only be reached if the activated arms satisfy the clause.
- Synchronizing the clock across $n$ stages ensures that the optimal policy can achieve high total reward if and only if the QBF formula evaluates to true.
Thus, optimal RMAB control is PSPACE-hard. $\blacksquare$

</details>
