# Architectural & Pedagogical Open Decisions (`docs/open-decisions.md`)

**Repository**: `theory-of-algorithms`  
**Last Updated**: November 3, 2026

In accordance with Section 13 of the Master Mission Prompt (*"Record genuinely ambiguous decisions in `docs/open-decisions.md`, choose a sensible default when possible, and continue"*), this document records the key architectural and pedagogical design choices where multiple valid options existed, the default selected, and the rationale.

---

## Decision Log

### OD-001: Disposition of Legacy Raw Directories (`ayed/`, `tda/`, `teoria/`) in the Working Tree

- **Context**: Section 1.4 grants full freedom to delete redundant files, rename directories, and rebuild the repository cleanly, while noting that original documents may be archived selectively when useful for provenance. Meanwhile, Section 1.1 requires English folder/file names, Section 1.2 requires Python as the only implementation language, and Section 1.3 forbids `.pptx` presentations.
- **Options Considered**:
  1. Keep `ayed/`, `tda/`, and `teoria/` alongside the new English structure (`00-prerequisites/` through `04-research-frontier/`).
  2. Migrate all valuable theory, exercises, and implementations into the new English/Python architecture, preserve the complete raw snapshot in Git history (commit `90a192b`), and remove the legacy `ayed/`, `tda/`, and `teoria/` folders from the active working tree.
- **Chosen Default**: **Option 2** (Clean active working tree; full raw provenance preserved in Git baseline commit `90a192b` and documented in `docs/source-inventory.md` and `docs/audit/legacy-mathematics.md`).
- **Rationale**: Leaving 110 `.pptx` files, 217 `.go` files, and 54 `estilista`-contaminated Spanish Markdown files in the active working tree would violate Sections 1.1, 1.2, 1.3, and 1.5, and would create massive duplication. Because commit `90a192b` on branch `agent/theory-of-algorithms` permanently snapshots every single byte of the original 1,277 files, zero provenance is lost while the active repository remains 100% clean, English-only, Python-only, and `.pptx`-free.

---

### OD-002: Placement of Peripheral Machine Learning / Statistics Units from Legacy `teoria/` (Units 04, 21, 22, 23, 24)

- **Context**: The legacy `teoria/` corpus included several topics that are peripheral to classical undergraduate TDA (Unit 04: Restless Bandits & Whittle Indices; Unit 21: Conformal Prediction; Unit 22: Differential Privacy in Streams; Unit 23: MaxEnt Inverse Reinforcement Learning; Unit 24: Persistent Homology & Topological Data Analysis).
- **Options Considered**:
  1. Discard these topics entirely as out-of-scope ML/statistics topics.
  2. Place them inside `02-advanced-tda/`.
  3. Retain their rigorous algorithmic and mathematical core (after fixing all mathematical errors and stripping `estilista` contamination) inside `03-beyond-tda/other-fields/`, clearly distinguishing them as neighboring theoretical intersections (Stochastic Control, Distribution-Free Statistics, Cryptography/Privacy, Optimal Control, and Computational Topology).
- **Chosen Default**: **Option 3** (`03-beyond-tda/other-fields/`).
- **Rationale**: Section 1.4 and Section 5 instruct us to evaluate all 26 units and place valuable neighboring subjects into `03-beyond-tda/` with explicit explanations of their relationship to TDA, rather than destroying valid mathematical material or misclassifying them as Core TDA.

---

### OD-003: Mathematical Rendering & Offline Operation in `slides/` and `index.html`

- **Context**: Section 7 and Section 8 require both `slides/` and `index.html` to support mathematical formulas, syntax highlighting, SVG diagrams, dark/light themes, and offline operation without a complex build system.
- **Options Considered**:
  1. Rely exclusively on an external CDN (e.g., MathJax/KaTeX CDN), which breaks when completely offline.
  2. Build a lightweight, self-contained HTML/CSS/JS mathematical typography and presentation engine in `slides/shared/` that renders mathematical notation natively offline using semantic HTML/CSS math layout + Unicode mathematical symbols, with optional progressive enhancement if KaTeX is cached.
- **Chosen Default**: **Option 2** (100% offline-capable local engine in `slides/shared/` with semantic math rendering and local SVG diagrams).
- **Rationale**: Guarantees 100% offline operation with zero external network requests required, instant slide transitions, and clean PDF printing.

---

### OD-004: Linear Programming Solver Dependency in Python (`01-core-tda/linear-programming/`)

- **Context**: The legacy `tda/guia/5_pl` and `tda/rpl/5_pl` files imported the third-party `pulp` library, which is not part of the Python standard library.
- **Options Considered**:
  1. Require `pulp` or `scipy` to run LP tests.
  2. Implement a self-contained, pure-Python **Two-Phase Simplex Solver** and **LP Duality / Complementary Slackness Verifier** using only the Python standard library (`fractions.Fraction` for exact rational arithmetic without floating-point drift, plus `math`), while also documenting how to formulate large-scale MILPs.
- **Chosen Default**: **Option 2** (Pure-Python exact rational Two-Phase Simplex + Duality Verifier in the standard library).
- **Rationale**: Follows Section 1.2 (*"Avoid unnecessary frameworks, build systems, dependencies, and infrastructure"*) and provides far deeper educational value by allowing the student to inspect exact Simplex pivots, dual variables, and Farkas certificates in pure Python.
