# Sub-Branch 02.4 — Mechanism Design and Auctions

> **Parent Branch**: [Algorithmic Game Theory](../README.md)  
> **Companion Module**: [`game_theory_algorithms.py`](../game_theory_algorithms.py) (`VCGMechanism`, `MyersonOptimalAuction`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

If an auctioneer sells an item to the highest bidder and charges them their own bid (a **first-price auction**), every rational bidder lies downward—shading their bid to turn a profit—forcing an exhausting guessing game about what rivals will bid. William Vickrey (1961) discovered a simple fix: award the item to the highest bidder, but charge them only the **second-highest bid**! Under this rule, lying never helps: bidding your true private value is a **dominant strategy** regardless of what anyone else does.

**Mechanism Design** generalizes this insight in two directions:
1. **VCG (Vickrey–Clarke–Groves)**: Extends truth-telling to arbitrary combinatorial allocations (spectrum auctions, ad slots) by charging each winner the exact *externality* (welfare loss) their participation imposes on others.
2. **Myerson's Revenue-Optimal Auction (1981)**: When the goal is maximizing *seller revenue* rather than social welfare, pricing must shift from raw valuations $v_i$ to **virtual valuations** $\varphi_i(v_i)$, yielding clean reserve prices—and explaining Bulow–Klemperer's famous result that adding one extra bidder beats sophisticated monopoly pricing!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $v_i : \Omega \to \mathbb{R}_{\ge 0}$ | Private valuation function of agent $i$ over outcome set $\Omega$; $b_i$ is reported bid. |
| $(x(b), p(b))$ | Direct-revelation mechanism: allocation rule $x : \mathbb{R}^n \to \Omega$ and payment rule $p : \mathbb{R}^n \to \mathbb{R}^n$. |
| $u_i(v_i, b) = v_i(x(b)) - p_i(b)$ | Quasi-linear utility of bidder $i$. |
| $\text{DSIC}$ | Dominant-Strategy Incentive Compatible: $u_i(v_i, (v_i, b_{-i})) \ge u_i(v_i, (b_i', b_{-i})) \; \forall b_i', b_{-i}$. |
| $F_i, f_i$ | Independent prior CDF and PDF of single-parameter valuation $v_i$. |
| $\varphi_i(v_i) = v_i - \frac{1 - F_i(v_i)}{f_i(v_i)}$ | Myerson **virtual valuation** (regular if $\varphi_i$ is strictly increasing). |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Truthfulness (DSIC) of the VCG Mechanism
Choose $x^*(b) \in \arg\max_{\omega \in \Omega} \sum_{j=1}^n b_j(\omega)$ and charge Clarke pivot payment:
$$p_i(b) = \max_{\omega \in \Omega} \sum_{j \neq i} b_j(\omega) - \sum_{j \neq i} b_j(x^*(b)).$$

**Theorem 3.1 (Vickrey 1961; Clarke 1971; Groves 1973).** *The VCG mechanism is DSIC, Individually Rational ($u_i \ge 0$), and collects non-negative payments ($p_i \ge 0$) when $\Omega$ is downward-closed/monotone.*

*Proof (Step-by-Step).*
1. Fix agent $i$, true valuation $v_i$, and arbitrary opponent bids $b_{-i}$. Notice the first term $h_i(b_{-i}) \triangleq \max_{\omega \in \Omega} \sum_{j \neq i} b_j(\omega)$ is completely **independent** of agent $i$'s bid $b_i$!
2. For any bid $b_i'$, agent $i$'s utility is:
   $$u_i(v_i, (b_i', b_{-i})) = v_i(x^*(b_i', b_{-i})) - p_i(b_i', b_{-i}) = \Big(v_i(x^*(b_i', b_{-i})) + \sum_{j \neq i} b_j(x^*(b_i', b_{-i}))\Big) - h_i(b_{-i}).$$
3. Because $x^*(v_i, b_{-i})$ was explicitly chosen to maximize $v_i(\omega) + \sum_{j \neq i} b_j(\omega)$ over all $\omega \in \Omega$, reporting $b_i' = v_i$ achieves the exact global maximum of the bracketed sum (while $h_i(b_{-i})$ is fixed)!
4. Individual Rationality follows because $v_i(x^*) + \sum_{j \neq i} b_j(x^*) \ge \sum_{j \neq i} b_j(\omega_{-i}^*) = h_i(b_{-i})$ (since $\omega_{-i}^*$ is feasible and $v_i \ge 0$), ensuring $u_i \ge 0$, and $p_i(b) \ge 0$ by optimality of $h_i(b_{-i})$ over $\sum_{j \neq i} b_j(\omega)$. $\blacksquare$

### B. Myerson's Lemma & Revenue = Virtual Surplus (1981)
For single-parameter agents ($u_i = v_i x_i(b) - p_i(b)$ with $x_i \in [0, 1]$):
**Theorem 3.2 (Myerson, *Math. Oper. Res.* 1981).**
1. *(Characterization of DSIC)*: An allocation rule $x$ is implementable as a DSIC mechanism iff for each $i$ and $b_{-i}$, $x_i(z, b_{-i})$ is **monotone non-decreasing** in $z$, and the unique zero-baseline payment is $p_i(b) = b_i x_i(b) - \int_0^{b_i} x_i(z, b_{-i}) \, dz$.
2. *(Revenue Equivalence)*: Integrating $p_i(v)$ by parts against $f_i(v_i)$ yields:
   $$\mathbb{E}_{v}\!\left[\sum_{i=1}^n p_i(v)\right] = \mathbb{E}_{v}\!\left[\sum_{i=1}^n \varphi_i(v_i) x_i(v)\right].$$

*Proof of Part 2 (Integration by Parts).* Fixing $v_{-i}$, write:
$$\mathbb{E}_{v_i}[p_i(v_i, v_{-i})] = \int_0^{\bar{v}} \left(v_i x_i(v_i, v_{-i}) - \int_0^{v_i} x_i(z, v_{-i}) \, dz\right) f_i(v_i) \, dv_i.$$
Swap the order of integration in the double integral: $\int_0^{\bar{v}} \int_z^{\bar{v}} x_i(z, v_{-i}) f_i(v_i) \, dv_i \, dz = \int_0^{\bar{v}} x_i(z, v_{-i}) (1 - F_i(z)) \, dz$. Substituting back and renaming $z \to v_i$:
$$\mathbb{E}_{v_i}[p_i(v)] = \int_0^{\bar{v}} x_i(v) \left(v_i f_i(v_i) - (1 - F_i(v_i))\right) dv_i = \int_0^{\bar{v}} x_i(v) \underbrace{\left(v_i - \frac{1 - F_i(v_i)}{f_i(v_i)}\right)}_{\varphi_i(v_i)} f_i(v_i) \, dv_i = \mathbb{E}_{v_i}[\varphi_i(v_i) x_i(v)].$$
Summing over $i$ proves expected revenue equals expected virtual surplus—so pointwise maximizing $\sum_i \varphi_i(v_i) x_i(v)$ (awarding to $\arg\max_i \varphi_i(v_i)$ iff $\ge 0$) is revenue-optimal whenever $\varphi_i$ is increasing! $\blacksquare$

---

## 4. Worked Numerical Trace

Compare **Vickrey** vs. **Myerson Optimal** vs. **Bulow–Klemperer** for i.i.d. bidders with $v_i \sim \text{Uniform}[0, 1]$ ($F(v) = v, f(v) = 1$):
1. **Virtual Valuation**: $\varphi(v) = v - \frac{1 - v}{1} = 2v - 1$. Setting $\varphi(r^*) = 0$ yields optimal reserve price **$r^* = 1/2$**!
2. **$n = 2$ Bidders**:
   - **Vickrey (no reserve)**: Winner pays $\min(v_1, v_2)$. Expected revenue $= \mathbb{E}[\min(v_1, v_2)] = \frac{1}{3} \approx \mathbf{0.3333}$.
   - **Myerson Optimal (2nd-price with reserve $r^* = 1/2$)**:
     - Both $\ge 1/2$ (prob $1/4$): conditional $\mathbb{E}[\min(v_1, v_2) \mid \ge 1/2] = \frac{1}{2} + \frac{1}{2} \cdot \frac{1}{3} = \frac{2}{3}$.
     - Exactly one $\ge 1/2$ (prob $2 \cdot \frac{1}{2} \cdot \frac{1}{2} = 1/2$): winner pays reserve $1/2$.
     - Both $< 1/2$ (prob $1/4$): item unsold, revenue $0$.
     - Expected revenue $= \frac{1}{4}\left(\frac{2}{3}\right) + \frac{1}{2}\left(\frac{1}{2}\right) = \frac{1}{6} + \frac{1}{4} = \frac{5}{12} \approx \mathbf{0.4167}$ ($+25\%$ gain over Vickrey!).
3. **Bulow–Klemperer ($n + 1 = 3$ Bidders, Pure Vickrey)**:
   - Expected revenue of 2nd-highest of $3$ i.i.d. $U[0, 1]$ draws $= \frac{2}{4} = \mathbf{0.5000} > \frac{5}{12}$: one extra bidder beats Myerson optimization!

---

## 5. Complexity Comparison Table

| Mechanism / Problem | Objective | Complexity | Truthfulness / Caveats |
| :--- | :--- | :--- | :--- |
| **Vickrey (2nd-Price)** | Social welfare (single item) | $O(n)$ | DSIC, IR, $p \ge 0$ |
| **Combinatorial VCG** | Social welfare (subsets) | $\mathbf{NP}$-hard (even approx breaks DSIC!) | Greedy approx *destroys* truthfulness |
| **Myerson Optimal Auction** | Expected revenue (single-param) | $O(n)$ (with ironed virtual values) | Requires known priors $F_i$; prior-independent via $n+1$ |
| **Vickrey–Clarke–Groves Sponsored Search** | Ad slot welfare (GSP vs VCG) | $O(n \log n)$ | VCG is DSIC; GSP is *not* DSIC |

---

## 6. Structural Failure Modes & Python Correspondence

1. **VCG + Approximation Trap**: Replacing the exact welfare maximizer $x^*(b)$ in VCG with a fast heuristic or $(1 - 1/e)$-approximation **breaks DSIC**: bidders can manipulate the heuristic's tie-breaking or greedy order to lower their payment! Truthful approximations require **maximal-in-range** allocations or **Lavi–Swamy** LP-decomposition lotteries.
2. **Double-Auction Budget Deficit (Myerson–Satterthwaite 1983)**: No mechanism for bilateral trade (1 buyer, 1 seller with private valuations) can simultaneously be Bayes-Nash Incentive Compatible, Individually Rational, Ex-Post Efficient, and Budget Balanced without external subsidies!
3. **Python Implementation Walkthrough ([`game_theory_algorithms.py`](../game_theory_algorithms.py))**:
   - `VCGMechanism`: Computes welfare-maximizing allocations and exact Clarke externality payments.
   - `MyersonOptimalAuction`: Evaluates virtual valuations, reserve thresholds, and Myerson vs. Bulow–Klemperer revenues.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`general-equilibrium-and-markets`](../../01-economics-and-market-design/01-general-equilibrium-and-markets/README.md) | [`algorithmic-contract-theory`](../../01-economics-and-market-design/03-algorithmic-contract-theory/README.md).
- **Verified References**: Myerson (1981, *Math. Oper. Res.*); Nisan et al. (2007, *Algorithmic Game Theory*, DOI `10.1017/CBO9780511800481`).
- **Mastery Check**:
  - [ ] Prove that VCG with Clarke pivot payments is DSIC, IR, and non-negative.
  - [ ] Prove Myerson's integration-by-parts identity $\mathbb{E}[p_i(v)] = \mathbb{E}[\varphi_i(v_i) x_i(v)]$.
  - [ ] Compute optimal reserve price $r^*$ and expected revenue for $U[0, 1]$ bidders and verify Bulow–Klemperer.
  - [ ] Explain why plugging a greedy approximation algorithm into VCG breaks dominant-strategy truthfulness.
