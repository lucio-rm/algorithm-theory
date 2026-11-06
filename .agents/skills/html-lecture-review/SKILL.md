---
name: html-lecture-review
description: Quality audit procedure for offline HTML lecture decks and interactive dashboards, checking mathematical typography, responsive CSS, and interactive quiz components.
---

# HTML Lecture Review: Presentation & Dashboard Quality Audit Protocol

## 1. Overview & Objective
This skill defines an exhaustive auditing and quality assurance procedure for all offline HTML lecture presentations (`slides/`) and the root interactive single-page dashboard (`index.html`) in the Theory of Algorithms workspace. It ensures pristine mathematical typography, responsive presentation layout, robust navigation, interactive component integrity, and complete offline independence.

## 2. Activation Triggers
Activate this skill whenever:
- Creating or editing an HTML presentation deck in `slides/`.
- Modifying shared lecture assets (`slides/shared/slides.css`, `slides/shared/slides.js`).
- Enhancing or debugging the root dashboard (`index.html`).
- Conducting quality audits prior to milestone completions.

## 3. Step-by-Step Audit Procedure

### Step 1: Structural & Offline Integrity Inspection
- **Local Asset Resolution**: Verify all `<link rel="stylesheet">`, `<script src="...">`, and `<img>` tags point to valid relative local file paths:
  - Slide decks must reference `../shared/slides.css` and `../shared/slides.js` (or correct relative directory depth).
  - No external CDN links (e.g., Google Fonts, unpkg, cdnjs, Cloudflare CDN) are permitted. The workspace must function 100% offline.
- **HTML Document Structure**:
  - Proper DOCTYPE, `<html lang="en">`, `<meta charset="UTF-8">`, and responsive `<meta name="viewport" content="width=device-width, initial-scale=1.0">`.
  - Every presentation must possess a clear slide container structure: `<div class="slide" id="slide-N">` with explicit numerical IDs.

### Step 2: Mathematical Typography & Formatting Audit
- **Zero Raw LaTeX Delimiter Artifacts**: Inspect slides to ensure no raw unparsed LaTeX delimiters (`$...$`, `$$...$$`, `\(...\)`, `\[...\]`) are visible in rendered slide views.
- **Semantic HTML & Clean Unicode Mathematics**:
  - Use semantic elements: `<sup>` for exponents, `<sub>` for indices, `<code>` for inline algorithm identifiers.
  - Use clean Unicode mathematical symbols: $\mathcal{O}$ (`&Omicron;` or `&#x1D4AA;`), $\Omega$ (`&Omega;`), $\Theta$ (`&Theta;`), $\le$ (`&le;`), $\ge$ (`&ge;`), $\ne$ (`&ne;`), $\in$ (`&isin;`), $\notin$ (`&notin;`), $\sum$ (`&sum;`), $\prod$ (`&prod;`), $\int$ (`&int;`), $\infty$ (`&infin;`), $\to$ (`&rarr;`), $\iff$ (`&hArr;`), $\mathbb{R}$ (`&#x211D;`), $\mathbb{Z}$ (`&#x2124;`).
- **Equation Layout & Wrapping**: Verify displayed equations reside within `<div class="equation-box">` or `<pre class="math-block">` containers with horizontal scrolling enabled (`overflow-x: auto`) to prevent truncation or clipping on smaller screens.

### Step 3: SVG Diagram & Visual Hierarchy Check
- **Responsive ViewBox**: Ensure all `<svg>` elements specify a valid `viewBox="0 0 W H"` attribute and do not rely on rigid hardcoded pixel widths that cause overflow.
- **Coordinate Collision Detection**: Verify that nodes, labels, edge weights, and markers do not overlap.
- **Color Contrast & Dark Theme Compatibility**: Ensure diagrams adhere to accessible WCAG AA contrast standards against dark background themes (`#0f172a`, `#1e293b`).

### Step 4: Navigation & Interactivity Verification
- **Keyboard Navigation**: Verify keyboard event handlers in `slides.js`:
  - `ArrowRight` / `Space` $\to$ Next slide.
  - `ArrowLeft` $\to$ Previous slide.
  - `Home` $\to$ First slide; `End` $\to$ Final slide.
  - `Escape` / `F` $\to$ Toggle full-screen mode.
- **Mobile Touch Handling**: Check that touch-swipe handlers (`touchstart`, `touchend` with horizontal delta thresholds) allow natural slide progression on mobile devices.
- **Slide Progress Indicator**: Verify current slide counter (`Slide X of Y`) and progress bar update dynamically upon transition.
- **Interactive Quiz Components**: Verify self-assessment quiz widgets:
  - Option selection triggers immediate visual feedback (correct green / incorrect red).
  - Explanatory feedback text reveals dynamically without altering slide dimensions.

### Step 5: Dashboard Layout & View Synchronization (`index.html`)
- **View Switching**: Verify seamless switching between Sacred Timeline, Multiverse Nexus Graph, and Algorithmic Timeline.
- **DOM ID Uniqueness**: Verify no duplicate element IDs or duplicate event listener bindings.
- **Sanitized Metadata**: Verify that no demographic population estimates, rarity counts, or "Post-PhD" labels appear in dashboard cards.

### Step 6: Automated Validation Execution
Execute the automated HTML and presentation validator:
```bash
python3 scripts/validate_html.py
```
Ensure exit code is 0 with zero syntax errors, zero missing asset paths, and zero broken JSON data bindings.

## 4. Quality Checklist & Acceptance Criteria
- [ ] `python3 scripts/validate_html.py` passes with 0 errors.
- [ ] No raw LaTeX delimiters visible in presentations.
- [ ] Zero remote CDN dependencies; presentations load fully offline.
- [ ] Keyboard arrows and mobile touch gestures work smoothly.
- [ ] SVG diagrams scale responsively without node coordinate collisions.
- [ ] Quiz components render feedback cleanly without layout distortion.
