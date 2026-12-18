# Divide and Conquer — Verified Bibliography (`references.md`)

**Module**: `01.01` — Divide and Conquer

---

## 1. Foundational & Primary Research Papers

1. **Karatsuba, A., & Ofman, Y. (1962)**. Multiplication of many-digital numbers by automatic computers. *Doklady Akademii Nauk SSSR*, 145(2), 293–294. (English translation in *Soviet Physics Doklady*, 7, 595–596, 1963).
   - *Contribution*: Disproved Kolmogorov's $\Omega(n^2)$ conjecture by reducing 2-limb integer multiplication from 4 products to 3, achieving $\Theta(n^{\log_2 3})$.
2. **Cooley, J. W., & Tukey, J. W. (1965)**. An algorithm for the machine calculation of complex Fourier series. *Mathematics of Computation*, 19(90), 297–301. DOI: `10.1090/S0025-5718-1965-0178586-1`.
   - *Contribution*: Rediscovered and popularized the $\Theta(N \log N)$ radix-2 Fast Fourier Transform via the butterfly decomposition over roots of unity.
3. **Strassen, V. (1969)**. Gaussian elimination is not optimal. *Numerische Mathematik*, 13(4), 354–356. DOI: `10.1007/BF02165411`.
   - *Contribution*: Reduced $2 \times 2$ block matrix multiplication over arbitrary rings to 7 multiplications and 18 additions, achieving $\Theta(n^{\log_2 7}) \approx \Theta(n^{2.8074})$.
4. **Blum, M., Floyd, R. W., Pratt, V., Rivest, R. L., & Tarjan, R. E. (1973)**. Time bounds for selection. *Journal of Computer and System Sciences*, 7(4), 448–461. DOI: `10.1016/S0022-0000(73)80033-9`.
   - *Contribution*: Established deterministic worst-case $\Theta(n)$ selection via the 5-group median-of-medians pivot and $T(n) \le T(n/5) + T(7n/10) + O(n)$.
5. **Bentley, J. L., & Shamos, M. I. (1976)**. Divide-and-conquer in multidimensional space. *Proceedings of the 8th Annual ACM Symposium on Theory of Computing (STOC 1976)*, 220–230. DOI: `10.1145/800113.803652`.
   - *Contribution*: Established the $\Theta(n \log n)$ closest pair algorithm in $\mathbb{R}^2$ and the slab-packing technique in $\mathbb{R}^d$.
6. **Bentley, J. L., Haken, D., & Saxe, J. B. (1980)**. A general method for solving divide-and-conquer recurrences. *ACM SIGACT News*, 12(3), 36–44. DOI: `10.1145/1008861.1008865`.
   - *Contribution*: Formulated the unified Master Theorem for $T(n) = aT(n/b) + f(n)$.
7. **Akra, M., & Bazzi, L. (1998)**. On the solution of linear recurrence equations. *Computational Optimization and Applications*, 10(2), 195–210. DOI: `10.1023/A:1018373005182`.
   - *Contribution*: Generalized the Master Theorem to unbalanced recurrences $T(x) = \sum a_i T(\alpha_i x + h_i(x)) + f(x)$ via the characteristic exponent $\sum a_i \alpha_i^p = 1$.
8. **Harvey, D., & van der Hoeven, J. (2021)**. Integer multiplication in time $O(n \log n)$. *Annals of Mathematics*, 193(2), 563–617. DOI: `10.4007/annals.2021.193.2.4`.
   - *Contribution*: Achieved the long-conjectured Schönhage–Strassen $O(n \log n)$ bit-complexity bound for integer multiplication via multidimensional FFTs.
9. **Alman, J., Duan, R., Williams, V. V., Xu, Y., Xu, Z., & Zhou, R. (2025)**. More asymmetry yields faster matrix multiplication. *Proceedings of the 2025 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2025)*.
   - *Contribution*: Improved the laser method to bound the matrix multiplication exponent to $\omega < 2.371339$.

---

## 2. Canonical Textbooks

1. **Kleinberg, J., & Tardos, É. (2005)**. *Algorithm Design*, Chapter 5 ("Divide and Conquer", pp. 209–250). Pearson.
2. **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022)**. *Introduction to Algorithms* (4th ed.), Chapter 4 ("Divide-and-Conquer"), Chapter 9 ("Medians and Order Statistics"), and Chapter 30 ("Polynomials and the FFT"). MIT Press.
3. **Erickson, J. (2019)**. *Algorithms*, Chapter 1 ("Recursion"). Independently published (`https://jeffe.cs.illinois.edu/teaching/algorithms/`).
4. **Dasgupta, S., Papadimitriou, C. H., & Vazirani, U. V. (2006)**. *Algorithms*, Chapter 2 ("Divide-and-Conquer Algorithms", including FFT). McGraw-Hill.
