# Information Retrieval, Metric Indexing & Vector Search — Complete Solutions (`solutions.md`)

**Branch**: `03-beyond-tda/branches/21-information-retrieval-and-vector-search`  
**Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and runnable Python verifications for all 15 problems across Levels 0–6 (`#solution-1` through `#solution-15`).

---

## Level 0 — Foundational Mechanics & Traces

<a id="solution-1"></a>
### Solution 1: Okapi BM25 Term Saturation, Concavity, and Length Normalization
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Strict monotonicity, concavity, saturation bound $(k_1+1)\operatorname{IDF}(t)$, and exact 4-document BM25 scores verified.

#### 1. Mathematical Derivation & Proof
1. **Derivatives & Saturation Limit**: Write $s(x) = \operatorname{IDF}(t)(k_1 + 1)\left(1 - \frac{K(d)}{x + K(d)}\right)$ for $x = \operatorname{tf}(t, d) \ge 0$ and $K(d) > 0$. Differentiating gives:
   $$s'(x) = \operatorname{IDF}(t)\frac{(k_1 + 1)K(d)}{(x + K(d))^2} > 0, \qquad s''(x) = -\operatorname{IDF}(t)\frac{2(k_1 + 1)K(d)}{(x + K(d))^3} < 0.$$
   As $x \to \infty$, $\frac{K(d)}{x + K(d)} \to 0$, so $\sup_{x \ge 0} s(x) = (k_1 + 1)\operatorname{IDF}(t)$.
2. **Non-Negativity for WAND**: When $\operatorname{df}(t) > N/2$, $\frac{N - \operatorname{df}(t) + 0.5}{\operatorname{df}(t) + 0.5} < 1$, making the unsmoothed logarithm negative. Smoothed $\operatorname{IDF}(t) = \ln(1 + \frac{N - \operatorname{df}(t) + 0.5}{\operatorname{df}(t) + 0.5}) > 0$ ensures $s(t, d) \ge 0$ so partial term upper bounds remain valid upper bounds on total document score.
3. **4-Document Corpus Trace**: With $N = 4, \operatorname{avgdl} = 5.0$, $\operatorname{IDF}(\text{graph}) = \operatorname{IDF}(\text{wand}) = \ln 2 \approx 0.693147$:
   - $\operatorname{BM25}(Q, d_2) = \ln 2 \cdot \left(\frac{2(2.2)}{2 + 1.74} + \frac{1(2.2)}{1 + 1.74}\right) \approx 0.815467 + 0.556542 = 1.372009$.
   - $\operatorname{BM25}(Q, d_0) = \ln 2 \cdot \frac{2(2.2)}{2 + 1.02} \approx 1.009882$.
   - $\operatorname{BM25}(Q, d_3) = \ln 2 \cdot \frac{1(2.2)}{1 + 1.02} \approx 0.754911$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\sum_{d} |d|)$ index construction; $O(|Q|)$ score evaluation per matched document.
- **Space Complexity**: $O(\sum_{t} \operatorname{df}(t))$.

#### 3. Verification & Trace Implementation
```python
import math
from ir_and_vector_search import InvertedBM25Index

def verify_solution_1():
    docs = [
        ["graph", "search", "graph", "index"],
        ["vector", "search", "lsh", "index"],
        ["graph", "bm25", "wand", "block", "search", "prune", "graph", "index"],
        ["wand", "index", "bm25", "prune"],
    ]
    idx = InvertedBM25Index(k1=1.2, b=0.75, block_size=2)
    idx.build(docs)
    assert abs(idx.avgdl - 5.0) < 1e-12
    assert abs(idx.idf["graph"] - math.log(2.0)) < 1e-12

    ranked, _ = idx.search_exhaustive(["graph", "wand"], k=3)
    assert [doc_id for _, doc_id in ranked] == [2, 0, 3]
    assert abs(ranked[0][0] - 1.372009) < 1e-5
    assert abs(ranked[1][0] - 1.009882) < 1e-5
    assert abs(ranked[2][0] - 0.754911) < 1e-5

verify_solution_1()
```

---

<a id="solution-2"></a>
### Solution 2: Charikar's SimHash Random Hyperplane LSH & Cosine Collision Law
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Hyperplane collision probability $1 - \theta/\pi$ and multi-table SimHash retrieval verified.

#### 1. Mathematical Derivation & Proof
1. Project $r \sim \mathcal{N}(0, I_d)$ onto the 2D plane $\operatorname{span}(u, v)$. By spherical invariance of the standard normal distribution, the projected vector's angle $\phi \in [0, 2\pi)$ is uniform.
2. The signs $\operatorname{sgn}(\langle r, u \rangle)$ and $\operatorname{sgn}(\langle r, v \rangle)$ differ iff $r$'s projection falls inside one of the two opposite wedges of angle $\theta$ where $\langle r, u \rangle$ and $\langle r, v \rangle$ have opposite signs, which occurs with probability $\frac{2\theta}{2\pi} = \frac{\theta}{\pi}$. Hence $\mathbb{P}[h_r(u) = h_r(v)] = 1 - \frac{\theta}{\pi}$.
3. For $k$ independent bits per table and $L$ independent tables, a single table matches all $k$ bits with probability $p_{\text{table}} = (1 - \theta/\pi)^k$, and at least one of the $L$ tables collides with probability $1 - (1 - (1 - \theta/\pi)^k)^L$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(d k L)$ hashing time per query plus $O(d \cdot |\text{candidates}|)$ reranking.
- **Space Complexity**: $O(n L + d k L)$.

#### 3. Verification & Trace Implementation
```python
import math
import random
from ir_and_vector_search import SimHashLSH

def verify_solution_2():
    theta = math.pi / 6.0  # 30 degrees -> theoretical p = 1 - 1/6 = 5/6
    u = [1.0, 0.0, 0.0, 0.0]
    v = [math.cos(theta), math.sin(theta), 0.0, 0.0]
    rng = random.Random(123)
    trials = 2000
    matches = 0
    for _ in range(trials):
        r = [rng.gauss(0.0, 1.0) for _ in range(4)]
        su = (r[0] * u[0] + r[1] * u[1]) >= 0.0
        sv = (r[0] * v[0] + r[1] * v[1]) >= 0.0
        if su == sv:
            matches += 1
    emp_p = matches / trials
    assert abs(emp_p - (5.0 / 6.0)) < 0.03

    dataset = [u, v, [0.0, 1.0, 0.0, 0.0], [-1.0, 0.0, 0.0, 0.0]]
    sh = SimHashLSH(dim=4, num_tables=12, num_bits=4, seed=42)
    sh.index(dataset)
    top, _ = sh.query(u, k=2)
    assert [vid for _, vid in top] == [0, 1]

verify_solution_2()
```

---

## Level 1 — Standard Baseline Implementation

<a id="solution-3"></a>
### Solution 3: Broder's WAND (Weak AND) Pivot Pruning Invariant
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: WAND exact top-$k$ equivalence with exhaustive search and work reduction verified.

#### 1. Mathematical Derivation & Proof
1. At each iteration, active cursors are ordered by current document ID: $c_0.\text{doc} \le c_1.\text{doc} \le \dots \le c_{m-1}.\text{doc}$.
2. Let $p$ be the first index where $\sum_{i=0}^p q_i U_{t_i} \ge \theta$, and set $d_{\text{piv}} = c_p.\text{doc}$. For any document $d$ with $c_0.\text{doc} \le d < d_{\text{piv}}$, no list $i \ge p$ can contain $d$ (because list $i$ is sorted ascending and its current cursor is already at $c_i.\text{doc} \ge d_{\text{piv}} > d$).
3. Thus $\operatorname{BM25}(Q, d) \le \sum_{i=0}^{p-1} q_i U_{t_i} < \theta$, so skipping directly to $d_{\text{piv}}$ never misses a document with score $\ge \theta$.
4. Selecting a leading cursor with $c_i.\text{doc} < d_{\text{piv}}$ guarantees that `advance_to(c_i, d_piv)` strictly increases $c_i.\text{doc}$, preventing infinite loops when multiple cursors before $p$ already sit at $d_{\text{piv}}$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\sum_{t \in Q} \text{visited}(t) \log |Q|)$, strictly bounded by exhaustive $\Theta(\sum_{t \in Q} \operatorname{df}(t) \log |Q|)$.
- **Space Complexity**: $O(|Q| + k)$ auxiliary query memory.

#### 3. Verification & Trace Implementation
```python
import random
from ir_and_vector_search import InvertedBM25Index

def verify_solution_3():
    rng = random.Random(99)
    vocab = [f"w_{i}" for i in range(20)]
    docs = [
        [vocab[min(19, int(rng.expovariate(0.3)))] for _ in range(rng.randint(10, 25))]
        for _ in range(80)
    ]
    idx = InvertedBM25Index(k1=1.2, b=0.75, block_size=4)
    idx.build(docs)
    q = ["w_0", "w_2", "w_5", "w_9"]
    exh, st_exh = idx.search_exhaustive(q, k=5)
    wand, st_wand = idx.search_wand(q, k=5)
    assert [d for _, d in exh] == [d for _, d in wand]
    assert st_wand.postings_scored < st_exh.postings_scored

verify_solution_3()
```

---

<a id="solution-4"></a>
### Solution 4: Datar–Immorlica–Indyk–Mirrokni Euclidean $p$-Stable LSH (E2LSH)
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Closed-form Gaussian E2LSH integral verified against Monte Carlo projection buckets.

#### 1. Mathematical Derivation & Proof
1. By 2-stability of $a \sim \mathcal{N}(0, I_d)$, $\langle a, u - v \rangle \sim c Z$ with $c = \|u - v\|_2$ and $Z \sim \mathcal{N}(0, 1)$.
2. Conditioning on $|c Z| = t \in [0, w]$, the uniform shift $b \sim \operatorname{Uniform}[0, w)$ places both projections in the same width-$w$ bucket with probability $1 - t/w$.
3. Substituting $z = t/c \in [0, r]$ where $r = w/c$:
   $$p(c) = \int_0^r \frac{2}{\sqrt{2\pi}} e^{-z^2/2}\left(1 - \frac{z}{r}\right) dz = 1 - 2\Phi(-r) - \frac{2}{\sqrt{2\pi} r}\left(1 - e^{-r^2/2}\right).$$
4. Differentiating with respect to $r = w/c$ via Leibniz's rule gives $\frac{dp}{dr} = \int_0^r \frac{2}{\sqrt{2\pi}} e^{-z^2/2} \frac{z}{r^2} dz > 0$, proving $p(c)$ is strictly increasing in $w$ and strictly decreasing in $c$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(1)$ analytical evaluation via `math.erfc`; $O(d k L)$ per E2LSH table query.
- **Space Complexity**: $O(n L + d k L)$.

#### 3. Verification & Trace Implementation
```python
import math
import random
from ir_and_vector_search import EuclideanLSH, e2lsh_collision_prob

def verify_solution_4():
    w = 4.0
    c_near, c_far = 1.0, 5.0
    p_near = e2lsh_collision_prob(c_near, w)
    p_far = e2lsh_collision_prob(c_far, w)
    assert p_near > p_far > 0.0

    # Monte Carlo check at c = 1.0 in d = 4
    rng = random.Random(42)
    u = [0.0, 0.0, 0.0, 0.0]
    v = [1.0, 0.0, 0.0, 0.0]
    hits = 0
    trials = 2500
    for _ in range(trials):
        a = [rng.gauss(0.0, 1.0) for _ in range(4)]
        b = rng.uniform(0.0, w)
        hu = math.floor((sum(x * y for x, y in zip(a, u)) + b) / w)
        hv = math.floor((sum(x * y for x, y in zip(a, v)) + b) / w)
        if hu == hv:
            hits += 1
    assert abs((hits / trials) - p_near) < 0.03

    lsh = EuclideanLSH(dim=4, num_tables=10, num_hashes=2, bucket_width=w, seed=7)
    lsh.index([u, v, [10.0, 10.0, 10.0, 10.0]])
    res, _ = lsh.query(u, k=2)
    assert [vid for _, vid in res] == [0, 1]

verify_solution_4()
```

---

## Level 2 — Core Algorithmic Design

<a id="solution-5"></a>
### Solution 5: Ding–Suel Block-Max WAND (BMW) & Block-Skip Mechanics
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Block-Max WAND returns exact top-$k$ while skipping blocks where WAND evaluates false pivots.

#### 1. Mathematical Derivation & Proof
1. Suppose cursors $0, \dots, \text{last\_piv}$ have $c_i.\text{doc} \le d_{\text{piv}}$, and let $(U_{t_i, b_i}, \text{end}_i)$ be the block ceiling and end document ID of the block covering $d_{\text{piv}}$ in list $i$.
2. For any document $d$ in the range $[d_{\text{piv}}, \min(\min_{i \le \text{last\_piv}} \text{end}_i, c_{\text{last\_piv}+1}.\text{doc} - 1)]$, only lists $0, \dots, \text{last\_piv}$ can contain $d$, and in each such list $i$, $s(t_i, d) \le U_{t_i, b_i}$.
3. Consequently, $\operatorname{BM25}(Q, d) \le \sum_{i=0}^{\text{last\_piv}} q_i U_{t_i, b_i} < \theta$, so advancing the highest-UB cursor in $0 \dots \text{last\_piv}$ to $\text{next\_target}$ bypasses all documents in that range without decoding their postings. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\log(\operatorname{df}(t)/B))$ binary-search block jump per skipped block.
- **Space Complexity**: $O(\sum_t \operatorname{df}(t)/B)$ block summary metadata.

#### 3. Verification & Trace Implementation
```python
from ir_and_vector_search import InvertedBM25Index

def verify_solution_5():
    # Construct 60 docs: docs 0..3 have high TF for tA & tB (setting high threshold + global U_t),
    # while docs 4..59 have low TF (1 occurrence in long docs) so local block maxima are small!
    docs = []
    for d in range(60):
        if d < 4:
            docs.append(["tA"] * 6 + ["tB"] * 6)
        else:
            docs.append(["tA", "tB"] + [f"pad_{j}" for j in range(30)])

    idx = InvertedBM25Index(k1=1.2, b=0.75, block_size=4)
    idx.build(docs)
    exh, st_exh = idx.search_exhaustive(["tA", "tB"], k=2)
    wand, st_wand = idx.search_wand(["tA", "tB"], k=2)
    bmw, st_bmw = idx.search_bmw(["tA", "tB"], k=2)

    assert [d for _, d in exh] == [d for _, d in wand] == [d for _, d in bmw]
    assert st_bmw.blocks_skipped > 0
    assert st_bmw.postings_scored < st_wand.postings_scored <= st_exh.postings_scored

verify_solution_5()
```

---

<a id="solution-6"></a>
### Solution 6: Product Quantization (PQ) & Asymmetric Distance Computation (ADC)
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Exact algebraic equality between $O(m)$ PQ-ADC table sum and $O(d)$ decoded vector distance.

#### 1. Mathematical Derivation & Proof
1. Partitioning $\mathbb{R}^d$ into $m$ disjoint coordinate blocks of length $d_{\text{sub}} = d/m$ gives:
   $$\|q - \hat{x}\|_2^2 = \sum_{j=0}^{d-1} (q_j - \hat{x}_j)^2 = \sum_{s=0}^{m-1} \sum_{r=0}^{d_{\text{sub}}-1} \big(q^{(s)}_r - C^{(s)}_{c_s, r}\big)^2 = \sum_{s=0}^{m-1} \|q^{(s)} - C^{(s)}_{c_s}\|_2^2 = \sum_{s=0}^{m-1} T[s][c_s].$$
2. Each vector code uses $m \lceil \log_2 K \rceil$ bits instead of $32 d$ bits, and scanning $n$ vectors takes $O(dK + nm)$ operations instead of $\Theta(nd)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(dK)$ distance table construction + $O(nm)$ table lookups for $n$ database codes.
- **Space Complexity**: $O(nm \log_2 K + dK)$ bits.

#### 3. Verification & Trace Implementation
```python
import random
from ir_and_vector_search import ProductQuantizer, l2_dist_sq

def verify_solution_6():
    rng = random.Random(42)
    dim, m, k_c = 12, 3, 8
    vecs = [[rng.gauss(0.0, 1.0) for _ in range(dim)] for _ in range(40)]
    pq = ProductQuantizer(dim=dim, num_subspaces=m, num_centroids=k_c, max_iters=15, seed=42)
    pq.fit(vecs)
    codes = pq.encode_all(vecs)
    q = [rng.gauss(0.0, 1.0) for _ in range(dim)]
    tbl = pq.compute_distance_table(q)
    for code in codes:
        d_adc = pq.adc_squared_distance(tbl, code)
        d_exact = l2_dist_sq(q, pq.decode(code))
        assert abs(d_adc - d_exact) < 1e-10

verify_solution_6()
```

---

<a id="solution-7"></a>
### Solution 7: HNSW Skip-List Level Distribution & Memory Bound
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Geometric level law $\mathbb{P}[\ell \ge k] = M^{-k}$ and degree caps verified on `HNSWIndex`.

#### 1. Mathematical Derivation & Proof
1. For $U \sim \operatorname{Uniform}(0, 1]$ and $m_L = 1/\ln M$:
   $$\mathbb{P}[\ell(p) \ge k] = \mathbb{P}[\lfloor -\ln(U)/\ln M \rfloor \ge k] = \mathbb{P}[-\ln(U) \ge k \ln M] = \mathbb{P}[U \le M^{-k}] = M^{-k}.$$
2. Summing expected node counts across layers $k \ge 1$ gives $\sum_{k=1}^\infty n M^{-k} = \frac{n}{M - 1}$. Since layer $0$ has at most $2M$ edges per node and each layer $k \ge 1$ has at most $M$ edges per node:
   $$\mathbb{E}[|E_{\text{total}}|] \le 2M n + M \frac{n}{M - 1} = n M \left(2 + \frac{1}{M - 1}\right). \quad \blacksquare$$

#### 2. Complexity Analysis
- **Time Complexity**: $O(1)$ level sampling; $O(d M \operatorname{ef} \log n)$ expected insertion time.
- **Space Complexity**: $O(n(d + M))$ expected words.

#### 3. Verification & Trace Implementation
```python
import random
from ir_and_vector_search import HNSWIndex

def verify_solution_7():
    rng = random.Random(7)
    n, dim, M = 120, 8, 4
    vecs = [[rng.gauss(0.0, 1.0) for _ in range(dim)] for _ in range(n)]
    hnsw = HNSWIndex(dim=dim, M=M, ef_construction=16, seed=7)
    hnsw.build(vecs)

    # Check degree bounds at layer 0 (<= 2M) and upper layers (<= M)
    for nid, nbrs in hnsw.adj[0].items():
        assert len(nbrs) <= 2 * M
    for lvl in range(1, len(hnsw.adj)):
        for nid, nbrs in hnsw.adj[lvl].items():
            assert len(nbrs) <= M

    # Check geometric decay of layer occupancy
    c0 = len(hnsw.adj[0])
    c1 = len(hnsw.adj[1]) if len(hnsw.adj) > 1 else 0
    assert c0 == n and 10 <= c1 <= 50

verify_solution_7()
```

---

<a id="solution-8"></a>
### <a id="sol-8"></a>Solution 8: Relative Neighborhood Graph (RNG) Diversity vs. Naive $k$-NN Disconnection
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: RNG neighbor selection bridges separated clusters where naive $M$-closest selection disconnects the graph.

#### 1. Mathematical Derivation & Proof
1. Let $C_1 = \{(0.01 i, 0) : 0 \le i < 6\}$ and $C_2 = \{(10 + 0.01 i, 0) : 0 \le i < 6\}$. For any $p \in C_1$, the $5$ other points in $C_1$ lie at distance $\le 0.05$, while all points in $C_2$ lie at distance $\ge 9.95$. Thus naive $M=2$ nearest-neighbor selection picks only neighbors inside $C_1$, leaving $C_1$ and $C_2$ disconnected.
2. Under RNG pruning (`keep_pruned=False`), once $p = (0.05, 0) \in C_1$ selects its closest left neighbor $r_L = (0.04, 0)$, every other left point $e = (0.01 i, 0) \in C_1$ is closer to $r_L$ than to $p$ ($\|e - r_L\|_2 < \|e - p\|_2$) and is occluded! Thus $p$'s second edge slot is free to connect to the closest point in $C_2$, bridging the two clusters! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(|C| \cdot M \cdot d)$ per RNG heuristic call on candidate list $C$.
- **Space Complexity**: $O(M)$ selected neighbors.

#### 3. Verification & Trace Implementation
```python
from ir_and_vector_search import HNSWIndex, l2_dist_sq

def verify_solution_8():
    c1 = [[0.01 * i, 0.0] for i in range(6)]
    c2 = [[10.0 + 0.01 * i, 0.0] for i in range(6)]
    pts = c1 + c2
    hnsw = HNSWIndex(dim=2, M=2, ef_construction=12, seed=42)
    hnsw.vectors = [list(p) for p in pts]

    # Node 5 is rightmost in C1: (0.05, 0)
    base_id = 5
    base_vec = pts[base_id]
    cands = [(l2_dist_sq(base_vec, pts[j]), j) for j in range(len(pts)) if j != base_id]

    # Naive M=2 closest picks only from C1 (indices < 6)
    naive_nbrs = [j for _, j in sorted(cands)[:2]]
    assert all(j < 6 for j in naive_nbrs)

    # RNG heuristic (keep_pruned=False) prunes redundant C1 nodes and bridges to C2 (index >= 6)!
    rng_nbrs = hnsw._select_neighbors_heuristic(base_vec, cands, max_conn=2, keep_pruned=False)
    assert any(j < 6 for j in rng_nbrs) and any(j >= 6 for j in rng_nbrs)

verify_solution_8()
```

---

## Level 3 — Intermediate Synthesis

<a id="solution-9"></a>
### <a id="sol-9"></a>Solution 9: Indyk–Motwani LSH Amplification Theorem & Optimal $(k, L)$ Sizing
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Theoretical $(k, L, \rho)$ derivation and optimal bucket-width minimization verified.

#### 1. Mathematical Derivation & Proof
1. With $k = \lceil \ln n / \ln(1/p_2) \rceil$, any far vector ($\|q - v\|_2 \ge cr$) collides in a table with probability $\le p_2^k \le p_2^{\ln n / \ln(1/p_2)} = e^{-\ln n} = 1/n$.
2. A near neighbor ($\|q - p^*\|_2 \le r$) collides in a table with probability $p_1^k \ge p_1 \cdot p_1^{\ln n / \ln(1/p_2)} = p_1 n^{-\ln(1/p_1)/\ln(1/p_2)} = p_1 n^{-\rho}$.
3. Across $L = \lceil \frac{1}{p_1} n^\rho \ln(1/\delta) \rceil$ tables, the miss probability is $(1 - p_1^k)^L \le \exp(-L p_1^k) \le \exp(-\ln(1/\delta)) = \delta$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(d k L) = O(d n^\rho \log_{1/p_2} n \cdot \ln(1/\delta))$ expected query time.
- **Space Complexity**: $O(n L) = O(n^{1+\rho} \ln(1/\delta))$.

#### 3. Verification & Trace Implementation
```python
import math
from ir_and_vector_search import e2lsh_collision_prob

def verify_solution_9():
    r = 1.0
    c = 2.0
    best_rho = math.inf
    best_w = 0.0
    for w_int in range(5, 80):
        w = w_int * 0.1
        p1 = e2lsh_collision_prob(r, w)
        p2 = e2lsh_collision_prob(c * r, w)
        rho = math.log(1.0 / p1) / math.log(1.0 / p2)
        if rho < best_rho:
            best_rho = rho
            best_w = w
    # For c = 2.0, optimal finite-w E2LSH achieves rho <= 1/c = 0.5
    assert best_rho < 0.5 and 0.5 <= best_w <= 8.0

verify_solution_9()
```

---

## Level 4 — Advanced Reductions & Approximation Algorithms

<a id="solution-10"></a>
### <a id="sol-10"></a>Solution 10: Vamana Two-Pass $\alpha$-RNG `RobustPrune` ($\alpha = 1.0$ vs. $\alpha > 1.0$)
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Exact exponential shortcut sequence $\{1, 3, 7, 15\}$ for $\alpha = 2.0$ vs. single neighbor $\{1\}$ for $\alpha = 1.0$ verified on a 1D line.

#### 1. Mathematical Derivation & Proof
1. On the 1D line $x_m = m \in \mathbb{R}^1$ ($m = 0, \dots, 15$), let pivot be $p = 0$.
2. **Case $\alpha = 1.0$**: First selected neighbor is $p_1^* = 1$. For every $m \ge 2$, $\alpha |p_1^* - m| = 1.0(m - 1) = m - 1 \le |0 - m| = m$, so every $m \ge 2$ is pruned! Thus $N_{\text{out}}(0) = \{1\}$.
3. **Case $\alpha = 2.0$**: After selecting $p_k^*$, a candidate $m > p_k^*$ is pruned iff $2(m - p_k^*) \le m \iff m \le 2 p_k^*$. Therefore the smallest surviving candidate is $p_{k+1}^* = 2 p_k^* + 1$. Starting from $p_1^* = 1$, induction gives $p_k^* = 2^k - 1 \in \{1, 3, 7, 15, \dots\}$, creating binary-search-like long-range shortcuts of hop diameter $O(\log n)$! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(|C| \cdot R \cdot d)$ for `robust_prune`; reduces 1D greedy search hops from $n - 1$ to $\lceil \log_2 n \rceil$.
- **Space Complexity**: $O(R)$ edges per vertex.

#### 3. Verification & Trace Implementation
```python
from ir_and_vector_search import VamanaIndex

def verify_solution_10():
    n = 16
    line_vecs = [[float(i)] for i in range(n)]
    vam = VamanaIndex(dim=1, R=6, L_build=16, alpha=2.0, seed=42)
    vam.vectors = line_vecs
    all_cands = list(range(1, n))

    nbrs_alpha_1 = vam.robust_prune(0, all_cands, alpha=1.0)
    assert nbrs_alpha_1 == [1]

    nbrs_alpha_2 = vam.robust_prune(0, all_cands, alpha=2.0)
    assert nbrs_alpha_2 == [1, 3, 7, 15]

verify_solution_10()
```

---

<a id="solution-11"></a>
### <a id="sol-11"></a>Solution 11: DiskANN Hybrid Architecture: In-RAM PQ Routing + SSD Full-Precision Reranking
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: DiskANN exact full-precision reranking of visited beam candidates improves recall over pure PQ-ADC ranking.

#### 1. Mathematical Derivation & Proof
1. During beam search with pool capacity $L_{\text{search}}$, each iteration expands one unvisited node $u$ from the top-$L_{\text{search}}$ pool, fetching $u$'s 4 KB SSD page (which holds both $x_u \in \mathbb{R}^d$ and $N_{\text{out}}(u)$).
2. Neighbor distances $\|q - \hat{x}_v\|_2^2$ for $v \in N_{\text{out}}(u)$ are estimated in RAM via $O(m)$ PQ-ADC lookups without reading $v$'s SSD page.
3. Upon termination, the engine already holds the exact full-precision vectors $x_u$ for all visited nodes $u \in \mathcal{V}$ in RAM. Reranking $\mathcal{V}$ using exact $\|q - x_u\|_2^2$ eliminates quantization noise among the final candidates with zero additional SSD I/O requests. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(dK + |\mathcal{V}| R m)$ RAM operations $+ O(|\mathcal{V}| d)$ exact reranking $+ |\mathcal{V}|$ SSD page reads.
- **Space Complexity**: $O(nm)$ bytes in RAM $+ O(n(d + R))$ words on SSD.

#### 3. Verification & Trace Implementation
```python
import random
from ir_and_vector_search import DiskANNIndex, l2_dist_sq

def verify_solution_11():
    rng = random.Random(314)
    dim, n = 16, 100
    vecs = [[rng.gauss(0.0, 1.0) for _ in range(dim)] for _ in range(n)]
    diskann = DiskANNIndex(
        dim=dim, R=10, L_build=24, alpha=1.2, pq_subspaces=4, pq_centroids=8, seed=314
    )
    diskann.build(vecs)

    q = [x + 0.05 * rng.gauss(0.0, 1.0) for x in vecs[10]]
    exact_top5 = {vid for _, vid in sorted((l2_dist_sq(q, v), i) for i, v in enumerate(vecs))[:5]}
    diskann_top5 = {vid for _, vid in diskann.search(q, k=5, L_search=24)}
    assert 10 in diskann_top5 and len(exact_top5 & diskann_top5) >= 4

verify_solution_11()
```

---

<a id="solution-12"></a>
### <a id="sol-12"></a>Solution 12: Subspace Correlation Trap & Orthogonal Pre-Rotation (OPQ / JL-PQ)
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Orthogonal Hadamard pre-rotation preserves exact Euclidean distances and strictly lowers PQ reconstruction MSE on variance-skewed vectors.

#### 1. Mathematical Derivation & Proof
1. Let $H_d \in \mathbb{R}^{d \times d}$ ($d = 2^k$) be the normalized Walsh–Hadamard matrix satisfying $H_d^T H_d = I_d$. For any $x, y \in \mathbb{R}^d$, $\|H_d x - H_d y\|_2^2 = (x - y)^T H_d^T H_d (x - y) = \|x - y\|_2^2$.
2. When all variance of $x$ sits in subspace $0$ ($0 \le j < d_{\text{sub}}$), axis-aligned PQ quantizes subspace $0$ with only $K$ centroids (MSE $\propto \operatorname{Var}(x^{(0)}) / K^{2/d_{\text{sub}}}$).
3. Multiplying by $H_d$ spreads the energy of $x^{(0)}$ evenly across all $m$ subspaces of $H_d x$, allowing all $m$ codebooks ($K^m$ product centroids) to quantize the active dimensions jointly and reducing total reconstruction MSE. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(d \log d)$ fast Walsh–Hadamard rotation per vector prior to $O(dK)$ PQ encoding/querying.
- **Space Complexity**: Zero extra matrix storage for structured Hadamard rotation.

#### 3. Verification & Trace Implementation
```python
import math
import random
from ir_and_vector_search import ProductQuantizer, l2_dist_sq

def verify_solution_12():
    def orthogonal_prerotate(v, m=4, d_sub=4):
        # 1. Orthonormal coordinate-interleaving permutation (places the 4 active coords of
        #    subspace 0 across the 4 distinct subspaces) followed by normalized 4-point Hadamard
        interleaved = [v[(j % d_sub) * m + (j // d_sub)] for j in range(m * d_sub)]
        a = list(interleaved)
        n = len(a)
        h = 1
        while h < n:
            for i in range(0, n, h * 2):
                for j in range(i, i + h):
                    x, y = a[j], a[j + h]
                    a[j], a[j + h] = x + y, x - y
            h *= 2
        scale = 1.0 / math.sqrt(n)
        return [x * scale for x in a]

    rng = random.Random(2026)
    dim = 16
    # All 4 independent high-variance coordinates sit in Subspace 0 (indices 0..3); indices 4..15 are 0
    skewed_vecs = [
        [rng.gauss(0.0, 10.0) for _ in range(4)] + [0.0] * 12
        for _ in range(100)
    ]

    pq_raw = ProductQuantizer(dim=dim, num_subspaces=4, num_centroids=8, max_iters=20, seed=1)
    pq_raw.fit(skewed_vecs)
    mse_raw = sum(l2_dist_sq(v, pq_raw.decode(pq_raw.encode(v))) for v in skewed_vecs) / len(skewed_vecs)

    rot_vecs = [orthogonal_prerotate(v) for v in skewed_vecs]
    pq_rot = ProductQuantizer(dim=dim, num_subspaces=4, num_centroids=8, max_iters=20, seed=1)
    pq_rot.fit(rot_vecs)
    mse_rot = sum(l2_dist_sq(v, pq_rot.decode(pq_rot.encode(v))) for v in rot_vecs) / len(rot_vecs)

    assert mse_rot < 0.5 * mse_raw

verify_solution_12()
```

---

## Level 5 — Doctoral Research Preparation

<a id="solution-13"></a>
### <a id="sol-13"></a>Solution 13: Orthogonal Vectors Hypothesis (OVH / SETH) Reduction to Exact High-Dimensional NN
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Exact OVH-to-Euclidean-NN reduction verified across binary vector families.

#### 1. Mathematical Derivation & Proof
1. For any $a, b \in \{0, 1\}^d$ with $w = \|a\|_1 = \|a\|_2^2$ and complement $\bar{b} = \mathbf{1} - b \in \{0, 1\}^d$:
   $$\|a - \bar{b}\|_2^2 = \|a\|_2^2 + \|\bar{b}\|_2^2 - 2\langle a, \mathbf{1} - b \rangle = w + \|\bar{b}\|_2^2 - 2(w - \langle a, b \rangle) = \|\bar{b}\|_2^2 - w + 2\langle a, b \rangle.$$
2. Since $a_j, b_j \in \{0, 1\}$, $\langle a, b \rangle \in \mathbb{Z}_{\ge 0}$, so $\|a - \bar{b}\|_2^2 \ge \|\bar{b}\|_2^2 - w$, with equality if and only if $\langle a, b \rangle = 0$.
3. Grouping $A$ into weight buckets $A_0, \dots, A_d$ and querying an exact NN oracle on each bucket with $\bar{b}$ decides Orthogonal Vectors in $O(d(T_{\text{prep}}(n) + n T_{\text{query}}(n)))$ time. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(d n)$ reduction overhead plus $d + 1$ NN index builds and $n(d+1)$ NN queries.
- **Space Complexity**: $O(nd)$.

#### 3. Verification & Trace Implementation
```python
import random
from ir_and_vector_search import l2_dist_sq

def verify_solution_13():
    def has_orthogonal_pair_via_nn(set_a, set_b, d):
        buckets = {}
        for a in set_a:
            w = sum(a)
            buckets.setdefault(w, []).append([float(x) for x in a])

        for b in set_b:
            b_bar = [float(1 - x) for x in b]
            b_bar_norm2 = sum(b_bar)
            for w, a_list in buckets.items():
                min_d2 = min(l2_dist_sq(a_vec, b_bar) for a_vec in a_list)
                if abs(min_d2 - (b_bar_norm2 - w)) < 1e-9:
                    return True
        return False

    rng = random.Random(55)
    d = 10
    # Dense binary vectors with all coordinate 0 == 1 (never orthogonal)
    A_no = [[1] + [rng.randint(0, 1) for _ in range(d - 1)] for _ in range(25)]
    B_no = [[1] + [rng.randint(0, 1) for _ in range(d - 1)] for _ in range(25)]
    assert not has_orthogonal_pair_via_nn(A_no, B_no, d)

    # Plant orthogonal pair: a = [1, 0, 1, 0, ...], b = [0, 1, 0, 1, ...]
    A_yes = list(A_no) + [[i % 2 for i in range(d)]]
    B_yes = list(B_no) + [[(i + 1) % 2 for i in range(d)]]
    assert has_orthogonal_pair_via_nn(A_yes, B_yes, d)

verify_solution_13()
```

---

<a id="solution-14"></a>
### <a id="sol-14"></a>Solution 14: Data-Independent vs. Data-Dependent LSH Exponents ($\rho = 1/c$ vs. $\rho = 1/(2c^2 - 1)$)
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Strict separation $\rho_{\text{AR}}(c) = \frac{1}{2c^2 - 1} < \frac{1}{c} \le \rho_{\text{E2LSH}}(c, w)$ verified across approximation factors $c > 1$.

#### 1. Mathematical Derivation & Proof
1. By O'Donnell, Wu, and Zhou (2014), any data-independent $\ell_2$ LSH family has $\rho \ge \frac{1}{c} - o(1)$, approached by E2LSH as bucket width $w \to \infty$.
2. Andoni and Razenshteyn (2015) reduce general $\ell_2$ $(c, r)$-ANN to spherical instances of radius $R = cr / \sqrt{2}$ where far points at distance $\ge cr$ are nearly orthogonal (angle $\ge \pi/2$), while near points at distance $\le r$ have cosine similarity $1 - \frac{r^2}{2 R^2} = 1 - \frac{1}{c^2}$. Gaussian spherical cap partitioning on this geometry achieves $\rho_{\text{AR}}(c) = \frac{1 - (1 - 1/c^2)}{1 + (1 - 1/c^2)} = \frac{1/c^2}{2 - 1/c^2} = \frac{1}{2c^2 - 1}$.
3. For all $c > 1$, $2c^2 - 1 - c = (c - 1)(2c + 1) > 0 \implies \frac{1}{2c^2 - 1} < \frac{1}{c}$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(1)$ analytical evaluation per $(c, w)$ configuration.
- **Space Complexity**: $O(1)$.

#### 3. Verification & Trace Implementation
```python
import math
from ir_and_vector_search import e2lsh_collision_prob

def verify_solution_14():
    for c in (1.5, 2.0, 3.0):
        rho_ar = 1.0 / (2.0 * c * c - 1.0)
        rho_indep_lb = 1.0 / c
        # Large bucket width w = 12.0 approaches data-independent limit 1/c from below/above
        p1 = e2lsh_collision_prob(1.0, 12.0)
        p2 = e2lsh_collision_prob(c, 12.0)
        rho_e2 = math.log(1.0 / p1) / math.log(1.0 / p2)
        assert rho_ar < rho_indep_lb
        assert abs(rho_e2 - rho_indep_lb) < 0.08
    # At c = 2.0: Andoni-Razenshteyn gives 1/7 = 0.142857 vs 1/2 = 0.5
    assert abs(1.0 / (2.0 * 4.0 - 1.0) - (1.0 / 7.0)) < 1e-12

verify_solution_14()
```

---

## Level 6 — Frontier Research Challenge

<a id="solution-15"></a>
### <a id="sol-15"></a>Solution 15: Indyk–Xu (2023) Worst-Case Proximity-Graph Guarantees vs. Fast-Build Local Minimum Traps
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Slow-preprocessing Vamana ($O(n^2)$ all-candidate `robust_prune`) escapes local minimum cluster trap where beam-limited fast build gets stuck.

#### 1. Mathematical Derivation & Proof
1. **Slow-Preprocessing Upper Bound (Indyk & Xu 2023)**: When `robust_prune(u, P \ {u}, alpha)` evaluates every point $p \in P \setminus \{u\}$, the true nearest neighbor $p^*$ of query $q$ is always in the candidate pool of $u$. Thus either $p^* \in N_{\text{out}}(u)$, or some selected neighbor $v \in N_{\text{out}}(u)$ pruned $p^*$ via $\alpha \|v - p^*\|_2 \le \|u - p^*\|_2$. By the triangle inequality, $\|v - q\|_2 \le \frac{1}{\alpha}\|u - q\|_2 + (1 + \frac{1}{\alpha})\|p^* - q\|_2$, guaranteeing geometric progress at every hop!
2. **Fast-Build Beam Trap**: Suppose $P$ consists of a large entry cluster $C_{\text{start}}$ of $12$ nodes around $x = 0$ and a distant target node $p^* = (100, 0)$, and suppose the initial random graph connects $C_{\text{start}}$ internally while `L_build = 3` is smaller than $|C_{\text{start}}|$. During fast construction (`greedy_search` with `L_build = 3`), the search for $p^*$ starting at the medoid inside $C_{\text{start}}$ terminates after exploring only $3$ local nodes inside $C_{\text{start}}$ and never visits $p^*$! By contrast, slow-preprocessing Vamana passes `all_nodes` to `robust_prune`, preserving the long-range bridge from $C_{\text{start}}$ to $p^*$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Slow preprocessing takes $O(n^2 (d + R))$ time and achieves $O(\log_\alpha \Delta)$ worst-case greedy query hops; fast preprocessing takes $O(n L_{\text{build}} R d)$ time but admits $\Omega(n)$ worst-case queries.
- **Space Complexity**: $O(n R)$ directed edges.

#### 3. Verification & Trace Implementation
```python
from ir_and_vector_search import VamanaIndex

def verify_solution_15():
    # 10 tightly clustered points around 0.0, plus 1 isolated target at x = 100.0
    pts = [[0.01 * i, 0.0] for i in range(10)] + [[100.0, 0.0]]
    target_id = 10
    n = len(pts)

    # 1. Slow-preprocessing Vamana: robust_prune runs over ALL n-1 candidates for every node
    slow_vam = VamanaIndex(dim=2, R=3, L_build=2, alpha=1.2, seed=42)
    slow_vam.vectors = [list(p) for p in pts]
    slow_vam.medoid = 0
    slow_vam.adj = [
        slow_vam.robust_prune(i, [j for j in range(n) if j != i], alpha=1.2)
        for i in range(n)
    ]
    res_slow, visited_slow = slow_vam.greedy_search([100.0, 0.0], k=1, L_search=2, start_id=0)
    assert res_slow[0][1] == target_id and len(visited_slow) <= 3

    # 2. Fast-build disconnected trap when initial local edges stay inside cluster 0..9 and L_build=2
    fast_vam = VamanaIndex(dim=2, R=2, L_build=2, alpha=1.2, seed=42)
    fast_vam.vectors = [list(p) for p in pts]
    fast_vam.medoid = 0
    fast_vam.adj = [[(i + 1) % 10, (i + 2) % 10] for i in range(10)] + [[0, 1]]
    res_fast, _ = fast_vam.greedy_search([100.0, 0.0], k=1, L_search=2, start_id=0)
    assert res_fast[0][1] != target_id

verify_solution_15()
```
