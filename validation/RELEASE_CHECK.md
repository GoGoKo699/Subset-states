# Supporting-materials reviews

## Entropy-maximum integration — 17 December 2026

The technical note now contains the asymptotic entropy maximum, controlled random matrix correction, fixed-size transfer, Page criterion, width and simultaneous trajectory concentration. The mean-purity result remains separate. The new numerical data are from prescribed-size experiments and do not restore any missing global-search records.

The local checks for this update cover 39 existing regression tests, the existing exhaustive scientific validation, all seven inherited CSV figure redraws, and the new tests:

- 4,752 exact rational array/parameter combinations at dimensions 2 and 3.
- 65,536 binary arrays and 3,932,160 directed swaps at dimension 4, including the block-reflection identity and entropy separation bound.
- Sparse spectral correction integral and simplified mean-purity derivative.
- 27,488 individual numerical records, 15 paired contrasts and the historical point-estimate comparison.
- Replay of the first two seeds at 14 qubits from each of the two new experiments.
- All 51 inherited evidence/license hashes and 21 new CSV hashes, including exact reconstruction of the two raw streams.

The new validations and reduced simulation are included in the scientific-tests workflow. See [the data guide](../data/entropy_maximum/README.md) for commands and [the technical note](../docs/ENTROPY_MAXIMUM.md) for the analytic results. These checks are scoped to the listed identities and numerical records, with no claim of external peer review, priority, or exact finite-size global optimization. No new release has been created.

## Supporting-materials scope — 10 December 2026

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
