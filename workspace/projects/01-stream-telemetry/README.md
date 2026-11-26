# Practical Project 01: Sublinear Streaming Telemetry & Heavy-Hitter Defense Engine

**Identifier**: `stream-telemetry-engine`  
**Project Tier**: `Foundational`  
**Difficulty**: `Level 2`  
**Estimated Hours**: `6 hours`  
**Stage / Branch Alignment**: [Stage 01 — Randomized Algorithms (`01-rand`)](../../../01-core-tda/randomized-algorithms/README.md) × [Stage 02 — Streaming Algorithms & Linear Sketches (`02-streaming`)](../../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md)  
**Two-Month Roadmap Subset**: `Included — Mandatory Core (Week 4)`  
**Language**: Pure Python 3.10+ standard library only (zero external dependencies)

---

## 1. Problem Statement & Motivation

High-throughput distributed network edges, cloud proxies, and event ingestion pipelines process tens of millions of events per second. Maintaining exact per-IP connection frequency tables or exact distinct-client sets via hash maps requires $\Omega(N)$ memory across $N$ distinct keys, exhausting CPU cache capacity and causing garbage-collection or allocator stalls under volumetric bursts (such as DDoS traffic spikes).

Given a finite stream of network telemetry keys $x_1, x_2, \dots, x_T \in \mathcal{U}$ (modeled via `TelemetryEvent`), the engine computes three streaming summaries in bounded sublinear memory:
1. **Distinct Cardinality Estimation (`HyperLogLog`, $p = 12$)**: Estimates $|\{x_1, \dots, x_T\}|$ in fixed $m = 2^p = 4{,}096$ single-byte registers using 64-bit SHA-256 prefix hashing, harmonic mean aggregation, and small-range Linear Counting correction.
2. **Frequency Estimation with Conservative Update (`CountMinSketch`)**: Tracks per-key frequencies in a $d \times w$ integer matrix where `stream_telemetry.py` defaults to `epsilon=0.001, delta=0.01` ($w = \lceil e / \varepsilon \rceil = 2{,}719$ columns, $d = \lceil \ln(1/\delta) \rceil = 5$ rows), while tests and benchmarks explicitly parameterize `(epsilon, delta)` for workload trade-offs.
3. **Top-$K$ Heavy Hitters (`TopKHeavyHitters`)**: Pairs `CountMinSketch` with a bounded size-$K$ min-heap and active-key set to surface the highest-volume candidate keys in $O(K \log K)$ maintenance time per hit.

---

## 2. Mathematical Foundations & Algorithms

1. **HyperLogLog Cardinality Guarantee (`HyperLogLog`)**:
   - **Algorithm**: Partition a 64-bit uniform hash $h(x)$ into a $p$-bit bucket index $j \in \{0, \dots, m - 1\}$ ($m = 2^p$) and a $(64 - p)$-bit suffix $w$. Let $\rho(w)$ be the 1-indexed position of the leading `1`-bit in $w$. Each register stores $M[j] \leftarrow \max(M[j], \rho(w))$.
   - **Harmonic Mean Estimator**:
     $$\hat{E} = \alpha_m m^2 \left(\sum_{j=0}^{m-1} 2^{-M[j]}\right)^{-1}, \qquad \alpha_m = \frac{0.7213}{1 + 1.079 / m} \;\; (m \ge 128).$$
     When $\hat{E} \le 2.5 m$ and $V$ registers remain zero ($V > 0$), `HyperLogLog.estimate()` applies Linear Counting $\hat{E}_{\text{LC}} = m \ln(m / V)$.
   - **Asymptotic Standard Error & Complexity**: Standard error $\sigma \approx 1.04 / \sqrt{m}$ (at $p = 12$, $1.04 / 64 = 1.625\%$). Update time is $O(1)$, register merge (`merge()`) is $O(2^p)$ elementwise $\max$, and space is $O(2^p)$ bytes (`bytearray(4096)`).

2. **Count-Min Sketch One-Sided Error & Conservative Update (`CountMinSketch`)**:
   - **Dimensions**: Setting $w = \lceil e / \varepsilon \rceil$ and $d = \lceil \ln(1 / \delta) \rceil$ with $d$ seeded hash functions $h_0, \dots, h_{d-1}$ yields space $O\big(\frac{1}{\varepsilon} \ln \frac{1}{\delta}\big)$ words and $O(d)$ update/query time.
   - **One-Sided Error Invariant**: Because all increments are non-negative, every counter satisfies $C[i, h_i(x)] \ge f_x$, so $\hat{f}_x = \min_{0 \le i < d} C[i, h_i(x)] \ge f_x$ holds deterministically (zero underestimates). By Markov's inequality on each row and independence across $d$ rows, $\Pr[\hat{f}_x > f_x + \varepsilon \|f\|_1] \le \delta$.
   - **Conservative Update (Estan & Varghese 2002)**: On `add(key, count)`, the sketch computes $t = \min_i C[i, h_i(x)] + \text{count}$ and updates $C[i, h_i(x)] \leftarrow \max(C[i, h_i(x)], t)$, suppressing overestimation noise from heavy-key hash collisions while preserving $\hat{f}_x \ge f_x$.

3. **Top-$K$ Heap Maintenance (`TopKHeavyHitters`)**:
   - Updates `self.sketch`, checks whether `key` is already tracked in `self.key_set`, or promotes `key` above the min-heap root `self.heap[0]` when `est > self.heap[0][0]`, returning descending sorted `(key, est)` pairs via `get_top_k()`.

---

## 3. Evidence-Backed Real-World Relevance

| Organization / System | Engineering Domain | Documented Deployment & Verifiable Public Reference |
| :--- | :--- | :--- |
| **Cloudflare (`pingora` / `pingora-limits`)** | Global Edge Proxy & Rate Limiting | Uses Count-Min Sketch inside the `estimator` module of the open-source `pingora-limits` crate (`cloudflare/pingora`) for lock-free, fixed-memory connection and request rate limiting at edge scale (Yuchen Wu, Cloudflare Engineering Blog *"How Pingora keeps count"*). |
| **Redis (`PFADD`/`PFCOUNT`) & RedisBloom (`CMS.*`)** | In-Memory Data Store & Stream Analytics | Official Redis core implements HyperLogLog (`PFADD`, `PFCOUNT`, `PFMERGE`) in a bounded $\le 12\text{ KB}$ dense/sparse representation; the official RedisBloom module exposes Count-Min Sketch commands (`CMS.INITBYDIM`, `CMS.INITBYPROB`, `CMS.INCRBY`, `CMS.QUERY`) (Redis Documentation). |
| **Apache Spark SQL (`approx_count_distinct`)** | Distributed Big Data Processing | Implements HyperLogLog++ (`HyperLogLogPlusPlus`) across Spark executors with associative register merging to compute distributed distinct counts over large event tables without full key shuffles (Heule, Nunkesser & Hall, *EDBT* 2013; Apache Spark SQL Docs). |

**Systems Engineering Trade-Offs**: Pure Python `hashlib.sha256` / `md5` calls dominate per-event CPU cost here for cryptographic uniformity, whereas production engines (`pingora-limits`, Spark, Redis) substitute non-cryptographic 64-bit hashes (`SipHash`, `xxHash`, `MurmurHash3`) and SIMD/cache-line-aligned register arrays to achieve nanosecond-scale per-event latency.

**Primary Literature**:
- Flajolet, P., Fusy, É., Gandouet, O., & Meunier, F. (2007). *HyperLogLog: the analysis of a near-optimal cardinality estimation algorithm*. Discrete Mathematics and Theoretical Computer Science (*AofA* 2007).
- Cormode, G., & Muthukrishnan, S. (2005). *An improved data stream summary: the count-min sketch and its applications*. Journal of Algorithms, 55(1), 58–75.
- Estan, C., & Varghese, G. (2002). *New directions in traffic measurement and accounting*. ACM SIGCOMM.

---

## 4. Testing Strategy

Automated verification in [`test_stream_telemetry.py`](test_stream_telemetry.py) (`TestStreamTelemetry`) follows the four-tier [`integrative-project-design`](../../../.agents/skills/integrative-project-design/SKILL.md) testing protocol:

1. **Smoke / Minimal Inputs**: Basic instantiation and insertion across small deterministic inputs (`HyperLogLog(p=12)`, `CountMinSketch(epsilon=0.01, delta=0.01)`, `TopKHeavyHitters(k=3, ...)`). *(Recommended student extension: add explicit empty-stream, single-key, and `p=4` boundary assertions.)*
2. **Differential / Oracle Baseline Comparison**: `test_hll_cardinality` compares `HyperLogLog.estimate()` against an exact Python `set` oracle over 5,000 random IPv4 keys (`rel_err < 0.05`); `test_count_min_no_underestimate` compares `CountMinSketch.estimate()` against an exact `collections.Counter` across 2,000 updates; `test_top_k_heavy_hitters` checks exact top-3 detection (`heavy_1: 500`, `heavy_2: 300`, `heavy_3: 150`) amidst 100 noise keys.
3. **Boundary & Pathological Cases**: `HyperLogLog(p=12)` validates `4 <= p <= 16` assertions, zero-suffix bit-length handling, and small-range Linear Counting regime (`e <= 2.5 * m`); Top-$K$ heap replacement handles churn from low-frequency distinct keys (`noise_0..noise_99`).
4. **Structural Invariants**: `test_count_min_no_underestimate` enforces the deterministic one-sided invariant `est >= true_cnt` across all unique items, and `HyperLogLog.merge` preserves register-wise maxima (`p` equality check).

```bash
python3 -B -m unittest workspace/projects/01-stream-telemetry/test_stream_telemetry.py -v
```

---

## 5. Benchmark Protocol

[`benchmark.py`](benchmark.py) executes `run_benchmark(n_events=50000)` over $N = 50{,}000$ synthetic IP keys drawn uniformly from 1,000 distinct addresses (`seed=2026`), measuring:
- **HyperLogLog Throughput & Accuracy**: Wall-clock ingestion throughput (events/sec), elapsed seconds, and estimated vs. true unique cardinality (`1,000`).
- **Count-Min + Top-$K$ Throughput**: Ingestion throughput (`epsilon=0.005`, `delta=0.01`, `k=10`) and top-3 recovered heavy hitters.

```bash
python3 -B workspace/projects/01-stream-telemetry/benchmark.py
```

---

## 6. Evaluation Criteria & Rubric

Passing requires **100% unit test pass rate** (`3/3` baseline tests plus any extended boundary tests) and a total score $\ge 80/100$:

| Criterion | Max Points | Grading Standard |
| :--- | :---: | :--- |
| **Correctness & Algorithmic Invariants** | 35 | HLL cardinality relative error $< 5\%$ (`~1.625%` expected at $p=12$); CMS deterministic zero-underestimate (`est >= true_cnt`); Top-$K$ recovers planted heavy hitters; associative `merge()` matches single-stream state. |
| **Asymptotic & Empirical Scaling** | 25 | $O(1)$ per-update HLL / $O(d)$ CMS runtime; fixed $O(2^p)$ and $O(wd)$ space verified without $O(N)$ key-table growth; clean `benchmark.py` throughput execution. |
| **Mathematical Documentation & Proofs** | 20 | Clear derivation/explanation of $1.04/\sqrt{m}$ HLL error, Linear Counting switch threshold, Markov + Chernoff CMS error bound, and conservative update proof preserving non-underestimation. |
| **Edge Cases & Pure-Python Code Quality** | 20 | Strict Python 3.10+ stdlib compliance, full type annotations, clean handling of empty streams / `w == 0` hash suffix / $p$ bounds / heap updates. |
| **Total** | **100** | **Pass threshold: $\ge 80/100$ with zero failing tests** |

---

## 7. Deliverables

- [ ] [`stream_telemetry.py`](stream_telemetry.py): Complete `HyperLogLog`, `CountMinSketch` (conservative update), and `TopKHeavyHitters` engine.
- [ ] [`test_stream_telemetry.py`](test_stream_telemetry.py): Passing `unittest` suite covering cardinality error, zero-underestimate invariant, and heavy-hitter recovery.
- [ ] [`benchmark.py`](benchmark.py): Clean exit-0 throughput and accuracy output log at $N = 50{,}000$ events.
- [ ] Brief empirical trade-off note comparing `epsilon=0.001` (code default) vs. `epsilon=0.01` memory footprint and overestimation noise under skewed Zipf streams.

---

## 8. Skills Demonstrated

- **Algorithmic Skills**: Sublinear space complexity analysis, probabilistic cardinality estimation (HyperLogLog), randomized frequency sketching (Count-Min Sketch + Conservative Update), heap-based heavy-hitter maintenance.
- **Systems Engineering Skills**: Fixed-allocation `bytearray` register packing, reproducible cryptographic hashing (`hashlib` + `struct`), deterministic simulation testing, stream throughput profiling.
- **Related Engineering Domains**: Edge proxy infrastructure, streaming telemetry platforms, network rate-limiting and anomaly-detection systems.

---

## 9. Two-Month Roadmap Fit & File Organization

- **Catalog Reference**: [`docs/projects-catalog.md`](../../../docs/projects-catalog.md)
- **Two-Month Schedule Placement**: **Week 4** (`mandatory_core` across `3h`, `4h`, `5h`, and `6h` daily workload scenarios), scheduled immediately after completing `01-rand` and `02-streaming`.
- **Prerequisites**: [`01-core-tda/randomized-algorithms/`](../../../01-core-tda/randomized-algorithms/README.md) (`01-rand`), [`02-advanced-tda/streaming-algorithms-and-linear-sketches/`](../../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md) (`02-streaming`).

| File | Purpose |
| :--- | :--- |
| [`stream_telemetry.py`](stream_telemetry.py) | Core engine with `TelemetryEvent`, `HyperLogLog`, `CountMinSketch` (`epsilon=0.001` default), and `TopKHeavyHitters`. |
| [`test_stream_telemetry.py`](test_stream_telemetry.py) | Automated `unittest` suite checking HLL cardinality accuracy, CMS zero-underestimation, and Top-$K$ recovery. |
| [`benchmark.py`](benchmark.py) | Throughput and accuracy benchmark runner (`N = 50,000` events). |

```bash
# Execute unit tests
python3 -B -m unittest workspace/projects/01-stream-telemetry/test_stream_telemetry.py -v

# Execute performance benchmark
python3 -B workspace/projects/01-stream-telemetry/benchmark.py
```
