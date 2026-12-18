# Sub-Branch 13.2 — Neural Associative Memories and Energy Models

> **Parent Branch**: [Cognitive Science and Reinforcement Learning](../README.md)  
> **Companion Module**: [`cognitive_and_rl.py`](../cognitive_and_rl.py) (`HopfieldNetwork`, `ContinuousModernHopfield`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Computer RAM retrieves data by *address* (`memory[4096]`): if one bit of the address is wrong, you read garbage. Biological brains retrieve memories by *content*: hearing three bars of a melody or seeing half of a blurred face automatically completes the entire stored memory!

John Hopfield (1982) modeled this via an **energy landscape** over binary neurons: stored memories are sculpted as deep local valleys (**attractors**), so dropping a noisy query anywhere inside a valley lets asynchronous updates roll downhill until it settles at the exact clean pattern. Classical Hopfield networks suffer a tight $0.138 N$ capacity bottleneck—yet Ramsauer et al. (2020) showed that replacing quadratic energy with an **exponential LogSumExp energy** yields *exponential* storage capacity *and* produces the **exact Transformer Self-Attention equation** as its one-step update!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $s \in \{-1, +1\}^N$ | State vector of $N$ bipolar neurons in a classical Hopfield network. |
| $\{x^\mu\}_{\mu=1}^M \subset \{-1,+1\}^N$ | $M$ stored prototype pattern vectors (columns of $X \in \mathbb{R}^{d \times M}$ in continuous variant). |
| $W = \frac{1}{N}\sum_{\mu=1}^M x^\mu (x^\mu)^T - \frac{M}{N} I$ | Zero-diagonal symmetric Hebbian weight matrix ($W = W^T, \; W_{ii} = 0$). |
| $E(s) = -\frac{1}{2} s^T W s$ | Classical Hopfield Lyapunov quadratic energy function. |
| $\operatorname{lse}(\beta, z) = \beta^{-1} \ln\big(\sum_{\mu=1}^M e^{\beta z_\mu}\big)$ | Log-sum-exp smooth maximum with inverse temperature $\beta > 0$. |
| $E_{\text{mod}}(\xi) = -\operatorname{lse}(\beta, X^T \xi) + \frac{1}{2}\lVert \xi \rVert_2^2$ | Modern Continuous Hopfield energy functional (Ramsauer et al., 2020) over $\xi \in \mathbb{R}^d$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Lyapunov Energy Descent & Convergence (Hopfield, 1982)
**Theorem 3.1 (Asynchronous Hopfield Convergence).** *If $W$ is symmetric ($W = W^T$) with zero diagonal ($W_{ii} = 0$), then asynchronous updates $s_i \leftarrow \operatorname{sgn}\!\left(\sum_{j=1}^N W_{ij} s_j\right)$ never increase $E(s) = -\frac{1}{2} s^T W s$ and converge to a fixed-point attractor in finitely many steps.*

*Proof (Step-by-Step).*
1. Suppose neuron $i$ updates from $s_i$ to $s_i' \neq s_i$ (so $\Delta s_i = s_i' - s_i \in \{-2, +2\}$), while all $s_j$ ($j \neq i$) stay unchanged.
2. Expand $E(s') - E(s)$ separating terms involving $s_i$: since $W_{ii} = 0$ and $W_{ij} = W_{ji}$:
   $$E(s) = -\frac{1}{2}\sum_{j \neq i}\sum_{k \neq i} W_{jk} s_j s_k - s_i \sum_{j \neq i} W_{ij} s_j.$$
   Subtracting gives:
   $$\Delta E = E(s') - E(s) = -\Delta s_i \sum_{j \neq i} W_{ij} s_j = -(s_i' - s_i) h_i, \qquad h_i \triangleq \sum_{j \neq i} W_{ij} s_j.$$
3. By the update rule $s_i' = \operatorname{sgn}(h_i)$ (breaking $h_i = 0$ as $+1$ or keeping $s_i$), whenever $s_i' \neq s_i$ we have $s_i' = +1, s_i = -1$ (so $\Delta s_i = +2$ and $h_i > 0$) or $s_i' = -1, s_i = +1$ (so $\Delta s_i = -2$ and $h_i < 0$). In **both** cases, $\Delta E = -2 |h_i| < 0$!
4. Because $\{-1, +1\}^N$ is finite ($2^N$ states) and $E(s)$ strictly decreases on every bit flip, no cycle is possible and updates terminate at a stable local minimum! $\blacksquare$

*(Note: Under **synchronous** parallel updates $s \leftarrow \operatorname{sgn}(W s)$, 2-cycles $s^{(t+2)} = s^{(t)}$ can occur! Zero diagonal $W_{ii} = 0$ is strictly essential—otherwise a self-coupling flips $\Delta E$ sign!)*

### B. Equivalence of Modern Continuous Hopfield Update & Transformer Attention (Ramsauer et al., 2020)
Using Concave–Convex Procedure (CCCP) on $E_{\text{mod}}(\xi) = \underbrace{\frac{1}{2}\|\xi\|_2^2}_{\text{convex}} + \underbrace{(-\operatorname{lse}(\beta, X^T \xi))}_{\text{concave}}$:
- Differentiating the convex part gives $\nabla_\xi (\frac{1}{2}\|\xi\|_2^2) = \xi$, and differentiating the concave part gives:
  $$\nabla_\xi \big(\operatorname{lse}(\beta, X^T \xi)\big) = \frac{\sum_{\mu=1}^M e^{\beta (X^T \xi)_\mu} x^\mu}{\sum_{\nu=1}^M e^{\beta (X^T \xi)_\nu}} = X \, \operatorname{softmax}(\beta X^T \xi)!$$
- Setting $\xi^{(t+1)} = X \operatorname{softmax}(\beta X^T \xi^{(t)})$ guarantees $E_{\text{mod}}(\xi^{(t+1)}) \le E_{\text{mod}}(\xi^{(t)})$ monotonically—and for query matrix $Q$, key matrix $K = X^T$, value matrix $V = X^T W_V$, and $\beta = 1/\sqrt{d_k}$, this is **literally** Scaled Dot-Product Self-Attention $\operatorname{softmax}(Q K^T / \sqrt{d_k}) V$!

---

## 4. Worked Numerical Trace

Trace **Classical Hopfield Pattern Storage & Retrieval** on $N = 4$ neurons storing $M = 1$ pattern $x^1 = (+1, +1, -1, -1)^T$:
1. **Zero-Diagonal Hebbian Matrix**:
   $$W = \frac{1}{4}\big(x^1 (x^1)^T - I_4\big) = \frac{1}{4} \begin{pmatrix} 0 & 1 & -1 & -1 \\ 1 & 0 & -1 & -1 \\ -1 & -1 & 0 & 1 \\ -1 & -1 & 1 & 0 \end{pmatrix}.$$
2. **Noisy Query Recovery**: Corrupt neuron $2$ ($x^1_2 = +1 \to -1$): start at $s = (+1, -1, -1, -1)^T$.
   - Energy at $s$: $W s = \frac{1}{4}(1, 3, -1, -1)^T$? Let's compute carefully:
     - $(W s)_1 = \frac{1}{4}(0 - 1 + 1 + 1) = +0.25$
     - $(W s)_2 = \frac{1}{4}(1 + 0 + 1 + 1) = \mathbf{+0.75} > 0$!
     - $(W s)_3 = \frac{1}{4}(-1 + 1 + 0 - 1) = -0.25$
     - $(W s)_4 = \frac{1}{4}(-1 + 1 - 1 + 0) = -0.25$.
   - Update neuron $2$: $h_2 = +0.75 > 0 \implies s_2' = \operatorname{sgn}(+0.75) = \mathbf{+1}$!
   - Energy drops by $\Delta E = -(1 - (-1))(0.75) = -1.50$, arriving at $s' = (+1, +1, -1, -1)^T = x^1$ (fixed point, exact retrieval in 1 flip!).

---

## 5. Complexity Comparison Table

| Associative Memory Model | Storage Capacity ($N$ / dim $d$) | Retrieval Rule | Key Mathematical Mechanism |
| :--- | :--- | :--- | :--- |
| **Classical Binary Hopfield (1982)** | $M_{\max} \approx 0.138 N$ patterns | $s_i \leftarrow \operatorname{sgn}((W s)_i)$ | Quadratic spin-glass energy ($E = -\frac{1}{2}s^T W s$) |
| **Dense Associative Memory ($p$-body)** | $M = \Theta(N^{p-1})$ (Krotov–Hopfield) | Polynomial $\sigma_p(X^T s)$ | Sharpens attractor basins via order-$p$ interactions |
| **Modern Continuous Hopfield (2020)** | Exponential $2^{O(d)}$ well-separated | $\xi' = X \operatorname{softmax}(\beta X^T \xi)$ | LogSumExp energy $\iff$ Transformer Self-Attention |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Spin-Glass Spurious States Above $0.138 N$**: Loading $M > 0.138 N$ random patterns into a classical Hopfield network creates an exponential number of "mixture" local minima ($s = \operatorname{sgn}(x^1 + x^2 + x^3)$) that trap queries far from every stored pattern (Amit–Gutfreund–Sompolinsky, 1985).
2. **Synchronous Oscillation & Self-Loop Artifacts**: Updating all $N$ neurons *simultaneously* on a bipartite weight matrix (e.g., anti-Hebbian 2-cycle) can oscillate forever without decreasing energy; asynchronous updates with $W_{ii} = 0$ are required for Theorem 3.1.
3. **Python Implementation Walkthrough ([`cognitive_and_rl.py`](../cognitive_and_rl.py))**:
   - `HopfieldNetwork`: Implements Hebbian learning with zero diagonal, Lyapunov energy checks, and asynchronous pattern recall.
   - `ContinuousModernHopfield`: Implements exponential LogSumExp energy evaluation and softmax attention-step retrieval.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`gibbs-measures-and-phase-transitions`](../../11-statistical-physics-and-random-structures/01-gibbs-measures-and-phase-transitions/README.md) | [`first-order-and-interior-point`](../../05-continuous-optimization-and-manifolds/01-first-order-and-interior-point/README.md).
- **Verified References**: Hopfield (1982, *PNAS*); Amit, Gutfreund & Sompolinsky (1985, *Phys. Rev. A*); Ramsauer et al. (2021, *ICLR* — Hopfield Networks Is All You Need).
- **Mastery Check**:
  - [ ] Prove $\Delta E = -(s_i' - s_i) \sum_{j \neq i} W_{ij} s_j < 0$ for asynchronous Hopfield updates and explain where $W = W^T$ and $W_{ii} = 0$ are used.
  - [ ] Trace noisy pattern recovery on a 4-neuron Hopfield network and verify $\Delta E < 0$.
  - [ ] Differentiate $E_{\text{mod}}(\xi)$ to derive Transformer Self-Attention $X \operatorname{softmax}(\beta X^T \xi)$.
  - [ ] Contrast the $0.138 N$ linear capacity limit with exponential modern Hopfield capacity.
