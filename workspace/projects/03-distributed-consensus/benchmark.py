"""
Performance & Scalability Benchmark: Distributed Consensus Engine
==================================================================

Evaluates throughput (committed transactions per second) and latency
across scaling cluster sizes (N in {3, 5, 7}) and injected packet drop rates (0%, 5%, 15%).
"""

import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from consensus_engine import RaftConsensusCluster


def benchmark_consensus(cluster_size: int, drop_rate: float, num_txs: int = 50) -> dict:
    cluster = RaftConsensusCluster(num_nodes=cluster_size, drop_rate=drop_rate)
    leader_id = cluster.run_until_leader(max_ticks=100)
    if leader_id is None:
        return {"status": "ELECTION_FAILED", "committed": 0}

    start_time = time.perf_counter()
    committed = 0
    ticks_total = 0

    for i in range(num_txs):
        ok = cluster.execute_transaction("SET", f"key_{i}", f"val_{i}")
        if ok:
            # Advance simulation until committed or limit reached
            for _ in range(15):
                cluster.step()
                ticks_total += 1
                leader = cluster.get_leader()
                if leader and leader.kv_store.get(f"key_{i}") == f"val_{i}":
                    committed += 1
                    break

    elapsed = time.perf_counter() - start_time
    tps = committed / elapsed if elapsed > 0 else 0.0

    return {
        "cluster_size": cluster_size,
        "drop_rate": drop_rate,
        "txs_submitted": num_txs,
        "txs_committed": committed,
        "elapsed_seconds": elapsed,
        "commits_per_second": tps,
        "ticks_total": ticks_total,
    }


def main():
    print("=" * 70)
    print("  DISTRIBUTED CONSENSUS ENGINE: THROUGHPUT & FAULT TOLERANCE BENCHMARK")
    print("=" * 70)
    print(f"{'Nodes':<8}{'Drop Rate':<12}{'Submitted':<12}{'Committed':<12}{'Time (s)':<12}{'Commits/sec':<12}")
    print("-" * 70)

    test_configs = [
        (3, 0.0),
        (3, 0.05),
        (5, 0.0),
        (5, 0.05),
        (5, 0.15),
        (7, 0.0),
        (7, 0.05),
    ]

    for size, drop in test_configs:
        res = benchmark_consensus(cluster_size=size, drop_rate=drop, num_txs=30)
        drop_pct_str = f"{int(res['drop_rate'] * 100)}%"
        print(
            f"{res['cluster_size']:<8}"
            f"{drop_pct_str:<12}"
            f"{res['txs_submitted']:<12}"
            f"{res['txs_committed']:<12}"
            f"{res['elapsed_seconds']:<12.3f}"
            f"{res['commits_per_second']:<12.1f}"
        )

    print("=" * 70)


if __name__ == "__main__":
    main()
