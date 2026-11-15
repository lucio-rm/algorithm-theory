# Yggdrasil 2.0 Architecture Specification & Visual Remediation Record

**Document**: `docs/yggdrasil-2-architecture.md`  
**Component**: [`index.html`](../index.html) & [`scripts/build_yggdrasil_2.py`](../scripts/build_yggdrasil_2.py)  
**Canonical Data Sources**: [`data/study-path.json`](../data/study-path.json) (`112` nodes, `137` typed edges) & [`data/timeline.json`](../data/timeline.json) (`55` historical & contemporary milestones)

---

## 1. Visual & Structural Audit of Prior Dashboard State

Before finalizing the Yggdrasil 2.0 build pipeline, an independent browser inspection using headless Chromium across five viewports (`1920x1080`, `1440x900`, `1366x768`, `1024x768`, `390x844`) identified seven concrete structural defects in commit `4cb86bf`:

1. **Self-Overwriting Generator Regression**: `scripts/build_yggdrasil_2.py` extracted `#view-roadmap`, `#view-timeline`, and `renderRoadmap` / `renderTimeline` by regex-scraping the *current* `index.html`. Re-running the generator after replacing `index.html` silently dropped `#view-timeline`, `#roadmap-inspector`, `#timeline-inspector`, `.roadmap-*`/`.timeline-*` CSS rules, and all legacy rendering JS, producing uncaught `ReferenceError: renderRoadmap is not defined` and `ReferenceError: renderTimeline is not defined` exceptions when clicking those tabs.
2. **Stale Hardcoded Discipline Metadata**: The `DISCIPLINES` registry in `build_yggdrasil_2.py` contained outdated folder paths (e.g., `03-distributed-systems/...`) and obsolete sub-branch IDs (e.g., `03-rnla-01-linear-sketching-and-jl`) that disagreed with `data/study-path.json`.
3. **View 1 Macro-Cosmos Text Overflow & Cropping**: Stage 02 cards (`width: 125px`) allowed `"Central Algorithmic Discipline"` (`~160px`) to overflow adjacent cards (`20` clipped text elements across all viewports), long titles truncated abruptly, and Stage 04 clusters at `y=950` lacked space in the `1800x1050` viewBox while omitting two of the 10 frontier nodes (`04-evolutionary`, `04-research-papers`).
4. **View 2 Missing Pointer Interaction & Static Minimap**: `#explorer-canvas-wrap` lacked drag-pan and wheel-zoom handlers, and `updateExplorerMinimap()` rendered two hardcoded static circles and a fixed `10%/80%` box instead of live Buchheim node coordinates and actual viewport bounds.
5. **View 3 Vertical Strip & Stage 03/04 Collision**: Mapping both `03-beyond-tda` (`77` nodes) and `04-research-frontier` (`10` nodes) to `x = 1300` produced a narrow `4412px`-tall vertical strip (`103/112` nodes) with overlapping bounding boxes (`Algorithmic Number ...` / `Modern Graph & Flow...` and `Neural Associative ...` / `Millennium Open Pro...`), missing column headers, and straight-line self-column overlap.
6. **Light Theme SVG Dark Cards & Mobile Overflow**: SVG node rectangles hardcoded dark fills (`rgba(8, 12, 22, 0.92)`, `#141e33`) and light text (`#f8fafc`) even when `[data-theme="light"]` was active; mobile viewport `390x844` forced a `607px` layout width due to uncontained header/control controls.
7. **Stale Header Ribbon Telemetry**: Stat cards displayed outdated M12 numbers (`219` solutions, `47` slides, `42` tests) instead of the verified corpus counts.

---

## 2. Multi-Scale Architecture & Design Specification

Yggdrasil 2.0 implements a unified 5-tab architecture backed directly by `data/study-path.json` and `data/timeline.json` with zero external runtime requests (`100%` offline):

| Tab / View | Primary Purpose | Layout / Algorithm | Interactive Controls |
| :--- | :--- | :--- | :--- |
| **View 1: Universe Overview** | Full 5-stage macro map (`00 -> 04`) + 19-branch directory cards | Stratified horizontal coordinate grid (`viewBox="0 0 2160 1160"`), generous card widths (`>= 172px`) with bounded subtitle truncation | Stage tier filters (`all`, `00`–`04`), card click -> View 2 subtree drill-down or View 4 Inspector |
| **View 2: Branch Explorer** | Interactive per-discipline subtree explorer | Linear-time **Buchheim-Jünger-Leipert** tree layout + sweepline relaxation enforcing clearance `>= 54px` (`>= 32px` threshold) | Mouse drag pan, wheel zoom (`0.35x`–`2.8x`), live node minimap + click-to-pan, HUD buttons, fullscreen |
| **View 3: Knowledge Connections** | Full `112`-node typed relationship explorer across all `8` edge semantics | 7-column stratified layout (`Stages 00, 01, 02, 03A, 03B, 03C, 04`; `viewBox="0 0 2240 1650"`, `0` DOM overlaps) with curved cross-column & intra-column Bezier arcs | 8 typed relation filters, interactive edge selection/hover updating the Knowledge Path Explanation sidebar (pre-seeded on initial render) |
| **Tab 4: Topological Study DAG** | Granular filterable swimlane DAG with prerequisite/unlock trace | Self-contained 5-column responsive swimlane grid + dynamic SVG arrow overlay | Track, stage, line (`spine`/`multiverse`), keyword search, local mastery checkboxes |
| **Tab 5: Algorithmic Timeline** | Historical & STOC/FOCS/SODA 2022–2026 chronicle | Epoch summary ribbon + alternating panoramic spine layout (`55` verified milestones) | Era selector, historical/contemporary filter, keyword search, source/DOI drawer |
| **View 4: Topic Inspector Drawer** | Cross-view node telemetry dossier | Right slide-out panel (`580px`, `92vw` max on mobile) | Direct prerequisite/unlock chips, incoming/outgoing relationship rationales, verified local deliverable buttons (`[DOCS]`, `[CODE]`, `[EXERCISES]`, `[SLIDES]`) |

---

## 3. Data Derivation & Non-Destructive Build Pipeline

`scripts/build_yggdrasil_2.py` derives `DISCIPLINES` directly from `sp_data["nodes"]` (`stage == "03-beyond-tda"` hub nodes and their `parentBranchId == hub.id` sub-branches) so branch resource URLs and sub-branch rosters can never drift from `data/study-path.json`. All static CSS, HTML, and JS templates for Roadmap and Timeline views live explicitly inside `scripts/build_yggdrasil_2.py` (idempotent generation — never scraping output `index.html`).

---

## 4. Theme Contrast & Responsive Contracts

- **Theme Awareness**: A centralized SVG palette helper `getSvgThemePalette()` checks `document.documentElement.getAttribute('data-theme') === 'light'` and maps card fills (`#ffffff` vs `#0c1324`), card selected fills (`#eff6ff` vs `#0f172a`), primary text (`#0f172a` vs `#f8fafc`), secondary text (`#475569` vs `#94a3b8`), and grid lines (`rgba(15, 23, 42, 0.08)` vs `rgba(255, 255, 255, 0.04)`). `toggleTheme()` re-renders the active view immediately so switching themes updates every rendered SVG without reload.
- **Viewport Contracts**: Verified in Chromium at `1920x1080`, `1440x900`, `1366x768`, `1024x768`, and `390x844` with `document.documentElement.scrollWidth <= window.innerWidth`, `0` horizontal overflow on mobile, `0` clipped SVG card text bounds, `0` DOM `<rect>` intersections across View 2 & View 3, and `0` console/page errors.
