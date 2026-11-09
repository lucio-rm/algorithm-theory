# Sub-Branch 11.3: Random Graphs and Percolation

**Parent Branch**: [`../`](../README.md) (Statistical Physics and Random Structures)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Random graph models provide the mathematical substrate for analyzing average-case algorithmic complexity, epidemic spreading, network robustness, and structural phase transitions.

---

## 2. Mathematical Formalization

### 2.1 Erdős-Rényi Random Graphs $G(n, p)$
Each of the $\binom{n}{2}$ potential edges is included independently with probability $p$.
- **The Phase Transition at $p = c/n$ (Erdős & Rényi 1960)**:
  - Subcritical ($c < 1$): All connected components are small trees or unicyclic components of size $O(\log n)$.
  - Critical ($c = 1$): Largest component has size $\Theta(n^{2/3})$.
  - Supercritical ($c > 1$): A unique **giant component** of size $\Theta(n)$ emerges, while all other components remain of size $O(\log n)$.
- **Connectivity Threshold**: At $p = \frac{\ln n + c}{n}$, the probability that $G(n, p)$ is connected approaches $e^{-e^{-c}}$.

### 2.2 The Algorithmic Lovász Local Lemma (LLL)
The probabilistic LLL proves the existence of a configuration avoiding all bad events $\mathcal{A}$.
Moser and Tardos (2010) converted this non-constructive existential statement into an efficient, constructive algorithm using **Entropy Compression**:
- The log of the solver execution trace is compressed into a compact encoding.
- If the algorithm ran for too many steps without finding a solution, the compressed trace would be strictly shorter than the random bits consumed, violating Shannon's source coding lower bound!
- Hence, the randomized algorithm must terminate in expected linear time $\sum_A \frac{x(A)}{1 - x(A)}$.

---

## 3. Enterprise Applications

- **Telecommunications Network Reliability**: Modeling fiber-optic network survivability under random link failures via percolation thresholds.
- **Viral Dissemination in Social Networks**: Determining critical thresholds for viral marketing and epidemic containment on scale-free graph topologies.
