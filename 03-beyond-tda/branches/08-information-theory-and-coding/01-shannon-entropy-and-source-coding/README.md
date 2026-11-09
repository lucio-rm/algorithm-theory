# Sub-Branch 08.1: Shannon Entropy and Source Coding

**Parent Branch**: [`../`](../README.md) (Information Theory and Coding)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Lossless source coding addresses data compression: representing sequences of symbols from an alphabet $\mathcal{X}$ using the minimum expected number of binary bits, such that the original source sequence can be reconstructed perfectly without loss. Shannon's entropy $H(X)$ defines the fundamental theoretical limit.

---

## 2. Mathematical Formalization

### 2.1 Information Measures
- **Shannon Entropy**: $H(X) = -\sum_x p(x) \log_2 p(x)$.
- **Kullback-Leibler Divergence (Relative Entropy)**:
  $$D_{\text{KL}}(P \parallel Q) = \sum_{x \in \mathcal{X}} P(x) \log_2 \frac{P(x)}{Q(x)}$$
  Always non-negative ($D_{\text{KL}} \ge 0$, Information Inequality via Jensen's inequality).
- **Data Processing Inequality**: If $X \to Y \to Z$ forms a Markov chain, then $I(X; Z) \le I(X; Y)$.

### 2.2 Kraft-McMillan Inequality and Optimal Codes
For any uniquely decodable binary code with codeword lengths $\ell_1, \dots, \ell_m$:
$$\sum_{i=1}^m 2^{-\ell_i} \le 1$$
- **Huffman Coding (1952)**: Greedy bottom-up merging of the two least probable symbols builds an optimal prefix-free tree in $O(m \log m)$ time.
- **Arithmetic Coding**: Encodes an entire string into a single sub-interval of $[0, 1)$, achieving expected length within 2 bits of the true Shannon entropy for arbitrarily long sequences.

---

## 3. Enterprise Applications

- **Streaming Video / Audio Codecs (H.265 / AV1 / Opus)**: Using context-adaptive binary arithmetic coding (CABAC) to compress entropy residuals in real time.
- **High-Throughput Compression (Zstandard / Snappy)**: Core decompression pipelines in Google BigQuery, Apache Parquet, and Linux kernel btrfs.
