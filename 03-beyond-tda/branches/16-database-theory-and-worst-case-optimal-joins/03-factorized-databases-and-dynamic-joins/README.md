# Sub-Branch 16.3: Factorized Databases and Dynamic Query Evaluation

**Parent Branch**: [`../`](../README.md) (Database Theory and Worst-Case Optimal Joins)  
**Classification**: Central Algorithmic Discipline  
**Difficulty**: Level 4 (Advanced Disciplinary Sub-Branch)

---

## 1. Factorized Relational Representations
Standard relational tables store tuples in flat Cartesian format, causing massive redundant duplication when Cartesian products of independent sub-queries arise. **Factorized Databases** (Olteanu & Závodný 2015) represent relational tables as algebraic expressions over union ($\cup$) and product ($\times$) operators.

### 1.1 Factorization Trees (F-trees)
An F-tree determines the hierarchical nesting of attributes. If attributes $B$ and $C$ are conditionally independent given $A$, the join $R(A, B) \bowtie S(A, C)$ factorizes as:
$$\bigcup_{a} \{a\} \times \left( \pi_B(R_a) \times \pi_C(S_a) \right)$$
This yields an exponential compression from $O(N^2)$ flat tuples down to $O(N)$ factorized representation size.

---

## 2. Dynamic Query Evaluation & Incremental Maintenance
When the underlying relations receive streaming insertions ($\Delta R$) or deletions:
- **D-Tree structures** maintain factorized states in time proportional to the fractional margin.
- Counting, aggregation, and linear regression over query results can be executed directly over the factorized representation in $O(|F|)$ time without materializing the flat join output!

---

## 3. Recommended Readings
- Olteanu & Závodný (2015) — *Size Bounds for Factorised Representations of Query Results*. ACM TODS 40(1).
- Bakibayev, Kocisky, Olteanu, Závodný (2013) — *FDB: A Query Engine for Factorised Relational Databases*. VLDB 2013.
- Berkholz, Keppeler, Schweikardt (2017) — *Answering Conjunctive Queries under Updates*. PODS 2017.
