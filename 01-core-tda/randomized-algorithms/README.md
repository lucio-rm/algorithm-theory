# 01.09 — Randomized Algorithms (`01-core-tda/randomized-algorithms/`)

**Module ID**: `01.09`  
**Stage**: [`01-core-tda`](../README.md)  
**Prerequisites**: [`00.1 Mathematical Foundations`](../../00-prerequisites/mathematical-foundations/README.md), [`01.01 Divide and Conquer`](../divide-and-conquer/README.md), [`01.07 Reductions & Complexity`](../reductions-and-complexity/README.md), [`01.08 Approximation Algorithms`](../approximation-algorithms/README.md)  
**Unlocks**: [`02.09 Sublinear Algorithms`](../../02-advanced-tda/sublinear-algorithms-and-property-testing/README.md), [`02.10 Streaming Algorithms`](../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md), [`04.04 Derandomization & Pseudorandomness`](../../04-research-frontier/research-areas/space-bounded-computation-and-catalytic-computing.md)  
**Slide Decks**: [`slides/core-tda/09a-randomized-las-vegas-and-monte-carlo.html`](../../slides/core-tda/09a-randomized-las-vegas-and-monte-carlo.html) · [`slides/core-tda/09b-derandomization-and-probabilistic-method.html`](../../slides/core-tda/09b-derandomization-and-probabilistic-method.html)

---

## 1. Module Overview

**Randomized algorithms** harness internal random coin flips to break deterministic worst-case lower bounds, defeat adversarial inputs, and discover solutions to combinatorial problems with dramatic speed and simplicity:

- **Architectural Paradigms**: The distinction between **Las Vegas** (always correct, random runtime, e.g., Quicksort, Quickselect, Moser-Tardos) and **Monte Carlo** (bounded runtime, bounded error probability, e.g., Freivalds, Miller-Rabin, Karger).
- **The Nine Canonical Pillars**:
  1. **Randomized Quicksort**: Expected comparisons $2n \ln n \approx 1.386 n \log_2 n$ via indicator random variables.
  2. **Randomized Quickselect**: Expected $O(n)$ order statistics.
  3. **Karger's Min-Cut Contraction**: Telescoping $\ge \frac{2}{n(n-1)}$ success bound via random edge contraction.
  4. **Karger-Stein Fast Contraction**: Recursive tree contraction in $O(n^2 \log n)$ time.
  5. **Freivalds' Matrix Verification**: $O(n^2)$ matrix product verification with error $\le 1/2^k$.
  6. **Miller-Rabin Primality Testing**: Number-theoretic non-trivial square roots of 1 with error $\le (1/4)^k$.
  7. **Carter-Wegman Universal Hashing**: 2-universal hash family guaranteeing collision probability $\le 1/m$.
  8. **Method of Conditional Expectations**: Deterministic derandomization of random coin flips.
  9. **Moser-Tardos Algorithmic Lovász Local Lemma**: Resampling algorithm for sparse constraint satisfaction.
- **Structural Complexity**: The probabilistic classes $\mathbf{ZPP}, \mathbf{RP}, \mathbf{co\text{-}RP}, \mathbf{BPP}$, Adleman's Theorem ($\mathbf{BPP} \subseteq \mathbf{P/poly}$), and the Sipser-Gács-Lautemann Theorem ($\mathbf{BPP} \subseteq \Sigma_2^P \cap \Pi_2^P$).

```mermaid
flowchart TD
    RAND["Internal Random Bits"]
    LV["Las Vegas Paradigm\nAlways Correct\nRandom Runtime"]
    MC["Monte Carlo Paradigm\nDeterministic Runtime\nBounded Error"]

    RAND --> LV
    RAND --> MC

    LV --> QS["Quicksort / Quickselect\n(Expected O(n log n) / O(n))"]
    LV --> MT["Moser-Tardos LLL\n(Resampling SAT)"]
    LV --> UH["Universal Hashing\n(Carter-Wegman)"]

    MC --> FR["Freivalds Verification\n(Error <= 1/2^k)"]
    MC --> MR["Miller-Rabin Primality\n(Error <= 1/4^k)"]
    MC --> KC["Karger & Karger-Stein\n(Global Min-Cut)"]
```

---

## 2. File Guide

| File | Description |
| :--- | :--- |
| [`theory/fundamentals.md`](theory/fundamentals.md) | Complete 15-part theoretical exposition covering probability spaces, tail inequalities (Markov, Chebyshev, Chernoff), Las Vegas vs Monte Carlo, all 9 pillars, full mathematical proofs, and structural complexity (BPP, Adleman, Sipser-Gács-Lautemann). |
| [`exercises/problems.md`](exercises/problems.md) | **15 graded exercises (Levels 0, 1, 2, 4, 5)** equipped with progressive `<details>` hints, rigorously distributed as Level 0 (1), Level 1 (1), Level 2 (5), Level 4 (5), and Level 5 (3). |
| [`exercises/solutions.md`](exercises/solutions.md) | Comprehensive mathematical solutions and proofs for all 15 exercises. |
| [`slides/core-tda/09a-randomized-las-vegas-and-monte-carlo.html`](../../slides/core-tda/09a-randomized-las-vegas-and-monte-carlo.html) | Interactive 14-slide presentation on Las Vegas vs. Monte Carlo, tail bounds (Markov, Chebyshev, Chernoff), Quickselect, and Karger's contraction. |
| [`slides/core-tda/09b-derandomization-and-probabilistic-method.html`](../../slides/core-tda/09b-derandomization-and-probabilistic-method.html) | Interactive 14-slide presentation on Karger-Stein recursive contraction, Freivalds verification, Erdős's Probabilistic Method, conditional expectations, and P = BPP. |
| [`python/randomized_algorithms.py`](python/randomized_algorithms.py) | Pure-Python standard library implementations of all 9 randomized algorithms with automated self-tests. |
| [`references.md`](references.md) | Annotated bibliography of foundational papers (Rabin 1976/1980, Freivalds 1977, Carter-Wegman 1979, Karger 1993, Karger-Stein 1996, Moser-Tardos 2010). |
| [`gaps.md`](gaps.md) | Analysis of curriculum gaps in the undergraduate FIUBA coverage of randomized algorithms. |

---

## 3. Mastery Checklist

Before advancing to [`02.09 Sublinear Algorithms`](../../02-advanced-tda/sublinear-algorithms-and-property-testing/README.md) or [`02.10 Streaming Algorithms`](../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md), verify that you can perform each of the following from memory:

- [ ] **Quicksort Indicator Comparison Proof**: Define $X_{ij}$, prove $\mathbb{P}(X_{ij} = 1) = \frac{2}{j - i + 1}$, and derive $\mathbb{E}[C] = 2n \ln n + \Theta(n)$ via Linearity of Expectation.
- [ ] **Karger's Contraction Probability**: Derive $|E_i| \ge \frac{r k}{2}$ and the telescoping product $\prod_{r=3}^n \frac{r - 2}{r} = \frac{2}{n(n-1)}$.
- [ ] **Freivalds' Error Bound**: Prove that if $A B \neq C$, then $\mathbb{P}(A(Br) = Cr) \le 1/2$ for $r \sim \{0, 1\}^n$ using the Principle of Deferred Decisions.
- [ ] **Miller-Rabin Non-Trivial Square Roots**: Prove that in $\mathbb{Z}_p$ for prime $p$, $x^2 \equiv 1 \pmod p \implies x \equiv \pm 1$, and explain how non-trivial square roots factor composite numbers.
- [ ] **Carter-Wegman 2-Universality**: State the condition $\mathbb{P}(h(x) = h(y)) \le 1/m$, and prove that expected collisions in a table of size $m = n^2$ is $< 1/2$.
- [ ] **Adleman's Theorem**: Prove $\mathbf{BPP} \subseteq \mathbf{P/poly}$ using error amplification to $2^{-(n+1)}$ and the Union Bound across all $2^n$ inputs.
