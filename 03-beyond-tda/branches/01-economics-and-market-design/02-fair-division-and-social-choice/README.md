# Sub-Branch 01.2: Fair Division and Social Choice

**Parent Branch**: [`../`](../README.md) (Economics and Market Design)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Fair division addresses the allocation of a set of items (divisible goods such as land or computing resources, or indivisible goods such as course seats or estate assets) among $n$ agents with heterogeneous preferences, ensuring the outcome satisfies rigorous fairness axioms:
- **Proportionality**: Each agent receives at least $\frac{1}{n}$-th of their total valuation.
- **Envy-Freeness**: No agent prefers another agent's bundle to their own.
- **Pareto Optimality**: No alternative allocation makes someone better off without harming someone else.

Social choice theory examines how individual preference orderings can be aggregated into a collective preference or single winning alternative (voting rules, ranking aggregation).

---

## 2. Mathematical Formalization

### 2.1 Envy-Freeness up to One Item (EF1)
Let $M$ be a set of $m$ indivisible items and $N$ a set of $n$ agents with valuation functions $v_i: 2^M \to \mathbb{R}_{\ge 0}$.
An allocation $A = (A_1, \dots, A_n)$ is a partition of $M$ into $n$ disjoint bundles.

**Definition.** An allocation $A$ is **EF1** if for all $i, j \in N$:
$$v_i(A_i) \ge v_i(A_j) \quad \text{or} \quad \exists g \in A_j \text{ such that } v_i(A_i) \ge v_i(A_j \setminus \{g\})$$

### 2.2 The Lipton Envy-Cycle Elimination Algorithm
**Theorem (Lipton et al. 2004).** An EF1 allocation can be found in $O(m n^3)$ time for additive valuations.

*Algorithm Walkthrough*:
1. Start with empty bundles $A_i = \emptyset$ for all $i \in N$.
2. For each unallocated item $g \in M$:
   a. Construct the **envy graph** $G_A = (N, E)$, where directed edge $(i, j) \in E$ iff agent $i$ strictly envies agent $j$ ($v_i(A_i) < v_i(A_j)$).
   b. While $G_A$ contains a directed cycle $C = (i_1, i_2, \dots, i_k, i_1)$:
      - Shift bundles backward: give $A_{i_{t+1}}$ to agent $i_t$ (and $A_{i_1}$ to $i_k$).
      - This strictly increases the vector of utilities in lexicographic order and terminates in finite steps with an acyclic graph.
   c. Since $G_A$ is a DAG, select a node $i^*$ with in-degree 0 (no agent envies $i^*$).
   d. Assign item $g$ to agent $i^*$: $A_{i^*} \leftarrow A_{i^*} \cup \{g\}$.
3. The resulting allocation is guaranteed to be EF1!

### 2.3 Social Choice Impossibilities
**Theorem (Arrow's Impossibility Theorem, 1951).** Any social welfare function over three or more alternatives that satisfies Unrestricted Domain, Pareto Efficiency, and Independence of Irrelevant Alternatives (IIA) must be a dictatorship.

**Theorem (Gibbard-Satterthwaite, 1973/1975).** Any deterministic, strategy-proof voting rule with at least three possible outcomes and unrestricted domain is either dictatorial or limits voters to at most two choices.

---

## 3. Computational Algorithms & Complexity

- **Round-Robin Protocol**: Agents take turns choosing their single favorite remaining item. For additive valuations, produces an EF1 allocation in $O(m \log m + m n)$ time.
- **EFX Approximations**: While EF1 is always achievable in polynomial time, finding an EFX allocation (envy eliminated by removing *any* item from an envied bundle) is known to be polynomial for $n=3$ (Chaudhury, Garg, Mehlhorn 2020), but open for $n \ge 4$.
- **Cake-Cutting Moving-Knife**: Dubins-Spanier protocol computes a proportional allocation in $O(n \log n)$ query steps using moving knife cuts.

---

## 4. Enterprise Applications

- **Course Match (Wharton / Stanford GSB)**: Allocation of popular MBA elective seats among hundreds of students using Approximate Competitive Equilibrium from Equal Incomes (A-CEEI, Budish 2011).
- **Splitwise / Fair Outcomes**: Rent and chore division calculators computing envy-free and Pareto optimal room-rent assignments.
