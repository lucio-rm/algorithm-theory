# Randomized Algorithms — Curriculum Gap Analysis (`gaps.md`)

**Module**: `01.09` — Randomized Algorithms

---

## 1. What the Standard FIUBA TDA Course Covers vs. Omissions

In the undergraduate *Teoría de Algoritmos* curriculum at FIUBA (`tda/clases/postPRIMERparcial/`), Randomized Algorithms are usually taught across one or two lectures (or distributed across sorting in *AyED* and hashing in *Algo II*), focusing on:
- Randomized Quicksort and Quickselect (expected running times).
- Elementary hashing with chaining and open addressing.
- Occasionally Karger's basic min-cut contraction algorithm.

While these provide good foundational intuition, the standard undergraduate syllabus **omits six essential pillars** of modern randomized algorithm design:

| Omitted Topic in FIUBA TDA | Why the Omission Matters | How `01.09` and Stage 02 Bridge the Gap |
| :--- | :--- | :--- |
| **1. Karger-Stein Fast Contraction ($O(n^2 \log n)$)** | Students learn the basic $O(n^4)$ repetition of Karger's min-cut, missing the recursive branching paradigm that achieves near-quadratic min-cut. | Derived in [`theory/fundamentals.md` §8.4 & §10](theory/fundamentals.md), implemented in [`python/randomized_algorithms.py`](python/randomized_algorithms.py), and solved in Exercise 8. |
| **2. Freivalds' Matrix Verification** | Polynomial checking and verification via random projection are foundational to probabilistic checking, property testing, and interactive proofs. | Derived with error $\le 1/2^k$ in [`theory/fundamentals.md` §8.5 & §10.1](theory/fundamentals.md), implemented, and solved in Exercises 2 and 15. |
| **3. Miller-Rabin Primality & Number-Theoretic Testing** | Primality testing is taught only via trial division or Euler's totient, omitting the algebraic structure of non-trivial square roots of unity in $\mathbf{co\text{-}RP}$. | Derived in [`theory/fundamentals.md` §8.6](theory/fundamentals.md), implemented in Python, and analyzed in Exercise 9. |
| **4. Carter-Wegman 2-Universal Hashing** | Hash tables are taught using ad-hoc modulo arithmetic, leaving students unaware of universal families that provably guarantee $O(1)$ collisions without heuristic assumptions. | Formalized in [`theory/fundamentals.md` §8.7](theory/fundamentals.md), implemented, and analyzed in Exercise 6. |
| **5. The Method of Conditional Expectations** | The bridge between randomized existence proofs and deterministic polynomial algorithms is completely absent from the undergraduate curriculum. | Explored in [`theory/fundamentals.md` §8.8](theory/fundamentals.md), implemented for Max-Cut, and solved in Exercise 10. |
| **6. The Moser-Tardos Algorithmic Lovász Local Lemma** | The Lovász Local Lemma is often considered non-constructive pure mathematics; Moser and Tardos' 2010 constructive algorithm provides a powerful paradigm for constraint satisfaction. | Fully covered in [`theory/fundamentals.md` §8.9](theory/fundamentals.md), implemented in Python, and solved in Exercises 12–13. |
