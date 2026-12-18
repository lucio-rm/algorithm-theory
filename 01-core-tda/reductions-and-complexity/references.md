# Reductions and Complexity — Verified Bibliography (`references.md`)

**Module**: `01.07` — Reductions and Computational Complexity

---

## 1. Foundational & Primary Research Papers

1. **Turing, A. M. (1936)**. On computable numbers, with an application to the Entscheidungsproblem. *Proceedings of the London Mathematical Society*, 2(42), 230–265.
   - *Contribution*: Defined the Turing Machine model of computation and proved the undecidability of the Halting Problem via diagonalization.
2. **Cook, S. A. (1971)**. The complexity of theorem-proving procedures. *Proceedings of the 3rd Annual ACM Symposium on Theory of Computing (STOC 1971)*, 151–158. DOI: `10.1145/800157.805047`.
   - *Contribution*: Introduced the class NP, polynomial-time reductions, and proved that Boolean Satisfiability (SAT) is NP-complete.
3. **Levin, L. A. (1973)**. Universal search problems. *Problemy Peredachi Informatsii*, 9(3), 56–60. (English translation in *Problems of Information Transmission*, 9(3), 265–266).
   - *Contribution*: Independently discovered NP-completeness and formulated search problems with efficient verification.
4. **Karp, R. M. (1972)**. Reducibility among combinatorial problems. In R. E. Miller & J. W. Thatcher (Eds.), *Complexity of Computer Computations* (pp. 85–103). Plenum Press. DOI: `10.1007/978-1-4684-2001-2_9`.
   - *Contribution*: The foundational paper establishing the web of 21 canonical NP-complete problems (including 3-SAT, Clique, Vertex Cover, Set Cover, Hamiltonian Cycle, and Subset Sum).
5. **Ladner, R. E. (1975)**. On the structure of polynomial time reducibility. *Journal of the ACM*, 22(1), 155–171. DOI: `10.1145/321864.321877`.
   - *Contribution*: Proved that if $\mathbf{P} \neq \mathbf{NP}$, there exist NP-intermediate problems that are neither in $\mathbf{P}$ nor NP-complete.
6. **Baker, T., Gill, J., & Solovay, R. (1975)**. Relativizations of the $\mathcal{P} =? \mathcal{NP}$ question. *SIAM Journal on Computing*, 4(4), 431–442. DOI: `10.1137/0204037`.
   - *Contribution*: Established the Relativization Barrier by constructing oracles $A, B$ with $\mathbf{P}^A = \mathbf{NP}^A$ and $\mathbf{P}^B \neq \mathbf{NP}^B$.
7. **Impagliazzo, R., Paturi, R., & Zane, F. (2001)**. Which problems have strongly exponential complexity? *Journal of Computer and System Sciences*, 63(4), 512–530. DOI: `10.1006/jcss.2001.1774`.
   - *Contribution*: Formulated the Exponential Time Hypothesis (ETH) and the Sparsification Lemma.

---

## 2. Canonical Textbooks

1. **Garey, M. R., & Johnson, D. S. (1979)**. *Computers and Intractability: A Guide to the Theory of NP-Completeness*. W. H. Freeman.
2. **Sipser, M. (2012)**. *Introduction to the Theory of Computation* (3rd ed.), Chapter 7 ("Time Complexity") and Chapter 8 ("Space Complexity"). Cengage Learning.
3. **Arora, S., & Barak, B. (2009)**. *Computational Complexity: A Modern Approach*, Chapter 2 ("NP and NP completeness") and Chapter 3 ("Diagonalization"). Cambridge University Press.
4. **Kleinberg, J., & Tardos, É. (2005)**. *Algorithm Design*, Chapter 8 ("NP and Computational Intractability"). Pearson.
5. **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022)**. *Introduction to Algorithms* (4th ed.), Chapter 34 ("NP-Completeness"). MIT Press.
