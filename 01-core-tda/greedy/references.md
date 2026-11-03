# Greedy Algorithms — Verified Bibliography (`references.md`)

**Module**: `01.02` — Greedy Algorithms

---

## 1. Foundational & Primary Research Papers

1. **Huffman, D. A. (1952)**. A method for the construction of minimum-redundancy codes. *Proceedings of the IRE*, 40(9), 1098–1101. DOI: `10.1109/JRPROC.1952.1071011`.
   - *Contribution*: Established the optimal bottom-up prefix-free binary coding tree algorithm merging the two least frequent nodes.
2. **Kruskal, J. B. (1956)**. On the shortest spanning subtree of a graph and the traveling salesman problem. *Proceedings of the American Mathematical Society*, 7(1), 48–50. DOI: `10.1090/S0002-9939-1956-0078686-7`.
   - *Contribution*: Introduced the edge-sorting greedy algorithm for Minimum Spanning Trees using acyclic forest maintenance.
3. **Prim, R. C. (1957)**. Shortest connection networks and some generalizations. *Bell System Technical Journal*, 36(6), 1389–1401. DOI: `10.1002/j.1538-7305.1957.tb01515.x`.
   - *Contribution*: Formulated the vertex-growing MST algorithm with priority queue relaxation (originally discovered by Jarník in 1930).
4. **Dijkstra, E. W. (1959)**. A note on two problems in connexion with graphs. *Numerische Mathematik*, 1(1), 269–271. DOI: `10.1007/BF01386390`.
   - *Contribution*: Designed the greedy shortest path tree algorithm for non-negative edge weights and an alternative MST construction.
5. **Belady, L. A. (1966)**. A study of replacement algorithms for a virtual-storage computer. *IBM Systems Journal*, 5(2), 78–101. DOI: `10.1147/sj.52.0078`.
   - *Contribution*: Proved that the Farthest-in-Future (MIN) page eviction rule minimizes cache misses in offline paging.
6. **Edmonds, J. (1971)**. Matroids and the greedy algorithm. *Mathematical Programming*, 1(1), 127–136. DOI: `10.1007/BF01584082`.
   - *Contribution*: Proved the exact characterization of greedy optimality: an independence system admits optimal greedy solutions for all linear objective functions if and only if it is a matroid.
7. **Chvátal, V. (1979)**. A greedy heuristic for the set-covering problem. *Mathematics of Operations Research*, 4(3), 233–235. DOI: `10.1287/moor.4.3.233`.
   - *Contribution*: Proved the $H_n = \sum_{i=1}^n \frac{1}{i} \le \ln n + 1$ approximation bound for the greedy set cover algorithm.
8. **Feige, U. (1998)**. A threshold of $\ln n$ for approximating set cover. *Journal of the ACM*, 45(4), 634–652. DOI: `10.1145/285055.285059`.
   - *Contribution*: Proved that unless $\text{NP} \subseteq \text{DTIME}(n^{O(\log \log n)})$, no polynomial-time algorithm can approximate Set Cover within $(1 - \epsilon)\ln n$, establishing that greedy is strictly optimal up to lower-order terms.

---

## 2. Canonical Textbooks

1. **Kleinberg, J., & Tardos, É. (2005)**. *Algorithm Design*, Chapter 4 ("Greedy Algorithms", pp. 115–182). Pearson.
   - Comprehensive exposition of Greedy Stays Ahead, Exchange Arguments, Interval Scheduling/Partitioning, Caching, and MSTs.
2. **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022)**. *Introduction to Algorithms* (4th ed.), Chapter 15 ("Greedy Algorithms") and Chapter 21 ("Minimum Spanning Trees"). MIT Press.
   - Rigorous treatment of Matroid theory, Huffman trees, fractional knapsack, and task scheduling.
3. **Erickson, J. (2019)**. *Algorithms*, Chapter 4 ("Greedy Algorithms"). Independently published (`https://jeffe.cs.illinois.edu/teaching/algorithms/`).
   - Elegant structural exchange arguments and clear distinctions between greedy choices and dynamic programming.
4. **Korte, B., & Vygen, J. (2018)**. *Combinatorial Optimization: Theory and Algorithms* (6th ed.), Chapter 13 ("Matroids"). Springer.
   - Advanced polyhedral and structural treatment of matroids, matroid intersection, and greedy optimization.
