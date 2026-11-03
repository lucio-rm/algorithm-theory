# Linear Programming — Verified Bibliography (`references.md`)

**Module**: `01.05` — Linear Programming

---

## 1. Foundational & Primary Research Papers

1. **Dantzig, G. B. (1947/1951)**. Maximization of a linear function of variables subject to linear inequalities. In T. C. Koopmans (Ed.), *Activity Analysis of Production and Allocation* (pp. 339–347). John Wiley & Sons.
   - *Contribution*: Introduced the Simplex Algorithm, the foundational edge-walking method for linear programming.
2. **von Neumann, J. (1947)**. *Discussion of a Maximum Problem*. Working paper, Institute for Advanced Study, Princeton.
   - *Contribution*: Established the foundational Duality Theorem of Linear Programming and its connection to two-player zero-sum games.
3. **Hoffman, A. J., & Kruskal, J. B. (1956)**. Integral boundary points of convex polyhedra. In H. W. Kuhn & A. W. Tucker (Eds.), *Linear Inequalities and Related Systems* (Annals of Mathematics Studies No. 38, pp. 223–246). Princeton University Press.
   - *Contribution*: Proved the characterization of Total Unimodularity (TUM) guaranteeing integer extreme points for integer constraints.
4. **Klee, V., & Minty, G. J. (1972)**. How good is the simplex algorithm? In O. Shisha (Ed.), *Inequalities III* (pp. 159–175). Academic Press.
   - *Contribution*: Constructed the deformed hypercube demonstrating that Dantzig's pivot rule requires $2^n - 1$ steps in the worst case.
5. **Bland, R. G. (1977)**. New finite pivoting rules for the simplex method. *Mathematics of Operations Research*, 2(2), 103–107. DOI: `10.1287/moor.2.2.103`.
   - *Contribution*: Formulated the Smallest-Index Rule, mathematically proving termination and preventing cycling in degenerate LPs.
6. **Khachiyan, L. G. (1979)**. A polynomial algorithm in linear programming. *Doklady Akademii Nauk SSSR*, 244(5), 1093–1096. (English translation in *Soviet Mathematics Doklady*, 20, 191–194).
   - *Contribution*: Disproved the conjecture that LP is not in $\mathbf{P}$ by introducing the first polynomial-time algorithm using the Ellipsoid method.
7. **Karmarkar, N. (1984)**. A new polynomial-time algorithm for linear programming. *Combinatorica*, 4(4), 373–395. DOI: `10.1007/BF02579150`.
   - *Contribution*: Introduced the Interior Point Method with projective transformations, achieving polynomial worst-case runtime and practical industrial scalability.
8. **Spielman, D. A., & Teng, S.-H. (2004)**. Smoothed analysis of algorithms: Why the simplex algorithm usually takes polynomial time. *Journal of the ACM*, 51(3), 385–463. DOI: `10.1145/990308.990314`.
   - *Contribution*: Resolved the paradox between exponential worst-case and polynomial practical performance by inventing Smoothed Analysis.

---

## 2. Canonical Textbooks

1. **Bertsimas, D., & Tsitsiklis, J. N. (1997)**. *Introduction to Linear Optimization*. Athena Scientific.
   - The definitive mathematical treatise on polyhedral geometry, simplex tableau mechanics, duality, and interior point methods.
2. **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022)**. *Introduction to Algorithms* (4th ed.), Chapter 29 ("Linear Programming"). MIT Press.
   - Algorithmic introduction to standard and slack forms, simplex pivoting, and duality certificates.
3. **Chvátal, V. (1983)**. *Linear Programming*. W. H. Freeman.
   - Masterful pedagogical guide to duality proofs, complementary slackness, and Beale's cycling counterexamples.
4. **Schrijver, A. (1998)**. *Theory of Linear and Integer Programming*. John Wiley & Sons.
   - Rigorous reference for polyhedral combinatorics, totally unimodular matrices, and Farkas' Lemma.
