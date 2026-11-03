# Iteration 0007 — User Request (`history/0007-root-dashboard/request.md`)

## Scope of Phase 7: Root Interactive Dashboard

1. Build an interactive, single-page offline web application in `index.html` at the repository root.
2. Provide two central views:
   - **View A: The Algorithmic Timeline**: Historical progression of theoretical computer science (1936–2026), filterable by era and paradigm, with modal dialogs containing formal problem statements, theorems, and paper citations.
   - **View B: The Master Study Roadmap**: Comprehensive curriculum tree spanning Stages 00 through 04 with live filtering, difficulty tags, and direct deep links to theory, exercises, code, and slide decks.
3. Integrate persistent `localStorage` study progress tracking and dark/light mode toggle.
4. Supply structured JSON data files in `data/timeline.json` and `data/study-path.json`.
