# Supporting-materials review — 10 December 2026

This review covers the repository's scope, navigation, documentation checks, and retained evidence. The journal draft and its bibliography are maintained separately. The September release remains a historical snapshot; this organizational change does not create a new release.

## Repository scope

The active tree contains numerical code, experimental and validation scripts, released CSV/PNG evidence, concise technical derivations, and provenance/reproducibility documentation. The manuscript copy, standalone literature list, duplicate manuscript figures, source inventory, and manuscript-specific checks have been removed.

[PROVENANCE.md](../PROVENANCE.md) records the source and limits of the historical peak estimates. [REPRODUCIBILITY.md](../docs/REPRODUCIBILITY.md) distinguishes CSV redraws, local checks, and expensive simulations. Those records remain the repository's account of the available numerical evidence.

The [search-record recovery record](search_record_recovery.json) covers complete reachable Git history, GitHub release/Actions attachments, and four available archives. The June archives contain byte-identical copies of the retained local peak-check evidence. No original global-search records were recovered, and no duplicate evidence or paper assets were restored.

## Verification

The supporting-materials cleanup is checked with:

```bash
python scripts/run_smoke_tests.py
python scripts/final_scientific_validation.py
python scripts/check_repository.py
```

The repository checker retains native-math syntax validation, local paths and fragment links, and all frozen evidence/license checksums. It no longer requires a complete manuscript, its numbered objects, or a bibliography. The scientific validator continues to check the exact formulas, retained tables, and residue-control evidence independently of any draft.

All three commands passed on 10 December 2026:

- All 39 unit tests passed.
- Scientific validation covered 65,550 exhaustively enumerated supports, 16,660 dense-bulk formula comparisons, all 11 retained peak-table rows, all 12,000 residue-control observations, and 36 seeded support replays.
- All 51 frozen evidence/license checksums matched. Native mathematical syntax, local paths and Markdown fragments passed across all 14 Markdown documents, with no TeX/PDF artifacts in the active tree.
- Focused checks of the extracted Markdown helper accepted valid math and links and rejected malformed delimiters/braces, missing files, and missing fragments.

No claim about global peak-search recovery, novelty, or journal acceptance follows from these checks.

## Attribution

[CITING.md](../docs/CITING.md) and [CITATION.cff](../CITATION.cff) retain the authors' public-preprint and software/data attribution. These identify the work and version used; they are separate from the paper's bibliography.
