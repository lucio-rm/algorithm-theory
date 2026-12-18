# Backtracking & State-Space Search — Verified Bibliography (`references.md`)

**Module**: `01.03` — Backtracking

---

## 1. Foundational & Primary Research Papers

1. **Golomb, S. W., & Baumert, L. D. (1965)**. Backtrack programming. *Journal of the ACM*, 12(4), 516–524. DOI: `10.1145/321296.321300`.
   - *Contribution*: Formulated the general mathematical framework of backtrack programming and state-space pruning.
2. **Land, A. H., & Doig, A. G. (1960)**. An automatic method of solving discrete programming problems. *Econometrica*, 28(3), 497–520. DOI: `10.2307/1907643`.
   - *Contribution*: Introduced the original Branch-and-Bound method for discrete and mixed-integer linear programming.
3. **Held, M., & Karp, R. M. (1970)**. The traveling-salesman problem and minimum spanning trees. *Operations Research*, 18(6), 1138–1162. DOI: `10.1287/opre.18.6.1138`.
   - *Contribution*: Introduced the 1-tree relaxation and subgradient optimization for sharp lower bounds in TSP branch-and-bound.
4. **Knuth, D. E. (2000)**. Dancing links. *Millennial Perspectives in Computer Science*, 187–214. arXiv: `cs/0011047`.
   - *Contribution*: Formulated Algorithm X and the circular 2D doubly linked list technique (Dancing Links) for exact cover and polyomino tiling.
5. **Bitner, J. R., & Reingold, E. M. (1975)**. Backtrack programming techniques. *Communications of the ACM*, 18(11), 651–656. DOI: `10.1145/361219.361224`.
   - *Contribution*: Analyzed bit manipulation, macro-processing, and non-chronological search techniques.
6. **Haralick, R. M., & Elliott, G. L. (1980)**. Increasing tree search efficiency for constraint satisfaction problems. *Artificial Intelligence*, 14(3), 263–313. DOI: `10.1016/0004-3702(80)90051-X`.
   - *Contribution*: Formalized Forward Checking, the Fail-First Principle, and the Minimum Remaining Values (MRV) heuristic.
7. **Marques-Silva, J. P., & Sakallah, K. A. (1999)**. GRASP: A search algorithm for propositional satisfiability. *IEEE Transactions on Computers*, 48(5), 500–510. DOI: `10.1109/12.769433`.
   - *Contribution*: Pioneer of Conflict-Driven Clause Learning (CDCL), lifting backtracking with clause learning and backjumping.

---

## 2. Canonical Textbooks

1. **Russell, S., & Norvig, P. (2020)**. *Artificial Intelligence: A Modern Approach* (4th ed.), Chapter 6 ("Constraint Satisfaction Problems"). Pearson.
   - Definitive guide to CSPs, MRV, Degree heuristic, LCV, AC-3 arc consistency, and forward checking.
2. **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022)**. *Introduction to Algorithms* (4th ed.), Chapter 34 ("NP-Completeness"). MIT Press.
3. **Erickson, J. (2019)**. *Algorithms*, Chapter 2 ("Backtracking"). Independently published (`https://jeffe.cs.illinois.edu/teaching/algorithms/`).
   - Clear treatment of recursive state restoration and tree exploration invariants.
4. **Korte, B., & Vygen, J. (2018)**. *Combinatorial Optimization: Theory and Algorithms* (6th ed.), Chapter 21 ("Branch-and-Bound and Cutting Planes"). Springer.
   - Rigorous polyhedral and operational treatment of branch-and-bound for discrete optimization.
