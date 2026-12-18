# Information Theory and Coding — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/08-information-theory-and-coding`  
**Companion Implementation**: `../information_and_coding.py`  
**Distribution**: Exactly 7 problems across the 7-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 1, `Level 3`: 1, `Level 4`: 1, `Level 5`: 1, `Level 6`: 1).  
**Instructions**: Attempt each problem independently and record your derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Shannon Entropy, Conditional Entropy, and Mutual Information
- **Difficulty**: `Level 0`
- **Problem Focus**: Compute entropy $H(X)$, conditional entropy $H(Y|X)$, joint entropy $H(X, Y)$, and mutual information $I(X; Y)$ for a Binary Symmetric Channel $\text{BSC}(p)$.
- **Audit Criteria**: Binary entropy function $h_2(p) = -p \log_2 p - (1-p) \log_2(1-p)$, chain rule $H(X, Y) = H(X) + H(Y|X)$, and capacity formula $C = 1 - h_2(p)$.
- **Statement**:
  Let $X \in \{0, 1\}$ be the input to a Binary Symmetric Channel $\text{BSC}(p)$ with transition probability $P(Y=1|X=0) = P(Y=0|X=1) = p \in (0, 1/2)$.
  Let $P(X=0) = \alpha \in (0, 1)$ and $P(X=1) = 1 - \alpha$.
  1. Derive the conditional entropy $H(Y|X)$ and prove that it depends only on the crossover probability $p$, independent of $\alpha$.
  2. Compute the joint entropy $H(X, Y)$ and mutual information $I(X; Y) = H(Y) - H(Y|X)$.
  3. For $p = 0.11$ and uniform input $\alpha = 0.5$, compute $H(X)$, $H(Y|X)$, and $I(X; Y)$ numerically to 4 decimal places.

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Huffman Optimal Prefix-Free Source Coding
- **Difficulty**: `Level 1`
- **Problem Focus**: Construct the optimal Huffman coding tree for a discrete source, prove the Kraft-McMillan inequality $\sum_i 2^{-l_i} \le 1$, and bound the average codeword length.
- **Audit Criteria**: Greedy priority queue tree construction, prefix-free binary string assignment, average length $\bar{L} = \sum p_i l_i$, and Shannon bound $H(X) \le \bar{L} < H(X) + 1$.
- **Statement**:
  Let $X$ be an alphabet of 6 symbols $\Sigma = \{s_1, \dots, s_6\}$ with probability distribution:
  $$p = (0.30, 0.25, 0.20, 0.12, 0.08, 0.05)$$
  1. Build the Huffman tree by iteratively merging the two least probable nodes.
  2. Assign binary codewords to each symbol and verify that the code is prefix-free.
  3. Calculate the source entropy $H(X)$, the average codeword length $\bar{L} = \sum_i p_i l_i$, the redundancy $R = \bar{L} - H(X)$, and verify the Kraft inequality $\sum_i 2^{-l_i} \le 1$.

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Exercise 3: Blahut-Arimoto Alternating Minimization for Channel Capacity
- **Difficulty**: `Level 2`
- **Problem Focus**: Implement the Blahut (1972) and Arimoto (1972) alternating minimization algorithm for computing channel capacity $C = \max_{p(x)} I(X; Y)$ and the optimal prior distribution $p^*(x)$.
- **Audit Criteria**: Transition matrix $W_{x, y}$, posterior update $Q(x|y) = \frac{p(x) W(y|x)}{\sum_{x'} p(x') W(y|x')}$, input prior update $p_{k+1}(x) \propto p_k(x) \exp(\sum_y W(y|x) \ln Q(x|y))$, and sandwich stopping criteria $I_L \le C \le I_U$.
- **Statement**:
  Let $W \in \mathbb{R}^{|X| \times |Y|}$ be a Discrete Memoryless Channel (DMC).
  1. Prove that channel capacity can be expressed as a double maximum:
     $$C = \max_{p \in \Delta_{|X|}} \max_{Q: Y \to \Delta_{|X|}} \sum_{x, y} p(x) W(y|x) \ln\left(\frac{Q(x|y)}{p(x)}\right)$$
  2. Derive the alternating update formulas for $Q(x|y)$ and $p(x)$ that monotonically increase the objective.
  3. Run Blahut-Arimoto in Python for the asymmetric Z-Channel $Z(\delta = 0.25)$ (where $0 \to 0$ with prob 1, and $1 \to 0$ with prob $0.25$) and verify the non-uniform optimal input prior $p^*(1) \approx 0.444$.

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Exercise 4: Reed-Solomon Error Correcting Codes & Singleton Bound
- **Difficulty**: `Level 3`
- **Problem Focus**: Formulate Reed-Solomon codes over finite fields $\mathbb{F}_q$, prove that they meet the Singleton bound with equality ($d_{\min} = n - k + 1$), and verify syndrome-based decoding.
- **Audit Criteria**: Evaluation polynomial $f(x) = \sum_{i=0}^{k-1} m_i x^i$, Vandermonde generator matrix $G$, maximum distance separable (MDS) property, and error-correction capacity $t = \lfloor (n - k)/2 \rfloor$.
- **Statement**:
  A Reed-Solomon code $\text{RS}_q(n, k)$ encodes message polynomial $m(x) \in \mathbb{F}_q[x]$ of degree $< k$ by evaluating $m$ at $n$ distinct field elements $\{\alpha_1, \dots, \alpha_n\} \subseteq \mathbb{F}_q$.
  1. Prove that any non-zero message polynomial $m(x)$ has at most $k - 1$ roots, and deduce that the minimum Hamming distance of $\text{RS}_q(n, k)$ is exactly $d_{\min} = n - k + 1$.
  2. State the Singleton bound for any block code $(n, k, d)$ over an alphabet of size $q$: $d \le n - k + 1$. Conclude that Reed-Solomon codes are Maximum Distance Separable (MDS).
  3. Write a Python implementation of an $\text{RS}_{11}(7, 3)$ code over $\mathbb{F}_{11}$ that encodes a 3-element message and corrects $t = 2$ corrupted symbols.

---

## Level 4 — Advanced Hardness & Complexity (1 Problem)

### Exercise 5: Gallager LDPC Codes & Tanner Graph Belief Propagation
- **Difficulty**: `Level 4`
- **Problem Focus**: Implement Log-Likelihood Ratio (LLR) Sum-Product Belief Propagation on the Tanner graph of a Low-Density Parity-Check (LDPC) code, verifying the hyperbolic tangent check-node update rule.
- **Audit Criteria**: Tanner bipartite graph $G = (V, C, E)$, variable-to-check LLR update $m_{v \to c} = l_v + \sum_{c' \in N(v) \setminus \{c\}} m_{c' \to v}$, check-to-variable rule $m_{c \to v} = 2 \operatorname{atanh}\left(\prod_{v' \in N(c) \setminus \{v\}} \tanh(m_{v' \to c} / 2)\right)$, and syndrome check $H \hat{x}^T = 0 \pmod 2$.
- **Statement**:
  Let $H \in \mathbb{F}_2^{m \times n}$ be a sparse parity-check matrix defining code $\mathcal{C} = \{x \in \mathbb{F}_2^n : H x^T = 0 \pmod 2\}$.
  1. Derive the check-to-variable message update rule in the log-likelihood ratio (LLR) domain:
     $$\tanh\left(\frac{m_{c \to v}}{2}\right) = \prod_{v' \in N(c) \setminus \{v\}} \tanh\left(\frac{m_{v' \to c}}{2}\right)$$
  2. Explain the role of girth (shortest cycle in the Tanner graph) and why 4-cycles cause correlated error feedback that degrades BP convergence.
  3. Implement LDPC Belief Propagation decoding in Python for a $(7, 4)$ code and verify correction of a channel bit-flip error.

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Exercise 6: Arıkan's Polar Codes: Polarization Transform & SC Decoding
- **Difficulty**: `Level 5`
- **Problem Focus**: Derive the channel polarization transform $G_N = B_N F^{\otimes n}$ of Arıkan (2009), prove the Bhattacharyya parameter martingale conservation law, and implement the Successive Cancellation (SC) decoder.
- **Audit Criteria**: Kernel $F = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$, Bhattacharyya recursion $Z(W^-) = 2 Z(W) - Z(W)^2$ and $Z(W^+) = Z(W)^2$, martingale conservation $\frac{1}{N} \sum_i (1 - Z(W_N^{(i)})) = 1 - Z(W)$, frozen bit selection, and $O(N \log N)$ SC decoding.
- **Statement**:
  Let $W: \mathbb{F}_2 \to \mathcal{Y}$ be a binary-input memoryless symmetric channel with Bhattacharyya parameter $Z(W) \in [0, 1]$.
  The two-channel polarization transform synthesizes $W^-: \mathbb{F}_2 \to \mathcal{Y}^2$ and $W^+: \mathbb{F}_2 \to \mathcal{Y}^2 \times \mathbb{F}_2$.
  1. For the Binary Erasure Channel $\text{BEC}(\epsilon)$ where $Z(W) = \epsilon$, prove that $Z(W^+) = \epsilon^2$ and $Z(W^-) = 2\epsilon - \epsilon^2$.
  2. Prove the Martingale Conservation Law: for any block length $N = 2^n$:
     $$\frac{1}{N} \sum_{i=1}^N (1 - Z(W_N^{(i)})) = 1 - Z(W)$$
  3. State Arıkan's Polarization Theorem: as $n \to \infty$, the fraction of synthetic subchannels with $Z(W_N^{(i)}) \to 0$ approaches the channel capacity $I(W)$, while the fraction with $Z(W_N^{(i)}) \to 1$ approaches $1 - I(W)$.
  4. Implement Polar$(16, 8)$ encoding and Successive Cancellation decoding in Python and verify recovery of an 8-bit message over a noisy channel.

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Exercise 7: The Capacity of General Feedback Channels & Multi-Terminal Networks
- **Difficulty**: `Level 6`
- **Problem Focus**: Investigate the open problem of characterizing the Shannon capacity region of multi-terminal networks with feedback, Shannon's two-way channel capacity, and the directed information theory of Massey (1990) and Permuter et al. (2008).
- **Audit Criteria**: Shannon's 1961 two-way channel bounds, inner bound via independent inputs, outer bound via dependence, directed information $I(X^n \to Y^n) = \sum_{i=1}^n I(X^i; Y_i | Y^{i-1})$, and open capacity gap.
- **Statement**:
  In a two-way channel $W(y_1, y_2 | x_1, x_2)$, two terminals simultaneously transmit and receive messages.
  1. Explain Shannon's classic result that feedback does not increase the capacity of memoryless single-user channels ($C_{\text{fb}} = C$).
  2. Contrast single-user channels with multi-terminal channels: explain why feedback *does* increase capacity for multiple-access channels (MAC) and broadcast channels (e.g. Gaarder-Wolf effect).
  3. Formulate Massey's directed information $I(X^n \to Y^n)$ and explain why directed information characterizes the capacity of channels with memory and feedback:
     $$C = \lim_{n \to \infty} \frac{1}{n} \max_{P(x_i | x^{i-1}, y^{i-1})} I(X^n \to Y^n)$$
  4. Write a Python simulator calculating directed information vs mutual information on a channel with 1-step delayed feedback and verifying that feedback strictly increases transmission rate for correlated sources.
