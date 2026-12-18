# Sub-Branch 24.1 — PRAM Hierarchy, the Work-Span DAG Model, Brent's Theorem & Blelloch Scan

> **Parent Treatise**: [Branch 24 Hub (`24-parallel-and-cache-oblivious-algorithms`)](../README.md)  
> **Companion Module**: [`parallel_and_cache_oblivious.py`](../parallel_and_cache_oblivious.py) (`TaskNode`, `WorkSpanDAG`, `simulate_brent_schedule`, `build_parallel_reduction_dag`, `blelloch_exclusive_scan`, `blelloch_inclusive_scan`, `parallel_list_ranking`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) ([Problems 1, 2, 3, 4, 7, 12](../exercises/problems.md#problem-1)) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition (Stages A–B)

How do we design an algorithm once and guarantee that it runs fast whether executed on $4$ laptop cores, $128$ server threads, or $10{,}000$ GPU streaming multiprocessors? Writing explicit message-passing schedules for every processor count $P$ is brittle and hardware-dependent. **Richard Brent (1974)** and **Guy Blelloch (1990)** solved this by replacing processor-centric specifications with the **Work-Span (DAG) Model**:

1. **Two Intrinsic Numbers Characterize Any Parallel Algorithm**:
   - **Work ($W = T_1$)**: The total number of primitive operations across the entire computation (what $1$ processor would execute sequentially).
   - **Span ($D = T_\infty$)**: The length of the longest chain of sequential dependencies (what infinitely many processors would still have to wait through).
   **Brent's Scheduling Theorem** proves that any computation with work $W$ and span $D$ can be scheduled on $P$ processors in $T_P \le \lfloor(W - D)/P\rfloor + D$ time steps. Therefore, as long as an algorithm is **work-efficient** ($W(n) = \Theta(T_{\text{seq}}(n))$) and has **low span** ($D(n) = O(\log^k n)$), it achieves linear speedup $\Theta(P)$ for every processor count $P \le W / D$!
2. **Breaking Apparent Sequential Dependencies (Blelloch Prefix Scan & Wyllie Pointer Jumping)**:
   Operations that look inherently sequential—such as running prefix sums $s_i = \sum_{j=0}^{i-1} a_j$ or finding every node's distance to the end of a linked list—can be reorganized into balanced binary trees or pointer-doubling cascades of depth $O(\log n)$.

---

## 2. Formal Problem Definition, Symbol Table & Worked Trace (Stages C–E)

| Symbol | Formal Definition |
| :--- | :--- |
| $G = (V, E)$ | Computation DAG of unit-time tasks $V$ ($W = \lvert V \rvert$) and precedence edges $E$; longest path has $D$ vertices. |
| $T_P$ | Execution time on $P$ processors; satisfies $\max(\lceil W/P \rceil, D) \le T_P \le \lfloor(W-D)/P\rfloor + D$. |
| $S_P = T_1 / T_P$, $W / D$ | Speedup on $P$ processors ($S_P \le P$) and **Parallelism** $\bar{P} = W / D$ (max useful processor count). |
| $\text{EREW} \subsetneq \text{CREW} \subsetneq \text{CRCW}$ | PRAM models: Exclusive/Concurrent Read, Exclusive/Concurrent Write (Common, Arbitrary, Priority). |
| $\oplus$, $I_\oplus$ | Associative binary operator ($(a \oplus b) \oplus c = a \oplus (b \oplus c)$) and identity ($I_\oplus \oplus a = a \oplus I_\oplus = a$). |

### Worked Trace — Wyllie's Synchronous Pointer Jumping on a 5-Node Linked List
Suppose a 5-node linked list $2 \to 0 \to 4 \to 1 \to 3 \to \text{NULL}(-1)$ is scattered in memory with successor array $\text{succ}^{(0)} = [4, 3, 0, -1, 1]$ and initial hop distances $\text{dist}^{(0)} = [1, 1, 1, 0, 1]$:
- **Round 1 ($t = 1$)**: Every node $i$ with $\text{succ}[i] \neq -1$ sets $\text{dist}^{(1)}[i] = \text{dist}^{(0)}[i] + \text{dist}^{(0)}[\text{succ}^{(0)}[i]]$ and $\text{succ}^{(1)}[i] = \text{succ}^{(0)}[\text{succ}^{(0)}[i]]$:
  - Node $2$ ($\text{succ}=0$): $\text{dist} \leftarrow 1 + 1 = 2$, $\text{succ} \leftarrow \text{succ}[0] = 4$.
  - Node $0$ ($\text{succ}=4$): $\text{dist} \leftarrow 1 + 1 = 2$, $\text{succ} \leftarrow \text{succ}[4] = 1$.
  - Node $4$ ($\text{succ}=1$): $\text{dist} \leftarrow 1 + 1 = 2$, $\text{succ} \leftarrow \text{succ}[1] = 3$.
  - Node $1$ ($\text{succ}=3$): $\text{dist} \leftarrow 1 + 0 = 1$, $\text{succ} \leftarrow \text{succ}[3] = -1$.
  - Node $3$ ($\text{succ}=-1$): $\text{dist} = 0$, $\text{succ} = -1$.
  State after Round 1: $\text{dist}^{(1)} = [2, 1, 2, 0, 2]$, $\text{succ}^{(1)} = [1, -1, 4, -1, 3]$.
- **Round 2 ($t = 2$)**:
  - Node $2$ ($\text{succ}=4$): $\text{dist} \leftarrow 2 + 2 = 4$, $\text{succ} \leftarrow \text{succ}^{(1)}[4] = 3$.
  - Node $0$ ($\text{succ}=1$): $\text{dist} \leftarrow 2 + 1 = 3$, $\text{succ} \leftarrow \text{succ}^{(1)}[1] = -1$.
  - Node $4$ ($\text{succ}=3$): $\text{dist} \leftarrow 2 + 0 = 2$, $\text{succ} \leftarrow \text{succ}^{(1)}[3] = -1$.
  State after Round 2: $\text{dist}^{(2)} = [3, 1, 4, 0, 2]$, $\text{succ}^{(2)} = [-1, -1, 3, -1, -1]$.
- **Round 3 ($t = 3$)**:
  - Node $2$ ($\text{succ}=3$): $\text{dist} \leftarrow 4 + 0 = 4$, $\text{succ} \leftarrow \text{succ}^{(2)}[3] = -1$.
  All pointers are now $-1$, and $\text{dist}^{(3)} = [3, 1, 4, 0, 2]$ gives the exact rank of every node in $\lceil \log_2 5 \rceil = 3$ rounds!

---

## 3. Algorithm Construction, Theorems & Proofs (Stages F–J)

### Blelloch Exclusive Scan Pseudocode with Inductive Invariant
```
Algorithm Blelloch_Exclusive_Scan(A[0 .. 2^L - 1], op, identity):
  // Phase 1: Up-Sweep (Reduce)
  For d = 0 to L - 1:
    In Parallel for k = 0 to 2^(L - d - 1) - 1:
      left  = k * 2^(d + 1) + 2^d - 1
      right = k * 2^(d + 1) + 2^(d + 1) - 1
      A[right] = op(A[left], A[right])
    // Invariant (U_d): Every index r = (k+1)*2^(d+1) - 1 holds op_{j = k*2^(d+1) .. r} A_orig[j].

  A[2^L - 1] = identity
  // Phase 2: Down-Sweep (Distribute)
  For d = L - 1 down to 0:
    In Parallel for k = 0 to 2^(L - d - 1) - 1:
      left  = k * 2^(d + 1) + 2^d - 1
      right = k * 2^(d + 1) + 2^(d + 1) - 1
      temp = A[left]
      A[left]  = A[right]
      A[right] = op(A[right], temp)
    // Invariant (D_d): Every index r = (m+1)*2^d - 1 holds the exclusive prefix sum
    //                  op_{j = 0 .. m*2^d - 1} A_orig[j] of all elements preceding block m!
```

### Theorem 24.1.1 (Correctness & Work-Span Optimality of Blelloch Scan and PRAM Separation)
1. **Inductive Proof of Down-Sweep Invariant $(D_d)$**:
   - *Base Case ($d = L$)*: Prior to the loop, the single block $m = 0$ of size $2^L$ has rightmost index $2^L - 1$ set to `identity` $= \bigoplus_{j=0}^{-1} A_{\text{orig}}[j]$ (empty prefix).
   - *Inductive Step ($d + 1 \to d$)*: Consider any parent block $k$ of size $2^{d+1}$ covering $[k 2^{d+1}, (k+1)2^{d+1}-1]$, split into left half $[k 2^{d+1}, k 2^{d+1} + 2^d - 1]$ (ending at `left`) and right half $[k 2^{d+1} + 2^d, (k+1)2^{d+1}-1]$ (ending at `right`). Before step $d$:
     - By Up-Sweep Invariant $(U_d)$, `temp = A[left]` equals the sum of the left half: $\bigoplus_{j = k 2^{d+1}}^{k 2^{d+1} + 2^d - 1} A_{\text{orig}}[j]$.
     - By Down-Sweep Invariant $(D_{d+1})$, `A[right]` equals the exclusive prefix sum prior to parent block $k$: $\bigoplus_{j = 0}^{k 2^{d+1} - 1} A_{\text{orig}}[j]$.
     Assigning `A[left] <- A[right]` gives the left half the exact exclusive prefix sum prior to $k 2^{d+1}$, and assigning `A[right] <- op(A[right], temp)` concatenates the prefix before $k 2^{d+1}$ with the left half to yield $\bigoplus_{j=0}^{k 2^{d+1} + 2^d - 1} A_{\text{orig}}[j]$, which is the exact exclusive prefix sum prior to the right half! At $d = 0$, every block has size $2^0 = 1$, proving $A[i] = \bigoplus_{j=0}^{i-1} A_{\text{orig}}[j]$.
2. **Work & Span Count**:
   Both up-sweep and down-sweep execute $\sum_{d=0}^{L-1} 2^{L-1-d} = 2^L - 1 = n - 1$ operations across $L = \log_2 n$ parallel steps, giving $W(n) = 2(n - 1) = \Theta(n)$ and $D(n) = 2\log_2 n = \Theta(\log n)$.
3. **PRAM Hierarchy Separation (Cook–Dwork–Reischuk 1986)**:
   Simulating $1$ step of a $P$-processor Priority-CRCW PRAM on an EREW PRAM takes $O(\log P)$ time (by sorting memory requests by `(address, proc_id)` and running a parallel prefix scan to broadcast read values / resolve write winners), and computing the $n$-input Boolean OR requires $\Omega(\log n)$ steps on CREW/EREW PRAM versus $O(1)$ on Common-CRCW PRAM. $\blacksquare$

---

## 4. Complexity Derivations, Failure Modes & Python Correspondence (Stages K–M)

| Parallel Algorithm | Work $W(n)$ | Span $D(n)$ | Parallelism $W/D$ | Companion Implementation |
| :--- | :--- | :--- | :--- | :--- |
| **Binary Tree Reduction** | $n - 1 = \Theta(n)$ | $\lceil \log_2 n \rceil$ | $\Theta(n / \log n)$ | `build_parallel_reduction_dag(n)` |
| **Hillis–Steele Naive Scan** | $\Theta(n \log n)$ (Work-inefficient!) | $\lceil \log_2 n \rceil$ | $\Theta(n)$ | Analyzed in Problem 3 |
| **Blelloch Up/Down Scan** | $2(n - 1) = \Theta(n)$ (Work-optimal!) | $2\lceil \log_2 n \rceil$ | $\Theta(n / \log n)$ | `blelloch_exclusive_scan(arr)` |
| **Wyllie Pointer Jumping** | $\Theta(n \log n)$ | $\lceil \log_2 n \rceil$ | $\Theta(n)$ | `parallel_list_ranking(next_idx)` |
| **Cole–Vishkin List Ranking** | $\Theta(n)$ (via $3$-coloring ruling sets) | $\Theta(\log n)$ | $\Theta(n / \log n)$ | Analyzed in Problem 12 |

### Structural Failure Modes & Edge Cases
1. **Non-Associative Operators in Parallel Scan**: If `op` is non-associative (such as subtraction $a - b$ or floating-point addition with catastrophic cancellation across vastly different scales), tree reordering alters the parenthesization $((a_0 \oplus a_1) \oplus (a_2 \oplus a_3)) \neq (((a_0 \oplus a_1) \oplus a_2) \oplus a_3)$.
2. **In-Place Read-After-Write Race in Pointer Jumping**: In Wyllie's list ranking, updating `succ[i] = succ[succ[i]]` sequentially in-place corrupts `succ[j]` for nodes reading `j` in the same round! `parallel_list_ranking` in [`parallel_and_cache_oblivious.py`](../parallel_and_cache_oblivious.py) allocates double-buffered `new_succ` and `new_dist` per synchronous round (and raises `ValueError` if a cycle is detected after $> n$ rounds).

---

## 5. Connections, Frontier Status & Sub-Branch Mastery Check (Stages N–P)

- **Cross-Branch Bridges**: Blelloch prefix scan is the core engine of parallel stream compaction, parallel radix sort, and parallel BFS frontier expansion, directly supporting parallel octree construction in Branch 23 (`03-scicomp`) and suffix array construction in Branch 25 (`03-strings`).
- **Research Frontier**: **Ghaffari, Grunau, and Rozhoň (FOCS 2023 / STOC 2024)** proved that randomized parallel algorithms using pairwise-independent random variables can be deterministically derandomized in $\text{NC}$ without losing work efficiency.
- **Verified References**: Brent (1974, DOI `10.1145/321812.321815`); Blelloch (1990, CMU-CS-90-190); JáJá (1992); Ghaffari, Grunau & Rozhoň (2023/2024, DOI `10.1109/FOCS57990.2023.00115`).
- **Sub-Branch Mastery Checklist**:
  - [ ] Prove Brent's upper bound $T_P \le \lfloor(W-D)/P\rfloor + D$ for any work-conserving greedy list schedule.
  - [ ] Trace Blelloch's up-sweep and down-sweep on an 8-element array and state both loop invariants $(U_d)$ and $(D_d)$.
  - [ ] Explain why Hillis–Steele scan ($W = \Theta(n\log n)$) is slower than sequential scan when $P < \log_2 n$.
  - [ ] Run `simulate_brent_schedule` and `blelloch_exclusive_scan` in [`parallel_and_cache_oblivious.py`](../parallel_and_cache_oblivious.py).
