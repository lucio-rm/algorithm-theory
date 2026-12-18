# Sub-Branch 21.1 — Lexical Retrieval, Okapi BM25, and Dynamic Pruning (WAND & Block-Max WAND)

> **Parent Treatise**: [Branch 21 Monograph](../README.md)  
> **Companion Module**: [`ir_and_vector_search.py`](../ir_and_vector_search.py) (`InvertedBM25Index`, `Posting`, `PostingBlock`, `SearchStats`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) (Exercises 1–2) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Keyword search engines serve top-$k$ documents over corpora of $N \sim 10^{9}$ documents in milliseconds. Scanning every document linearly takes $\Theta(N)$ time, while storing an **inverted index** maps each vocabulary term $t$ to a sorted list of document IDs $\mathcal{L}(t)$ containing $t$. Even so, a common query word such as `"algorithm"` or `"search"` can appear in tens of millions of documents, so scoring every posting in $\bigcup_{t \in Q} \mathcal{L}(t)$ exhaustively—known as full Document-at-a-Time (DAAT) or Term-at-a-Time (TAAT) evaluation—remains far too slow under tight tail-latency budgets.

**Exact dynamic pruning** solves this without sacrificing even a single bit of ranking exactness:

1. **Okapi BM25 Saturation**: Instead of letting a term repeated $100$ times in a document dominate the score linearly (as raw TF-IDF does), BM25 models diminishing returns via a concave rational saturation curve bounded above by $k_1 + 1$, normalized against document length.
2. **WAND (Weak AND)**: Stores one global maximum score $U_t = \max_{d \in \mathcal{L}(t)} s(t, d)$ per query term. If the sum of $U_t$ across all query terms whose cursors point at or before a candidate document $d$ already falls below the $k$-th best score $\theta$ found so far, document $d$ cannot possibly enter the top-$k$, allowing the cursor to leap forward past $d$.
3. **Block-Max WAND (BMW)**: Global maxima $U_t$ are often inflated by one outlier document in a million. Partitioning $\mathcal{L}(t)$ into compressed blocks of $B$ postings and storing each block's local maximum $U_{t,b}$ lets the engine skip entire blocks whenever local upper bounds fall short of $\theta$.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathcal{D} = \{d_0, \dots, d_{N-1}\}$ | Corpus of $N$ tokenized documents with lengths $\lvert d_i \rvert \in \mathbb{Z}_{\ge 0}$ and mean length $\operatorname{avgdl} = \frac{1}{N}\sum_{i=0}^{N-1} \lvert d_i \rvert$. |
| $\operatorname{tf}(t, d)$, $\operatorname{df}(t)$ | Term frequency of $t$ in document $d$; document frequency $\lvert \{d \in \mathcal{D} : \operatorname{tf}(t, d) > 0\} \rvert$. |
| $k_1 \ge 0,\; b \in [0, 1]$ | BM25 term-saturation slope ($k_1 \approx 1.2$) and length-normalization interpolation weight ($b \approx 0.75$). |
| $s(t, d) \ge 0$ | Non-negative additive score contribution of term $t$ to document $d$. |
| $U_t = \max_{d \in \mathcal{L}(t)} s(t, d)$ | Global term upper bound for posting list $\mathcal{L}(t)$. |
| $\mathcal{B}_{t,j},\; U_{t,j},\; \operatorname{maxdoc}(\mathcal{B}_{t,j})$ | $j$-th contiguous block of $\le B$ postings in $\mathcal{L}(t)$, its local score ceiling $\max_{d \in \mathcal{B}_{t,j}} s(t,d)$, and largest document ID in the block. |
| $\theta \in \mathbb{R}_{\ge 0}$ | Dynamic top-$k$ threshold (minimum score currently in the $k$-element min-heap; $-\infty$ while heap size $< k$). |

- **Okapi BM25 Score (Robertson–Zaragoza 2009)**: With non-negative smoothed Robertson–Sparck Jones weight $\operatorname{IDF}(t) = \ln\!\left(1 + \frac{N - \operatorname{df}(t) + 0.5}{\operatorname{df}(t) + 0.5}\right)$ and length factor $K(d) = k_1\big(1 - b + b \cdot \frac{|d|}{\operatorname{avgdl}}\big)$,
  $$\operatorname{BM25}(Q, d) = \sum_{t \in Q} q_{\text{tf}}(t) \cdot s(t, d), \qquad s(t, d) = \operatorname{IDF}(t) \cdot \frac{\operatorname{tf}(t, d)(k_1 + 1)}{\operatorname{tf}(t, d) + K(d)}.$$
- **Exact Top-$k$ Retrieval Problem**: Return the $k$ documents $d \in \mathcal{D}$ maximizing $\operatorname{BM25}(Q, d)$ (breaking ties deterministically by smaller `doc_id`), producing outputs *identical* to exhaustive evaluation while minimizing decoded postings.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. BM25 Concavity, Saturation Ceiling, and Monotonicity
1. For fixed $K(d) > 0$, set $g(x) = \frac{x(k_1 + 1)}{x + K(d)} = (k_1 + 1)\big(1 - \frac{K(d)}{x + K(d)}\big)$ for $x \ge 0$.
2. Differentiating twice gives $g'(x) = \frac{(k_1 + 1)K(d)}{(x + K(d))^2} > 0$ and $g''(x) = -\frac{2(k_1 + 1)K(d)}{(x + K(d))^3} < 0$. Hence $s(t, d)$ is strictly increasing and strictly concave in $\operatorname{tf}(t, d)$, modeling diminishing marginal evidence per repeated occurrence.
3. Taking $x \to \infty$ gives $\sup_{\operatorname{tf}} s(t, d) = (k_1 + 1)\operatorname{IDF}(t) < \infty$, guaranteeing a finite global upper bound $U_t$ even before examining corpus outliers.

### B. Exactness Invariant of WAND and Block-Max WAND (Broder et al. 2003; Ding & Suel 2011)
**Theorem**: *For any query $Q$ with non-negative term weights $q_{\text{tf}}(t) s(t, d) \ge 0$, both WAND and Block-Max WAND return the exact top-$k$ documents matching exhaustive scoring.*

**Step-by-Step Proof**:
1. *Pivot Invariant*: At the start of each iteration, active posting cursors are ordered by current document ID: $c_0.\text{doc} \le c_1.\text{doc} \le \dots \le c_{m-1}.\text{doc}$. Because every posting list is sorted strictly ascending, for any document $d$ with $d < c_i.\text{doc}$, cursor $i$ cannot contain $d$, so $s(t_i, d) = 0$.
2. *WAND Skip Safety*: Let $p$ be the smallest index satisfying $\sum_{i=0}^{p} q_i U_{t_i} \ge \theta$, and let $d_{\text{piv}} = c_p.\text{doc}$. Any document $d$ with $\min_i c_i.\text{doc} \le d < d_{\text{piv}}$ can only appear in lists $i \in \{0, \dots, p-1\}$ (since $c_i.\text{doc} \ge d_{\text{piv}} > d$ for all $i \ge p$). Because $s(t_i, d) \le U_{t_i}$ and $p$ is minimal,
   $$\operatorname{BM25}(Q, d) \le \sum_{i=0}^{p-1} q_i U_{t_i} < \theta.$$
   Therefore no skipped document $d < d_{\text{piv}}$ can surpass or enter the top-$k$ heap, and advancing any cursor $i < p$ to the first posting $\ge d_{\text{piv}}$ preserves all top-$k$ candidates.
3. *Block-Max Refinement*: If $\sum_{i=0}^{p} q_i U_{t_i} \ge \theta$ triggers a pivot $d_{\text{piv}}$, let $b(i, d_{\text{piv}})$ be the unique block in list $i$ whose ID interval could cover $d_{\text{piv}}$ (contributing $U_{t_i, b(i, d_{\text{piv}})}$ if $d_{\text{piv}} \in [\text{first}(b), \operatorname{maxdoc}(b)]$, or $0$ if $d_{\text{piv}}$ falls in a gap before the block). Every document $d \in [d_{\text{piv}}, \min_{i \le p} \operatorname{maxdoc}(b(i, d_{\text{piv}}))]$ satisfies:
   $$\operatorname{BM25}(Q, d) \le \sum_{i : c_i.\text{doc} \le d_{\text{piv}}} q_i U_{t_i, b(i, d_{\text{piv}})} + \mathbf{1}[d > d_{\text{piv}}] \sum_{i : c_i.\text{doc} > d_{\text{piv}} \land b(i, d) \text{ overlaps } d} q_i U_{t_i, b(i, d)}.$$
   At $d = d_{\text{piv}}$, no list with $c_i.\text{doc} > d_{\text{piv}}$ contains $d_{\text{piv}}$, so if $\sum_{i : c_i.\text{doc} \le d_{\text{piv}}} q_i U_{t_i, b(i, d_{\text{piv}})} < \theta$, then $\operatorname{BM25}(Q, d_{\text{piv}}) < \theta$ unconditionally; moreover, across $[d_{\text{piv}}, \min(\min_{i \le p} \operatorname{maxdoc}(b_i),\, c_{p+1}.\text{doc} - 1)]$, every active list's upper bound remains unchanged and strictly $< \theta$, letting BMW jump directly past $\min(\min_{i \le p} \operatorname{maxdoc}(b_i) + 1,\; c_{p+1}.\text{doc})$ with zero posting decodes inside those blocks. $\blacksquare$

---

## 4. Worked Numerical Trace

### Trace A — Exact Okapi BM25 Arithmetic
Consider $N = 4$ documents with $k_1 = 1.2$, $b = 0.75$:
- $d_0 = [\text{"graph"}, \text{"search"}, \text{"graph"}, \text{"index"}]$ ($|d_0| = 4$)
- $d_1 = [\text{"vector"}, \text{"search"}, \text{"lsh"}, \text{"index"}]$ ($|d_1| = 4$)
- $d_2 = [\text{"graph"}, \text{"bm25"}, \text{"wand"}, \text{"block"}, \text{"search"}, \text{"prune"}, \text{"graph"}, \text{"index"}]$ ($|d_2| = 8$)
- $d_3 = [\text{"wand"}, \text{"index"}, \text{"bm25"}, \text{"prune"}]$ ($|d_3| = 4$)

Mean length is $\operatorname{avgdl} = \frac{4 + 4 + 8 + 4}{4} = 5.0$. Length normalizers $K(d) = 1.2(0.25 + 0.75 \cdot |d|/5)$ evaluate to $K(d_0) = K(d_1) = K(d_3) = 1.02$ and $K(d_2) = 1.74$. For query $Q = (\text{"graph"}, \text{"wand"})$:
- $\operatorname{df}(\text{graph}) = 2 \implies \operatorname{IDF}(\text{graph}) = \ln(1 + \frac{4 - 2 + 0.5}{2 + 0.5}) = \ln 2 \approx 0.69315$.
  - $s(\text{graph}, d_0) = 0.69315 \cdot \frac{2 \cdot 2.2}{2 + 1.02} = 0.69315 \cdot 1.45695 \approx 1.00988$.
  - $s(\text{graph}, d_2) = 0.69315 \cdot \frac{2 \cdot 2.2}{2 + 1.74} = 0.69315 \cdot 1.17647 \approx 0.81547$.
- $\operatorname{df}(\text{wand}) = 2 \implies \operatorname{IDF}(\text{wand}) = \ln 2 \approx 0.69315$.
  - $s(\text{wand}, d_2) = 0.69315 \cdot \frac{1 \cdot 2.2}{1 + 1.74} = 0.55654$, $\quad s(\text{wand}, d_3) = 0.69315 \cdot \frac{1 \cdot 2.2}{1 + 1.02} = 0.75491$.

Thus $\operatorname{BM25}(Q, d_2) = 0.81547 + 0.55654 = 1.37201$ beats single-term matches $d_0$ ($1.00988$) and $d_3$ ($0.75491$).

### Trace B — Block-Max WAND Skipping Where WAND Fails
Suppose top-$1$ threshold is already $\theta = 2.0$, and three query terms have global upper bounds $U_A = 1.8$, $U_B = 1.6$, $U_C = 1.5$. At the current step:
- Cursors stand at $c_A.\text{doc} = 10$, $c_B.\text{doc} = 10$, $c_C.\text{doc} = 45$.
- **WAND**: Checks $U_A + U_B = 3.4 \ge 2.0$, picks pivot $d_{\text{piv}} = 10$, and **must decompress and score** doc $10$ in lists $A$ and $B$.
- **Block-Max WAND**: Checks block ceilings around doc $10$, finding $U_{A,b} = 0.7$ ($\operatorname{maxdoc} = 30$) and $U_{B,b} = 0.9$ ($\operatorname{maxdoc} = 28$). Their sum is $0.7 + 0.9 = 1.6 < 2.0 = \theta$! BMW **skips doc $10$ completely** and jumps forward to $\min(28 + 1, 30 + 1, 45) = 29$ with zero posting decodes in $[10, 28]$.

---

## 5. Algorithm Construction & Complexity Comparison Table

| Method | Time Per Query | Auxiliary Space | Exactness | Bottleneck Mechanism |
| :--- | :--- | :--- | :--- | :--- |
| **Exhaustive TAAT / DAAT** | $\Theta\!\left(\sum_{t \in Q} \lvert \mathcal{L}(t) \rvert\right)$ | $O(N)$ (TAAT) or $O(\lvert Q \rvert + k)$ (DAAT) | Exact | Decodes all postings of high-$\operatorname{df}$ terms |
| **WAND (Broder et al. 2003)** | $O\!\left(\sum_{t \in Q} \text{visited}(t) \log \lvert Q \rvert\right)$ | $O(\lvert Q \rvert + k)$ | Exact | Global outlier $U_t$ inflates pivot frequency |
| **Block-Max WAND (Ding & Suel 2011)** | Sublinear in $\sum \lvert \mathcal{L}(t) \rvert$; skips blocks in $O(1)$ per block | $O(\lvert Q \rvert + k + \sum \lvert \mathcal{L}(t) \rvert/B)$ metadata | Exact | Block size $B \in [64, 128]$ trades metadata vs skip granularity |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Negative IDF Under Classic Robertson–Sparck Jones Formula**: The unsmoothed formula $\ln\frac{N - \operatorname{df}(t) + 0.5}{\operatorname{df}(t) + 0.5}$ turns negative whenever $\operatorname{df}(t) > N/2$, breaking the non-negativity invariant $s(t, d) \ge 0$ required by WAND/BMW upper bounds. `InvertedBM25Index` uses the smoothed $\ln(1 + \frac{N - \operatorname{df}(t) + 0.5}{\operatorname{df}(t) + 0.5}) > 0$ guarantee.
2. **Missing Tie-Breaker Consistency**: If two documents tie at score $\theta$, storing `(score, doc_id)` in a min-heap breaks ties against smaller `doc_id` inconsistently with descending sort. `InvertedBM25Index` stores `(score, -doc_id)` in `top_heap` and checks `ub_sum + 1e-12 >= threshold` so `search_exhaustive`, `search_wand`, and `search_bmw` match identically.
3. **Oversized Blocks ($B \to |\mathcal{L}(t)|$)**: Setting $B$ too large degenerates BMW back to WAND because each block maximum equals the global maximum $U_t$.
4. **Python Correspondence**: Inspect `InvertedBM25Index.build`, `.search_exhaustive`, `.search_wand`, and `.search_bmw` in [`ir_and_vector_search.py`](../ir_and_vector_search.py).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Related Branches**: [`../README.md`](../README.md) | [`../exercises/problems.md`](../exercises/problems.md) (Exercises 1–2) | [`01-core-tda/greedy`](../../../../01-core-tda/greedy/README.md) (heap-based selection invariants).
- **Verified References**: Robertson & Zaragoza (2009, `robertson2009probabilistic`, DOI `10.1561/1500000019`); Ding & Suel (2011, `ding2011faster`, DOI `10.1145/2009916.2010048`).
- **Mastery Check**:
  - [ ] Prove BM25 term-saturation concavity ($g''(\operatorname{tf}) < 0$) and bounded limit $(k_1 + 1)\operatorname{IDF}(t)$.
  - [ ] Prove why WAND never skips a top-$k$ document when $s(t, d) \ge 0$ and cursors are sorted by `doc_id`.
  - [ ] Construct a concrete block layout where WAND evaluates a pivot while Block-Max WAND skips the entire block.
  - [ ] Run [`ir_and_vector_search.py`](../ir_and_vector_search.py) and verify exact top-$k$ equivalence across `search_exhaustive`, `search_wand`, and `search_bmw`.
