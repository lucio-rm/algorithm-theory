# Randomized Numerical Linear Algebra — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/15-randomized-numerical-linear-algebra`  
**Companion Implementation**: `../randomized_linear_algebra.py`  
**Instructions**: Attempt each problem independently and record derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces

### Exercise 1: Gaussian Random Projection Norm Preservation Trace
- **Difficulty**: `Level 0`
- **Focus**: Verify the Johnson-Lindenstrauss projection lemma empirically on explicit small-dimensional vectors.
- **Statement**:
  Let $x = (3.0, 4.0, 0.0, 0.0) \in \mathbb{R}^4$ with $\|x\|_2 = 5.0$.
  Construct a projection matrix $P \in \mathbb{R}^{2 \times 4}$ with entries $P_{ij} \sim \mathcal{N}(0, 1/2)$.
  1. Compute the projected vector $y = P x \in \mathbb{R}^2$.
  2. Evaluate $\|y\|_2$ and compute the distortion factor $|\|y\|_2 - \|x\|_2| / \|x\|_2$.
  3. Verify via Python implementation that distortion is within expectation over repeated trials.

---

## Level 1 — Standard Baseline Implementation

### Exercise 2: Count-Sketch Streaming Operator
- **Difficulty**: `Level 1`
- **Focus**: Implement the Count-Sketch streaming hash matrix and verify unbiasedness of the inner product estimator.
- **Statement**:
  For two vectors $u, v \in \mathbb{R}^n$, Count-Sketch uses random hash function $h: [n] \to [k]$ and sign hash $s: [n] \to \{-1, +1\}$.
  1. Prove that $\mathbb{E}[\langle S u, S v \rangle] = \langle u, v \rangle$.
  2. Prove that $\text{Var}(\langle S u, S v \rangle) \le \frac{2}{k} \|u\|_2^2 \|v\|_2^2$.
  3. Write a Python verification function asserting unbiasedness over randomized vector pairs.
