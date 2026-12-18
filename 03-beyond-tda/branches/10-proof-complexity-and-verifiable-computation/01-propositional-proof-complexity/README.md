# Sub-Branch 10.1 — Propositional Proof Complexity

> **Parent Branch**: [Proof Complexity and Verifiable Computation](../README.md)  
> **Companion Module**: [`proof_complexity_and_ip.py`](../proof_complexity_and_ip.py) (`ResolutionStep`, `ResolutionAnalysis`, `ResolutionProver`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

If $\mathbf{NP} \neq \mathbf{coNP}$, then there must exist unsatisfiable Boolean formulas (equivalently, tautologies) that have **no short proof** in *any* sound and complete propositional proof system. Propositional proof complexity approaches $\mathbf{NP} \stackrel{?}{=} \mathbf{coNP}$ from the ground up by studying concrete proof systems—Resolution, Cutting Planes, Polynomial Calculus, and Frege—and asking how many lines a refutation needs.

Beyond pure complexity theory, proof complexity directly explains modern SAT solvers: every Conflict-Driven Clause Learning (CDCL) SAT solver run corresponds to constructing a **Resolution** refutation. Proving exponential Resolution lower bounds (such as Haken's bound for the Pigeonhole Principle) explains precisely why CDCL stalls on certain symmetric counting formulas unless augmented with algebraic or symmetry-breaking reasoning.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $F = C_1 \land \dots \land C_m$ | Unsatisfiable $k$-CNF formula over Boolean variables $x_1, \dots, x_n$. |
| $w(C),\, w(F)$ | Width of clause $C$ (number of literals) and initial width $w(F) = \max_i w(C_i)$. |
| $\pi = (D_1, \dots, D_S = \bot)$ | Resolution refutation of size $S = \lvert \pi \rvert$ deriving the empty clause $\bot$ via $\frac{A \lor x \;\; B \lor \neg x}{A \lor B}$. |
| $w(F \vdash \bot)$ | Minimum width $\max_{D \in \pi} w(D)$ achievable by any Resolution refutation $\pi$ of $F$. |
| $\text{PHP}_n^{n+1}$ | Pigeonhole Principle CNF asserting $n+1$ pigeons map injectively into $n$ holes ($n(n+1)$ variables $p_{i,j}$). |
| $\text{CP}, \text{PC}, \text{NS}$ | Cutting Planes (integer linear inequalities), Polynomial Calculus, and Nullstellensatz proof systems. |

- **Cook–Reckhow Theorem (1979)**: $\mathbf{NP} = \mathbf{coNP}$ if and only if there exists a *polynomially bounded* propositional proof system (one admitting $\operatorname{poly}(|F|)$-size proofs for every tautology).

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Ben-Sasson–Wigderson Width–Size Relation (2001)
**Theorem 3.1 (Ben-Sasson & Wigderson, *J. ACM* 2001).** *For any unsatisfiable CNF formula $F$ on $n$ variables, every Resolution refutation $\pi$ of $F$ satisfies:*
$$w(F \vdash \bot) \le w(F) + O\!\left(\sqrt{n \ln |\pi|}\right), \qquad \text{equivalently} \qquad |\pi| \ge \exp\!\left(\Omega\!\left(\frac{(w(F \vdash \bot) - w(F))^2}{n}\right)\right).$$

*Proof (Step-by-Step via Restriction & Width-Reduction).*
1. Let $S = |\pi|$ be the size of the shortest refutation, and call a clause *fat* if its width exceeds $k = \sqrt{2 n \ln S}$. Suppose $\pi$ contains $b$ fat clauses ($b \le S$).
2. Pick a literal $\ell$ among the $2n$ literals $\{x_1, \neg x_1, \dots, x_n, \neg x_n\}$ maximizing the number of fat clauses containing $\ell$. Since every fat clause has $> k$ literals, by averaging over $2n$ literals, $\ell$ appears in at least $\frac{k}{2n} b$ fat clauses!
3. Set $\ell = \text{True}$ (restricting $F \mapsto F|_{\ell=1}$): every clause containing $\ell$ disappears (is satisfied), and $\neg \ell$ is stripped from all remaining clauses. Thus the number of fat clauses drops by a factor of at least $(1 - \frac{k}{2n})$.
4. After $t = \lceil \frac{2n}{k} \ln S \rceil$ greedy literal restrictions, the remaining number of fat clauses is at most $S(1 - \frac{k}{2n})^t < S e^{-t k / (2n)} \le 1$, so **zero** fat clauses remain!
5. Inducting on $n$ and accounting for the $t$ restricted variables (by resolving the two restricted sub-proofs $F|_{\ell=1}$ and $F|_{\ell=0}$ back together, which adds at most $1$ literal per step along the decision path) bounds the total refutation width by $w(F) + t + k = w(F) + O(\sqrt{n \ln S})$. Rearranging yields the exponential size lower bound! $\blacksquare$

### B. Linear Width Lower Bound for Tseitin Contradictions on Expanders
Let $G = (V, E)$ be a $d$-regular spectral expander ($d = O(1)$, edge expansion $h(G) = \Omega(1)$) on $n$ vertices with odd charge vector $c \in \{0, 1\}^V$ ($\sum_{v \in V} c_v \equiv 1 \pmod 2$). The Tseitin formula $\text{Tseitin}(G, c)$ assigns variables $x_e$ to edges and asserts $\bigoplus_{e \ni v} x_e \equiv c_v \pmod 2$ at every vertex $v$ (each vertex takes $2^{d-1}$ CNF clauses of width $d$).
- **Width Proof**: Any sub-CNF over $S \subset V$ edges is satisfiable (we can route parity discrepancies out of $S$ along boundary edges $\partial S$ unless $S = V$). Define complexity measure $\mu(C) = \min\{|S| : \text{clauses of } S \text{ semantically imply } C\}$. Since $\mu(\text{axiom}) = 1$, $\mu(\bot) = n$, and $\mu$ is subadditive across resolution ($\mu(A \lor B) \le \mu(A) + \mu(B)$), some clause $C^* \in \pi$ must satisfy $n/3 \le \mu(C^*) \le 2n/3$. Minimizing $|S|$ witnessing $C^*$ forces $C^*$ to contain at least one variable from every boundary component of $\partial S$, giving $w(C^*) \ge |\partial S| \ge h(G) \cdot n/3 = \Omega(n)$, hence $|\pi| = 2^{\Omega(n)}$ by Theorem 3.1!

---

## 4. Worked Numerical Trace

Execute a complete, tautology-free **Resolution Refutation** of the Pigeonhole Principle $\text{PHP}_2^3$ ($3$ pigeons in $2$ holes, variables $p_{i,j}$ meaning pigeon $i$ enters hole $j$):
- **Axioms**:
  - Pigeon clauses: $P_1 = (p_{11} \lor p_{12})$, $P_2 = (p_{21} \lor p_{22})$, $P_3 = (p_{31} \lor p_{32})$.
  - Hole 1 exclusions: $H_{12,1} = (\neg p_{11} \lor \neg p_{21})$, $H_{13,1} = (\neg p_{11} \lor \neg p_{31})$, $H_{23,1} = (\neg p_{21} \lor \neg p_{31})$.
  - Hole 2 exclusions: $H_{12,2} = (\neg p_{12} \lor \neg p_{22})$, $H_{13,2} = (\neg p_{12} \lor \neg p_{32})$, $H_{23,2} = (\neg p_{22} \lor \neg p_{32})$.
- **Step-by-Step Refutation ($10$ steps, max width $= 2$)**:
  1. $\text{Res}(P_1, H_{12,2}, p_{12}) = (p_{11} \lor \neg p_{22})$.
  2. $\text{Res}((p_{11} \lor \neg p_{22}), P_2, p_{22}) = (p_{11} \lor p_{21})$.
  3. $\text{Res}((p_{11} \lor p_{21}), H_{13,1}, p_{11}) = (p_{21} \lor \neg p_{31})$.
  4. $\text{Res}((p_{21} \lor \neg p_{31}), H_{23,1}, p_{21}) = (\neg p_{31})$.
  5. $\text{Res}(P_1, H_{12,1}, p_{11}) = (p_{12} \lor \neg p_{21})$.
  6. $\text{Res}((p_{12} \lor \neg p_{21}), P_2, p_{21}) = (p_{12} \lor p_{22})$.
  7. $\text{Res}((p_{12} \lor p_{22}), H_{13,2}, p_{12}) = (p_{22} \lor \neg p_{32})$.
  8. $\text{Res}((p_{22} \lor \neg p_{32}), H_{23,2}, p_{22}) = (\neg p_{32})$.
  9. $\text{Res}(P_3, (\neg p_{31}), p_{31}) = (p_{32})$.
  10. $\text{Res}((p_{32}), (\neg p_{32}), p_{32}) = \bot$. $\blacksquare$

*(Notice how **Cutting Planes** refutes $\text{PHP}_n^{n+1}$ in just $O(n^2)$ steps by summing $\sum_{j} p_{i,j} \ge 1$ over $n+1$ pigeons and subtracting $\sum_i p_{i,j} \le 1$ over $n$ holes to get $0 \ge 1$!)*

---

## 5. Complexity Comparison Table

| Proof System | $\text{PHP}_n^{n+1}$ Proof Size | $\text{Tseitin}(G, c)$ on Expander | Lower Bound Status |
| :--- | :--- | :--- | :--- |
| **Tree-Like Resolution** | $2^{\Omega(n \log n)}$ | $2^{\Omega(n)}$ | Tight via Prover–Delayer games |
| **DAG Resolution** | $2^{\Omega(n)}$ (Haken 1985) | $2^{\Omega(n)}$ (Urquhart 1987) | Exponential via BSW width-size |
| **Cutting Planes (CP)** | $\operatorname{poly}(n)$ ($O(n^2)$) | $2^{\Omega(n)}$ (Pudlák / Clique-Coloring) | Exponential via monotone interpolation |
| **Polynomial Calculus (PC)** | $2^{\Omega(n)}$ (over $\mathbb{F}$, unary) | $2^{\Omega(n)}$ (chars $\neq 2$); $\operatorname{poly}(n)$ over $\mathbb{F}_2$! | Exponential via degree bounds |
| **Frege / Extended Frege** | $\operatorname{poly}(n)$ (Buss 1987) | $\operatorname{poly}(n)$ (over $\mathbb{F}_2$ parity) | **OPEN** (No super-quadratic lower bound!) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **BSW Width Trap on Dense Formulas**: The Ben-Sasson–Wigderson bound degrades when initial clause width $w(F)$ is $\Omega(n)$ (e.g., un-expanded $\text{PHP}$ clauses of width $n$); proving size lower bounds on $\text{PHP}$ requires converting to $3$-CNF via extension variables or restricting directly as in Haken's bottleneck argument.
2. **CDCL vs. Parity Formulas**: Standard Resolution cannot efficiently encode XOR-Gaussian elimination ($\mathbb{F}_2$ linear algebra), explaining why Tseitin formulas on expanders are trivial ($O(n^3)$) for Gaussian elimination yet exponential for CDCL solvers without XOR-module extensions.
3. **Python Implementation Walkthrough ([`proof_complexity_and_ip.py`](../proof_complexity_and_ip.py))**:
   - `ResolutionStep`, `ResolutionAnalysis`, `ResolutionProver`: Constructs and verifies Resolution DAGs, computes refutation size and maximum clause width, and validates refutations of $\text{PHP}_n^{n+1}$.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`cutting-planes-and-lift-and-project-hierarchies`](../../../../02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/README.md) | [`sat-smt-and-decision-procedures`](../../06-formal-verification-and-program-logics/01-sat-smt-and-decision-procedures/README.md).
- **Verified References**: Cook & Reckhow (1979, DOI `10.2307/2273446`); Ben-Sasson & Wigderson (2001, *J. ACM*).
- **Mastery Check**:
  - [ ] Prove the Ben-Sasson–Wigderson width-size theorem via greedy literal restriction.
  - [ ] Execute a complete 10-step Resolution refutation of $\text{PHP}_2^3$ and contrast it with an $O(n^2)$ Cutting Planes refutation.
  - [ ] Explain why $\text{Tseitin}(G, c)$ is exponentially hard for Resolution and PC($\mathbb{F}_p, p\ne 2$) yet polynomial for PC($\mathbb{F}_2$).
  - [ ] Explain the Cook–Reckhow link between superpolynomial proof lower bounds and $\mathbf{NP} \neq \mathbf{coNP}$.
