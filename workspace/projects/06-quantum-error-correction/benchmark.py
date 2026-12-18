"""
Monte Carlo Threshold & Throughput Benchmark: Quantum Error Correction Engine
=============================================================================

Measures:
1. Topological Surface / Toric Code [[2L^2, 2, L]] logical error rate P_L vs
   physical depolarizing error rate p in [0.01, 0.10] across lattice sizes
   L in {3, 4, 5}, demonstrating exponential error suppression below threshold.
2. Decoder throughput comparison between Minimum-Weight Perfect Matching (MWPM)
   and Delfosse-Nickerson Union-Find Peeling Decoder, plus Steane [[7,1,3]]
   and Shor [[9,1,3]] block codes.
"""

import pathlib
import random
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stabilizer_decoder import (
    ToricCodeLattice,
    ToricMinimumWeightDecoder,
    UnionFindPeelingDecoder,
    sample_depolarizing_error,
    shor_9_1_3_code,
    steane_7_1_3_code,
)


def main() -> None:
    print("=" * 90)
    print("  PROJECT 06 BENCHMARK: QUANTUM STABILIZER & TOPOLOGICAL TORIC CODE DECODING")
    print("=" * 90)

    rng = random.Random(2026)
    physical_rates = [0.01, 0.03, 0.05, 0.08, 0.10]
    trials = 400

    lattices = {l_sz: ToricCodeLattice(l_sz) for l_sz in (3, 4, 5)}
    mwpm_decoders = {
        l_sz: ToricMinimumWeightDecoder(lattices[l_sz]) for l_sz in (3, 4, 5)
    }
    uf_decoders = {
        l_sz: UnionFindPeelingDecoder(lattices[l_sz]) for l_sz in (3, 4, 5)
    }
    steane = steane_7_1_3_code()
    shor = shor_9_1_3_code()

    print(
        f"\n[Part 1] Monte Carlo Depolarizing Channel Logical Error Rate ({trials} shots/point)"
    )
    print("-" * 90)
    header1 = (
        f"{'Phys p':<10}{'Steane [[7,1,3]]':<18}{'Shor [[9,1,3]]':<18}"
        f"{'Toric L=3 (18q)':<18}{'Toric L=4 (32q)':<18}{'Toric L=5 (50q)':<18}"
    )
    print(header1)
    print("-" * 90)

    for p in physical_rates:
        steane_fail = 0
        shor_fail = 0
        toric_fails = {3: 0, 4: 0, 5: 0}

        for _ in range(trials):
            err_st = sample_depolarizing_error(7, p, rng)
            if not steane.correct_error(err_st)[2]:
                steane_fail += 1

            err_sh = sample_depolarizing_error(9, p, rng)
            if not shor.correct_error(err_sh)[2]:
                shor_fail += 1

            for l_sz in (3, 4, 5):
                err_tor = sample_depolarizing_error(lattices[l_sz].num_qubits, p, rng)
                if not mwpm_decoders[l_sz].correct_error(err_tor)[2]:
                    toric_fails[l_sz] += 1

        print(
            f"{p:<10.2f}"
            f"{steane_fail / trials:<18.4f}"
            f"{shor_fail / trials:<18.4f}"
            f"{toric_fails[3] / trials:<18.4f}"
            f"{toric_fails[4] / trials:<18.4f}"
            f"{toric_fails[5] / trials:<18.4f}"
        )

    print(
        "\n[Part 2] Decoder Latency & Throughput Scaling (MWPM vs Union-Find Peeling at p = 0.04)"
    )
    print("-" * 90)
    header2 = (
        f"{'Lattice L':<12}{'Qubits (2L^2)':<16}{'MWPM Time/dec (ms)':<22}"
        f"{'UF Peeling (ms)':<20}{'UF Throughput (dec/s)':<20}"
    )
    print(header2)
    print("-" * 90)

    for l_sz in (3, 4, 5):
        lat = lattices[l_sz]
        mwpm = mwpm_decoders[l_sz]
        uf = uf_decoders[l_sz]
        samples = [
            sample_depolarizing_error(lat.num_qubits, 0.04, rng) for _ in range(200)
        ]

        t0 = time.perf_counter()
        for err in samples:
            mwpm.decode(err)
        mwpm_ms = (time.perf_counter() - t0) * 1000.0 / len(samples)

        t1 = time.perf_counter()
        for err in samples:
            uf.decode(err)
        uf_elapsed = time.perf_counter() - t1
        uf_ms = uf_elapsed * 1000.0 / len(samples)
        uf_tput = len(samples) / uf_elapsed if uf_elapsed > 0 else 0.0

        print(
            f"L = {l_sz:<8}{lat.num_qubits:<16}{mwpm_ms:<22.4f}"
            f"{uf_ms:<20.4f}{uf_tput:<20.1f}"
        )

    print("=" * 90)


if __name__ == "__main__":
    main()
