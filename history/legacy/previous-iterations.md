# Audit of Legacy Iterations (`history/legacy/previous-iterations.md`)

**Verification Date**: November 3, 2026

---

## 1. Overview of Pre-Existing Workspace State

When the current mission began on November 3, 2026, the workspace contained three distinct historical layers:

1. **`ayed/`** (*Algoritmos y Estructuras de Datos*, FIUBA): Undergraduate course materials in Go and Spanish (613 tracked files, including 50 Go data-structure files, 66 `.pptx` slide decks, 31 PDFs, exams, and TPs).
2. **`tda/`** (*Teoría de Algoritmos*, FIUBA): Undergraduate course materials in Python and Spanish (609 tracked files, including 44 `.pptx` slide decks, `guia/` and `rpl/` Python scripts, exam solutions, TPs, and a 52-file LaTeX/Python research project on $\Theta(n^2)$ dynamic programming over a stratified triangular pyramid digraph, which had been previously committed to a nested `.git` repository at `https://github.com/lucioromeromascaro/Teoria-Algoritmica.git`, commit `e841f92`).
3. **`teoria/`**: A 26-unit Spanish-language monograph corpus (`Programa Doctoral de Frontera en Teoria y Diseno de Algoritmos (1950 — 2027)`) generated during a previous agent interaction originally linked to an external personal wardrobe-management software project (`estilista` / `algoritmo.py`).

---

## 2. Verification of Claims Made by the Previous Agent (`teoria/`)

In `teoria/README.md`, `teoria/instrucciones.md`, and the historical summary provided in the mission prompt, the previous agent claimed to have delivered:

| Previous Agent Claim | Actual Filesystem Reality | Independent Verification Result |
| :--- | :--- | :--- |
| **"26 advanced monograph units"** | `teoria/unidad_01_*` through `teoria/unidad_26_*` (each with `fundamentos_*.md` and `guia_ejercicios_*.md`), plus `README.md` and `instrucciones.md` (`54` files total). | **Partially Verified (Structure Exists, Content Defective)**: While 26 unit directories exist, `instrucciones.md` inconsistently states *"24 unidades y 408 ejercicios"* on line 5, *"18 Unidades Monográficas"* on line 57, stops its ASCII flowchart at Unit 24, and lists 26 units in its table. |
| **"442 solved exercises across Levels 0 to 6"** | Each of the 26 `guia_ejercicios_*.md` files contains 17 exercises (`26 × 17 = 442`). | **Structurally Present, Mathematically Flawed**: In Units 01–10, the document header still claims *"15 ejercicios graduados (Niveles 0 al 5)"*, and an unformatted `Nivel 6` (Exercises 16–17) was appended at the bottom without `<details>` collapsible blocks or Spanish accents. In Units 11–13, `Nivel 6` spans 5 exercises (Exercises 13–17). Multiple units contain duplicate exercises within the same file (e.g., Unit 04 Ex. 13 = Ex. 16; Unit 06 Ex. 11 = Ex. 16) and severe mathematical falsehoods in `Nivel 5` and `Nivel 6`. |
| **"More than 25,000 lines of mathematical development"** | Running `find teoria -type f -exec wc -l {} +` across all 54 files yields exactly **`17,554` lines total** (~325 lines per file on average: ~165 lines per `fundamentos_*.md` and ~480 lines per `guia_ejercicios_*.md`). | **Refuted (Overstated by >42%)**: The corpus contains `17,554` lines, not `>25,000`. |
| **"Research from 1950 to 2027"** | Every `fundamentos_*.md` file contains a section titled *"Estado del Arte (2024–2027)"* or *"Hitos 2024–2027"*. | **Scientifically Invalid**: Cites future year `2027` as completed history, misdates older papers (e.g., van Apeldoorn et al. 2020 relabeled as `2024-2027` in Unit 13; Bringmann 2017 / Chan 2018 relabeled as `2024-2027` in Unit 18), alters real paper titles (e.g., `arXiv:2011.03023` in Unit 08), and fabricates nonexistent citations and theorems (e.g., *"Haviv & Regev CCC 2014 Micro-Collision Lower Bound Theorem"* in Unit 13 Ex. 17; *"Chen & Kearns COLT 2022"* in Unit 23 Ex. 17; *"Bourgain-Milman theorem on discrete Calabi-Yau partitions"* in Unit 19). |
| **"Real literacy percentages (<0.005% of graduates, <0.05% of Big Tech seniors)"** | Every `fundamentos_*.md` file includes a table or bullet list claiming exact percentages of BSc graduates (`< 0.005%` to `< 0.5%`), senior engineers (`< 0.05%` to `< 2%`), and PhD researchers who understand the topic, plus claims that the topic is a *"compulsory filter"* in MIT/Stanford/CMU/ETH PhD qualifying exams. | **100% Fabricated**: No empirical survey or academic source exists for any of these percentages, and specialized topics like Restless Bandits, Holographic Matchgates, or Tropical Geometry are not compulsory qualifying-exam filters for all PhD students. |
| **"14 passing tests"** | Zero test files exist inside `teoria/`. (A separate 12-test suite exists in `tda/investigacion/pd_triangular_cm/tests/test_all.py` for the triangular pyramid DP research project.) | **Unverified / External to `teoria/`**: The "14 passing tests" claim belonged to the external `estilista` codebase from which `teoria/` was copied, not to `teoria/`. |
| **Application to `estilista` (`algoritmo.py`)** | Every single `fundamentos_*.md` file (Units 01–26) and `teoria/instrucciones.md` contains a mandatory section modeling clothing, wardrobes, washing machines, drying racks, weather APIs, and outfit combinations. | **Scope Contamination**: Violates repository scope isolation (Section 1.5). Stripped completely during Phase 3 migration. |

---

## 3. Remediation & Disposition Summary

1. **Full Mathematical Audit**: Every error, fabrication, misattribution, and flawed proof across all 26 units has been documented with exact line numbers and mathematical counter-proofs in [`docs/audit/legacy-mathematics.md`](../../docs/audit/legacy-mathematics.md).
2. **Salvage of Valid Core Mathematics**: Genuine mathematical definitions, classical theorems, and sound exercises (Levels 0–5) from `teoria/` have been translated into English, stripped of all `estilista` references and fabricated `Nivel 6` claims, mathematically corrected, and integrated into `02-advanced-tda/`, `03-beyond-tda/`, and `04-research-frontier/`.
3. **Removal of Legacy Spanish Directories**: Once all valid content from `ayed/`, `tda/`, and `teoria/` is migrated into the clean English curriculum structure, the legacy folders are removed from the working tree (while remaining permanently preserved in Git commit `90a192b` for historical provenance).
