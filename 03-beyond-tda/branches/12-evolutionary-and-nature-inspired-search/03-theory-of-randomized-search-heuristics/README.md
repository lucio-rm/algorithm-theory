# Sub-Branch 12.3 — Theory of Randomized Search Heuristics

> **Parent Branch**: [Evolutionary and Nature-Inspired Search](../README.md)  
> **Companion Module**: [`evolutionary_algorithms.py`](../evolutionary_algorithms.py) (`SimulatedAnnealingTSP`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

For years, evolutionary algorithms and simulated annealing were dismissed as pure heuristics with no provable runtime bounds. **Theory of Randomized Search Heuristics** flips that narrative: by viewing an evolutionary algorithm as a stochastic Markov chain tracking a potential $X_t$ (such as the Hamming distance to the optimum), **Drift Analysis** converts the single-step expected progress $\mathbb{E}[X_t - X_{t+1} \mid X_t]$ directly into tight expected optimization times $\mathbb{E}[T]$!

Just as importantly, **Negative Drift Theorems** prove sharp exponential lower bounds ($2^{\Omega(n)}$) when an algorithm must cross a deceptive valley, while **Hajek's Cooling Theorem** characterizes the exact inverse-logarithmic temperature floor $T_k \ge d^*/\ln k$ required for Simulated Annealing to escape the deepest local trap.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $(1+1)\text{-EA}$ | Single-individual evolutionary algorithm flipping each of $n$ bits independently w.p. $1/n$; accepts iff $f(y) \ge f(x)$. |
| $\text{OneMax}(x),\, \text{LeadingOnes}(x)$ | $\sum_{i=1}^n x_i$ and $\sum_{i=1}^n \prod_{j=1}^i x_j$ on $\{0, 1\}^n$. |
| $\text{Jump}_k(x)$ | Deceptive fitness equal to $k + \lvert x \rvert_1$ if $\lvert x \rvert_1 \le n-k$ or $\lvert x \rvert_1 = n$, else $n - \lvert x \rvert_1$ (valley of width $k$). |
| $X_t \in \{0\} \cup [x_{\min}, x_{\max}]$ | Non-negative potential / distance-to-optimum stochastic process; $T = \inf \{t : X_t = 0\}$. |
| $d^*$ | Maximum depth (barrier height to escape to a strictly lower basin) of any non-global local minimum in SA. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Multiplicative Drift Theorem & Tight $\Theta(n \ln n)$ Bound for $(1+1)$-EA on $\text{OneMax}$
**Theorem 3.1 (Doerr, Johannsen & Winzen, *Algorithmica* 2012).** *Let $\{X_t\}_{t \ge 0}$ be a stochastic process over $\{0\} \cup [x_{\min}, x_{\max}]$ ($x_{\min} > 0$). If $\mathbb{E}[X_t - X_{t+1} \mid X_t] \ge \delta X_t$ for some $\delta > 0$ whenever $X_t > 0$, then $T = \inf\{t \ge 0 : X_t = 0\}$ satisfies:*
$$\mathbb{E}[T \mid X_0] \le \frac{1 + \ln(X_0 / x_{\min})}{\delta}.$$

*Proof of $(1+1)$-EA Upper Bound on $\text{OneMax}$ (Step-by-Step).*
1. Define potential $X_t = n - \text{OneMax}(x^{(t)})$ (number of $0$-bits remaining, so $x_{\min} = 1$, $X_0 \le n$). Because $(1+1)$-EA is elitist (rejects $f(y) < f(x)$), $X_{t+1} \le X_t$ always holds.
2. Suppose $X_t = k \ge 1$. Consider the mutually exclusive events where **exactly one** of the $k$ zero-bits flips to $1$ and none of the $n - k$ one-bits flip to $0$. Each such single-bit flip decreases $X_t$ by $1$ and occurs with probability $\frac{1}{n}\left(1 - \frac{1}{n}\right)^{n-1} \ge \frac{1}{e n}$ (using $(1 - 1/n)^{n-1} > e^{-1}$ for all $n \ge 1$).
3. Summing over all $k$ single-zero flips gives:
   $$\mathbb{E}[X_t - X_{t+1} \mid X_t = k] \ge k \cdot \frac{1}{e n} = \frac{1}{e n} X_t.$$
4. Applying Theorem 3.1 with $\delta = \frac{1}{e n}$ and $x_{\min} = 1$ yields:
   $$\mathbb{E}[T] \le e n (1 + \ln n) = O(n \ln n)! \quad \blacksquare$$
*(Coupon-collector / drift lower bounds match $\Omega(n \ln n)$ with leading constant $e$, giving exact $\mathbb{E}[T] = (1 \pm o(1)) e n \ln n$!)*

### B. Negative Drift & Exponential Lower Bound on $\text{Jump}_k$
On $\text{Jump}_k(x)$, once $(1+1)$-EA reaches the rim $|x|_1 = n - k$ (fitness $n$), *every* point in the valley $n - k < |x|_1 < n$ has strictly lower fitness ($< k < n$) and is rejected! To jump directly from $n - k$ ones to the global optimum $1^n$, mutation must flip **all $k$ remaining zeros simultaneously** and zero of the $n - k$ ones:
$$p_{\text{jump}} = \left(\frac{1}{n}\right)^k \left(1 - \frac{1}{n}\right)^{n-k} = \Theta(n^{-k}) \implies \mathbb{E}[T_{\text{Jump}_k}] = \Theta(n^k)!$$
In contrast, a $(\mu + 1)$-GA with uniform crossover recombines two distinct rim solutions at distance $2k$ (having their $k$ zeros in disjoint positions!) and reaches $1^n$ in $O(n \ln n + 2^{O(k)})$ steps—providing a rigorous **exponential separation proving the value of crossover** (Jansen & Wegener, 2002)!

### C. Hajek's Simulated Annealing Cooling Theorem (1988)
Under Metropolis acceptance $\Pr[\text{accept } y] = \min(1, e^{-(E(y) - E(x))/T_t})$ on a finite connected state space with maximum non-global trap depth $d^*$, a slow logarithmic schedule $T_t \ge \frac{c}{\ln(t+1)}$ guarantees $\sum_{t=1}^\infty e^{-d^*/T_t} = \sum_{t=1}^\infty (t+1)^{-d^*/c} = \infty$ iff **$c \ge d^*$**—which by Borel–Cantelli is necessary and sufficient for escaping every local minimum infinitely often and converging to the global optimum in probability!

---

## 4. Worked Numerical Trace

1. **Exact $(1+1)$-EA Drift Calculation on $\text{OneMax}$ ($n = 100$)**:
   - At $X_t = 50$ zeros: single-zero flip prob $= 50 \cdot \frac{1}{100}(0.99)^{99} \approx 0.5 \times 0.3697 = 0.1849$ (expected gain $\ge 0.185$ bits/step!).
   - At $X_t = 1$ zero (last bit!): single-zero flip prob $= 1 \cdot \frac{1}{100}(0.99)^{99} \approx 0.003697$, taking $\approx 270$ steps just for the final bit!
   - Total expected steps bound: $e \cdot 100 (1 + \ln 100) \approx 271.8 \times 5.605 = \mathbf{1{,}524}$ steps (compared to $2^{100}$ exhaustive search!).
2. **Hajek Cooling Rate Check**:
   For a landscape whose deepest non-global trap has barrier height $d^* = 12$:
   - Exponential schedule $T_t = 100 \cdot (0.99)^t$: after $t = 2000$ steps, $T_{2000} \approx 1.8 \times 10^{-7}$, freezing prematurely in local minima!
   - Hajek schedule $T_t = \frac{12}{\ln(t + 2)}$: at $t = 2000$, $T_{2000} \approx \frac{12}{7.60} \approx 1.58$, allowing escape probability $e^{-12/1.58} \approx 5 \times 10^{-4}$ so $\sum e^{-d^*/T_t} = \infty$.

---

## 5. Complexity Comparison Table

| Benchmark / Heuristic | $(1+1)$-EA Runtime | Advanced / Population Runtime | Bottleneck / Mechanism |
| :--- | :--- | :--- | :--- |
| **$\text{OneMax}(x)$** | $(1 \pm o(1)) e n \ln n$ | $O(n \ln \ln n)$ ($(1+(\lambda,\lambda))$-GA) | Multiplicative drift ($\delta = 1/(en)$) |
| **$\text{LeadingOnes}(x)$** | $\frac{e-1}{2} n^2 \approx 0.859 n^2$ | $\Omega(n^2)$ unary unbiased | Sequential prefix bit locking |
| **$\text{Jump}_k(x)$** | $\Theta(n^k)$ | $O(n \ln n + 2^{O(k)})$ (GA + crossover) | Valley crossing; crossover separation |
| **Simulated Annealing** | $T_t \ge d^* / \ln(t+1)$ | Polynomial iff $d^* = O(\log n)$ | Hajek barrier height $d^*$ |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Exponential Cooling Freezing in Simulated Annealing**: Using geometric cooling $T_{t+1} = 0.95 T_t$ violates Hajek's $d^* / \ln t$ criterion, guaranteeing non-zero trapping probability in suboptimal basins whenever $d^* > 0$.
2. **Missing Elitism Trap in Drift**: If an algorithm accepts strictly worse offspring ($X_{t+1} > X_t$) without a bounded positive net drift $\mathbb{E}[X_t - X_{t+1} \mid X_t] > 0$, negative drift theorems lock the chain away from $0$ for $2^{\Omega(n)}$ steps!
3. **Python Implementation Walkthrough ([`evolutionary_algorithms.py`](../evolutionary_algorithms.py))**:
   - `SimulatedAnnealingTSP`: Implements Metropolis transition acceptance, 2-opt neighborhood moves, and cooling schedule sweeps.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`randomized-algorithms`](../../../../01-core-tda/randomized-algorithms/README.md) | [`mcmc-sampling-and-mixing-times`](../../11-statistical-physics-and-random-structures/02-mcmc-sampling-and-mixing-times/README.md).
- **Verified References**: Doerr, Johannsen & Winzen (2012, *Algorithmica* — Multiplicative Drift); Hajek (1988, *Math. Oper. Res.*); Wegener (2001, *Complexity Theory / RSH*).
- **Mastery Check**:
  - [ ] Apply the Multiplicative Drift Theorem to prove the $O(n \ln n)$ expected runtime of $(1+1)$-EA on $\text{OneMax}$.
  - [ ] Explain why $\text{Jump}_k$ requires $\Theta(n^k)$ time for mutation-only $(1+1)$-EA yet only $O(n \ln n + 2^{O(k)})$ with uniform crossover.
  - [ ] State Hajek's Theorem and prove via $\sum_t e^{-d^*/T_t}$ why logarithmic cooling $c / \ln t$ is sharp at $c = d^*$.
  - [ ] Contrast Multiplicative Drift (upper bounds) with Simplified Negative Drift (exponential lower bounds).
