# Algorithmic Game Theory & Mechanism Design — Pedagogical Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/02-algorithmic-game-theory`  
**Problem Set**: [`problems.md`](problems.md)  
**Instructions**: Attempt problems independently first. If stuck, consult Tier 1 for conceptual direction. If still stuck, consult Tier 2 for structural decomposition. Use Tier 3 only when you need algebraic or algorithmic specifics.

---

## Hints for Exercise 1: Pure Nash Equilibrium Verification in 2-Player Bimatrix Games
- **Tier 1 (Conceptual Clue)**: A pure Nash equilibrium requires that neither player has an incentive to deviate. Check for each cell $(i, j)$ whether $A_{ij} = \max_r A_{rj}$ AND $B_{ij} = \max_c B_{ic}$.
- **Tier 2 (Structural / Decomposition Clue)**: Mark the maximum entry in each column of $A$ (Player 1's best response to each column). Then mark the maximum entry in each row of $B$ (Player 2's best response to each row). Any cell with both marks is a PNE.
- **Tier 3 (Algorithmic / Analytical Clue)**: For column 0 of $A$: max is 3 at row 0. For column 1: max is 2 at row 1. For column 2: max is 4 at row 2. Now check row 0, 1, 2 of $B$ to find the intersection.

---

## Hints for Exercise 2: Vickrey-Clarke-Groves (VCG) Clarke Pivot Payments
- **Tier 1 (Conceptual Clue)**: The VCG Clarke pivot payment charges each winning bidder their "externality" on other bidders: the difference between what others could have achieved without bidder $i$, and what others actually achieve with bidder $i$ present.
- **Tier 2 (Structural / Decomposition Clue)**: Total social welfare without bidder $i$ is $W_{-i}^* = \max_{S \in \mathcal{P}(M \setminus \{S_i\})} \sum_{j \ne i} v_j(S_j)$. The payment is $p_i = W_{-i}^* - \sum_{j \ne i} v_j(S_j^*)$.
- **Tier 3 (Algorithmic / Analytical Clue)**: For the 3 bidders, first evaluate all allocations of $\{g_1, g_2\}$: (B1, B2) gives $6+8=14$; (B1, B3) gives $6+4=10$; (B3 takes both) gives 10. The optimal allocation is $S_1^* = \{g_1\}, S_2^* = \{g_2\}$, with total welfare 14. Compute $W_{-1}^*$ and $W_{-2}^*$.

---

## Hints for Exercise 3: Atomic Congestion Games & Rosenthal Potential Convergence
- **Tier 1 (Conceptual Clue)**: Rosenthal's potential function tracks the sum of historical edge costs as if players arrived sequentially.
- **Tier 2 (Structural / Decomposition Clue)**: Decompose the change in latency when player $i$ moves from path $s_i$ to $s_i'$. The edges in $s_i \cap s_i'$ do not change load. For edges in $s_i \setminus s_i'$, load decreases by 1; for edges in $s_i' \setminus s_i$, load increases by 1.
- **Tier 3 (Algorithmic / Analytical Clue)**: Write $\Phi(s_i', s_{-i}) - \Phi(s) = \sum_{e \in s_i' \setminus s_i} d_e(x_e(s) + 1) - \sum_{e \in s_i \setminus s_i'} d_e(x_e(s))$. Notice that this exactly matches $c_i(s_i', s_{-i}) - c_i(s)$. Because $\Phi$ decreases with every improvement and the strategy space is finite, cycling is impossible.

---

## Hints for Exercise 4: Mixed Nash Equilibrium via Support Enumeration
- **Tier 1 (Conceptual Clue)**: If Player 1 mixes between row 0 and row 1, their expected payoff from row 0 must equal their expected payoff from row 1.
- **Tier 2 (Structural / Decomposition Clue)**: Let Player 2 play column 0 with probability $q_0$ and column 1 with probability $1-q_0$. Equate $2 q_0 + 0(1-q_0) = 0 q_0 + 1(1-q_0)$ to solve for $q_0$.
- **Tier 3 (Algorithmic / Analytical Clue)**: For Player 2: equate expected payoffs from column 0 and column 1 given Player 1's mixture $(p_0, 1-p_0)$: $0 p_0 + 1(1-p_0) = 3 p_0 + 0(1-p_0) \implies 1 - p_0 = 3 p_0 \implies p_0 = 1/4$.

---

## Hints for Exercise 5: Roughgarden's Smooth Games Framework and Price of Anarchy Bound
- **Tier 1 (Conceptual Clue)**: The cost of edge $e$ is $a_e x_e^2 + b_e x_e$. When player $i$ switches to the optimal path $s_i^*$, the new load is at most $x_e + 1$.
- **Tier 2 (Structural / Decomposition Clue)**: Use the algebraic fact $y(x+1) \le \frac{5}{3} y^2 + \frac{1}{3} x^2$ for integers $x, y \ge 0$. Here $y = x_e(s^*)$ is the optimal load and $x = x_e(s)$ is the Nash load.
- **Tier 3 (Algorithmic / Analytical Clue)**: Summing over all edges gives $\sum_i c_i(s_i^*, s_{-i}) \le \frac{5}{3} C(s^*) + \frac{1}{3} C(s)$. In Nash equilibrium, $c_i(s) \le c_i(s_i^*, s_{-i})$. Summing over all $i$: $C(s) \le \frac{5}{3} C(s^*) + \frac{1}{3} C(s) \implies \frac{2}{3} C(s) \le \frac{5}{3} C(s^*) \implies C(s) \le \frac{5}{2} C(s^*)$.

---

## Hints for Exercise 6: Myerson's Optimal Single-Item Auction Design
- **Tier 1 (Conceptual Clue)**: A bidder's virtual valuation $\psi_i(v_i) = v_i - \frac{1 - F_i(v_i)}{f_i(v_i)}$ represents their net contribution to the seller's revenue after accounting for information rents.
- **Tier 2 (Structural / Decomposition Clue)**: For $v \sim U[0, 1]$, $F(v) = v$ and $f(v) = 1$. Thus $\psi(v) = v - (1 - v) = 2v - 1$. The seller only allocates if the highest virtual valuation is non-negative: $\psi(v) \ge 0 \implies 2v - 1 \ge 0 \implies v \ge 1/2$.
- **Tier 3 (Algorithmic / Analytical Clue)**: With asymmetric bidders, compute $\psi_1(v_1) = 2v_1 - 1$ and $\psi_2(v_2) = 2v_2 - 2$. The item is awarded to the bidder with the highest positive virtual valuation. The winner pays the threshold bid at which their virtual valuation equals $\max(0, \max_{j \ne i} \psi_j(v_j))$.

---

## Hints for Exercise 7: The Complexity of Approximate Nash Equilibria
- **Tier 1 (Conceptual Clue)**: In an $\epsilon$-Nash equilibrium, no player can gain more than $\epsilon$ in expected payoff by deviating to any pure action.
- **Tier 2 (Structural / Decomposition Clue)**: Compute the expected payoff $u_1(i, y) = \sum_j A_{ij} y_j$ for each row $i$. Compare against the current expected payoff $x^T A y$. The maximum regret is $\max_i u_1(i, y) - x^T A y$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Repeat symmetrically for Player 2: regret is $\max_j x^T B e_j - x^T B y$. An equilibrium is $\epsilon$-approximate if both regrets are $\le \epsilon$. Write a verification function taking $(A, B, x, y, \epsilon)$ and asserting both bounds.
