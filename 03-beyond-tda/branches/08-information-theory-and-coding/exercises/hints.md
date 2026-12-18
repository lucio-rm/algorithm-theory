# Information Theory and Coding — Pedagogical Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/08-information-theory-and-coding`  
**Problem Set**: [`problems.md`](problems.md)  
**Instructions**: Attempt problems independently first. If stuck, consult Tier 1 for conceptual direction. If still stuck, consult Tier 2 for structural decomposition. Use Tier 3 only when you need algebraic or algorithmic specifics.

---

## Hints for Exercise 1: Shannon Entropy, Conditional Entropy, and Mutual Information
- **Tier 1 (Conceptual Clue)**: In a BSC($p$), the channel noise is independent of the input symbol. Once $X$ is known, $Y$ is a Bernoulli random variable with parameter $p$.
- **Tier 2 (Structural / Decomposition Clue)**: The conditional entropy is $H(Y|X) = P(X=0) H(Y|X=0) + P(X=1) H(Y|X=1) = \alpha h_2(p) + (1-\alpha) h_2(p) = h_2(p)$.
- **Tier 3 (Algorithmic / Analytical Clue)**: When $\alpha = 0.5$, by symmetry $P(Y=0) = 0.5(1-p) + 0.5p = 0.5$, so $H(Y) = 1$ bit. Thus $I(X; Y) = H(Y) - H(Y|X) = 1 - h_2(p)$. For $p = 0.11$: $h_2(0.11) = -0.11 \log_2(0.11) - 0.89 \log_2(0.89) \approx 0.5003$. Thus $I(X; Y) \approx 0.4997$ bits.

---

## Hints for Exercise 2: Huffman Optimal Prefix-Free Source Coding
- **Tier 1 (Conceptual Clue)**: Use a min-priority queue to repeatedly extract the two lowest-probability nodes, combine them into an internal node whose weight is their sum, and re-insert into the queue until one root remains.
- **Tier 2 (Structural / Decomposition Clue)**: Traverse from root to leaves: assign '0' to left branch and '1' to right branch. Because symbols reside only at leaves, no codeword can be a prefix of another.
- **Tier 3 (Algorithmic / Analytical Clue)**: Symbols $s_5 (0.08)$ and $s_6 (0.05)$ merge to $0.13$. Next $s_4 (0.12)$ and $0.13$ merge to $0.25$. Then $s_2 (0.25)$ and $0.25$ merge to $0.50$. In parallel, $s_1 (0.30)$ and $s_3 (0.20)$ merge to $0.50$. The root combines the two $0.50$ nodes to $1.00$.

---

## Hints for Exercise 3: Blahut-Arimoto Alternating Minimization for Channel Capacity
- **Tier 1 (Conceptual Clue)**: The Blahut-Arimoto algorithm alternates between optimizing the backward transition probabilities $Q(x|y)$ via Bayes' theorem and optimizing the prior distribution $p(x)$ via exponentiated gradient updates.
- **Tier 2 (Structural / Decomposition Clue)**: The inner loop calculates $c(x) = \exp(\sum_y W(y|x) \ln Q(x|y))$. The updated prior is $p_{k+1}(x) = \frac{p_k(x) c(x)}{\sum_{x'} p_k(x') c(x')}$.
- **Tier 3 (Algorithmic / Analytical Clue)**: The lower bound is $I_L = \sum_x p_k(x) \ln c(x) - \ln(\sum_x p_k(x) c(x))$, and the upper bound is $I_U = \ln(\max_x c(x))$. The difference $I_U - I_L \to 0$ monotonically.

---

## Hints for Exercise 4: Reed-Solomon Error Correcting Codes & Singleton Bound
- **Tier 1 (Conceptual Clue)**: A polynomial of degree $k-1$ is uniquely determined by any $k$ evaluation points. Two distinct degree $< k$ polynomials can agree on at most $k-1$ points.
- **Tier 2 (Structural / Decomposition Clue)**: If two codewords agree on at most $k-1$ positions out of $n$, they must differ on at least $n - (k - 1) = n - k + 1$ positions. This establishes $d_{\min} = n - k + 1$.
- **Tier 3 (Algorithmic / Analytical Clue)**: In $\mathbb{F}_{11}$, to correct $t$ errors, construct the syndrome vector $S_j = \sum_{i=1}^n r_i \alpha_i^j$ for $j = 0, \dots, 2t-1$. Find the error locator polynomial $\Lambda(x) = \prod_{l=1}^t (1 - X_l x)$ using the Berlekamp-Massey algorithm or linear system inversion.

---

## Hints for Exercise 5: Gallager LDPC Codes & Tanner Graph Belief Propagation
- **Tier 1 (Conceptual Clue)**: In Tanner graph BP, variable nodes represent bits and check nodes represent parity equations. Messages exchanged are log-likelihood ratios $L = \ln \frac{P(b=0)}{P(b=1)}$.
- **Tier 2 (Structural / Decomposition Clue)**: At check node $c$, the parity equation is $\bigoplus_{v \in N(c)} x_v = 0$. In terms of signs, this requires $\prod_{v \in N(c)} (-1)^{x_v} = +1$. The hyperbolic tangent maps LLR to expected sign: $\mathbb{E}[(-1)^x] = \tanh(L/2)$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Check-node update: $\tanh(m_{c \to v} / 2) = \prod_{v' \ne v} \tanh(m_{v' \to c} / 2)$. Invert using $2 \operatorname{atanh}(\cdot)$. Add channel LLR $l_v$ at variable nodes. Hard decisions take $\hat{x}_v = 0$ if total LLR $> 0$ else $1$.

---

## Hints for Exercise 6: Arıkan's Polar Codes: Polarization Transform & SC Decoding
- **Tier 1 (Conceptual Clue)**: The 2-bit kernel $F = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ combines two identical copies of channel $W$ into a worse channel $W^-$ and a better channel $W^+$.
- **Tier 2 (Structural / Decomposition Clue)**: In recursive polar coding, frozen bits (set to 0) are assigned to channels whose Bhattacharyya parameter $Z(W_i) \approx 1$. Information bits are assigned to channels with $Z(W_i) \approx 0$.
- **Tier 3 (Algorithmic / Analytical Clue)**: In SC decoding, decisions are made sequentially: bit $u_i$ is decoded from channel LLRs and previous decisions $\hat{u}_1, \dots, \hat{u}_{i-1}$. If $i$ is a frozen index, set $\hat{u}_i = 0$ immediately. If $i$ is an information bit, set $\hat{u}_i = 0$ if $\text{LLR}_i \ge 0$ else $1$.

---

## Hints for Exercise 7: The Capacity of General Feedback Channels
- **Tier 1 (Conceptual Clue)**: In a memoryless single-user channel, feedback cannot create new information about future noise. But in channels with memory or multiple users, feedback allows transmitters to cooperate.
- **Tier 2 (Structural / Decomposition Clue)**: Massey's directed information $I(X^n \to Y^n) = \sum_{i=1}^n I(X^i; Y_i | Y^{i-1})$ excludes the acausal feedback flow from $Y^n$ back to $X^n$.
- **Tier 3 (Algorithmic / Analytical Clue)**: In the Gaarder-Wolf multiple-access channel, feedback informs both senders of collisions, allowing them to act like a 2-antenna array in subsequent time slots, strictly exceeding the non-feedback capacity region.
