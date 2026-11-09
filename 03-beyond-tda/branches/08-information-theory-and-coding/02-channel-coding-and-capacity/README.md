# Sub-Branch 08.2: Channel Coding and Capacity

**Parent Branch**: [`../`](../README.md) (Information Theory and Coding)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Channel coding addresses error control: adding structured redundancy to transmitted messages so that a receiver can detect and correct transmission errors caused by noise, interference, and packet corruption.

---

## 2. Mathematical Formalization

### 2.1 Linear Block Codes
An $[n, k, d]$ linear block code over $\mathbb{F}_2$ encodes $k$ message bits into $n$ transmitted bits with minimum Hamming distance $d$.
- **Generator Matrix**: $G \in \mathbb{F}_2^{k \times n}$; codeword $c = m G$.
- **Parity-Check Matrix**: $H \in \mathbb{F}_2^{(n-k) \times n}$; a vector $c$ is a valid codeword iff $H c^\top = 0$.
- Syndrome decoding: $s = H r^\top$ identifies the error vector $e$ with minimum weight.
- **Hamming Bound (Sphere-Packing)**: $2^n \ge 2^k \sum_{i=0}^{\lfloor (d-1)/2 \rfloor} \binom{n}{i}$.

### 2.2 Modern Capacity-Approaching Codes
1. **Low-Density Parity-Check (LDPC) Codes**:
   - Defined by sparse bipartite Tanner graphs between bit nodes and check nodes.
   - Decoded using the **Sum-Product Algorithm (Belief Propagation)** passing log-likelihood ratio (LLR) messages iteratively along graph edges in $O(n)$ time per iteration.
2. **Polar Codes (Arıkan 2009)**:
   - Uses the recursive Kronecker transformation $G_N = B_N G_2^{\otimes \log_2 N}$.
   - Channel polarization splits $N$ identical channels into pure noise and pure capacity channels, decoded in $O(N \log N)$ time via Successive Cancellation List (SCL) decoding with CRC aiding.

---

## 3. Enterprise Applications

- **Wi-Fi 6 / 7 (IEEE 802.11ax/be)**: High-order QAM modulations protected by LDPC block codes.
- **Enterprise Storage (Solid-State Drives - SSDs)**: Hardware LDPC controllers correcting raw flash bit-error rates across billions of write/erase cycles.
