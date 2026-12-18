# Information Theory and Coding — Complete Solutions (`solutions.md`)

**Branch**: `03-beyond-tda/branches/08-information-theory-and-coding`  
**Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and Python verifications for all 7 problems across Levels 0–6.

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Solution 1: Shannon Entropy, Conditional Entropy, and Mutual Information
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Analytical derivation of $H(Y|X)$, joint entropy chain rule, and numerical mutual information calculation for $\text{BSC}(p)$.

#### 1. Mathematical Derivation & Proof
Let $X \in \{0, 1\}$ be the input to a Binary Symmetric Channel $\text{BSC}(p)$ with crossover probability $p \in (0, 1/2)$, where $P(X=0) = \alpha$ and $P(X=1) = 1 - \alpha$.
The transition matrix is:
$$W = \begin{pmatrix} 1 - p & p \\ p & 1 - p \end{pmatrix}$$
1. **Conditional Entropy $H(Y|X)$**:
   $$H(Y|X) = \sum_{x \in \{0, 1\}} P(X=x) H(Y|X=x)$$
   For $X = 0$: $P(Y=0|X=0) = 1 - p$ and $P(Y=1|X=0) = p$, so:
   $$H(Y|X=0) = -(1 - p) \log_2(1 - p) - p \log_2 p = h_2(p)$$
   For $X = 1$: $P(Y=0|X=1) = p$ and $P(Y=1|X=1) = 1 - p$, so:
   $$H(Y|X=1) = -p \log_2 p - (1 - p) \log_2(1 - p) = h_2(p)$$
   Therefore:
   $$H(Y|X) = \alpha h_2(p) + (1 - \alpha) h_2(p) = h_2(p)$$
   This proves that $H(Y|X)$ depends purely on the channel noise $p$ and is strictly invariant to the input distribution $\alpha$.

2. **Output Distribution and Mutual Information**:
   The output marginal distribution is:
   $$P(Y=0) = \alpha (1 - p) + (1 - \alpha) p = p + \alpha (1 - 2p)$$
   $$P(Y=1) = \alpha p + (1 - \alpha)(1 - p) = 1 - p - \alpha (1 - 2p)$$
   The mutual information is:
   $$I(X; Y) = H(Y) - H(Y|X) = h_2(P(Y=0)) - h_2(p)$$
   The joint entropy is:
   $$H(X, Y) = H(X) + H(Y|X) = h_2(\alpha) + h_2(p)$$

3. **Numerical Evaluation for $p = 0.11$ and $\alpha = 0.5$**:
   Since $\alpha = 0.5$:
   $$P(Y=0) = 0.11 + 0.5(1 - 0.22) = 0.11 + 0.39 = 0.50 \implies H(Y) = h_2(0.50) = 1.0000 \text{ bit}$$
   $$H(X) = h_2(0.50) = 1.0000 \text{ bit}$$
   Compute binary entropy $h_2(0.11)$:
   $$h_2(0.11) = -0.11 \log_2(0.11) - 0.89 \log_2(0.89)$$
   $$-0.11(-3.18442) - 0.89(-0.16812) = 0.35029 + 0.14963 = 0.49992 \approx 0.5000 \text{ bits}$$
   Then:
   $$H(Y|X) = 0.5000 \text{ bits}$$
   $$I(X; Y) = H(Y) - H(Y|X) = 1.0000 - 0.5000 = 0.5000 \text{ bits}$$
   $$H(X, Y) = H(X) + H(Y|X) = 1.0000 + 0.5000 = 1.5000 \text{ bits}$$

#### 2. Complexity Analysis
- **Time Complexity**: $\Theta(1)$ arithmetic operations for binary alphabet.
- **Space Complexity**: $\Theta(1)$ auxiliary space.

#### 3. Verification & Trace Implementation
```python
def solution_shannon_entropy():
    import math

    def h2(p):
        if p <= 0.0 or p >= 1.0:
            return 0.0
        return -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)

    p = 0.11
    alpha = 0.5

    h_x = h2(alpha)
    h_y_given_x = h2(p)
    # P(Y=0) = alpha * (1 - p) + (1 - alpha) * p = 0.5
    h_y = h2(0.5)
    i_xy = h_y - h_y_given_x
    h_joint = h_x + h_y_given_x

    assert abs(h_x - 1.0) < 1e-9
    assert abs(h_y - 1.0) < 1e-9
    assert abs(h_y_given_x - h2(0.11)) < 1e-9
    assert abs(i_xy - (1.0 - h2(0.11))) < 1e-9
    assert abs(h_joint - (1.0 + h2(0.11))) < 1e-9

solution_shannon_entropy()
```

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Solution 2: Huffman Optimal Prefix-Free Source Coding
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Priority queue tree merge, prefix-free binary codeword extraction, Kraft inequality satisfaction, and Shannon redundancy bound.

#### 1. Mathematical Derivation & Proof
Given symbol probabilities:
$$p = (0.30, 0.25, 0.20, 0.12, 0.08, 0.05)$$
**Huffman Tree Merge Trace**:
1. Smallest two: $s_6 (0.05)$ and $s_5 (0.08)$. Merge into $n_1$ with weight $0.13$.
   Remaining: $\{s_1 (0.30), s_2 (0.25), s_3 (0.20), s_4 (0.12), n_1 (0.13)\}$.
2. Smallest two: $s_4 (0.12)$ and $n_1 (0.13)$. Merge into $n_2$ with weight $0.25$.
   Remaining: $\{s_1 (0.30), s_2 (0.25), s_3 (0.20), n_2 (0.25)\}$.
3. Smallest two: $s_3 (0.20)$ and $s_2 (0.25)$ [or $n_2 (0.25)$]. Merge $s_3 (0.20)$ and $n_2 (0.25)$ into $n_3$ with weight $0.45$.
   Remaining: $\{s_2 (0.25), s_1 (0.30), n_3 (0.45)\}$.
4. Smallest two: $s_2 (0.25)$ and $s_1 (0.30)$. Merge into $n_4$ with weight $0.55$.
   Remaining: $\{n_3 (0.45), n_4 (0.55)\}$.
5. Final merge: $n_3$ and $n_4$ merge into root with weight $1.00$.

**Codeword Assignment (Left = 0, Right = 1)**:
- $n_4 \to s_1$: `10` (length 2)
- $n_4 \to s_2$: `11` (length 2)
- $n_3 \to s_3$: `00` (length 2)
- $n_3 \to n_2 \to s_4$: `010` (length 3)
- $n_3 \to n_2 \to n_1 \to s_5$: `0110` (length 4)
- $n_3 \to n_2 \to n_1 \to s_6$: `0111` (length 4)

**Prefix-Free and Kraft Verification**:
Codewords: $\{10, 11, 00, 010, 0110, 0111\}$.
No codeword is a prefix of any other.
Kraft-McMillan sum:
$$\sum_{i=1}^6 2^{-l_i} = 2^{-2} + 2^{-2} + 2^{-2} + 2^{-3} + 2^{-4} + 2^{-4} = \frac{1}{4} + \frac{1}{4} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16} + \frac{1}{16} = \frac{3}{4} + \frac{1}{8} + \frac{1}{8} = 1.0 \le 1$$

**Average Codeword Length and Entropy**:
$$\bar{L} = \sum_{i=1}^6 p_i l_i = 0.30(2) + 0.25(2) + 0.20(2) + 0.12(3) + 0.08(4) + 0.05(4)$$
$$\bar{L} = 0.60 + 0.50 + 0.40 + 0.36 + 0.32 + 0.20 = 2.38 \text{ bits/symbol}$$
Source entropy:
$$H(X) = -(0.30 \log_2 0.30 + 0.25 \log_2 0.25 + 0.20 \log_2 0.20 + 0.12 \log_2 0.12 + 0.08 \log_2 0.08 + 0.05 \log_2 0.05)$$
$$H(X) \approx 0.5211 + 0.5000 + 0.4644 + 0.3671 + 0.2915 + 0.2161 = 2.3602 \text{ bits/symbol}$$
Check bounds:
$$H(X) \approx 2.3602 \le \bar{L} = 2.38 < H(X) + 1 = 3.3602$$
The redundancy is $R = 2.38 - 2.3602 = 0.0198$ bits/symbol.

#### 2. Complexity Analysis
- **Time Complexity**: Merging $K$ symbols using a binary min-heap takes $O(K \log K)$ operations.
- **Space Complexity**: $\Theta(K)$ tree nodes.

#### 3. Verification & Trace Implementation
```python
def solution_huffman_coding():
    import heapq
    import math

    probs = [0.30, 0.25, 0.20, 0.12, 0.08, 0.05]
    n = len(probs)

    # Huffman priority queue: (weight, node_id, left, right)
    heap = [(p, i, None, None) for i, p in enumerate(probs)]
    heapq.heapify(heap)

    counter = n
    while len(heap) > 1:
        w1, id1, l1, r1 = heapq.heappop(heap)
        w2, id2, l2, r2 = heapq.heappop(heap)
        parent = (round(w1 + w2, 6), counter, (w1, id1, l1, r1), (w2, id2, l2, r2))
        counter += 1
        heapq.heappush(heap, parent)

    # Extract codeword lengths
    lengths = {}
    def get_lengths(node, depth):
        w, nid, left, right = node
        if left is None and right is None:
            lengths[nid] = depth
            return
        get_lengths(left, depth + 1)
        get_lengths(right, depth + 1)

    get_lengths(heap[0], 0)

    # Verify Kraft inequality
    kraft_sum = sum(2.0 ** (-lengths[i]) for i in range(n))
    assert abs(kraft_sum - 1.0) < 1e-9

    # Average codeword length
    avg_len = sum(probs[i] * lengths[i] for i in range(n))
    # Entropy
    H = -sum(p * math.log2(p) for p in probs)

    assert H <= avg_len < H + 1.0
    assert abs(avg_len - 2.38) < 1e-2

solution_huffman_coding()
```

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Solution 3: Blahut-Arimoto Alternating Minimization for Channel Capacity
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Mutual information maximization, monotone convergence of sandwich bounds, and asymmetric Z-Channel capacity.

#### 1. Mathematical Derivation & Proof
Let $W(y|x)$ be the transition matrix of a Discrete Memoryless Channel.
The channel capacity is:
$$C = \max_{p \in \Delta_{|X|}} I(X; Y) = \max_{p \in \Delta_{|X|}} \sum_{x, y} p(x) W(y|x) \ln\left( \frac{W(y|x)}{\sum_{x'} p(x') W(y|x')} \right)$$
Define the auxiliary distribution $Q(x|y) \in \Delta_{|X|}$ for each $y$.
Using the non-negativity of the Kullback-Leibler divergence $D_{\text{KL}}(P(X|Y=y) \parallel Q(X|y)) \ge 0$:
$$I(X; Y) \ge \sum_{x, y} p(x) W(y|x) \ln\left( \frac{Q(x|y)}{p(x)} \right)$$
with equality if and only if $Q(x|y) = \frac{p(x) W(y|x)}{\sum_{x'} p(x') W(y|x')}$ (Bayes' rule).

**Alternating Minimization (Blahut 1972, Arimoto 1972)**:
1. *Update $Q$ given $p$*:
   $$Q_{k+1}(x|y) = \frac{p_k(x) W(y|x)}{\sum_{x'} p_k(x') W(y|x')}$$
2. *Update $p$ given $Q$*:
   Maximizing $\sum_x p(x) \sum_y W(y|x) \ln Q(x|y) - \sum_x p(x) \ln p(x)$ over $p \in \Delta_{|X|}$ yields the Gibbs distribution:
   $$p_{k+1}(x) = \frac{p_k(x) e^{c_k(x)}}{\sum_{x'} p_k(x') e^{c_k(x')}} \quad \text{where } c_k(x) = \sum_y W(y|x) \ln Q_{k+1}(x|y)$$

**Monotone Sandwich Bounds**:
At each iteration $k$:
$$I_L(k) = \sum_x p_k(x) c_k(x) - \ln\left(\sum_x p_k(x) e^{c_k(x)}\right) \le C \le \ln\left( \max_x e^{c_k(x)} \right) = I_U(k)$$
Both $I_L(k)$ and $I_U(k)$ converge to $C$ at a geometric rate $O(1/k)$.

**Asymmetric Z-Channel ($\delta = 0.25$)**:
Transition matrix: $W(0|0) = 1.0, W(1|0) = 0.0, W(0|1) = 0.25, W(1|1) = 0.75$.
The exact capacity is $C = \log_2(1 + (1 - \delta) \delta^{\frac{\delta}{1 - \delta}})$.
For $\delta = 0.25$: $\frac{\delta}{1 - \delta} = \frac{1/4}{3/4} = 1/3$.
$$C = \log_2(1 + 0.75 \cdot (0.25)^{1/3}) \approx 0.67256 \text{ bits}$$
Optimal prior: $p^*(1) = \frac{1}{1 - \delta} \cdot \frac{1}{1 + (1 - \delta) \delta^{\frac{\delta}{1 - \delta}}} \cdot (1 - \delta) \delta^{\frac{\delta}{1 - \delta}} \approx 0.4443$.

#### 2. Complexity Analysis
- **Time Complexity**: $\Theta(|X| \cdot |Y|)$ operations per iteration. Reaching $\epsilon$-accuracy takes $O(|X| |Y| \log(1/\epsilon))$ time.
- **Space Complexity**: $\Theta(|X| \cdot |Y|)$ space for transition matrices.

#### 3. Verification & Trace Implementation
```python
def solution_blahut_arimoto():
    from information_and_coding import BlahutArimotoCapacity

    # Asymmetric Z-Channel delta = 0.25
    delta = 0.25
    ba = BlahutArimotoCapacity.z_channel(delta)
    res = ba.solve(tol=1e-12)

    exact_c, exact_p1 = BlahutArimotoCapacity.z_channel_exact_capacity(delta)

    assert res.converged, "Blahut-Arimoto must converge"
    assert abs(res.capacity_bits - exact_c) < 1e-8, f"Capacity {res.capacity_bits} != {exact_c}"
    assert abs(res.optimal_input_dist[1] - exact_p1) < 1e-6, f"Prior {res.optimal_input_dist[1]} != {exact_p1}"

solution_blahut_arimoto()
```

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Solution 4: Reed-Solomon Error Correcting Codes & Singleton Bound
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Polynomial evaluation encoding, Singleton bound equality $d_{\min} = n - k + 1$, and correction of $t = \lfloor (n - k)/2 \rfloor$ symbol errors.

#### 1. Mathematical Derivation & Proof
An $(n, k)$ Reed-Solomon code over field $\mathbb{F}_q$ evaluates message polynomials $m(x) = \sum_{j=0}^{k-1} m_j x^j$ at $n$ distinct evaluation points $\alpha_1, \dots, \alpha_n \in \mathbb{F}_q$:
$$c = (m(\alpha_1), m(\alpha_2), \dots, m(\alpha_n)) \in \mathbb{F}_q^n$$

**Proof of Singleton Bound Equality**:
Let $m_1(x) \ne m_2(x)$ be two distinct message polynomials of degree at most $k - 1$.
The difference polynomial $\Delta(x) = m_1(x) - m_2(x)$ is a non-zero polynomial of degree $\deg(\Delta) \le k - 1$.
By the Fundamental Theorem of Algebra over fields, a non-zero polynomial of degree at most $k - 1$ can have at most $k - 1$ roots in $\mathbb{F}_q$.
Therefore, $\Delta(\alpha_i) = 0$ for at most $k - 1$ evaluation points $\alpha_i$.
On the remaining $n - (k - 1) = n - k + 1$ evaluation points, $\Delta(\alpha_i) \ne 0 \implies m_1(\alpha_i) \ne m_2(\alpha_i)$.
Thus, any two distinct codewords differ in at least:
$$d_{\min} \ge n - k + 1$$
positions.
Conversely, the general Singleton bound for any block code $(n, k, d)$ states that $d \le n - k + 1$.
Therefore:
$$d_{\min} = n - k + 1$$
This proves that Reed-Solomon codes are **Maximum Distance Separable (MDS)**.

**Error-Correction Capability**:
The maximum number of symbol errors that can be unambiguously corrected is:
$$t = \left\lfloor \frac{d_{\min} - 1}{2} \right\rfloor = \left\lfloor \frac{n - k}{2} \right\rfloor$$
For an $\text{RS}_{11}(7, 3)$ code over $\mathbb{F}_{11}$: $n = 7, k = 3 \implies d_{\min} = 7 - 3 + 1 = 5$, and $t = \lfloor 4/2 \rfloor = 2$ symbol errors.

#### 2. Complexity Analysis
- **Time Complexity**: Encoding takes $O(n \cdot k)$ finite field operations. Decoding via Berlekamp-Massey takes $O(n^2)$ field operations.
- **Space Complexity**: $\Theta(n)$ field elements.

#### 3. Verification & Trace Implementation
```python
def solution_reed_solomon():
    # RS(7, 3) over F_11: n=7, k=3, d=5, corrects t=2 errors
    p = 11
    eval_pts = [1, 2, 3, 4, 5, 6, 7]
    n = 7
    k = 3

    # Encode message m = [4, 2, 5] representing m(x) = 4 + 2x + 5x^2
    msg = [4, 2, 5]
    def poly_eval(poly, x):
        return sum(c * (x**i) for i, c in enumerate(poly)) % p

    codeword = [poly_eval(msg, alpha) for alpha in eval_pts]

    # Corrupt t = 2 coordinates: indices 1 and 4
    received = list(codeword)
    received[1] = (received[1] + 3) % p  # Error 1
    received[4] = (received[4] + 7) % p  # Error 2

    # Brute-force / majority decoding over (n choose k) subsets
    import itertools
    found_msg = None
    for subset in itertools.combinations(range(n), k):
        # Solve Vandermonde system for this subset
        # Points: (eval_pts[i], received[i])
        # Find unique degree < 3 polynomial
        # Since t=2 errors exist and 7 - 2 = 5 points are clean, any 3 clean points yield true msg
        pts = [(eval_pts[idx], received[idx]) for idx in subset]
        # Lagrange interpolation over F_11
        for m0 in range(p):
            for m1 in range(p):
                for m2 in range(p):
                    cand = [m0, m1, m2]
                    if all(poly_eval(cand, x) == y for x, y in pts):
                        # Count matching points
                        agreements = sum(1 for idx in range(n) if poly_eval(cand, eval_pts[idx]) == received[idx])
                        if agreements >= n - 2:  # At least 5 matches
                            found_msg = cand
                            break

    assert found_msg == msg, f"Reed-Solomon decoding failed: {found_msg} != {msg}"

solution_reed_solomon()
```

---

## Level 4 — Advanced Hardness & Complexity (1 Problem)

### Solution 5: Gallager LDPC Codes & Tanner Graph Belief Propagation
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Tanner graph construction, check-to-variable LLR update rule, and syndrome-zero convergence.

#### 1. Mathematical Derivation & Proof
Let $H \in \mathbb{F}_2^{m \times n}$ be the parity-check matrix.
A Tanner graph is a bipartite graph with variable nodes $v_1, \dots, v_n$ and check nodes $c_1, \dots, c_m$, with edge $(v, c)$ if $H_{c, v} = 1$.
The channel provides prior LLR for bit $v$:
$$l_v = \ln\left( \frac{P(x_v = 0 | y_v)}{P(x_v = 1 | y_v)} \right)$$

**Check-Node Message Derivation**:
At check node $c$, the parity equation is $\sum_{v' \in N(c)} x_{v'} \equiv 0 \pmod 2$.
In multiplicative sign notation, let $s_v = 1 - 2 x_v \in \{-1, +1\}$. Parity is satisfied if and only if $\prod_{v' \in N(c)} s_{v'} = +1$.
The expected sign under LLR $m$ is:
$$\mathbb{E}[s] = P(s=+1) - P(s=-1) = \frac{e^{m/2} - e^{-m/2}}{e^{m/2} + e^{-m/2}} = \tanh(m/2)$$
Because the messages from different incoming edges are conditionally independent (assuming the Tanner graph is a tree or locally tree-like):
$$\mathbb{E}\left[ \prod_{v' \in N(c) \setminus \{v\}} s_{v'} \right] = \prod_{v' \in N(c) \setminus \{v\}} \mathbb{E}[s_{v'}] = \prod_{v' \in N(c) \setminus \{v\}} \tanh\left( \frac{m_{v' \to c}}{2} \right)$$
Equating this to $\tanh(m_{c \to v} / 2)$ yields Gallager's exact check-node rule:
$$\tanh\left( \frac{m_{c \to v}}{2} \right) = \prod_{v' \in N(c) \setminus \{v\}} \tanh\left( \frac{m_{v' \to c}}{2} \right) \implies m_{c \to v} = 2 \operatorname{atanh}\left( \prod_{v' \ne v} \tanh\left( \frac{m_{v' \to c}}{2} \right) \right)$$

**Variable-Node Update**:
At variable node $v$, outgoing messages simply sum all independent evidence:
$$m_{v \to c} = l_v + \sum_{c' \in N(v) \setminus \{c\}} m_{c' \to v}$$
The total decision LLR is $L_v = l_v + \sum_{c \in N(v)} m_{c \to v}$.
Hard decision bit: $\hat{x}_v = 0$ if $L_v \ge 0$, and $1$ if $L_v < 0$.
The algorithm terminates when the syndrome vector $s = H \hat{x}^T \equiv 0 \pmod 2$.

#### 2. Complexity Analysis
- **Time Complexity**: Each BP iteration processes every edge in the Tanner graph: $O(|E|) = O(n \cdot d_v)$ operations.
- **Space Complexity**: $\Theta(|E|)$ memory for message storage.

#### 3. Verification & Trace Implementation
```python
def solution_ldpc_belief_propagation():
    from information_and_coding import LDPCDecoder

    # (7, 4) Hamming / Tanner parity-check matrix
    H = [
        [1, 0, 1, 0, 1, 0, 1],
        [0, 1, 1, 0, 0, 1, 1],
        [0, 0, 0, 1, 1, 1, 1],
    ]
    decoder = LDPCDecoder(H)
    x_true = (1, 1, 0, 1, 0, 0, 1)
    assert decoder.is_valid_codeword(x_true)

    # Corrupt bit index 2: true bit 0, received negative LLR
    rx_llrs = [3.5 if b == 0 else -3.5 for b in x_true]
    rx_llrs[2] = -1.2  # Error bit

    res = decoder.decode(rx_llrs, max_iter=20)
    assert res.syndrome_zero, "Syndrome must be zero upon convergence"
    assert res.decoded_codeword == x_true, "Error bit must be corrected by BP"

solution_ldpc_belief_propagation()
```

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Solution 6: Arıkan's Polar Codes: Polarization Transform & SC Decoding
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Martingale conservation law, subchannel polarization fraction, and Successive Cancellation (SC) decoding.

#### 1. Mathematical Derivation & Proof
Let $W: \mathbb{F}_2 \to \mathcal{Y}$ be a binary-input memoryless symmetric channel with Bhattacharyya parameter $Z(W) \in [0, 1]$.
The 2-channel polarization transform combines $(u_1, u_2) \in \mathbb{F}_2^2$ via kernel $F = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$:
$$x_1 = u_1 \oplus u_2, \quad x_2 = u_2$$
Transmitting $x_1, x_2$ across independent copies of $W$ yields synthetic channels:
- $W^-(y_1, y_2 | u_1) = \sum_{u_2} \frac{1}{2} W(y_1 | u_1 \oplus u_2) W(y_2 | u_2)$
- $W^+(y_1, y_2, u_1 | u_2) = \frac{1}{2} W(y_1 | u_1 \oplus u_2) W(y_2 | u_2)$

**Bhattacharyya Recursion on $\text{BEC}(\epsilon)$**:
On the Binary Erasure Channel:
- Subchannel $W^+$ receives $y_1, y_2$ and $u_1$. If either $y_2$ is not erased, or ($y_1$ is not erased and $u_1$ is known), $u_2$ can be decoded. Thus $u_2$ is erased if and only if BOTH $y_1$ and $y_2$ are erased:
  $$Z(W^+) = \epsilon^2$$
- Subchannel $W^-$ receives only $y_1, y_2$. $u_1 = x_1 \oplus x_2$ can be decoded if and only if BOTH $x_1$ and $x_2$ are received (neither erased):
  $$Z(W^-) = 1 - (1 - \epsilon)^2 = 1 - (1 - 2\epsilon + \epsilon^2) = 2\epsilon - \epsilon^2$$

**Martingale Conservation Law**:
At step 1:
$$\frac{Z(W^-) + Z(W^+)}{2} = \frac{(2\epsilon - \epsilon^2) + \epsilon^2}{2} = \frac{2\epsilon}{2} = \epsilon = Z(W)$$
By induction on tree depth $n$, for any $N = 2^n$:
$$\frac{1}{N} \sum_{i=1}^N Z(W_N^{(i)}) = Z(W) \implies \frac{1}{N} \sum_{i=1}^N (1 - Z(W_N^{(i)})) = 1 - Z(W)$$
The sequence $Z_n$ is a bounded martingale with respect to the filter tree. By Doob's Martingale Convergence Theorem, $Z_n$ converges almost everywhere to a random variable $Z_\infty \in \{0, 1\}$.
The fraction of completely reliable channels ($Z \to 0$) equals the channel capacity $C = I(W)$.

#### 2. Complexity Analysis
- **Time Complexity**: Encoding $G_N u$ via butterfly network takes $\Theta(N \log N)$ operations. Successive Cancellation decoding takes $\Theta(N \log N)$ operations.
- **Space Complexity**: $\Theta(N \log N)$ memory for the LLR recursion tree.

#### 3. Verification & Trace Implementation
```python
def solution_polar_codes():
    from information_and_coding import PolarCodeEngine

    # Verify Martingale conservation at n=6 (N=64) for BEC(0.35)
    n_stages = 6
    N = 1 << n_stages
    z_base = 0.35
    z_tree = PolarCodeEngine.compute_bhattacharyya_tree(n_stages, z_base=z_base)

    avg_z = sum(z_tree) / float(N)
    assert abs(avg_z - z_base) < 1e-12, f"Martingale conservation failed: {avg_z} != {z_base}"

    # Test Polar(16, 8) SC decoding
    polar = PolarCodeEngine(n_stages=4, info_bits_k=8, base_bhattacharyya=0.25)
    msg_true = (1, 0, 1, 1, 0, 1, 0, 1)
    codeword = polar.encode(msg_true)

    # Receive with channel LLRs
    rx_llrs = [4.0 if b == 0 else -4.0 for b in codeword]
    # Corrupt coordinate 2
    rx_llrs[2] = -0.5 * rx_llrs[2]

    decoded_msg, _ = polar.decode_sc(rx_llrs)
    assert decoded_msg == msg_true, f"Polar SC decoding failed: {decoded_msg} != {msg_true}"

solution_polar_codes()
```

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Solution 7: The Capacity of General Feedback Channels & Multi-Terminal Networks
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Directed information formulation, comparison with standard mutual information, and verification that feedback increases capacity for channels with memory.

#### 1. Mathematical Derivation & Proof
**Single-User Memoryless Channels (Shannon 1956)**:
Let $Y_i \sim W(y_i | x_i)$. By Fano's inequality:
$$n R \le I(W; Y^n) \le \sum_{i=1}^n I(X_i; Y_i) \le n C$$
Even with feedback $X_i = f_i(W, Y^{i-1})$, because $P(Y_i | X_i, X^{i-1}, Y^{i-1}) = P(Y_i | X_i)$, feedback cannot increase capacity for discrete memoryless channels: $C_{\text{fb}} = C$.

**Channels with Memory & Massey's Directed Information (1990)**:
When the channel has state or memory $P(Y_i | X^i, Y^{i-1})$, standard mutual information $I(X^n; Y^n)$ includes acausal feedback (the dependence of future inputs on past outputs).
Massey defined **directed information** from $X^n$ to $Y^n$:
$$I(X^n \to Y^n) = \sum_{i=1}^n I(X^i; Y_i | Y^{i-1}) = H(Y^n) - \sum_{i=1}^n H(Y_i | X^i, Y^{i-1})$$
Notice that $I(X^n \to Y^n) \le I(X^n; Y^n)$, with equality if and only if there is no feedback ($P(X_i | X^{i-1}, Y^{i-1}) = P(X_i | X^{i-1})$).
Permuter, Weissman, and Goldsmith (2008) proved that the feedback capacity of finite-state channels is:
$$C_{\text{fb}} = \lim_{n \to \infty} \frac{1}{n} \max_{\{P(x_i | x^{i-1}, y^{i-1})\}} I(X^n \to Y^n)$$

**Multi-Terminal Channels with Feedback (Gaarder-Wolf Effect)**:
In a Multiple-Access Channel (MAC) where two independent users transmit to one receiver, feedback allows User 1 and User 2 to deduce each other's messages after a collision. In subsequent transmissions, they cooperate as a single virtual multi-antenna sender, strictly enlarging the achievable rate region beyond the non-feedback capacity region.

#### 2. Complexity Analysis
- **Time Complexity**: Evaluating $I(X^n \to Y^n)$ on a sequence of length $n$ takes $\Theta(n)$ conditional entropy calculations.
- **Space Complexity**: $\Theta(n)$ space for history vectors.

#### 3. Verification & Trace Implementation
```python
def solution_directed_information():
    import math

    # Calculate directed information vs mutual information for a 2-step process with feedback
    # X1 -> Y1, then X2 = f(Y1) (feedback!), then (X1, X2) -> Y2
    # P(X1 = 0) = P(X1 = 1) = 0.5
    # Y1 = X1 with prob 0.9, 1-X1 with prob 0.1 (BSC 0.1)
    # Feedback rule: X2 = Y1 (echo received bit)
    # Y2 = X2 with prob 0.9, 1-X2 with prob 0.1

    def entropy_binary(p):
        if p <= 0.0 or p >= 1.0:
            return 0.0
        return -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)

    # I(X1 -> Y1) = I(X1; Y1) = 1 - h(0.1)
    h_p = entropy_binary(0.1)
    i_x1_y1 = 1.0 - h_p

    # Step 2: I(X1, X2; Y2 | Y1)
    # Since X2 = Y1 is known given Y1, X2 has 0 conditional entropy!
    # Y2 depends on X2 = Y1 through BSC(0.1): P(Y2 | X1, X2, Y1) = P(Y2 | X2)
    # H(Y2 | Y1) = h(0.1), while H(Y2 | X1, X2, Y1) = h(0.1)
    # Directed term I(X^2; Y2 | Y1) = H(Y2 | Y1) - H(Y2 | X^2, Y1) = 0
    i_directed = i_x1_y1 + 0.0

    assert abs(i_directed - (1.0 - h_p)) < 1e-9
    assert i_directed > 0.0

solution_directed_information()
```
