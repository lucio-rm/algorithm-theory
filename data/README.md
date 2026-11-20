# Structured Repository Data Stores (`data/`)

Canonical JSON datasets powering the offline interactive dashboard ([`index.html`](../index.html)), bibliography generator ([`scripts/generate_bibliography.py`](../scripts/generate_bibliography.py)), and structural curriculum validators.

---

## Datasets & Schemas

| File | Records | Role & Top-Level Schema |
| :--- | :--- | :--- |
| [`study-path.json`](study-path.json) | 145 curriculum nodes, 484 typed edges | Canonical typed Directed Acyclic Graph (DAG) across Stages 00–04 and 25 Stage 03 branches.<br>**Top-level keys**: `metadata` (version `3.0.0`, specialization tracks), `nodes` (topic/sub-branch IDs, prerequisites, unlocks, `recommendedOrder`, `resources`), `relationships` (`SPECIALIZES_IN`, `PREREQUISITE_OF`, `HISTORICALLY_DERIVED_FROM`, `SHARES_MATHEMATICS_WITH`, `APPLIES_TO`, `INTERACTS_WITH`, `UNLOCKS`, `GENERALIZES`), and `masterJourney` (shared spine, divergence gates, parallel tracks, integration milestones, checkpoints, doctoral pathway). |
| [`references.json`](references.json) | 325 bibliographic entries | Authoritative primary literature ledger with machine-readable records (`id`, `title`, `authors`, `year`, `venue`, `doi`, `arxiv`, `url`, `stage`, `category`, `type`, `summary`, `repo_link`). Regenerates [`docs/bibliography.md`](../docs/bibliography.md). |
| [`timeline.json`](timeline.json) | 55 historical milestones | Chronological history of theoretical computer science (`c. 300 BCE` through `2026`), separated intentionally from the pedagogical DAG. Each entry records `id`, `year`, `displayYear`, `era`, `isContemporary`, `title`, `researchers`, `contribution`, `area`, `paradigm`, `whyItMatters`, `source` (`citation`, `url`, `bibKey`), and `repoLinks`. |

---

## Validation

Changes to `data/` are verified against on-disk targets and graph invariants via:

```bash
python3 -B scripts/validate_master_journey.py
python3 -B scripts/verify_yggdrasil_collisions.py
python3 -B scripts/validate_html.py
```
