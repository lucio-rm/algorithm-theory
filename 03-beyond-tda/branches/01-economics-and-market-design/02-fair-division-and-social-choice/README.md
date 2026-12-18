# Sub-Branch 01.2 — Fair Division and Social Choice

> **Parent Branch**: [Economics and Market Design](../README.md)  
> **Companion Module**: [`market_design.py`](../market_design.py) (`FairDivisionEF1`, `CakeCuttingProtocols`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

When dividing a heterogeneous resource—whether a continuous cake with different toppings or a set of discrete items like heirlooms or cloud GPUs—giving everyone identical pieces ignores personal preferences. Fair division formalizes *subjective fairness*: an allocation is **envy-free** if every agent believes their own bundle is at least as valuable as anyone else's.

For **indivisible items** (e.g., assigning one indivisible GPU to one of two users), exact envy-freeness is impossible! Algorithmic fair division resolves this impossibility by introducing clean relaxations—most notably **Envy-Freeness up to One Item (EF1)**—which always exist and can be computed in polynomial time by resolving cycles of jealousy in an envy graph. Meanwhile, social choice theory characterizes the sharp impossibility boundaries (Arrow, Gibbard–Satterthwaite) when aggregating ranked ballots into collective decisions.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $N = \{1, \dots, n\},\, M = \{g_1, \dots, g_m\}$ | Finite sets of agents ($n$) and indivisible items ($m$). |
| $v_i : 2^M \to \mathbb{R}_{\ge 0}$ | Monotone valuation function of agent $i$ with $v_i(\emptyset) = 0$; *additive* if $v_i(S) = \sum_{g \in S} v_i(\{g\})$. |
| $A = (A_1, \dots, A_n)$ | Complete allocation: partition $M = A_1 \sqcup \dots \sqcup A_n$ into $n$ disjoint bundles. |
| $G_A = (N, E_A)$ | Directed **envy graph** where $(i, j) \in E_A \iff v_i(A_i) < v_i(A_j)$. |
| $\text{EF1}$ | Envy-Free up to One Item: $\forall i, j \in N$, either $v_i(A_i) \ge v_i(A_j)$ or $\exists g \in A_j$ with $v_i(A_i) \ge v_i(A_j \setminus \{g\})$. |
| $\text{EFX}$ | Envy-Free up to Any Item: $\forall i, j \in N$, $\forall g \in A_j$ (with $v_i(g) > 0$), $v_i(A_i) \ge v_i(A_j \setminus \{g\})$. |
| $\text{MMS}_i$ | Maximin Share of agent $i$: $\max_{(P_1,\dots,P_n)} \min_{k \in [n]} v_i(P_k)$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Existence and Polynomial-Time Computation of EF1 (Lipton et al., 2004)
**Theorem 3.1 (Lipton, Markakis, Mossel & Saberi, *EC* 2004).** *For any set of $n$ agents with arbitrary monotone (even non-additive) valuations over $m$ indivisible goods, an EF1 allocation always exists and can be computed in $O(m n^3)$ valuation-oracle queries.*

*Proof (Step-by-Step via Envy-Cycle Elimination).*
1. **Invariant**: At the end of round $t \in \{0, \dots, m\}$ (after allocating items $\{g_1, \dots, g_t\}$), the partial allocation $A^{(t)}$ is EF1 and its envy graph $G_{A^{(t)}}$ is acyclic (a DAG).
2. **Base Case ($t = 0$)**: $A_i^{(0)} = \emptyset$ for all $i$. No agent envies another, so $E_{A^{(0)}} = \emptyset$ (trivially EF1 and acyclic).
3. **Inductive Step (Allocating $g_{t+1}$)**: Since $G_{A^{(t)}}$ is a DAG, it contains at least one source vertex $i^* \in N$ with in-degree $0$ (no agent $j$ envies $i^*$, i.e., $v_j(A_j^{(t)}) \ge v_j(A_{i^*}^{(t)})$ for all $j \in N$). Give $g_{t+1}$ to $i^*$: $A'_{i^*} = A_{i^*}^{(t)} \cup \{g_{t+1}\}$ and $A'_j = A_j^{(t)}$ for $j \ne i^*$.
   - *EF1 Preservation*: Only $A'_{i^*}$ gained an item. For any $j \ne i^*$, removing $g_{t+1}$ yields $v_j(A'_j) = v_j(A_j^{(t)}) \ge v_j(A_{i^*}^{(t)}) = v_j(A'_{i^*} \setminus \{g_{t+1}\})$. For all pairs $(a, b)$ with $b \ne i^*$, bundles are unchanged (or $A'_{i^*}$ only grew by monotonicity), so EF1 is preserved!
4. **Cycle Elimination Restores Acyclicity**: Adding $g_{t+1}$ may create incoming envy edges into $i^*$, possibly forming directed cycles in $G_{A'}$. While a directed cycle $C = (i_1 \to i_2 \to \dots \to i_k \to i_1)$ exists, rotate bundles backward: assign $A'_{i_{r+1}}$ to agent $i_r$ (indices mod $k$).
   - Every agent on $C$ receives a strictly preferred bundle ($v_{i_r}(A'_{i_{r+1}}) > v_{i_r}(A'_{i_r})$), and off-cycle agents keep their bundles.
   - Because the multi-set of bundles $\{A'_1, \dots, A'_n\}$ is *invariant* under permutation, EF1 holds automatically after any rotation!
   - Each rotation strictly reduces the total number of envy edges $|E_{A'}|$ by at least $|C| \ge 2$: every agent outside $C$ maintains the exact same envy relations toward the invariant multiset of bundles, while each $i_r \in C$ transitions to $A'_{i_{r+1}}$ which it strictly preferred to $A'_{i_r}$, eliminating its edge $(i_r \to i_{r+1})$ and keeping only strict subsets of its previous out-neighbors. Since $|E| \le n(n-1)$, at most $O(n^2)$ cycle eliminations occur per item, yielding $O(m n^3)$ total time. $\blacksquare$

### C. Participatory Budgeting, Extended Justified Representation (EJR), & Method of Equal Shares (MES)
When voters allocate a divisible budget $B > 0$ across discrete public projects $C$ with costs $c(p) > 0$ and additive voter utilities $u_i(p) \ge 0$ (e.g., approval utilities $u_i(p) \in \{0, 1\}$), standard utilitarian maximization ($W$ maximizing $\sum_{i, p \in W} u_i(p)$) can disenfranchise large minorities ("tyranny of the majority").
1. **$T$-Cohesive Groups & Extended Justified Representation (EJR / EJR-1, Peters–Pierczyński–Skowron `[peters2021proportional]`)**:
   A voter group $S \subseteq N$ is *$T$-cohesive* for project subset $T \subseteq C$ if $c(T) \le \frac{|S|}{n} B$ (group $S$ owns sufficient proportional budget to fund $T$ alone) and $p \in A_i$ for all $i \in S, p \in T$. Outcome $W \subseteq C$ ($c(W) \le B$) satisfies **EJR-1** (*EJR up to one project*) if for every $T$-cohesive $(S, T)$ there exists $i \in S$ and $p' \in T$ such that $|W \cap A_i| > |T \setminus \{p'\}|$ (or $|W \cap A_i| \ge |T| - 1$, strengthening JR and PJR).
2. **Method of Equal Shares (MES, `[peters2021proportional]`, `[peters2020proportionality]`)**:
   - Initialize equal voter endowments $b_i \leftarrow B / n$ for every $i \in N$.
   - Repeat while any unselected $p \in C \setminus W$ has aggregate supporter budget $\sum_{i \in N : u_i(p) > 0} b_i \ge c(p)$:
     For each affordable project $p$, compute the minimum unit-utility price $\rho_p > 0$ solving $\sum_{i \in N} \min\big(b_i,\; \rho_p \cdot u_i(p)\big) = c(p)$. Choose $p^* = \arg\min_p \rho_p$, append $p^*$ to $W$, and update $b_i \leftarrow b_i - \min\big(b_i,\; \rho_{p^*} \cdot u_i(p^*)\big)$.
   - **Proportionality Theorem (`[peters2021proportional]`)**: Under approval participatory budgeting, MES always terminates in polynomial time ($O(|C|^2 n \log n)$) and guarantees **EJR up to one project (EJR-1)** (and exact EJR on unit-cost multiwinner elections): if every $i \in S$ approved strictly fewer than $|T| - 1$ funded projects, each $i \in S$ spent at most $\rho_{\max}$ per approval and retained total unspent endowment $\sum_{i \in S} b_i \ge c(p)$ for some $p \in T \setminus W$, contradicting termination. $\blacksquare$

### B. Impossibility of Exact Envy-Freeness and Arrow's Barrier
**Proposition 3.2.** *With $n = 2$ agents and $m = 1$ valuable indivisible item ($v_1(g) = v_2(g) = 1$), no complete allocation can be envy-free, yet assigning $g$ to either agent is EF1.*
Similarly, in continuous cake cutting over $[0, 1]$ with contiguous pieces, Dubins–Spanier (1961) achieves **proportionality** ($v_i(A_i) \ge 1/n$) via a moving-knife sweep in $O(n^2)$ queries (and Even–Paz divide-and-conquer in $O(n \log n)$), whereas bounded-query envy-free cake cutting for $n \ge 4$ requires hyper-exponential $O(n^{n^{n^{n^{n^n}}}})$ queries (Aziz & Mackenzie, *FOCS* 2016).

---

## 4. Worked Numerical Trace

Consider $n = 3$ agents and $m = 4$ items $\{g_1, g_2, g_3, g_4\}$ with additive valuations:
$$v_1 = [10, 8, 2, 1], \qquad v_2 = [9, 8, 5, 1], \qquad v_3 = [3, 4, 6, 7].$$

1. **Step 1 ($g_1$)**: $G_A$ has no edges; pick source $1 \implies A = (\{g_1\}, \emptyset, \emptyset)$.
   - Values: Agent 1 has $10$; Agent 2 has $0 < 9$ (edge $2 \to 1$); Agent 3 has $0 < 3$ (edge $3 \to 1$).
2. **Step 2 ($g_2$)**: Sources (in-degree $0$): $\{2, 3\}$. Pick $2 \implies A = (\{g_1\}, \{g_2\}, \emptyset)$.
   - Values: $v_1(A_1)=10 \ge 8$; $v_2(A_2)=8 < 9$ (edge $2 \to 1$); $v_3(A_3)=0 < 3, 4$ (edges $3 \to 1, 3 \to 2$).
3. **Step 3 ($g_3$)**: Unique source: $\{3\}$. Pick $3 \implies A = (\{g_1\}, \{g_2\}, \{g_3\})$.
   - Values: $v_1=(10, 8, 2)$, $v_2=(9, 8, 5)$ (edge $2 \to 1$), $v_3=(3, 4, 6)$ (no outgoing edges!).
4. **Step 4 ($g_4$)**: Sources: $\{2, 3\}$. Pick $2 \implies A = (\{g_1\}, \{g_2, g_4\}, \{g_3\})$.
   - Final Bundle Values:
     - Agent 1: $v_1(A_1) = 10 \ge 9, 2$ (no envy).
     - Agent 2: $v_2(A_2) = 8 + 1 = 9 \ge 9, 5$ (no envy!).
     - Agent 3: $v_3(A_3) = 6 < v_3(A_2) = 4 + 7 = 11$ (3 envies 2), **but** removing $g_4$ gives $v_3(A_2 \setminus \{g_4\}) = 4 \le 6$. Thus **EF1 is satisfied**!

*Cycle Elimination Mini-Trace*: If instead at Step 4 we had $A = (\{g_1\}, \{g_2\}, \{g_3\})$ with $v_1(A_1) < v_1(A_2)$ and $v_2(A_2) < v_2(A_1)$, rotating $A_1 \leftrightarrow A_2$ eliminates the 2-cycle and reduces $|E_A|$ by at least $2$.

---

## 5. Complexity Comparison Table

| Protocol / Problem | Fairness Guarantee | Query / Time Complexity | Valuation Assumption |
| :--- | :--- | :--- | :--- |
| **Round-Robin** | EF1 (indivisible goods) | $O(m \log m + m n)$ | Additive only |
| **Lipton Envy-Cycle Elimination** | EF1 (indivisible goods) | $O(m n^3)$ | Arbitrary monotone |
| **Caragiannis et al. Max Nash Welfare** | EF1 + Pareto Optimality | $\mathbf{NP}$-hard (APX-hard) | Additive |
| **Even–Paz Cake Cutting** | Proportionality ($v_i \ge 1/n$) | $O(n \log n)$ Robertson–Webb queries | Divisible, non-atomic |
| **Aziz–Mackenzie Cake Cutting** | Exact Envy-Freeness | $O(n^{n^{n^{n^{n^n}}}})$ queries | Divisible, non-atomic |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Round-Robin Failure on Non-Additive Valuations**: With submodular or complementary goods, Round-Robin can violate EF1 when an early pick blocks synergies; Lipton's Envy-Cycle Elimination must be used instead.
2. **EF1 vs. Pareto Efficiency Conflict**: Envy-Cycle Elimination can destroy Pareto Optimality (or even yield low welfare) when an arbitrary source receives a low-value item; maximizing Nash Social Welfare $\prod_i v_i(A_i)$ achieves both EF1 and PO simultaneously, at the cost of $\mathbf{NP}$-hardness.
3. **Python Implementation Walkthrough ([`market_design.py`](../market_design.py))**:
   - `FairDivisionEF1`: Implements Lipton–Markakis–Mossel–Saberi envy-cycle detection, bundle rotation, and source selection, with assertions verifying the EF1 invariant after every item.
   - `CakeCuttingProtocols`: Implements recursive Even–Paz cut-and-choose proportional division over piecewise-uniform valuations.
   - `ParticipatoryBudgetingMES`: Implements exact-rational Method of Equal Shares (`fractions.Fraction`) and certifies EJR-1 proportionality for approval participatory budgeting (`[peters2021proportional]`).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`graph-foundations`](../../../../00-prerequisites/graph-foundations/README.md) | [`matroid-and-submodular-optimization`](../../../../02-advanced-tda/matroid-and-submodular-optimization/README.md).
- **Verified References**: Lipton, Markakis, Mossel & Saberi (2004, *EC*); Nisan et al. (2007, *Algorithmic Game Theory*, DOI `10.1017/CBO9780511800481`); Peters & Skowron (2020, `[peters2020proportionality]`, DOI `10.1145/3391403.3399465`); Peters, Pierczyński & Shah (2021, `[peters2021proportional]`, *NeurIPS*).
- **Mastery Check**:
  - [ ] Prove why rotating bundles along a directed envy cycle never breaks EF1 and strictly decreases $|E_A|$ by at least $|C|$.
  - [ ] Derive why the Method of Equal Shares achieves EJR-1 in approval participatory budgeting and contrast proportional budget shares against utilitarian welfare.
  - [ ] Explain why Round-Robin guarantees EF1 for additive valuations in $O(m \log m + mn)$ time, and construct a non-additive counterexample.
  - [ ] State Arrow's Impossibility Theorem and Gibbard–Satterthwaite's strategy-proofness theorem cleanly.
  - [ ] Contrast EF1, EFX (open for $n \ge 4$), and Maximin Share (MMS).
