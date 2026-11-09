# Sub-Branch 02.2: Complexity of Equilibria

**Parent Branch**: [`../`](../README.md) (Algorithmic Game Theory & Mechanism Design)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

While John Nash established the existence of mixed-strategy equilibria for all finite games, classical economics lacked a mechanical algorithm for computing them. Computational complexity theory answers this via total search problems: because an equilibrium always exists, the decision version ("Does an equilibrium exist?") is trivial. Christos Papadimitriou introduced the class **PPAD** (Polynomial Parity Argument on Directed Graphs) to characterize problems whose guaranteed existence stems from directed parity lemmas.

---

## 2. Mathematical Formalization

### 2.1 The Canonical Problem: End-of-the-Line
Given two boolean circuits $P, S: \{0, 1\}^n \to \{0, 1\}^n$ of polynomial size:
- Graph vertices are strings in $\{0, 1\}^n$.
- A directed edge $(u, v)$ exists if and only if $S(u) = v$ and $P(v) = u$.
- Vertex $0^n$ is a known source ($\text{in-degree} = 0, \text{out-degree} = 1$).
- **Goal**: Find any other vertex $v \ne 0^n$ that has in-degree $\ne$ out-degree (either a sink or another source).

By the Handshaking Lemma on directed graphs of max in/out-degree 1, the number of sources equals the number of sinks. Thus another endpoint must exist!

### 2.2 Sperner's Lemma and Brouwer's Fixed Point
A canonical PPAD-complete geometric problem is finding a completely labeled simplex in a Sperner-colored triangulation of a high-dimensional simplex. Through a chain of reductions:
$$\text{End-of-the-Line} \le_p \text{Sperner} \le_p \text{Brouwer} \le_p \text{Nash}$$

**Theorem (Daskalakis, Goldberg, Papadimitriou 2006; Chen & Deng 2006).** Computing a Nash equilibrium in a 2-player bimatrix game is **PPAD-complete**.

### 2.3 Lemke-Howson Pivoting
The Lemke-Howson algorithm operates on the polyhedra of best responses for both players:
1. Augment strategy spaces with artificial strategies.
2. Trace an alternating path of completely labeled points via complementary pivoting (analogous to the Simplex method).
3. The path cannot cycle and terminates at a genuine Nash equilibrium.
- *Worst-case complexity*: Exponential in the number of pure strategies (Savani & von Stengel 2006).

---

## 3. The PLS Class and Congestion Games

When games possess exact potential functions (e.g., Rosenthal's potential in atomic congestion games), pure Nash equilibria correspond to local minima of the potential function.
- Computing a pure Nash equilibrium in network congestion games is complete for **PLS (Polynomial Local Search)** (Fabrikant, Papadimitriou, Talwar 2004).

---

## 4. Enterprise Applications

- **Electricity Markets & Capacity Auctions**: Computing dispatch equilibria in multi-zone power grids (PJM, ERCOT) where transmission constraints induce non-convex equilibrium search spaces.
