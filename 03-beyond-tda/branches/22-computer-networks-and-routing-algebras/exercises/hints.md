# Computer Networks, Algebraic Routing & Congestion Control — Pedagogical Hints (`hints.md`)

> **Branch**: [`03-beyond-tda/branches/22-computer-networks-and-routing-algebras`](../README.md)  
> **Problem Set**: [`problems.md`](./problems.md) | **Solutions**: [`solutions.md`](./solutions.md)

---

## Hint 1: Sobrinho Routing Algebra Axioms & Shortest-Widest Counterexample <a id="hint-1"></a>
- **Tier 1 (Conceptual)**: Extending a path upstream along link $e = (u, v)$ takes the `min` of $e$'s bandwidth and the downstream path's bottleneck, while adding $1$ to the hop count. When $e$'s bandwidth ($5\text{ Gbps}$) is smaller than both $10\text{ Gbps}$ and $8\text{ Gbps}$, the bottleneck tie-breaker disappears!
- **Tier 2 (Structural)**: Under Shortest-Widest, $v$ compares $(10, 2)$ vs. $(8, 1)$ by bandwidth first, preferring $(10, 2)$. Extending both by $(5, 1)$ yields $(5, 3)$ vs. $(5, 2)$, which now reverses order because bandwidths are tied at $5$ and hops $2 < 3$.
- **Tier 3 (Analytical)**: Under Widest-Shortest, hops are compared *first*, so $v$ compares $(2, 10)$ vs. $(1, 8)$ and prefers $(1, 8)$. After extending by $(1, 5)$, $(2, 5)$ vs. $(3, 5)$ preserves strict hop order $2 < 3$—weak left-isotonicity holds across all signatures (though strict left-isotonicity can fail when tied hop counts tie on bottleneck after capping at $5$).
- **Links**: [Problem 1](./problems.md#problem-1) | [Solution 1](./solutions.md#solution-1)

---

## Hint 2: Generalized Dijkstra Exactness Under Left-Isotonicity & Monotonicity <a id="hint-2"></a>
- **Tier 1 (Conceptual)**: Look at the first step in a putative strictly better path $P$ where the path leaves the unsettled set or enters the settled set.
- **Tier 2 (Structural)**: Suppose $P = (v = v_0 \to \dots \to v_k = 0)$ has $\sigma(P) \prec \text{dist}[v]$ at the moment $v$ is popped. Let $v_i$ be the *last* unsettled node along $P$, so $v_{i+1}$ is already settled with optimal signature $\text{dist}[v_{i+1}]$.
- **Tier 3 (Analytical)**: Apply left-isotonicity along edge $(v_i, v_{i+1})$ and relaxation ($\text{dist}[v_i] \preceq \lambda_i \otimes \text{dist}[v_{i+1}]$), priority-queue minimality ($\text{dist}[v] \preceq \text{dist}[v_i]$), and $i$-fold monotonicity ($\text{dist}[v_i] \preceq \sigma(P_{v_i \leadsto 0}) \preceq \sigma(P)$). To break Dijkstra when monotonicity fails, let $u \to 0$ have weight $2$, $v \to 0$ have weight $5$, and add a non-monotone negative-style extension $(u, v)$ with label $-4$ giving $5 + (-4) = 1 < 2$.
- **Links**: [Problem 2](./problems.md#problem-2) | [Solution 2](./solutions.md#solution-2)

---

## Hint 3: Strict Monotonicity vs. Left-Isotonicity in Path-Vector Convergence (Sobrinho 2003) <a id="hint-3"></a>
- **Tier 1 (Conceptual)**: Convergence only asks whether path updates eventually *stop changing*, whereas optimality asks whether the final fixed point equals the *globally best* path in the graph.
- **Tier 2 (Structural)**: Since every strict extension satisfies $\alpha \prec \lambda \otimes \alpha$, any non-simple walk that repeats a vertex has strictly worse signature than cutting out the cycle. Hence optimal-among-advertised paths remain simple of length $\le |V|-1$, bounding every path-vector propagation chain!
- **Tier 3 (Analytical)**: To make Shortest-Widest converge to a suboptimal path, construct the 4-node extension of Problem 1: $u \xrightarrow{(5,1)} v \to 0$ with two paths from $v$ to $0$: direct $v \xrightarrow{(8,1)} 0$ and 2-hop $v \xrightarrow{(10,1)} w \xrightarrow{(10,1)} 0$. Because $v$ locks onto $(10, 2)$, $u$ receives $(5, 3)$ and misses $(5, 2)$ through $(8, 1)$!
- **Links**: [Problem 3](./problems.md#problem-3) | [Solution 3](./solutions.md#solution-3)

---

## Hint 4: Gao–Rexford Valley-Free Commercial Routing & DAG Potential Proof <a id="hint-4"></a>
- **Tier 1 (Conceptual)**: In `gao_rexford_algebra()`, any edge with `r_new > 0` (`'R'` or `'P'`) requires `r_prev == 0` (`'C'` or origin `(0, 0)`). Observe the direction carefully: route signatures extend *upstream* from destination $0$ toward source $u$.
- **Tier 2 (Structural)**: Under `extend(rel, sig)`, `u` learns a route from neighbor `v`: if `v`'s route has `r_prev > 0` (Peer or Provider), `u` cannot accept it over a Peer or Provider link (`r_new > 0`), whereas a Customer link (`r_new == 0`) can advertise upward along provider–customer edges.
- **Tier 3 (Analytical)**: Under `gao_rexford_algebra()`, `'C'` links (`r_new == 0`) can extend any `r_prev` (including `'R'`/`'P'`), whereas `'R'`/`'P'` links require `r_prev == 0`. Thus a Dispute Wheel's $R_i Q_{i+1} <_{u_i} Q_i$ cycle would force either an infinite descending cycle of `'C'` relations (contradicting DAG acyclicity) or a `'P'`/`'R'` rank inversion that valley-free export blocks.
- **Links**: [Problem 4](./problems.md#problem-4) | [Solution 4](./solutions.md#solution-4)

---

## Hint 5: BGP Stable Paths Problem — Bad Gadget, Disagree Gadget & Dispute-Wheel Nuance <a id="hint-5"></a>
- **Tier 1 (Conceptual)**: Every stable path assignment $\pi$ is a fixed point $\pi(u) = \text{best\_choice}(u, \pi)$ for all $u \in \{1, 2, 3\}$.
- **Tier 2 (Structural)**: In Bad Gadget, suppose node $1$ takes its preferred path $(1, 2, 0)$. For $(1, 2, 0)$ to be offered, $2$ must take $(2, 0)$—which only happens if $2$'s preferred $(2, 3, 0)$ is unavailable, i.e., $3$ does NOT take $(3, 0)$, so $3$ takes $(3, 1, 0)$—which requires $1$ to take $(1, 0)$, contradicting $\pi(1) = (1, 2, 0)$!
- **Tier 3 (Analytical)**: To build an instance *with* a Dispute Wheel that still has a **unique** stable path assignment, attach nodes $1, 2$ in a Disagree conflict (`(1, 2, 0) < (1, 0)` and `(2, 1, 0) < (2, 0)`) to an outside node $3$ whose route $(3, 0)$ is even *more* preferred by node $1$: ranking `(1, 3, 0) < (1, 2, 0) < (1, 0)` while forbidding `(2, 1, 3, 0)` at node $2$. The 2-pivot Dispute Wheel $(1, 2)$ remains present inside $\mathcal{P}$, yet $3 \to (3, 0)$ forces $1 \to (1, 3, 0)$ and $2 \to (2, 0)$ uniquely!
- **Links**: [Problem 5](./problems.md#problem-5) | [Solution 5](./solutions.md#solution-5)

---

## Hint 6: Kelly NUM KKT System & Weighted Proportional Fairness vs. Max-Min Fairness <a id="hint-6"></a>
- **Tier 1 (Conceptual)**: By symmetry across the $L$ identical links, set $\mu_1^* = \dots = \mu_L^* = \mu > 0$ so all single-hop flows share the same shadow price.
- **Tier 2 (Structural)**: Stationarity gives $x_0^* = \frac{1}{L \mu}$ and $x_r^* = \frac{1}{\mu}$ ($r = 1, \dots, L$). Since every link is tight at optimum, plug $x_0^* + x_r^* = C$ into the complementary slackness equality.
- **Tier 3 (Analytical)**: $\frac{1}{L \mu} + \frac{1}{\mu} = \frac{L+1}{L \mu} = C \implies \mu^* = \frac{L+1}{L C}$, giving $x_0^* = \frac{C}{L+1}$ and $x_r^* = \frac{L C}{L+1}$. For part 2, remember that a differentiable concave function $U$ is maximized at $x^*$ over convex feasible set $\mathcal{X}$ iff $\nabla U(x^*)^T(x - x^*) \le 0$ for all $x \in \mathcal{X}$.
- **Links**: [Problem 6](./problems.md#problem-6) | [Solution 6](./solutions.md#solution-6)

---

## Hint 7: Kelly–Maulloo–Tan Bregman-Quadratic Lyapunov Global Stability Proof <a id="hint-7"></a>
- **Tier 1 (Conceptual)**: Notice $\frac{1}{\kappa_r}$ cancels $\kappa_r$ when multiplying $\nabla_{x_r} V$ by $\dot{x}_r$, and $\frac{1}{\eta_l}$ cancels $\eta_l$ when differentiating $\frac{1}{2\eta_l}(\mu_l - \mu_l^*)^2$.
- **Tier 2 (Structural)**: Look closely at the projected dual term: if $\mu_l = 0$ and $y_l - c_l < 0$, the projection clamps $[y_l - c_l]_{\mu_l}^+ = 0$, whereas unprojected $(y_l - c_l) < 0$. Multiplying by $(\mu_l - \mu_l^*) = -\mu_l^* \le 0$ makes $(-\mu_l^*)(y_l - c_l) \ge 0$, so dropping the projection only moves the RHS **up**!
- **Tier 3 (Analytical)**: Rewrite $w_r - x_r p_r = (x_r^* p_r^* - x_r p_r^*) - x_r(p_r - p_r^*)$. Multiplying by $(1 - x_r^*/x_r) = (x_r - x_r^*)/x_r$ decomposes into $- \frac{p_r^*}{x_r}(x_r - x_r^*)^2 - (x_r - x_r^*)(p_r - p_r^*)$. Substitute $p_r^* = w_r / x_r^*$ and watch $-\sum_r (x_r - x_r^*)(p_r - p_r^*)$ cancel $+\sum_l (\mu_l - \mu_l^*)(y_l - y_l^*)$!
- **Links**: [Problem 7](./problems.md#problem-7) | [Solution 7](./solutions.md#solution-7)

---

## Hint 8: Kleinrock's Operating Point, AIMD Bufferbloat vs. BBR Model-Based Pacing <a id="hint-8"></a>
- **Tier 1 (Conceptual)**: When $W \le \mathrm{BDP}$, every packet sent in one RTT drains immediately before the next RTT arrives ($q = 0$, $\text{RTT} = T_0$). Once $W > \mathrm{BDP}$, the link is already $100\%$ saturated at rate $C$ and extra packets simply wait in the FIFO queue!
- **Tier 2 (Structural)**: Thus $\mathcal{P}(W) = \frac{W}{T_0^2}$ increases strictly on $(0, \mathrm{BDP}]$ and $\mathcal{P}(W) = \frac{C}{T_0 + (W - \mathrm{BDP})/C}$ decreases strictly on $[\mathrm{BDP}, \infty)$.
- **Tier 3 (Analytical)**: For periodic AIMD with overflow at $W_{\max} = \mathrm{BDP} + B_{\text{buf}}$ and multiplicative decrease to $W_{\max}/2$, if $W_{\max}/2 \ge \mathrm{BDP}$ (deep buffer $B_{\text{buf}} \ge \mathrm{BDP}$), the window oscillates linearly across $[\frac{1}{2}(\mathrm{BDP}+B_{\text{buf}}),\; \mathrm{BDP}+B_{\text{buf}}]$, yielding average inflight $\frac{3}{4}(\mathrm{BDP}+B_{\text{buf}})$ and average standing queue $\bar{q} = \frac{3}{4} B_{\text{buf}} - \frac{1}{4}\mathrm{BDP}$!
- **Links**: [Problem 8](./problems.md#problem-8) | [Solution 8](./solutions.md#solution-8)

---

## Hint 9: Discrete Euler Step-Size Stability Bounds & Heterogeneous Bottleneck Sharing <a id="hint-9"></a>
- **Tier 1 (Conceptual)**: Linearize $F(x, \mu) = \big(\kappa(w - x p),\; \eta(y - c)\big)$ around an interior KKT equilibrium where $y = c$ and $w_r = x_r^* p_r^*$.
- **Tier 2 (Structural)**: For a single link with shadow price $\mu^* > 0$, the linearized ODE is a $2$-eigenvalue / block $2 \times 2$ feedback loop linking total flow rate $y = \sum_r x_r$ and price $\mu$: $\delta \dot{x}_r = -\kappa_r (\mu^* \delta x_r + x_r^* \delta \mu)$ and $\delta \dot{\mu} = \eta \sum_r \delta x_r$.
- **Tier 3 (Analytical)**: With symmetric flows ($x_r^* = c / F$, $\mu^* = F w / c$), the trace/determinant or forward-Euler eigenvalues $\lambda = 1 + \Delta t \cdot \nu$ exit the unit disk $|\lambda| \le 1$ once $\Delta t \cdot \max_k |\nu_k|$ crosses the classic stability boundary (for $\eta \approx \kappa$ and small $\mu^*$, oscillation grows like $\eta \sum_r (x_r^*)^2 \kappa / \dots$, scaling quadratically with link capacity $c$ and step size $\Delta t$)!
- **Links**: [Problem 9](./problems.md#problem-9) | [Solution 9](./solutions.md#solution-9)

---

## Hint 10: $k$-ary Clos Fat-Tree Combinatorics & Adversarial ECMP $\Omega(k)$ Collision Gap <a id="hint-10"></a>
- **Tier 1 (Conceptual)**: Every switch has exactly $k$ ports: edge switches split $k/2$ downlinks to servers and $k/2$ uplinks to aggregation switches in the same pod; aggregation switches split $k/2$ downlinks to edge switches and $k/2$ uplinks to dedicated core switches.
- **Tier 2 (Structural)**: Each of the $k$ pods has $(k/2)^2$ inter-pod uplinks from aggregation to core ($k/2$ agg switches $\times$ $k/2$ uplinks each) matching the $k/2 \times k/2 = k^2/4$ servers in that pod ($1:1$ oversubscription). Total switches: $k(\frac{k}{2} + \frac{k}{2}) + \frac{k^2}{4} = \frac{5k^2}{4}$.
- **Tier 3 (Analytical)**: Between server $s$ (in pod $p_1$) and $d$ (in pod $p_2 \neq p_1$), $s$'s edge switch can pick any of the $k/2$ aggregation switches $i \in \{0, \dots, k/2-1\}$ in pod $p_1$, and from aggregation switch $i$ can pick any of its $k/2$ core neighbors $\text{core}_{i, j}$; from $\text{core}_{i, j}$, the path down to pod $p_2$'s aggregation switch $i$ and $d$'s edge switch is uniquely determined—giving $(k/2)^2$ equal-cost $6$-hop paths!
- **Links**: [Problem 10](./problems.md#problem-10) | [Solution 10](./solutions.md#solution-10)

---

## Hint 11: Valiant Load Balancing $2$-Competitiveness & Locality Bandwidth Tax Analysis <a id="hint-11"></a>
- **Tier 1 (Conceptual)**: Separate Valiant routing into Phase 1 ($s \to m$) and Phase 2 ($m \to d$), and sum each intermediate server $m$'s contribution using only the hose constraints!
- **Tier 2 (Structural)**: Under uniform relay selection ($1/N$ per intermediate $m$), total Phase-1 flow from $s$ to $m$ is $\sum_d D_{sd}/N \le 1/N = U_{sm}$, and total Phase-2 flow from $m$ to $d$ is $\sum_s D_{sd}/N \le 1/N = U_{md}$.
- **Tier 3 (Analytical)**: Since routing $U$ equally over shortest paths induces directed link load $\le 1$ on every arc $(u \to v)$, linearity of flow routing bounds total load by $\text{load}_e(f^{(1)}) + \text{load}_e(f^{(2)}) \le \text{load}_e(U) + \text{load}_e(U) \le 1 + 1 = 2$. Meanwhile, for purely intra-rack flows ($2$ server-edge hops), direct routing uses $0$ core hops whereas uniform random $m$ lies in a distinct pod with probability $1 - 1/k$, hitting $6$ switches ($3\times$ total hop-bandwidth tax!).
- **Links**: [Problem 11](./problems.md#problem-11) | [Solution 11](./solutions.md#solution-11)

---

## Hint 12: Highway-vs-Bypass $\Omega(n)$ Shortest-Path Gap & Räcke $O(\log n)$ Dual Proof <a id="hint-12"></a>
- **Tier 1 (Conceptual)**: Look at path hop lengths: routing $(s_i, t_i)$ via highway $(a, b)$ uses $s_i - a - b - t_i$ ($3$ hops), whereas the private bypass $s_i - x_i - y_i - z_i - t_i$ uses $4$ hops!
- **Tier 2 (Structural)**: For the duality reduction, take any demand $D$ with $\operatorname{OPT}(D) = 1$, fix an optimal multicommodity flow $f^*$, and write each pair's oblivious flow $\mathcal{R}_{uv}$ along every path $P$ used by $f^*$ via triangle-like subpath concatenation or linearity over edge flows $f^*(e') \le c_{e'}$.
- **Tier 3 (Analytical)**: Carefully apply path-triangle inequality for metric-projected tree routings: for any $u \leadsto v$ path $P_{uv}$ in an optimal flow $f^*$, $d_T(u, v) \le \sum_{(x,y) \in P_{uv}} d_T(x, y)$, so sampling $T$ via FRT on $\ell_e = p_e / c_e$ directly bounds expected dual-weighted congestion by $O(\log n)\sum_{e'} c_{e'} \ell_{e'} = O(\log n)$, matching the single-edge bottleneck demand dual matrix.
- **Links**: [Problem 12](./problems.md#problem-12) | [Solution 12](./solutions.md#solution-12)

---

## Hint 13: 3-SAT $\le_p$ BGP Stable Paths NP-Completeness Reduction & Algebraic Verification <a id="hint-13"></a>
- **Tier 1 (Conceptual)**: You need two gadgets attached to destination $0$: a binary-choice gadget for each variable $x_i$ with exactly $2$ stable states (`True` vs. `False`), and an unstable 3-node cycle (`Bad Gadget`) for each clause $C_j$.
- **Tier 2 (Structural)**: For each variable $x_i$, build a `Disagree Gadget` with nodes $t_i$ (representing $x_i = \text{True}$) and $f_i$ (representing $\neg x_i$): $t_i$ prefers $(t_i, f_i, 0)$ over $(t_i, 0)$, and $f_i$ prefers $(f_i, t_i, 0)$ over $(f_i, 0)$. In any stable state, *exactly one* of $\{t_i, f_i\}$ uses its direct path to $0$! (Say $t_i$ takes $(t_i, 0)$ when $x_i = \text{True}$, or $f_i$ takes $(f_i, 0)$ when $x_i = \text{False}$).
- **Tier 3 (Analytical)**: For clause $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$, connect pivot node $c_{j,r}$ ($r \in \{0, 1, 2\}$) of a 3-node Bad Gadget to the literal node $u(\ell_{j,r}) \in \{t_i, f_i\}$, and give $c_{j,r}$ its **highest** preference to the 2-hop path $(c_{j,r}, u(\ell_{j,r}), 0)$ (available **only** when $u(\ell_{j,r})$ selects its direct path $(u(\ell_{j,r}), 0)$!). If even one literal in $C_j$ is `True`, that $c_{j,r}$ locks onto $(c_{j,r}, u(\ell_{j,r}), 0)$, breaking the 3-node Dispute Wheel so the other two nodes stabilize cleanly!
- **Links**: [Problem 13](./problems.md#problem-13) | [Solution 13](./solutions.md#solution-13)

---

## Hint 14: Explicit MWU Convergence Rate for Räcke Oblivious Routing & $\tilde{O}(m)$ Sherman Route <a id="hint-14"></a>
- **Tier 1 (Conceptual)**: Normalize edge relative load $m_e^{(t)} = \frac{\text{load}_e(T^{(t)})}{c_e} \in [0, L_{\max}]$ and define exponential weights $w_e^{(t+1)} = w_e^{(t)} \exp\big(\frac{\eta}{L_{\max}} \frac{\text{load}_e(T^{(t)})}{c_e}\big)$.
- **Tier 2 (Structural)**: Use the inequality $\exp(\alpha x) \le 1 + (e^\alpha - 1) x$ for $x \in [0, 1]$ and $\alpha = \eta \in (0, 1]$, which gives $\Phi^{(t+1)} \le \Phi^{(t)} \big(1 + \frac{e^\eta - 1}{L_{\max}} \sum_e p_e^{(t)} \frac{\text{load}_e(T^{(t)})}{c_e}\big)$.
- **Tier 3 (Analytical)**: Since every $T^{(t)}$ satisfies the dual inequality $\sum_e p_e^{(t)} \frac{\text{load}_e(T^{(t)})}{c_e} \le \beta$ ($\beta = O(\log n)$ for FRT), unrolling from $\Phi^{(1)} = m$ over $T$ rounds gives $\max_e \exp(\frac{\eta}{L_{\max}} \sum_{t=1}^T \frac{\text{load}_e(T^{(t)})}{c_e}) \le \Phi^{(T+1)} \le m \exp(\frac{e^\eta - 1}{L_{\max}} \beta T)$. Taking $\ln$ and dividing by $\frac{\eta T}{L_{\max}}$ yields $\max_e \frac{\text{load}_e(\bar{\mathcal{R}})}{c_e} \le \frac{e^\eta - 1}{\eta} \beta + \frac{L_{\max} \ln m}{\eta T} \le (1 + \varepsilon)\beta + \frac{L_{\max}\ln m}{\varepsilon T}$ for $\eta \le \varepsilon \le 1$ (using $e^\eta - 1 \le \eta + \eta^2$)!
- **Links**: [Problem 14](./problems.md#problem-14) | [Solution 14](./solutions.md#solution-14)

---

## Hint 15: Multi-Bottleneck Heterogeneous Coexistence of BBR vs. AIMD/CUBIC & Stability Bifurcation <a id="hint-15"></a>
- **Tier 1 (Conceptual)**: In Kelly NUM, every flow adjusts rate monotonically as a decreasing function of link price $p_r = \sum_{l \in r} \mu_l$. Does BBRv1 slow down when queueing delay $\mu_{\text{delay}} > 0$ rises?
- **Tier 2 (Structural)**: No—up to $2\times \mathrm{BDP}$, BBRv1 caps inflight at $2 \cdot \widehat{\mathrm{BtlBw}} \cdot \widehat{\mathrm{RTprop}}$ (`cwnd_gain = 2.0`), independent of packet loss! When buffer $B_{\text{buf}} < \mathrm{BDP}$, BBR's $2\cdot\mathrm{BDP}$ target inflight fills the pipe and starves AIMD via drops; when $B_{\text{buf}} \gg \mathrm{BDP}$, AIMD pushes the queue to $B_{\text{buf}}$, hitting BBR's inflight cap so AIMD's window $(B_{\text{buf}} + \mathrm{BDP})$ dominates BBR's fixed $2\cdot\mathrm{BDP}$ ceiling!
- **Tier 3 (Analytical)**: Furthermore, as shown empirically and analytically by Ware et al. (*IMC* 2019), BBRv1 converges to being purely *inflight-limited* (`2 * BDP`) rather than rate-limited against CUBIC/Reno, creating non-concave best-response dynamics across multiple bottlenecks where homogeneous Lyapunov certificates break down. Keep genuine open boundaries explicit!
- **Links**: [Problem 15](./problems.md#problem-15) | [Solution 15](./solutions.md#solution-15)
