# Sub-Branch 27.1 — The `LOCAL` Model, Symmetry Breaking & Deterministic Network Decomposition

> **Parent Treatise**: [Branch 27 Hub (`27-distributed-and-parallel-graph-algorithms`)](../README.md)  
> **Companion Module**: [`distributed_graph_algorithms.py`](../distributed_graph_algorithms.py) (`cole_vishkin_3color_ring`, `linial_o_delta2_coloring`, `luby_mis_local`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) ([Problems 1, 2, 3, 4, 7, 9, 12](../exercises/problems.md#problem-1)) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition (Stages A–B)

In the synchronous **`LOCAL` model** (`Linial 1992`, `Peleg 2000`), every node $v \in V$ of a graph $G = (V, E)$ wakes up simultaneously knowing only its unique $O(\log n)$-bit ID, and in each round sends unbounded messages to all neighbors. After $t$ rounds, node $v$'s decision can depend **only** on its $t$-hop neighborhood ball $B_t(v)$.

Even on the simplest graph — a cycle $C_n$ — breaking symmetry deterministically requires astonishing locality compression:
- **Cole–Vishkin (1986)** showed that comparing the lowest differing bit index $(k, b)$ against your predecessor compresses an $n$-bit ID to $2 \lceil \log_2 n \rceil$ in **one** round, 3-coloring $C_n$ in $\log^* n + O(1)$ rounds!
- **Linial (1992)** proved this is essentially **tight**: 3-coloring $C_n$ requires $\Omega(\log^* n)$ rounds, while 1-round finite-field polynomial evaluation compresses arbitrary $M$ colors down to $O(\Delta^2 \log^2 n)$ (and $O(\Delta^2)$ iteratively).
- **Luby (1986)** solved Maximal Independent Set (MIS) in $O(\log n)$ randomized rounds, and **Rozhoň & Ghaffari (STOC 2020)** solved a 30-year open question by constructing $\operatorname{polylog}(n)$-round deterministic network decompositions, derandomizing MIS and $(\Delta+1)$-coloring.

---

## 2. Formal Problem Definition, Symbol Table & Worked Trace (Stages C–E)

| Symbol | Formal Definition |
| :--- | :--- |
| $B_t(v)$ | Induced $t$-hop neighborhood ball around $v$ in $G = (V, E)$ (including node IDs). |
| $\mathrm{MIS}$, $(\Delta+1)$-Coloring | Maximal Independent Set $I \subseteq V$; proper coloring $\phi: V \to [\Delta+1]$. |
| $S_v = \{(x, f_v(x)) : x \in \mathbb{F}_p\}$ | Linial cover-free set encoding vertex $v$ via degree-$d$ polynomial $f_v \in \mathbb{F}_p[x]$. |
| $\mathcal{C}_1, \dots, \mathcal{C}_\lambda$ | Network decomposition color classes partitioning $V$ into non-adjacent diameter-$\beta$ clusters. |

### Worked Trace — Cole–Vishkin Bit-Index Step
For $u = 13\,(01101_2) \to v = 5\,(00101_2)$, bits $0, 1, 2$ all match ($1=1, 0=0, 1=1$), and bit $k = 3$ is the first differing bit ($u_3 = 1 \neq 0 = v_3$). Thus $v$ outputs $c'(v) = 2(3) + 0 = 6$. Since $u$ cannot also produce $(k=3, \text{bit}=0)$ if $u$ compares against its predecessor or shares $u_3=1$, adjacent nodes never collide!

---

## 3. Algorithm Construction, Theorems & Proofs (Stages F–J)

### Theorem 27.1.1 (Linial's 1-Round $O(\Delta^2)$ Color Reduction via Polynomials)
**Statement**: Given a proper $M$-coloring of a graph $G$ with maximum degree $\Delta$, one synchronous `LOCAL` round reduces the palette size to $p^2$ where $p$ is any prime satisfying $p > \Delta \cdot d$ and $p^{d+1} \ge M$ (and choosing $d = \lceil \log_\Delta M \rceil$ yields $p = O(\Delta \log_\Delta M)$, which iterates in $\log^* n$ rounds to $O(\Delta^2)$ colors!).

**Proof**: Represent each initial color $c \in \{0, \dots, M-1\}$ in base $p$ as a degree-$\le d$ polynomial $f_c(x) = \sum_{j=0}^d a_j x^j \in \mathbb{F}_p[x]$. Two distinct polynomials $f_{c_u} \neq f_{c_v}$ of degree $\le d$ over a field $\mathbb{F}_p$ have at most $d$ roots in $\mathbb{F}_p$, so $|S_{c_u} \cap S_{c_v}| \le d$ where $S_c = \{(x, f_c(x)) : x \in \mathbb{F}_p\}$. For any vertex $u$ with neighbors $v_1, \dots, v_{\deg(u)}$ ($\deg(u) \le \Delta$):
$$\left| S_{c_u} \cap \bigcup_{j=1}^{\deg(u)} S_{c_{v_j}} \right| \le \Delta \cdot d < p = |S_{c_u}|.$$
Hence there exists at least one $x^* \in \mathbb{F}_p$ such that $(x^*, f_{c_u}(x^*)) \notin S_{c_{v_j}}$ for all neighbors $v_j$ of $u$. Assigning new color $(x^*, f_{c_u}(x^*)) \in \mathbb{F}_p^2$ guarantees that adjacent nodes pick distinct pairs (either differing in $x^*$, or sharing $x^* = x^{**}$ while $f_{c_u}(x^*) \neq f_{c_v}(x^*)$) in **1** round using $p^2$ colors! $\blacksquare$

### Theorem 27.1.2 (Rozhoň–Ghaffari Deterministic Network Decomposition, *STOC 2020*)
**Statement**: In the `CONGEST` (hence `LOCAL`) model, an $(O(\log n), O(\log^3 n))$-weak-diameter network decomposition (meaning $\lambda = O(\log n)$ color classes and cluster weak diameter $\beta = O(\log^3 n)$) can be computed deterministically in $O(\log^7 n)$ rounds (later improved to $\tilde{O}(\log^3 n)$), implying deterministic $\operatorname{polylog}(n)$-round algorithms for MIS and $(\Delta+1)$-coloring (`DOI: 10.1145/3357713.3384298`).

---

## 4. Complexity Derivations, Failure Modes & Python Correspondence (Stages K–M)

| Algorithm | Problem | Round Complexity | Companion Target |
| :--- | :--- | :--- | :--- |
| **Cole–Vishkin (1986)** | Directed Ring $C_n$ 3-Coloring | $\log^* n + O(1)$ (det.) | `cole_vishkin_3color_ring` |
| **Linial (1992)** | $M$-Color $\to O(\Delta^2)$ Color | $O(\log^* M)$ (det.) | `linial_o_delta2_coloring` |
| **Luby (1986)** | General Graph MIS | $O(\log n)$ w.h.p. (rand.) | `luby_mis_local` |
| **Rozhoň–Ghaffari (2020)** | Network Decomposition / MIS | $\operatorname{polylog} n$ (det.) | — |

### Structural Failure Modes
1. **Unbounded-Message Abstraction vs. `CONGEST`**: Linial's $O(\Delta^2)$-coloring reduction only requires passing 1-hop colors ($O(\log n)$ bits!), whereas full-ball `LOCAL` algorithms sending entire $B_t(v)$ neighborhoods blow up message sizes exponentially and fail in `CONGEST`.

---

## 5. Connections, Frontier Status & Sub-Branch Mastery Check (Stages N–P)

- **Cross-Branch Bridges**: Directly connects to PRAM parallel symmetry breaking (`24.1` in [`24-parallel-and-cache-oblivious-algorithms`](../../24-parallel-and-cache-oblivious-algorithms/README.md)) and `MPC` lifting ([`03-massively-parallel-computation-mpc`](../03-massively-parallel-computation-mpc/README.md)).
- **Verified References**: Cole & Vishkin (1986, DOI `10.1145/12130.12151`); Luby (1986, DOI `10.1137/0215074`); Linial (1992, DOI `10.1137/0221015`); Rozhoň & Ghaffari (2020, DOI `10.1145/3357713.3384298`).
- **Sub-Branch Mastery Checklist**:
  - [ ] Trace Cole–Vishkin bit reduction on a concrete ring and prove properness + $\log^* n$ termination.
  - [ ] Prove Linial's 1-round finite-field polynomial color reduction and $\chi(B_{t-1, n}) \le 2^{\chi(B_{t, n})}$ lower bound.
  - [ ] Prove Luby's $\Omega(m)$ expected edge-elimination lemma and verify `cole_vishkin_3color_ring`, `linial_o_delta2_coloring`, and `luby_mis_local` in [`distributed_graph_algorithms.py`](../distributed_graph_algorithms.py).
