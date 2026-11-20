# Sub-Branch 22.2 — Kelly Network Utility Maximization (NUM) & BBR Congestion Control

> **Parent Treatise**: [Branch 22 Monograph](../README.md)  
> **Companion Module**: [`networks_and_routing.py`](../networks_and_routing.py) (`KellyNUMSimulator`, `NUMResult`, `simulate_aimd`, `simulate_bbr`, `CongestionTrace`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) (Exercises 6–9, 15) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Every time you stream a video or download a model checkpoint, your computer's transport layer (TCP or QUIC) must decide **how fast to send packets** across a multi-hop Internet path shared with millions of unknown flows. If everyone sends too fast, switch queues overflow and packet drops trigger catastrophic congestion collapse; if everyone sends too slowly, expensive fiber capacity sits idle.

Two foundational paradigms govern decentralized transport rate control:

1. **Kelly's Primal-Dual Network Utility Maximization (1998)**: Frank Kelly showed that we can view the entire Internet as a distributed convex optimizer solving $\max_{x \ge 0} \sum_r w_r \ln x_r$ subject to link capacity constraints $R x \le c$. Each link $l$ acts as a **dual agent** updating a congestion shadow price $\mu_l$ proportional to overload, while each sender $r$ acts as a **primal agent** adjusting its rate $x_r$ until its marginal utility $w_r / x_r$ equals the sum of shadow prices $\sum_{l \in r} \mu_l$ along its path. This decentralized loop is globally asymptotically stable via an exact **Bregman-quadratic Lyapunov function** and converges to **weighted proportional fairness**!
2. **From Loss-Based AIMD Bufferbloat to BBR Model-Based Pacing (Cardwell et al. 2016)**: Classical TCP (Reno/CUBIC) uses *packet loss* as its shadow price signal—meaning it deliberately ramps up its window (`cwnd`) until the bottleneck switch buffer is $100\%$ full! In modern networks with deep memory buffers, this creates **bufferbloat**: hundreds of milliseconds of standing queue delay. **BBR (Bottleneck Bandwidth and Round-trip propagation time)** replaces loss-driven queue filling with explicit physical estimation of the pipe's two orthogonal parameters—maximum delivery rate $\mathrm{BtlBw}$ and minimum propagation RTT $\mathrm{RTprop}$—pacing packets at **Kleinrock's optimal operating point** ($\text{inflight} = \mathrm{BtlBw} \times \mathrm{RTprop}$) where throughput is maximized and standing queue delay is zero!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathcal{F} = \{1, \dots, F\},\; E = \{1, \dots, L\}$ | Set of end-to-end transport flows and set of directed bottleneck links. |
| $R \in \{0, 1\}^{L \times F}$ | Routing incidence matrix: $R_{lr} = 1$ iff flow $r$ traverses link $l$. |
| $x \in \mathbb{R}_{>0}^F,\; c \in \mathbb{R}_{>0}^L$ | Vector of flow sending rates $x_r$ and vector of physical link capacities $c_l$. |
| $U_r(x_r) = w_r \ln x_r$ | Weighted logarithmic utility function inducing weighted proportional fairness (generalized by $\alpha$-fairness $U_\alpha(x) = w_r \frac{x^{1-\alpha}}{1-\alpha}$). |
| $\mu \in \mathbb{R}_{\ge 0}^L,\; p_r = \sum_{l=1}^L R_{lr} \mu_l$ | Dual link shadow prices $\mu_l$ and aggregate path congestion price $p_r = (R^T \mu)_r$. |
| $V(x, \mu)$ | Kelly Bregman-quadratic Lyapunov potential certifying global primal-dual convergence. |
| $\mathrm{BtlBw},\; \mathrm{RTprop},\; \mathrm{BDP}$ | Bottleneck link capacity, minimum two-way propagation delay, and Bandwidth-Delay Product $\mathrm{BtlBw} \times \mathrm{RTprop}$. |
| $\operatorname{Power} = \frac{\text{Throughput}}{\text{RTT}}$ | Kleinrock's power metric, maximized when $\text{inflight} = \mathrm{BDP}$ ($q = 0$, $\text{Throughput} = \mathrm{BtlBw}$, $\text{RTT} = \mathrm{RTprop}$). |

- **Primal Kelly NUM Problem**:
  $$\max_{x > 0} \sum_{r=1}^F w_r \ln x_r \quad \text{subject to} \quad \sum_{r=1}^F R_{lr} x_r \le c_l \quad (\forall l \in E).$$

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. KKT Optimality & Proportional Fairness Equivalence (Kelly 1998)
**Statement**: *A feasible rate vector $x^* > 0$ ($R x^* \le c$) solves the Kelly NUM problem if and only if there exist non-negative link shadow prices $\mu^* \in \mathbb{R}_{\ge 0}^L$ satisfying:*
1. **Primal-Dual Stationarity**: $x_r^* = \frac{w_r}{\sum_{l=1}^L R_{lr} \mu_l^*}$ for every flow $r \in \mathcal{F}$.
2. **Complementary Slackness**: $\mu_l^* \left(c_l - \sum_{r=1}^F R_{lr} x_r^*\right) = 0$ for every link $l \in E$.
*Equivalently, $x^*$ is **weighted proportionally fair**: $\sum_{r=1}^F w_r \frac{x_r - x_r^*}{x_r^*} \le 0$ for every feasible $x$.*

**Proof Mechanism**: Because $U(x) = \sum_r w_r \ln x_r$ is strictly concave and differentiable on $\mathbb{R}_{>0}^F$ and the linear constraints $Rx \le c$ satisfy Slater's condition ($c > 0$), the KKT conditions are both necessary and sufficient for global optimality, and first-order concavity over the convex polytope $\{x > 0 : Rx \le c\}$ is precisely $\nabla U(x^*)^T(x - x^*) = \sum_r \frac{w_r}{x_r^*}(x_r - x_r^*) \le 0$.Notice the economic consequence: a flow traversing $k$ congested links with equal shadow price $\mu^*$ pays path price $k \mu^*$ and receives $1/k$ the rate of a 1-hop flow of the same weight $w_r$ (contrast this with Max-Min Fairness, which gives multi-hop and single-hop flows equal rates at the expense of total network throughput). $\blacksquare$

### B. Global Lyapunov Stability of Decentralized Primal-Dual Dynamics
**Statement**: *Under the decentralized primal-dual differential equations $\dot{x}_r = \kappa_r(w_r - x_r p_r)$ and $\dot{\mu}_l = \eta_l [y_l - c_l]_{\mu_l}^+$ ($y_l = (Rx)_l, p_r = (R^T\mu)_r$), the Lyapunov function*
$$V(x, \mu) = \sum_{r=1}^F \frac{1}{\kappa_r}\left(x_r - x_r^* - x_r^* \ln\frac{x_r}{x_r^*}\right) + \sum_{l=1}^L \frac{1}{2\eta_l}(\mu_l - \mu_l^*)^2$$
*satisfies $\dot{V}(x, \mu) \le -\sum_{r=1}^F \frac{w_r}{x_r x_r^*}(x_r - x_r^*)^2 \le 0$, proving global convergence $x(t) \to x^*$ from any positive initial state.*

**Proof Mechanism**: The primal component of $V$ is the **Itakura–Saito / Burg Bregman divergence** scaled by $x_r^*$, whose gradient is $\frac{1}{\kappa_r}(1 - \frac{x_r^*}{x_r})$. Taking the inner product with $\dot{x}_r$ and $\dot{\mu}_l$, the cross-term $-\sum_r (x_r - x_r^*)(p_r - p_r^*)$ cancels $+\sum_l (\mu_l - \mu_l^*)(y_l - y_l^*)$ via the transpose identity $\langle x - x^*, R^T(\mu - \mu^*) \rangle = \langle R(x - x^*), \mu - \mu^* \rangle$, leaving only the strictly negative definite primal dissipation $-\sum_r \frac{w_r}{x_r x_r^*}(x_r - x_r^*)^2$ and non-positive complementary slackness $(\mu_l - \mu_l^*)(y_l^* - c_l) \le 0$. $\blacksquare$

### C. Kleinrock's Operating Point & BBR vs. AIMD Queue Dynamics (Kleinrock 1979; Cardwell et al. 2016)
Let a bottleneck link have bandwidth $C = \mathrm{BtlBw}$, base propagation delay $T_0 = \mathrm{RTprop}$, Bandwidth-Delay Product $\mathrm{BDP} = C \cdot T_0$, and buffer capacity $B_{\text{buf}}$. As a function of packets in flight $W = \text{cwnd}$:
$$\text{Throughput}(W) = \min\!\left(C,\, \frac{W}{T_0}\right), \qquad \text{RTT}(W) = T_0 + \frac{\max(0, W - \mathrm{BDP})}{C}.$$
- **Sub-BDP Region ($0 < W < \mathrm{BDP}$)**: The queue is empty ($\text{RTT}(W) = T_0$), and throughput grows linearly $\frac{W}{T_0} < C$ (pipe under-utilized).
- **Super-BDP Region ($\mathrm{BDP} < W \le \mathrm{BDP} + B_{\text{buf}}$)**: Throughput is pinned at $C$, while excess packets $q = W - \mathrm{BDP}$ sit in the switch FIFO queue, inflating $\text{RTT}(W) = T_0 + q/C$ linearly without increasing throughput!
- **Kleinrock's Optimum ($W^* = \mathrm{BDP}$)**: Uniquely maximizes Kleinrock's power $\frac{\text{Throughput}(W)}{\text{RTT}(W)} = \frac{C}{T_0}$ by achieving $100\%$ link utilization ($C$) at minimum possible latency ($T_0$). Because $\mathrm{BtlBw}$ and $\mathrm{RTprop}$ cannot be observed simultaneously (measuring $\mathrm{BtlBw}$ requires filling the pipe, which risks a queue that obscures $\mathrm{RTprop}$), BBR alternates `ProbeBW` gain cycles $[1.25, 0.75, 1, 1, 1, 1, 1, 1]$ with periodic `ProbeRTT` drains. $\blacksquare$

---

## 4. Worked Numerical Trace

1. **2-Link 3-Flow Linear Network (`KellyNUMSimulator`)**:
   - Links $l \in \{0, 1\}$ with $c = [10, 10]$; Flow $0$ uses both links, Flow $1$ uses Link $0$, Flow $2$ uses Link $1$; weights $w = [1, 1, 1]$.
   - Exact KKT solution: $\mu_0^* = \mu_1^* = 0.15$, $x_0^* = \frac{1}{0.30} = 3.3333$, $x_1^* = x_2^* = \frac{1}{0.15} = 6.6667$.
   - Compare with Max-Min Fairness ($x_{\text{MMF}} = [5, 5, 5]$): Kelly proportional fairness achieves total throughput $3.33 + 6.67 + 6.67 = 16.67\text{ Gbps}$ vs. $15.0\text{ Gbps}$ for Max-Min Fairness, and log-utility $\ln(3.33 \cdot 6.67^2) = 5.00$ vs. $\ln(5^3) = 4.83$.
2. **AIMD vs. BBR on $\mathrm{BtlBw} = 10\text{ pkt/s}, \mathrm{RTprop} = 2\text{ s}$ ($\mathrm{BDP} = 20\text{ pkts}, B_{\text{buf}} = 40\text{ pkts}$)**:
   - **AIMD**: Ramps `cwnd` up to $\mathrm{BDP} + B_{\text{buf}} = 60\text{ pkts}$ before dropping to $30\text{ pkts}$, maintaining an average standing queue of $\sim 20\text{ pkts}$ ($\text{mean RTT} \approx 4.0\text{ s}$, Kleinrock power $\approx 2.41$).
   - **BBR**: Locks $\widehat{\mathrm{BtlBw}} = 10.0, \widehat{\mathrm{RTprop}} = 2.0$, keeping mean queue $< 1.5\text{ pkts}$ ($\text{mean RTT} \approx 2.13\text{ s}$, Kleinrock power $\approx 4.64$, nearly doubling power and cutting latency in half!).

---

## 5. Complexity Comparison Table

| Transport / NUM Paradigm | Congestion Signal | Equilibrium Fairness | Standing Queue ($B_{\text{buf}}$ Buffer) | Convergence Rate |
| :--- | :--- | :--- | :--- | :--- |
| **Kelly Primal-Dual (ECN/Price)** | Explicit shadow price $\mu_l$ | Weighted Proportional ($\alpha=1$) | $O(1)$ near capacity | Exponential Lyapunov decay |
| **TCP Reno / AIMD** | Packet loss ($p_{\text{loss}} \propto 1/\text{cwnd}^2$) | RTT-biased ($\propto 1/\text{RTT}\sqrt{p}$) | $\Theta(B_{\text{buf}})$ (fills buffer!) | Sawtooth period $\Theta(\mathrm{BDP} + B_{\text{buf}})$ |
| **TCP Vegas / FAST** | Queueing delay ($\text{RTT} - \text{RTprop}$) | Proportional Fairness ($\alpha=1$) | Small ($\alpha_{\text{vegas}}$ pkts) | Crushed when competing with loss-based AIMD |
| **BBR (Cardwell et al. 2016)** | Windowed $\max \text{bw}$ & $\min \text{RTT}$ | Operating at $\mathrm{BtlBw} \times \mathrm{RTprop}$ | Near-zero ($O(1)$ probe pulse) | 8-phase `ProbeBW` cycle + $\log_2 \mathrm{BDP}$ `Startup` |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Bufferbloat Under Loss-Based AIMD**: Increasing switch buffer size $B_{\text{buf}}$ delays the loss signal, linearly inflating standing queueing delay without improving steady-state throughput.
2. **Vegas Starvation by AIMD vs. BBR Coexistence**: Delay-only protocols (TCP Vegas) back off as soon as AIMD starts filling the buffer, getting starved; conversely, BBRv1's $2 \times \mathrm{BDP}$ inflight cap in shallow buffers ($B_{\text{buf}} < \mathrm{BDP}$) could induce high loss or claim excess share until BBRv2/v3 integrated ECN/loss headroom bounds.
3. **Euler Step-Size Instability in Discretized NUM**: If the discrete time-step `dt * kappa` or `dt * eta` exceeds the stability threshold $2 / \lambda_{\max}(\text{Hessian})$, discrete updates oscillate around $(x^*, \mu^*)$; `KellyNUMSimulator` uses semi-implicit updates with bounded step size.
4. **Python Correspondence ([`networks_and_routing.py`](../networks_and_routing.py))**:
   - `KellyNUMSimulator`: `.simulate()`, `.bregman_quadratic_lyapunov()`, `.kkt_residual()`.
   - `simulate_aimd()` and `simulate_bbr()`: Return `CongestionTrace` with `mean_queue`, `mean_rtt`, and `kleinrock_power`.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Cross-Branch Links**: [`01-core-tda/linear-programming`](../../../../01-core-tda/linear-programming/README.md) | [`03-beyond-tda/branches/02-algorithmic-game-theory/03-price-of-anarchy-and-congestion`](../../02-algorithmic-game-theory/03-price-of-anarchy-and-congestion/README.md) | [`03-beyond-tda/branches/05-continuous-optimization-and-manifolds`](../../05-continuous-optimization-and-manifolds/README.md).
- **Verified Literature**: Kelly, Maulloo & Tan (1998, `kelly1998rate`, DOI `10.1057/palgrave.jors.2600523`); Cardwell et al. (2016, `cardwell2016bbr`, DOI `10.1145/3012426.3022184`).
- **Mastery Check**:
  - [ ] Solve the KKT system for an $L$-link linear network with one $L$-hop flow and $L$ single-hop flows in closed form.
  - [ ] Prove that the Bregman-quadratic Lyapunov derivative $\dot{V}(x, \mu)$ is $\le 0$ along Kelly's primal-dual flow.
  - [ ] Prove that $W^* = \mathrm{BtlBw} \times \mathrm{RTprop}$ uniquely maximizes Kleinrock's power $\text{Throughput}(W)/\text{RTT}(W)$.
  - [ ] Run `simulate_aimd` and `simulate_bbr` in `networks_and_routing.py` and compare `mean_queue` and `kleinrock_power`.
