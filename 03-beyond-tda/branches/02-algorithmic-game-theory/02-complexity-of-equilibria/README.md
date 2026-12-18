# Sub-Branch 02.2 — Complexity of Equilibria

> **Parent Branch**: [Algorithmic Game Theory](../README.md)  
> **Companion Module**: [`game_theory_algorithms.py`](../game_theory_algorithms.py) (`BimatrixGame`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Every finite game has at least one mixed Nash equilibrium (Nash, 1951). Because the answer to *"Does an equilibrium exist?"* is always **YES**, computing one cannot be $\mathbf{NP}$-hard in the usual decision sense (unless $\mathbf{NP} = \mathbf{coNP}$)! Yet decades of research failed to produce a polynomial-time algorithm for $2$-player bimatrix games.

Why is Nash equilibrium hard to compute if it is guaranteed to exist? Christos Papadimitriou (1994) resolved this puzzle by defining **$\mathbf{PPAD}$** (*Polynomial Parity Argument on Directed Graphs*)—the class of total search problems ($\mathbf{TFNP}$) whose existence proof reduces to walking along directed paths in an exponentially large graph where every node has in-degree $\le 1$ and out-degree $\le 1$. Because a directed path starting at a known source $0^n$ cannot loop back onto itself and must end somewhere, another endpoint *must* exist—yet finding it may require traversing exponentially many steps!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathbf{TFNP}$ | Total Function $\mathbf{NP}$: search problems where a verifiable solution always exists for every input. |
| $\mathbf{PPAD}$ | Subclass of $\mathbf{TFNP}$ reducible to `End-of-the-Line` on $\{0, 1\}^n$. |
| $P, S : \{0,1\}^n \to \{0,1\}^n$ | Polynomial-size predecessor and successor Boolean circuits defining directed graph $G_{P,S}$. |
| $\mathbf{PLS}$ | Polynomial Local Search: finding a local optimum of a potential function $\Phi$ over a poly-time neighborhood. |
| $\Phi(s)$ | Rosenthal's exact potential function in congestion games: $\sum_{e \in E} \sum_{k=1}^{n_e(s)} \ell_e(k)$. |
| $(A, B) \in \mathbb{R}^{m \times n} \times \mathbb{R}^{m \times n}$ | Payoff matrices of a 2-player bimatrix game (`2-NASH`). |

- **`End-of-the-Line`**: Given circuits $P, S$ on $\{0, 1\}^n$ such that $P(0^n) = 0^n \neq S(0^n)$ (so $0^n$ is an unbalanced source with $\text{in}=0, \text{out}=1$), find any $v \neq 0^n$ with $\text{in}(v) \neq \text{out}(v)$ (where edge $u \to v$ exists iff $S(u) = v$ and $P(v) = u$).

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Total Existence via Directed Handshaking & Sperner's Lemma
**Proposition 3.1 (Totality of `End-of-the-Line` & 2D Sperner's Lemma).** *Every `End-of-the-Line` instance has at least one solution $v \neq 0^n$.*

*Proof.* In the induced directed graph $G_{P, S}$, every vertex $v \in \{0, 1\}^n$ satisfies $\text{in}(v) \in \{0, 1\}$ and $\text{out}(v) \in \{0, 1\}$. Summing $(\text{out}(v) - \text{in}(v))$ over all $2^n$ vertices counts each directed edge $(u, v)$ as $+1$ at $u$ and $-1$ at $v$, giving:
$$\sum_{v \in \{0, 1\}^n} \big(\text{out}(v) - \text{in}(v)\big) = 0.$$
Since $\text{out}(0^n) - \text{in}(0^n) = 1 - 0 = +1$, there must exist at least one other vertex $v^* \neq 0^n$ with $\text{out}(v^*) - \text{in}(v^*) \neq 0$ (in fact, at least one sink with $\text{out}(v^*) - \text{in}(v^*) = -1$). $\blacksquare$

**Sperner-to-`End-of-the-Line` Membership**: In a triangulated 2D triangle with boundary vertices properly Sperner-colored $\{1, 2, 3\}$ (no color $3$ on edge $1\text{–}2$, etc.), build a dual graph whose nodes are small triangles and whose edges cross **only** $\{1, 2\}$-bicolored edges (oriented consistently with color $1$ on the left and $2$ on the right). A triangle has degree $1$ in this dual graph **iff** it is trichromatic $\{1, 2, 3\}$ (a Sperner solution!), degree $2$ if $\{1, 1, 2\}$ or $\{1, 2, 2\}$, and degree $0$ otherwise. Because edge $1\text{–}2$ on the outer boundary has an odd number of $\{1, 2\}$ segments (guaranteed by 1D Sperner parity), pairing dummy outside nodes creates a known source entering the triangle, placing `Sperner` in $\mathbf{PPAD}$!

### B. $\mathbf{PPAD}$-Completeness of Nash & $\mathbf{CLS} = \mathbf{PPAD} \cap \mathbf{PLS}$
1. **Daskalakis, Goldberg & Papadimitriou (*STOC* 2006) + Chen & Deng (*FOCS* 2006)**: By embedding arithmetic comparator/adder gadgets into graphical polymatrix games simulating Brouwer fixed points, they proved that computing even a $1/\operatorname{poly}(n)$-approximate Nash equilibrium of a **2-player** bimatrix game is **$\mathbf{PPAD}$-complete**!
2. **Fearnley, Goldberg, Hollender & Savani (*STOC* 2021 / *J. ACM* 2022)**: Proved that $\mathbf{CLS} = \mathbf{PPAD} \cap \mathbf{PLS}$ (solving KKT / gradient-descent fixed points) is complete for **Continuous Local Search**, unifying continuous optimization barriers with game-theoretic fixed points!

---

## 4. Worked Numerical Trace

1. **Lemke–Howson Complementary Pivoting Intuition (2D Best-Response Polytopes)**:
   Consider a $2 \times 2$ game with Row payoff $A = \begin{pmatrix} 3 & 0 \\ 5 & 1 \end{pmatrix}$ and Col payoff $B = \begin{pmatrix} 3 & 5 \\ 0 & 1 \end{pmatrix}$ (Prisoner's Dilemma):
   - Label pure strategies $\{1, 2\}$ for Row and $\{3, 4\}$ for Col.
   - A pair $(x, y) \in \Delta_2 \times \Delta_2$ is **completely labeled** (all labels $\{1, 2, 3, 4\}$ present either by $x_i = 0$ / $y_j = 0$ or by strategy being a best response) iff $(x, y)$ is a Nash equilibrium!
   - Starting from artificial fully-unplayed origin $(x = (0,0), y = (0,0))$ (labels $\{1, 2, 3, 4\}$ via zero probabilities), drop label $1$ (raise $x_1$ until Col's best-response constraint tightens, picking up label $3$ or $4$), then pivot along the unique path until missing label $1$ is recovered at $(x = (0, 1), y = (0, 1))$ — the unique Nash equilibrium `(Defect, Defect)`!
2. **Rosenthal Potential Trace in Atomic Congestion Game ($\mathbf{PLS}$)**:
   Two players route $1$ unit each over two parallel edges $e_1, e_2$ with latencies $\ell_1(k) = k$, $\ell_2(k) = 2$:
   - State $(e_1, e_1)$: loads $(2, 0)$, player costs $(2, 2)$, Rosenthal potential $\Phi = (1 + 2) + 0 = 3$.
   - Player 1 deviates to $e_2$: state $(e_2, e_1)$, loads $(1, 1)$, Player 1's cost stays $2$? No: if $\ell_2(k) = 1.5$, Player 1's cost drops $2 \to 1.5$ ($\Delta C_1 = -0.5$) and $\Phi$ drops $(1 + 2) \to 1 + 1.5 = 2.5$ ($\Delta \Phi = -0.5 = \Delta C_1$)! Exact potential identity $\Delta \Phi = \Delta C_i$ guarantees finite convergence to pure Nash, yet finding a local minimum can take exponential steps ($\mathbf{PLS}$-complete on general networks)!

---

## 5. Complexity Comparison Table

| Equilibrium / Search Problem | Complexity Class | Witnessed By / Key Theorem |
| :--- | :--- | :--- |
| **2-Player Nash Equilibrium (`2-NASH`)** | **$\mathbf{PPAD}$-complete** | Chen, Deng & Teng (2006); DGP (2006) |
| **$\varepsilon$-Approximate Nash ($2$-player)** | **Quasi-polynomial** ($n^{O(\log n / \varepsilon^2)}$) | Lipton–Markakis–Mehta (2003); ETH-tight (Rubinstein 2016) |
| **Network Congestion Pure Nash** | **$\mathbf{PLS}$-complete** | Fabrikant, Papadimitriou & Talwar (2004) |
| **KKT Stationary Point / Contraction Map** | **$\mathbf{CLS}$-complete** ($\mathbf{PPAD} \cap \mathbf{PLS}$) | Fearnley, Goldberg, Hollender & Savani (2021) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Exponential Lemke–Howson Paths**: Although Lemke–Howson is guaranteed to terminate on non-degenerate bimatrix games, Savani & von Stengel (2006) constructed explicit $n \times n$ bimatrix games forcing Lemke–Howson to visit $2^{\Omega(n)}$ vertices regardless of the starting dropped label.
2. **ETH-for-$\mathbf{PPAD}$ Constant-$\varepsilon$ Barrier**: Under the Exponential Time Hypothesis for $\mathbf{PPAD}$ (Rubinstein, *FOCS* 2016), there exists a constant $\varepsilon_0 > 0$ such that no algorithm finds an $\varepsilon_0$-Nash equilibrium faster than $n^{\tilde{\Omega}(\log n)}$—meaning Lipton–Markakis–Mehta's support sampling is asymptotically optimal!
3. **Python Implementation Walkthrough ([`game_theory_algorithms.py`](../game_theory_algorithms.py))**:
   - `BimatrixGame`: Implements exact support-enumeration Nash solver and best-response verification on general-sum games.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`reductions-and-complexity`](../../../../01-core-tda/reductions-and-complexity/README.md) | [`general-equilibrium-and-markets`](../../01-economics-and-market-design/01-general-equilibrium-and-markets/README.md).
- **Verified References**: Nisan et al. (2007, *Algorithmic Game Theory*, DOI `10.1017/CBO9780511800481`); Daskalakis, Goldberg & Papadimitriou (2009, *SIAM J. Comput.*).
- **Mastery Check**:
  - [ ] Prove that every `End-of-the-Line` instance has a solution $v \neq 0^n$ via the directed Handshaking Lemma.
  - [ ] Explain why 2D Sperner's Lemma belongs to $\mathbf{PPAD}$ using oriented dual paths across $\{1, 2\}$-edges.
  - [ ] Prove $\Delta \Phi(s_i' , s_{-i}) - \Phi(s) = C_i(s_i', s_{-i}) - C_i(s)$ for Rosenthal's potential in atomic congestion games.
  - [ ] State the Lipton–Markakis–Mehta quasi-polynomial $\varepsilon$-Nash bound and explain why $\mathbf{PPAD}$ is unlikely to be $\mathbf{NP}$-hard ($\mathbf{TFNP}$ vs. $\mathbf{NP} = \mathbf{coNP}$ collapse).
