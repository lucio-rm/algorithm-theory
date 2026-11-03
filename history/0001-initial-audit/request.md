# Iteration 0001 — User Request (`history/0001-initial-audit/request.md`)

## 1. Summary of User Request

The user requested the transformation of the current working directory (`/home/lucio_romero_m/Documents/materias_fiuba/3_año3_Cuatri1/tda_premium/Teoria-Algoritmica`) into a comprehensive, scientifically rigorous, English-only academic repository named **`theory-of-algorithms`** (with the current working directory serving directly as the repository root).

## 2. Core Objectives of Phase 0 and Phase 1

1. **Phase 0 (Baseline and Protection)**:
   - Verify the current working directory (`ayed/`, `tda/`, `teoria/`).
   - Clean up untracked virtual environments (`.venv`), caches (`__pycache__`), and nested `.git` directories without losing provenance metadata.
   - Initialize a local Git repository on branch `agent/theory-of-algorithms` and create a baseline checkpoint commit (`90a192b`).
   - Never push or modify any remote repository.
2. **Phase 1 (Full Inventory & Official FIUBA Website Research)**:
   - Perform a complete recursive inventory of every file in `ayed/`, `tda/`, and `teoria/`, including all 110 `.pptx` presentations, 62 PDFs, 217 Go files, 223 Python files, and 54 legacy Spanish monographs.
   - Investigate the two mandatory official FIUBA course websites (`https://algoritmos-rw.github.io/algoritmos/` and `https://algoritmos-rw.github.io/tda_bg/`).
   - Produce `docs/source-inventory.md` and `docs/official-course-material.md` (including the mandatory coverage matrix).
   - Establish the `history/` tracking system and `state.md`.
