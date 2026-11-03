# Dynamic Programming — Verified Bibliography (`references.md`)

**Module**: `01.04` — Dynamic Programming

---

## 1. Foundational & Primary Research Papers

1. **Bellman, R. (1957)**. *Dynamic Programming*. Princeton University Press.
   - *Contribution*: Established the foundational Principle of Optimality and formal functional equation methodology for sequential decision processes.
2. **Held, M., & Karp, R. M. (1962)**. A dynamic programming approach to sequencing problems. *Journal of the Society for Industrial and Applied Mathematics*, 10(1), 196–210. DOI: `10.1137/0110015`.
   - *Contribution*: Introduced Bitmask Dynamic Programming for the Traveling Salesperson Problem (TSP), establishing the $O(n^2 2^n)$ benchmark.
3. **Levenshtein, V. I. (1966)**. Binary codes capable of correcting deletions, insertions, and reversals. *Soviet Physics Doklady*, 10(8), 707–710.
   - *Contribution*: Formulated Edit Distance and foundational sequence alignment recurrences.
4. **Nussinov, R., & Jacobson, A. B. (1980)**. Fast algorithm for predicting the secondary structure of single-stranded RNA. *Proceedings of the National Academy of Sciences*, 77(11), 6309–6313. DOI: `10.1073/pnas.77.11.6309`.
   - *Contribution*: Established the $O(n^3)$ interval dynamic programming algorithm for RNA secondary structure prediction.
5. **Avidan, S., & Shamir, A. (2007)**. Seam carving for content-aware image resizing. *ACM Transactions on Graphics (SIGGRAPH 2007)*, 26(3), Article 10. DOI: `10.1145/1276377.1276390`.
   - *Contribution*: Applied downward dynamic programming on 2D image energy fields for content-aware media retargeting.
6. **Backurs, A., & Indyk, P. (2015)**. Edit distance cannot be computed in strongly subquadratic time (unless SETH is false). *Proceedings of the 47th Annual ACM Symposium on Theory of Computing (STOC 2015)*, 51–58. DOI: `10.1145/2746539.2746612`.
   - *Contribution*: Established fine-grained conditional hardness proving that $O(n^{2-\epsilon})$ Edit Distance refutes the Strong Exponential Time Hypothesis (SETH).

---

## 2. Canonical Textbooks

1. **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022)**. *Introduction to Algorithms* (4th ed.), Chapter 14 ("Dynamic Programming", pp. 389–436). MIT Press.
   - Definitive coverage of Rod Cutting, Matrix Chain Multiplication, LCS, and Optimal Binary Search Trees.
2. **Kleinberg, J., & Tardos, É. (2005)**. *Algorithm Design*, Chapter 6 ("Dynamic Programming", pp. 251–336). Pearson.
   - Superb pedagogical development of Weighted Interval Scheduling, Segmented Least Squares, Knapsack, Sequence Alignment, and Bellman-Ford shortest paths.
3. **Erickson, J. (2019)**. *Algorithms*, Chapter 3 ("Dynamic Programming"). Independently published (`https://jeffe.cs.illinois.edu/teaching/algorithms/`).
   - Treats Dynamic Programming strictly as memoized recursion on DAGs and details topological orderings.
4. **Dasgupta, S., Papadimitriou, C. H., & Vazirani, U. V. (2006)**. *Algorithms*, Chapter 6 ("Dynamic Programming"). McGraw-Hill.
