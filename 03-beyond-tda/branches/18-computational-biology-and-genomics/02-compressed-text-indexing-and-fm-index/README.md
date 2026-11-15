# Sub-Branch 18.2: Compressed Text Indexing and the FM-Index

> **Parent Treatise**: [Branch 18 Monograph](../../18-computational-biology-and-genomics.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`computational_genomics.py`](../computational_genomics.py) (`FMIndex`, `SuffixArray`)  
> **Exercise Suite**: [`problems.md`](../exercises/problems.md) (Exercises 3, 4, 5) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition: Searching Compressed Texts

In the early days of bioinformatics, researchers searched genomes using **Suffix Trees** (Ukkonen 1995), which index all suffixes of a text in $O(n)$ time and answer queries in $O(m)$ time. However, a suffix tree node requires child pointers, suffix links, and coordinate integers, consuming approximately $30–50$ bytes of memory per character. For the $3.1 \times 10^9$ base-pair human genome, a suffix tree requires over $120\,\text{GB}$ of RAM—far too large for consumer computers or standard laboratory workstations.

The **FM-Index** (Ferragina & Manzini 2000) resolved this crisis by marrying data compression with indexing. Built upon the **Burrows-Wheeler Transform (BWT)**, the FM-Index stores a compressed permutation of the reference genome in less than $3.5\,\text{GB}$ of RAM. 

Crucially, the FM-Index allows **Backward Search**: by processing the query pattern $P$ from right to left using the **Last-to-First ($LF$) mapping**, the algorithm counts the exact number of occurrences in $O(|P|)$ operations—*completely independent of the 3-billion-base-pair reference genome length*—without ever decompressing the genome!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $T \in \Sigma^n \$$ | Reference text terminated by unique lexicographically smallest sentinel $\$$. |
| $SA[0 \dots n-1]$ | Suffix Array: sorted permutation of suffix indices such that $T[SA[i] \dots n-1]$ is the $i$-th suffix. |
| $L = \text{BWT}(T)$ | Burrows-Wheeler Transform string: $L[i] = T[(SA[i] - 1) \bmod n]$. |
| $F$ | First column of sorted cyclic rotations of $T$ ($F[i] = T[SA[i]]$). |
| $C[c]$ | Prefix count array: total number of characters in $T$ strictly smaller than $c \in \Sigma$. |
| $\operatorname{Occ}(c, i)$ | Rank query: number of occurrences of character $c$ in prefix $L[0 \dots i-1]$. |
| $[sp, ep)$ | Suffix Array interval of active candidate matches. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### Theorem 1 (The Last-to-First Column Mapping Invariant; Ferragina & Manzini 2000)
Let $F$ and $L = \text{BWT}(T)$ denote the first and last columns of the sorted rotation matrix of $T$. If character $c$ appears at position $i$ in column $L$, then the same character instance appears in column $F$ at index:
$$LF(i) = C[c] + \operatorname{Occ}(c, i).$$
Furthermore, if $i$ corresponds to suffix $T[k \dots n-1]$, then $LF(i)$ corresponds to suffix $T[k-1 \dots n-1]$.

**Step-by-Step Proof**:
1. *Row Structure*: Each row $r$ in the sorted cyclic rotation matrix begins with character $F[r]$ and ends with predecessor character $L[r]$.
2. *Suffix Correspondence*: Row $r$ corresponds to suffix $SA[r]$. Shifting the rotation right by one character prepends $L[r]$ to suffix $SA[r]$, forming suffix $(SA[r] - 1) \bmod n$.
3. *Order Preservation*: Consider two rows $i_1 < i_2$ that both have $L[i_1] = L[i_2] = c$. In row $i_1$, the suffix following $c$ is lexicographically smaller than the suffix following $c$ in row $i_2$ (because $i_1 < i_2$).
4. Prepending the identical character $c$ to both suffixes preserves their strict lexicographical ordering:
   $$c \circ T[SA[i_1] \dots] < c \circ T[SA[i_2] \dots].$$
5. Therefore, the $k$-th occurrence of character $c$ in $L$ must map to the $k$-th occurrence of character $c$ in $F$.
6. Because column $F$ is alphabetically sorted, all occurrences of $c$ are contiguous starting at index $C[c]$. Thus, the $k$-th occurrence is located at index $C[c] + (k - 1) = C[c] + \operatorname{Occ}(c, i)$. $\blacksquare$

### Theorem 2 (Backward Search Complexity)
For any pattern $P \in \Sigma^m$, the number of exact matches in text $T$ can be determined in $O(m)$ time using $2m$ lookups in table $C$ and $\operatorname{Occ}$.

---

## 4. Worked Numerical Trace: Backward Search for $P = \text{"ABA"}$

Let $T = \text{"ABRACADABRA\$"}$ ($n = 12$).  
Sorted suffixes give BWT:
$$L = \text{BWT}(T) = \text{"ARD\$RCAAAABB"}.$$

### Prefix Counts ($C$ Array):
- $C[\$] = 0$
- $C[\text{'A'}] = 1$ (1 of $\$$)
- $C[\text{'B'}] = 6$ (1 of $\$$, 5 of $\text{'A'}$)
- $C[\text{'C'}] = 8$ (1 of $\$$, 5 of $\text{'A'}$, 2 of $\text{'B'}$)
- $C[\text{'D'}] = 9$ (plus 1 of $\text{'C'}$)
- $C[\text{'R'}] = 10$ (plus 1 of $\text{'D'}$)

### Backward Search Steps for $P = \text{"ABA"}$:
1. **Initialize**: $[sp_0, ep_0) = [0, 12)$.
2. **Step 1: Match $P[2] = \text{'A'}$**:
   - $sp_1 = C[\text{'A'}] + \operatorname{Occ}(\text{'A'}, 0) = 1 + 0 = 1$.
   - $ep_1 = C[\text{'A'}] + \operatorname{Occ}(\text{'A'}, 12) = 1 + 5 = 6$.
   - Current interval: $[1, 6)$ (suffixes starting with $\text{'A'}$).
3. **Step 2: Match $P[1] = \text{'B'}$**:
   - $sp_2 = C[\text{'B'}] + \operatorname{Occ}(\text{'B'}, 1) = 6 + 0 = 6$.
   - $ep_2 = C[\text{'B'}] + \operatorname{Occ}(\text{'B'}, 6) = 6 + 0 = 6$.
   - **Prefix Count Evaluation**: Prefix $L[0 \dots 5] = \text{"ARD\$RC"}$ contains zero occurrences of $\text{'B'}$, so $\operatorname{Occ}(\text{'B'}, 6) = 0$. Consequently, both pointers evaluate to $6$.
   - **Interval Collapse**: The active Suffix Array interval collapses to $[sp_2, ep_2) = [6, 6)$, yielding an active count of $ep_2 - sp_2 = 0$.
   - **Combinatorial Invariant**: In $T = \text{"ABRACADABRA\$"}$, no suffix beginning with $\text{'A'}$ is preceded by $\text{'B'}$ (in $L[1 \dots 5] = \text{"RD\$RC"}$, $\text{'B'}$ appears $0$ times, as both occurrences of $\text{'B'}$ in $T$ precede $\text{'R'}$ in `"BRA"`). Because sub-pattern $\text{"BA"}$ does not exist in $T$, pattern $P = \text{"ABA"}$ cannot occur.
   - **Early Termination**: Because $sp_2 \ge ep_2$, the backward search terminates immediately and returns an exact match count of $0$ without examining character $P[0]$.
4. **Alternative Pattern $P = \text{"ABRA"}$**:
   - $P[3]=\text{'A'} \implies [1, 6)$.
   - $P[2]=\text{'R'}: sp = C[\text{'R'}] + \operatorname{Occ}(\text{'R'}, 1) = 10 + 0 = 10$. $ep = C[\text{'R'}] + \operatorname{Occ}(\text{'R'}, 6) = 10 + 2 = 12 \implies [10, 12)$.
   - $P[1]=\text{'B'}: sp = C[\text{'B'}] + \operatorname{Occ}(\text{'B'}, 10) = 6 + 0 = 6$. $ep = C[\text{'B'}] + \operatorname{Occ}(\text{'B'}, 12) = 6 + 2 = 8 \implies [6, 8)$.
   - $P[0]=\text{'A'}: sp = C[\text{'A'}] + \operatorname{Occ}(\text{'A'}, 6) = 1 + 0 = 1$. $ep = C[\text{'A'}] + \operatorname{Occ}(\text{'A'}, 8) = 1 + 2 = 3 \implies [1, 3)$.
   - Final interval: $[1, 3)$. Exact count: $3 - 1 = 2$ occurrences ($T[0 \dots 3]$ and $T[7 \dots 10]$).

---

## 5. Complexity Comparison Table

| Data Structure | Construction Time | Index Size (Bytes/Char) | Human Genome RAM | Pattern Count Time |
| :--- | :--- | :--- | :--- | :--- |
| **Suffix Tree** | $O(n)$ (Ukkonen) | $\approx 30 - 45\,\text{bytes}$ | $\approx 120 - 150\,\text{GB}$ | $O(m)$ |
| **Suffix Array** | $O(n)$ (SA-IS) | $4 - 8\,\text{bytes}$ | $\approx 16 - 24\,\text{GB}$ | $O(m \log n)$ |
| **Compressed Suffix Array (CSA)** | $O(n)$ | $\approx 1.5 - 2.5\,\text{bytes}$ | $\approx 6 - 8\,\text{GB}$ | $O(m \log |\Sigma|)$ |
| **FM-Index (with Wavelet Tree)** | $O(n)$ | $\approx 0.5 - 1.2\,\text{bytes}$ | $\approx 2.5 - 3.5\,\text{GB}$ | $O(m \log |\Sigma|)$ |

---

## 6. Pseudocode with Invariant Assertions

```python
def fm_backward_search(pattern: str, C: dict[str, int], Occ: OccTable) -> tuple[int, int]:
    """Find Suffix Array interval [sp, ep) matching pattern P using backward search.
    
    Invariant: At step k (from m-1 down to 0), [sp, ep) is the exact range of suffixes
    in SA that have pattern[k..m-1] as a prefix.
    Postcondition: Number of matches is max(0, ep - sp).
    """
    m = len(pattern)
    if m == 0:
        return (0, Occ.total_length)
        
    c = pattern[-1]
    sp = C[c]
    ep = C[c] + Occ.rank(c, Occ.total_length)
    
    for i in range(m - 2, -1, -1):
        c = pattern[i]
        sp = C[c] + Occ.rank(c, sp)
        ep = C[c] + Occ.rank(c, ep)
        if sp >= ep:
            return (0, 0)  # Pattern does not occur in text
            
    return (sp, ep)
```

---

## 7. Edge Cases, Pathologies & Counterexamples

1. **Inexact Search Branching Explosion**: Inexact alignment allows up to $k$ mismatches or indels via recursive depth-first backtracking on the FM-Index. If $k \ge 3$, the branching factor explodes, making pure backtracking slower than seed-and-extend heuristics (BWA-MEM).
2. **Locate Query Space-Time Tradeoff**: Storing the full Suffix Array ($SA$) requires $4n$ bytes. To save memory, practical FM-indexes sample $SA$ every $S$ positions (e.g. $S = 32$), using LF-mapping steps to walk backward to the nearest sampled entry in $O(S)$ steps.

---

## 8. Verified Primary Bibliography

1. **Burrows, M., & Wheeler, D. J.** (1994). *A block-sorting lossless data compression algorithm*. SRC Research Report 124, Digital Equipment Corporation.
2. **Ferragina, P., & Manzini, G.** (2000). *Opportunistic data structures with applications*. In Proc. 41st IEEE Annual Symposium on Foundations of Computer Science (FOCS 2000), 390–398. DOI: `10.1109/SFCS.2000.892127`.
3. **Li, H., & Durbin, R.** (2009). *Fast and accurate short read alignment with Burrows–Wheeler transform*. Bioinformatics, 25(14), 1754–1760. DOI: `10.1093/bioinformatics/btp324`.
