# Practical Project 1: Sublinear Streaming Telemetry & Heavy-Hitter Defense Engine

**Identifier**: `stream-telemetry-engine`  
**Paradigms**: Streaming Algorithms, Linear Sketches, Sublinear Space Complexity, Priority Queues  
**Standard**: AGENTS.md Rules 3, 10 & integrative-project-design Protocol  
**Language**: Pure Python 3 standard library (zero external dependencies)

---

## 1. Problem Statement & Motivation

High-throughput distributed network edges (such as Cloudflare Pingora or Databricks event streams) process millions of telemetry events per second. Tracking exact per-IP connection frequencies or exact unique client counts using traditional hash maps consumes $O(N)$ memory, exhausting cache space and triggering garbage collection pauses.

This project implements an integrated telemetry defense pipeline:
1. **HyperLogLog ($p=12$)**: Tracks unique active IP addresses in fixed $O(2^p)$ bytes with a standard error of $\approx 1.6\%$.
2. **Count-Min Sketch**: Estimates event frequencies with guaranteed one-sided error and conservative update optimization.
3. **Top-$K$ Heavy Hitters**: Maintains a bounded min-heap of candidate attack vectors with $O(1)$ query time.

---

## 2. Verified Industrial Systems Deployments

| Organization / System | Engineering Domain | Algorithmic Deployment & Verified Public Reference |
| :--- | :--- | :--- |
| **Cloudflare (Pingora & pingora-limits)** | Global Edge Proxy & DDoS Mitigation | Employs Count-Min sketches in the open-source `pingora-limits` crate for zero-lock, memory-safe request rate limiting and anomaly filtering at tens of millions of requests per second (Cloudflare Blog 2022/2024). |
| **Databricks & Apache Spark Streaming** | Big Data Analytics & Distributed Telemetry | Implements HyperLogLog sketches for distributed distinct-count aggregation (`approx_count_distinct`), enabling sub-second cardinality queries over petabyte event streams without memory exhaustion. |
| **Redis (HyperLogLog & RedisBloom Modules)** | High-Performance In-Memory Data Store | Standardized production commands `PFADD` / `PFCOUNT` (HyperLogLog) and `CMS.INCRBY` / `CMS.QUERY` (Count-Min sketch) used by Twitter/X, GitHub, and Airbnb for real-time analytics. |

## 3. Engineering Roles & Core Technical Skills

- **Target Engineering Roles**: Edge Proxy Infrastructure Engineer, Streaming Data Platform Engineer, Network Security Telemetry Specialist.
- **Required Core Technical Skills**: Sublinear Space Complexity Analysis, Hash Family Independence (MurmurHash, xxHash), Bitwise Register Packing, SIMD Vectorization, One-Sided Error Guarantees, Cache Line Alignment.

---

## 4. File Organization

| File | Purpose |
| :--- | :--- |
| [`stream_telemetry.py`](stream_telemetry.py) | Core engine with `HyperLogLog`, `CountMinSketch`, and `TopKHeavyHitters`. |
| [`test_stream_telemetry.py`](test_stream_telemetry.py) | Comprehensive test suite checking cardinality and one-sided error guarantees. |
| [`benchmark.py`](benchmark.py) | Throughput and memory benchmark script. |

---

## 5. Running Tests and Benchmarks

```bash
# Execute unit tests
python3 -m unittest workspace/projects/01-stream-telemetry/test_stream_telemetry.py

# Execute performance benchmark
python3 workspace/projects/01-stream-telemetry/benchmark.py
```
