# Economics and Market Design — Pedagogical Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/01-economics-and-market-design`  
**Problem Set**: [`problems.md`](problems.md)  
**Instructions**: Attempt problems independently first. If stuck, consult Tier 1 for conceptual direction. If still stuck, consult Tier 2 for structural decomposition. Use Tier 3 only when you need algebraic or algorithmic specifics.

---

## Hints for Exercise 1: Cobb-Douglas Market Equilibrium Analytical Evaluation
- **Tier 1 (Conceptual Clue)**: In a Cobb-Douglas utility setting $u_i(x_i) = \prod_j x_{ij}^{\alpha_{ij}}$ with $\sum_j \alpha_{ij} = 1$, buyer $i$ always spends a constant fraction $\alpha_{ij}$ of their wealth $w_i$ on good $j$, regardless of prices.
- **Tier 2 (Structural / Decomposition Clue)**: Total revenue spent on good $j$ by all buyers combined must equal $p_j s_j$. Thus, equate the aggregate expenditure $\sum_i w_i \alpha_{ij}$ to $p_j s_j$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Solve directly for $p_j = \frac{\sum_i w_i \alpha_{ij}}{s_j}$. Then set each buyer's consumption to $x_{ij} = \frac{w_i \alpha_{ij}}{p_j}$. Plug in the given numerical constants: $w_1=10, w_2=20, s_1=2, s_2=5, \alpha_{11}=0.6, \alpha_{21}=0.3$.

---

## Hints for Exercise 2: Round-Robin Algorithm and EF1 Verification
- **Tier 1 (Conceptual Clue)**: Think about the draft order: agent $i$ chooses an item before agent $j$ in round 1, or after agent $j$. Group rounds into pairs or cycles of length $n$.
- **Tier 2 (Structural / Decomposition Clue)**: If agent $i$ picks before agent $j$ in each round, agent $i$ never envies agent $j$. If agent $i$ picks after agent $j$, consider removing the very first item that agent $j$ selected.
- **Tier 3 (Algorithmic / Analytical Clue)**: When agent $j$ picks item $g_1$ in round 1, after $g_1$ is removed, in every subsequent round $r \ge 2$, agent $i$'s pick in round $r-1$ was chosen from a set that included agent $j$'s pick in round $r$. By greedy choice, $v_i(\text{pick}_{i, r-1}) \ge v_i(\text{pick}_{j, r})$. Summing over all rounds shows $v_i(A_i) \ge v_i(A_j \setminus \{g_1\})$.

---

## Hints for Exercise 3: Eisenberg-Gale Convex Program and KKT Bang-per-Buck Optimality
- **Tier 1 (Conceptual Clue)**: Formulate the Lagrangian $\mathcal{L}(x, p, \lambda)$ by assigning dual multiplier $p_j \ge 0$ to each supply constraint $\sum_i x_{ij} \le 1$.
- **Tier 2 (Structural / Decomposition Clue)**: Differentiate $\mathcal{L}$ with respect to $x_{ij}$. The partial derivative of $w_i \ln(u_i)$ with respect to $x_{ij}$ is $\frac{w_i}{u_i(x_i)} \cdot u_{ij}$. Set this equal to the dual price plus non-negativity multiplier.
- **Tier 3 (Algorithmic / Analytical Clue)**: From $\frac{w_i u_{ij}}{u_i(x_i)} \le p_j$, with equality if $x_{ij} > 0$, multiply by $x_{ij}$ and sum over $j$: $\sum_j p_j x_{ij} = \frac{w_i}{u_i(x_i)} \sum_j u_{ij} x_{ij} = w_i$. Thus $\frac{u_i(x_i)}{w_i}$ is the constant optimal bang-per-buck ratio.

---

## Hints for Exercise 4: Lipton et al. Envy-Cycle Elimination Algorithm
- **Tier 1 (Conceptual Clue)**: Envy is represented by directed edges: $i \to j$ means $i$ prefers $j$'s bundle to their own. If there is a cycle, nobody outside the cycle is affected if we swap bundles along the cycle.
- **Tier 2 (Structural / Decomposition Clue)**: When bundle $A_j$ is given to $i$ (who envied $j$), agent $i$'s utility strictly increases. The number of edges or total potential strictly changes, and each cyclic shift increases the sum of agent utilities $\sum_i v_i(A_i)$.
- **Tier 3 (Algorithmic / Analytical Clue)**: When the graph is a DAG, a topological sort identifies at least one source (in-degree 0). Giving the next unassigned item to this unenvied agent ensures that after adding the item, no other agent can envy this agent by more than that single new item.

---

## Hints for Exercise 5: Algorithmic Contract Theory: Optimal Principal-Agent Contracts
- **Tier 1 (Conceptual Clue)**: The agent chooses the action $a^*$ maximizing expected utility $\sum_j F_a(j) p_j - c(a)$. The principal sets payment vector $p_j$ to maximize $\sum_j F_{a^*}(j) (R_j - p_j)$ subject to IC and IR.
- **Tier 2 (Structural / Decomposition Clue)**: For a fixed target action $a^*$, the objective is linear in $p$, and all IC constraints ($\mathbb{E}_{a^*}[u] \ge \mathbb{E}_a[u]$) and IR constraints ($\mathbb{E}_{a^*}[u] \ge 0$) are linear inequalities in $p$.
- **Tier 3 (Algorithmic / Analytical Clue)**: For NP-hardness with combinatorial actions, reduce from Set Cover or Independent Set, where choosing an action corresponds to picking elements and achieving a success outcome only when full coverage is attained.

---

## Hints for Exercise 6: Competitive Equilibrium with Equal Incomes (CEEI) and the Budish A-CEEI Mechanism
- **Tier 1 (Conceptual Clue)**: Strict Walrasian equilibrium with discrete goods fails due to non-convexities (e.g. 2 students wanting the exact same single seat). Budish perturbs student budgets slightly to break ties and allows a small clearing slack.
- **Tier 2 (Structural / Decomposition Clue)**: Use an artificial exchange economy with continuum prices. A fixed-point mapping from prices to excess demand is established; when rounding demand to integer bundles, the rounding discrepancy is bounded by the dimension of the demand vector.
- **Tier 3 (Algorithmic / Analytical Clue)**: In tatonnement, price updates follow $p_j \leftarrow \max(0, p_j + \eta (\text{demand}_j - \text{capacity}_j))$. Test on a small 3-student, 3-course problem with capacity 1 per course.

---

## Hints for Exercise 7: The Envy-Free up to Any Item (EFX) Existence Conjecture
- **Tier 1 (Conceptual Clue)**: EFX requires that removing ANY positively valued item from $A_j$ eliminates agent $i$'s envy. In contrast, EF1 only requires that removing the MOST valuable item eliminates envy.
- **Tier 2 (Structural / Decomposition Clue)**: For $n=2$, cut-and-choose with lexicographic preference or maximizing the Nash Social Welfare $\prod_i v_i(A_i)$ yields an EFX allocation.
- **Tier 3 (Algorithmic / Analytical Clue)**: For Chaudhury et al. (2020), their proof for $n=3$ maintains an envy-free and EFX partial allocation and uses an alternating path argument on "source-like" agents. In your Python verifier, implement a recursive backtracking search over all $n^m$ assignments to test whether an EFX allocation exists.
