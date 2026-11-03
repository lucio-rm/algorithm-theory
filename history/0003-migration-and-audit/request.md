# Iteration 0003 — User Request (`history/0003-migration-and-audit/request.md`)

## Scope of Phase 3: Migration and Mathematical Audit

1. Audit all 26 legacy units in `teoria/` (`54` files, `17,554` lines, `442` exercises) critically for mathematical errors, fabricated citations/statistics/quotes, and `estilista` scope contamination, and publish the complete audit in `docs/audit/legacy-mathematics.md`.
2. Remove the legacy raw directories (`ayed/`, `tda/`, `teoria/` — containing 110 `.pptx` files, 217 `.go` files, compiled ELF binaries, `.zip` archives, 125 duplicate file groups, and 54 `estilista`-contaminated Spanish files) from the active working tree while preserving their complete historical snapshot in baseline commit `90a192b`.
