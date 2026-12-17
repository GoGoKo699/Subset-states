# Evidence and provenance

This document describes the evidence present in the repository, rather than treating earlier review verdicts as evidence. The cleanup started from commit [4cb99f1](https://github.com/GoGoKo699/Subset-states/tree/4cb99f109194124f500d75dd065ff43581a2682d), dated 21 August 2026.

The repository maintains code, data, technical notes, and the numerical provenance record. The journal draft and its bibliography are maintained separately. The historical-search details below belong to this supporting evidence record.

## Evidence hierarchy

| Material | What can be checked | Remaining limitation |
|---|---|---|
| Exact mean-state, purity, diagonal-entropy and residue formulas | Derivations in the [research notes](docs/RESEARCH.md), independent enumeration, production-code comparisons | Enumeration alone is not a proof for arbitrary size |
| [December entropy-maximum experiments](data/entropy_maximum/README.md) | 27,488 sample records across two independently seeded experiments, aggregate statistics, prediction error decomposition | Only prescribed support sizes, no finite-size global optimality claim |
| `data/table_i_peaks.csv` | Transcription of Table I in the [2025 preprint](https://arxiv.org/html/2501.06292v1), arithmetic regressions, agreement with released derived tables | No complete original global-search records, raw peak samples, search uncertainty or full execution provenance |
| `outputs/peak_verification/` | Local grids and quadratic fits for $`n = 10, 12, 14, 16, 18, 20`$ | These are neighborhood checks around given centers, not global rediscovery; files named `samples` hold aggregate statistics at each $`M`$ |
| `outputs/fig1/` | Released individual entropy samples and summaries | Support labels and a full original execution manifest are absent |
| `outputs/fig3/` | One $`n = 24`$ reduced-state spectrum | One sample does not establish typicality or a random-matrix limit |
| `outputs/fig4/`, `outputs/fig6/` | Summary curves and plotting inputs | Complete per-state records are not released here |
| `data/residue_matched_*` | 12,000 paired entropy observations, 12 group summaries, seeds, and residue populations | Raw support labels are absent; a limited seed replay checks implementation consistency, not every stored observation |
| `outputs/fig7/` | Partition entropy samples for two selected $`n = 20`$ states | Does not establish a uniform statement about all supports or all cuts |

CSV files and retained PNGs are unchanged by the cleanup. Their SHA-256 checksums are recorded in [the evidence manifest](validation/evidence_sha256.json), alongside the original license. This freezes the inherited evidence; it does not certify the original data-generation process.

## December entropy-maximum evidence

Two independently seeded experiments from 17 December 2026 supplement the historical release. The profile experiment contains 23,552 support evaluations from 384 independent random orderings at 14 and 18 qubits. The separate four-size experiment contains 3,936 support evaluations from 984 independent orderings at 14, 16, 18, 20 and 22 qubits. Within each ordering all sizes are paired. Both the original and centred entropies were calculated by direct diagonalization. The sample records and aggregate CSV files are in [data/entropy_maximum](data/entropy_maximum/README.md), with seed and workflow details. The raw CSV files are divided into ordered shards, with a repeated header for each shard.

The [new entropy evidence manifest](validation/entropy_maximum_sha256.json) records hashes for these CSV files and the reconstructed byte-identical original raw streams. The environment used for the recorded calculations was Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Both seeded simulations were repeated before integration with identical CSV records in that environment.

The derived historical comparison uses the eleven published Table I point estimates and an analytic prediction. It supplies no missing original peak-search observations. The paired experiment tests four prescribed sizes, and its standard errors describe variation across the independent orderings. The asymptotic entropy-maximum result in [the technical note](docs/ENTROPY_MAXIMUM.md) comes from the analytical argument, independent of the historical regressions. The new checks leave the historical recovery record unchanged.

## Retained peaks and finite fits

All eleven Table I rows, for even $`n = 10`$ through $`30`$, appear in the public 2025 preprint. Their publication establishes the source of the numbers, not independent reproducibility of the global searches. The available material does not include the complete intermediate searches at $`n = 22, 24, 26, 28, 30`$.

The unweighted regressions recomputed from the CSV are:

| Range | Entropy fit | Log-support fit |
|---|---|---|
| $`n = 10`$–$`30`$ | $`\widehat{S} = 0.509300n - 0.990091`$ | $`\log_2 \widehat{M} = 0.703541n - 0.357734`$ |
| $`n = 10`$–$`20`$ | $`\widehat{S} = 0.514457n - 1.065190`$ | $`\log_2 \widehat{M} = 0.693450n - 0.210116`$ |

The slopes differ by roughly 1.01% and 1.43%, respectively, relative to the full-range slopes. This is a descriptive sensitivity check. It supplies neither missing uncertainty estimates nor a proof that the historical estimates are unbiased. Regression standard errors describe scatter of the rounded table entries, not uncertainty in the original search.

The effective ratio $`\log_2 \widehat{M}/n`$ grows from about 0.674 to 0.694 across the table. These finite observations alone establish no limiting exponent. The separate December analytical result proves the limiting exponent and its logarithmic correction. In particular, the purity crossover at exponent $`3/4`$ does not predict convergence of the entropy maximizer to that exponent. An entropy slope above $`1/2`$ also cannot persist asymptotically, since $`S \le n/2`$.

## Search-record recovery — 10 December 2026

A recovery search examined the complete reachable Git history: 38 commits across seven advertised branches, the release tag, and PR heads 1–6. It also checked historical file inventories, the release's attachments, available Actions artifacts, and four project/draft archives saved in June, August, and December 2026. Archive hashes and file comparisons are recorded in the [recovery record](validation/search_record_recovery.json).

The [first repository commit](https://github.com/GoGoKo699/Subset-states/blob/3cd0a877c0aebc120b4c80ccbdb078e7d49b9600/README.md), dated 8 June 2026, already treats Table I as supplied production data and describes the checker as a local search around those values. The table, schedule, and retained peak-check CSVs have not changed since that import. The six local grids contain 114 aggregate rows; they do not contain individual-state peak samples.

Both June project archives contain the same 15 peak-related CSV files and seven PNGs as the active repository, byte for byte. Their additional peak figures are PDF versions. The August and December draft archives contain paper sources and figure PDFs, with no numerical search records. The published release has no separate assets, and no Actions artifacts were available at the time of inspection.

No original global peak-search records were recovered from these sources. The archive copies therefore establish additional provenance for the already retained local checks, without adding new numerical evidence. No duplicate data or paper assets were restored. Additional records may still exist outside the inspected material; any later recovery should preserve the original files, source, run settings, and hashes and distinguish them from local verification data.

## Residue-matched comparisons

The structured supports contain labels $`x`$ with $`1 \le \Omega(x) \le k`$, where $`\Omega`$ counts prime factors with multiplicity and $`k = 1, 2, 3`$. For $`n = 14`$, each support is compared with four ensembles matching populations modulo $`2^t`$, for $`t = 0, 1, 2, 3`$. Each group contains 1,000 samples, and the same sampled support is evaluated before and after the QFT.

A remaining deficit means that uniform placement conditional on those counts does not reproduce the structured entropy. It does not identify the cause or a unique fingerprint of primality. Zero sampled null entropies below a structured value is a finite rank observation, not a zero tail probability. The exact computational-basis residue ceiling is not automatically a Fourier-basis ceiling.

## Historical material

The old manuscript-readiness review, bibliography audit, duplicated text validation reports, and PDF copies of PNG figures were removed from the active tree. They remain available at the starting commit above. No manuscript source or complete revised bibliography was present in that tree during the initial cleanup.

On 10 December 2026, the repository was scoped to supporting research materials. The manuscript copy, its bibliography, duplicate manuscript figures, and source-inventory checks were removed from the active tree. The released CSV/PNG evidence under `data/` and `outputs/`, its original checksum manifest, the computational checks, and this provenance record are retained. Historical commits and the published release preserve their original contents.

The historical best-of-random-candidates experiment remains under [exploratory](exploratory/best_of_random_candidates/README.md). It selects among independent random candidates; it is not a greedy construction.
