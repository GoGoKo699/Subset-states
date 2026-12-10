# Repository working rules

- Keep research prose and audit reports in Markdown. Following the requested Hopf-Frame-Compilation style, use GitHub-native math fences for display equations and dollar-delimited inline mathematics with backticks inside the delimiters to protect braces and underscores from Markdown parsing. TeX-style math syntax inside Markdown is allowed; standalone TeX sources, BibTeX, PDF deliverables, and a LaTeX build dependency remain excluded. Preserve equation anchors and numbering. Check the rendered layout after equation edits.
- Preserve the existing license and author attribution.
- Maintain this repository as supporting code, numerical evidence, concise technical notes, and validation/provenance documentation. The journal draft and its bibliography are maintained separately; do not add a manuscript copy, manuscript-only figure assets, or manuscript inventory requirements.
- Keep historical-search records and their availability limits in the repository's provenance and reproducibility documentation. Keep project citation metadata and author attribution distinct from a manuscript bibliography.
- Keep proved finite-ensemble identities, asymptotic consequences, heuristic approximations, finite numerical observations, and historical estimates explicitly distinguished.
- Never infer a von Neumann entropy maximum from the purity minimum or its dense-side crossover. Never label local peak checks as a global search.
- Treat `data/` CSV files and `outputs/` CSV/PNG files as released evidence. Default computations write under `generated/`. Evidence changes require an explicit reason and an updated provenance record; never silently refresh the checksum manifest.
- Keep public preprint metadata tied to a verified public version, rather than an unpublished working title.
- Before delivery run the unit tests, `scripts/final_scientific_validation.py`, `scripts/check_repository.py`, and a CSV figure redraw if plotting changed. For computational changes use a small smoke run; do not launch high-n searches without a concrete research need.
- A validator PASS is scoped to its listed checks. It is not a novelty or submission-readiness verdict.
