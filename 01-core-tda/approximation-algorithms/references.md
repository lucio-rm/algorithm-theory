# Approximation Algorithms — Verified Bibliography (`references.md`)

**Module**: `01.08` — Approximation Algorithms

---

## 1. Foundational & Primary Research Papers

1. **Graham, R. L. (1966)**. Bounds for certain multiprocessing anomalies. *Bell System Technical Journal*, 45(9), 1563–1581. DOI: `10.1002/j.1538-7305.1966.tb01709.x`.
   - *Contribution*: The pioneer paper of approximation algorithms, establishing the $(2 - 1/m)$ list scheduling bound.
2. **Graham, R. L. (1969)**. Bounds on multiprocessing timing anomalies. *SIAM Journal on Applied Mathematics*, 17(2), 416–429. DOI: `10.1137/0117039`.
   - *Contribution*: Proved the $(4/3 - 1/(3m))$ bound for Longest Processing Time (LPT) scheduling.
3. **Johnson, D. S. (1974)**. Approximation algorithms for combinatorial problems. *Journal of Computer and System Sciences*, 9(3), 256–278. DOI: `10.1016/S0022-0000(74)80044-9`.
   - *Contribution*: Early systematic study of approximation ratios for Set Cover, Vertex Cover, and Max-Cut.
4. **Ibarra, O. H., & Kim, C. E. (1975)**. Fast approximation algorithms for the knapsack and related problems. *Journal of the ACM*, 22(4), 463–468. DOI: `10.1145/321906.321909`.
   - *Contribution*: Introduced the first Fully Polynomial-Time Approximation Scheme (FPTAS) via value scaling.
5. **Christofides, N. (1976)**. *Worst-case analysis of a new heuristic for the travelling salesman problem*. Technical Report 388, Graduate School of Industrial Administration, Carnegie-Mellon University.
   - *Contribution*: Established the celebrated $3/2$-approximation algorithm for Metric TSP using MST and minimum-weight perfect matching.
6. **Chvátal, V. (1979)**. A greedy heuristic for the set-covering problem. *Mathematics of Operations Research*, 4(3), 233–235. DOI: `10.1287/moor.4.3.233`.
   - *Contribution*: Established the $H_n = \sum 1/i$ logarithmic approximation bound for Greedy Set Cover.
7. **Gonzalez, T. F. (1985)**. Clustering to minimize the maximum intercluster distance. *Theoretical Computer Science*, 38, 293–306. DOI: `10.1016/0304-3975(85)90224-5`.
   - *Contribution*: Developed the 2-approximation farthest-first traversal for metric $k$-center.
8. **Goemans, M. X., & Williamson, D. P. (1995)**. Improved approximation algorithms for maximum cut and satisfiability problems using semidefinite programming. *Journal of the ACM*, 42(6), 1115–1145. DOI: `10.1145/227683.227684`.
   - *Contribution*: Introduced semidefinite programming (SDP) relaxations and random hyperplane rounding, achieving the $0.87856$ bound for Max-Cut.
9. **Arora, S., Lund, C., Motwani, R., Sudan, M., & Szegedy, M. (1998)**. Proof verification and the hardness of approximation problems. *Journal of the ACM*, 45(3), 501–555. DOI: `10.1145/278298.278306`.
   - *Contribution*: The PCP Theorem, establishing the foundations of modern inapproximability.
10. **Håstad, J. (2001)**. Some optimal inapproximability results. *Journal of the ACM*, 48(4), 798–859. DOI: `10.1145/502090.502098`.
    - *Contribution*: Proved the $7/8$ optimal inapproximability bound for MAX-3SAT.
11. **Khot, S. (2002)**. On the power of unique 2-prover 1-round games. *Proceedings of the 34th Annual ACM Symposium on Theory of Computing (STOC 2002)*, 767–775. DOI: `10.1145/509907.510017`.
    - *Contribution*: Formulated the Unique Games Conjecture (UGC).
12. **Dinur, I., & Safra, S. (2005)**. On the hardness of approximating minimum vertex cover. *Annals of Mathematics*, 162(1), 439–485. DOI: `10.4007/annals.2005.162.439`.
    - *Contribution*: Established the unconditional $1.3606$ NP-hardness threshold for Vertex Cover.

---

## 2. Canonical Textbooks

1. **Vazirani, V. V. (2001)**. *Approximation Algorithms*. Springer. DOI: `10.1007/978-3-662-04565-7`.
2. **Williamson, D. P., & Shmoys, D. B. (2011)**. *The Design of Approximation Algorithms*. Cambridge University Press. DOI: `10.1017/CBO9780511921117`.
3. **Kleinberg, J., & Tardos, É. (2005)**. *Algorithm Design*, Chapter 11 ("Approximation Algorithms"). Pearson.
4. **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022)**. *Introduction to Algorithms* (4th ed.), Chapter 35 ("Approximation Algorithms"). MIT Press.
