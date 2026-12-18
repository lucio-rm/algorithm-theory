# Module 00.4: Elementary Algorithms & Sorting

**Stage**: `00-prerequisites`  
**Directory**: `00-prerequisites/elementary-algorithms/`

---

## 1. Overview

Before designing advanced algorithmic paradigms like Divide and Conquer (`01.01`), Greedy heuristics (`01.02`), Dynamic Programming (`01.04`), or Approximation Algorithms (`01.08`), one must thoroughly master the fundamental searching, comparative sorting, non-comparative linear sorting, and streaming selection primitives.

This module provides an exhaustive mathematical analysis of the $\Omega(n \log n)$ information-theoretic lower bound, formal proofs of stability and non-comparative sorting performance, and tested Python 3 reference implementations.

## 2. Contents of This Module

- **[`theory/fundamentals.md`](theory/fundamentals.md)**:
  1. Binary Search on Monotone Predicates: Search interval invariant maintenance, overflow-safe midpoint calculation, first-true / last-true templates, unimodal array peak location.
  2. Comparative Sorting Algorithms: Insertion Sort (inversion-adaptive $O(n + I)$), Merge Sort ($\Theta(n \log n)$ divide-and-conquer), Quicksort (randomized pivot, Lomuto/Hoare partition, $O(\log n)$ call-stack depth), Heapsort (in-place Max-Heap).
  3. The $\Omega(n \log n)$ Lower Bound: Decision tree model, height $h \ge \log_2(n!)$, Stirling's approximation proof.
  4. Stability: Mathematical formulation, preservation of secondary keys, stabilization via index augmentation.
  5. Non-Comparative Sorting: Counting Sort ($\Theta(n + K)$), LSD Radix Sort ($O(d(n + b))$ with induction proof), Bucket Sort ($\Theta(n)$ expected under uniform continuous distribution).
  6. Selection Paradigms: Quickselect ($O(n)$ expected) vs. Streaming Top-$K$ with Min-Heap ($O(n \log k)$ time, strictly $O(k)$ working memory).
  7. Interactive `<details>` checkpoints testing edge-case analysis.
- **[`exercises/problems.md`](exercises/problems.md)**: 15 graded exercises across **Levels 0–5** with collapsible hints, translating and elevating the FIUBA AyED Divide & Conquer and Sorting guides.
- **[`exercises/solutions.md`](exercises/solutions.md)**: Full mathematical derivations, recurrence proofs, step-by-step traces, and complete Python implementations for all 15 exercises.
- **[`python/sorting_and_searching.py`](python/sorting_and_searching.py)**: Tested Python 3 reference implementations using only the standard library (`binary_search`, `binary_search_predicate`, `find_peak`, `merge_sort`, `quicksort`, `heapsort`, `counting_sort`, `radix_sort_lsd`, `bucket_sort`, and `streaming_top_k`).

## 3. Connections to Later Modules

- **Monotone Predicate Search** $\longrightarrow$ Binary Search on the Answer in Greedy Scheduling (`01.02`), Capacity Scaling in Network Flows (`01.06`), and PTAS parameter search (`01.08`).
- **Divide and Conquer Sorting & Master Theorem** $\longrightarrow$ Advanced Divide and Conquer (`01.01`), Fast Fourier Transform (FFT) polynomial multiplication.
- **Top-K & Streaming Heaps** $\longrightarrow$ Heavy Hitters and Count-Min Sketch in Streaming Algorithms (`02.09`).
- **Decision Tree Lower Bounds** $\longrightarrow$ Adversary arguments and Information-Theoretic Lower Bounds across Advanced TDA (`02`).

## 4. Mastery Verification Checklist

Before advancing past Module `00.4`, verify every competency below without external notes:

- [ ] **Monotone Binary Search Invariants**: Formulate loop invariants for first-true / last-true predicate search and unimodal peak finding without off-by-one or infinite-loop bugs on length-2 intervals.
- [ ] **Comparative Sorting & Stack Depth**: Derive Merge Sort $\Theta(n \log n)$ recurrence, prove expected $O(n \log n)$ Quicksort via indicator comparisons $X_{ij}$, explain $O(\log n)$ tail-call stack optimization, and analyze in-place Heapsort.
- [ ] **Decision-Tree $\Omega(n \log n)$ Lower Bound**: Prove that every deterministic (and randomized via Yao's minimax) comparison sort requires $\ge \lceil \log_2(n!) \rceil = \Omega(n \log n)$ comparisons using Stirling's approximation.
- [ ] **Sorting Stability**: Define stability formally, construct an input where unstable sorting corrupts secondary keys, and explain how index augmentation stabilizes any unstable sort.
- [ ] **Linear-Time Non-Comparative Sorting**: Prove correctness of LSD Radix Sort by induction on digit position (and explain why stability of the inner Counting Sort is mandatory) and derive $\Theta(n)$ expected Bucket Sort under uniform inputs.
- [ ] **Selection & Verification**: Contrast $O(n)$ expected Quickselect against $O(n \log k)$-time / $O(k)$-space Min-Heap streaming Top-$K$, solve all 15 problems in [`exercises/problems.md`](exercises/problems.md) against [`exercises/solutions.md`](exercises/solutions.md), and verify [`python/sorting_and_searching.py`](python/sorting_and_searching.py).
