# Repository Automation, Validation & Generator Tooling (`scripts/`)

Maintenance, dashboard generation, bibliographic synchronization, and automated certification tools for the **Theory of Algorithms** repository. All scripts run purely on Python 3 standard library dependencies.

---

## 1. Active Tooling (`scripts/`)

### Dashboard & Visualization Generators
| Script | Purpose & Invocation |
| :--- | :--- |
| [`build_yggdrasil_2.py`](build_yggdrasil_2.py) | Generates [`index.html`](../index.html) from [`data/study-path.json`](../data/study-path.json) and [`data/timeline.json`](../data/timeline.json), embedding View A (`view_a_universe.py`), View B (`view_b_templates.py`), and historical Explorer/Connections/Timeline views (`legacy_templates.py`).<br>**Usage**: `python3 -B scripts/build_yggdrasil_2.py` |
| [`view_a_universe.py`](view_a_universe.py) | Builds **View A: Yggdrasil Fullscreen Universe** (`100vw x 100vh` Browser Fullscreen API canvas, Buchheim hierarchy, collapsible sidebars, progressive semantic depth scaling, subtree auto-fit, 8 relationship edge overlays, cursor wheel zoom/drag pan, minimap, and synced node dossier inspector). |
| [`view_b_templates.py`](view_b_templates.py) | Builds **View B: Complete Algorithmic Universe — Master Study Journey** (145-node non-inflated denominator, 6-state `localStorage` mastery tracker, JSON import/export, live unlock detector, Common Trunk & 7 Divergences, 145-node interactive DAG, 7 Parallel Tracks, 12 Milestones, 30 Checkpoints, 18+18 Doctoral items). |
| [`legacy_templates.py`](legacy_templates.py) | Stores intact Branch Explorer, 8 Relationships graph, and Algorithmic Timeline HTML/CSS/JS templates consumed by `build_yggdrasil_2.py` without self-scraping `index.html`. |

### Automated Verification & Certification Gates
| Script | Purpose & Invocation |
| :--- | :--- |
| [`validate_structure.py`](validate_structure.py) | Audits canonical directory structure, prohibited legacy extensions (`.pptx`, `.docx`, etc.), non-academic terminology invariants, and relative Markdown link resolution across the repository.<br>**Usage**: `python3 -B scripts/validate_structure.py` |
| [`validate_html.py`](validate_html.py) | Validates [`index.html`](../index.html) and every presentation deck in [`slides/`](../slides/) for clean HTML, offline asset availability (`slides.css`, `slides.js`), zero unrendered LaTeX delimiters (`$...$`, `$$...$$`, `\frac`, etc.), and complete interactive quiz answers.<br>**Usage**: `python3 -B scripts/validate_html.py` |
| [`validate_master_journey.py`](validate_master_journey.py) | Certifies the Canonical Curriculum DAG in [`data/study-path.json`](../data/study-path.json): strict acyclicity via Kahn's algorithm, bidirectional `prerequisites`/`unlocks` symmetry, 1:1 edge sync across all 8 typed relation classes, resource path regularity, and doctoral anchor targets.<br>**Usage**: `python3 -B scripts/validate_master_journey.py` |
| [`verify_all_exercises.py`](verify_all_exercises.py) | Executes every fenced ` ```python ` block inside exercise `solutions.md` across Stages 00, 01, 02, and 03 in isolated namespaces and detects leftover placeholder markers.<br>**Usage**: `python3 -B scripts/verify_all_exercises.py` (or `--stage 03` / `-v`) |
| [`verify_exercise_solutions.py`](verify_exercise_solutions.py) | Targeted Stage 02 verifier checking all `02-advanced-tda/*/exercises/solutions.md` Python blocks and placeholder absence.<br>**Usage**: `python3 -B scripts/verify_exercise_solutions.py` |
| [`verify_yggdrasil_collisions.py`](verify_yggdrasil_collisions.py) | Geometric layout auditor for the Buchheim–Jünger–Leipert Yggdrasil tree coordinates, certifying pairwise placard Axis-Aligned Bounding Box (AABB) clearance ($\ge 32\,\text{px}$) and complete stage/branch link coverage.<br>**Usage**: `python3 -B scripts/verify_yggdrasil_collisions.py` |

### Bibliography & Formatting Utilities
| Script | Purpose & Invocation |
| :--- | :--- |
| [`generate_bibliography.py`](generate_bibliography.py) | Regenerates [`docs/bibliography.md`](../docs/bibliography.md) deterministically from [`data/references.json`](../data/references.json).<br>**Usage**: `python3 -B scripts/generate_bibliography.py` |
| [`sync_bib_and_ledger.py`](sync_bib_and_ledger.py) | Audits metadata parity across [`data/references.json`](../data/references.json), [`docs/bibliography.md`](../docs/bibliography.md), and [`research-ledger/ledger.md`](../research-ledger/ledger.md). |
| [`clean_math_formatting.py`](clean_math_formatting.py) | Helper converting raw LaTeX delimiters in standalone HTML slides to `<span class="math">` Unicode/HTML typography. |

---

## 2. Archived One-Off Migration Scripts (`scripts/archive/`)

The `scripts/archive/` directory preserves the 26 historical Milestone 01–14 construction, migration, and data-enrichment scripts for traceability without cluttering active repository tooling:

- **Bibliography & Ledger Migrations**: `add_bio_info_references.py`, `add_more_references.py`, `add_multiverse_references.py`, `merge_frontier_references.py`, `update_references_and_ledger.py`, `update_state_and_roadmap.py`.
- **Stage 00–03 Content & Exercise Scaffolds**: `create_workspace_branches_09_12.py`, `enrich_prerequisites_scratchpads.py`, `enrich_solution_scratchpads.py`, `expand_multiverse_doc.py`, `expand_stage02_workspaces.py`, `generate_stage02_exercises.py`, `generate_workspace_templates.py`, `scaffold_missing_branches.py`, `sync_student_scratchpads_03.py`, `update_stage02_readmes.py`, `upgrade_branches_01_04_phd.py`, `upgrade_branches_phd.py`.
- **Structural Link & Formatting Sanitizers**: `fix_structural_links.py`, `sanitize_slides_math.py`.
- **Historical Dashboard / Graph Migrations (pre-Yggdrasil 2.0)**: `expand_study_path.py`, `inject_multiverse_js.py`, `inject_multiverse_universe.py`, `inject_topological_dag.py`, `overhaul_index_html.py`, `upgrade_dashboard_v4.py`.
