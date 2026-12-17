# Subset states: support size and entanglement

**Current research update:** 17 December 2026. The latest tagged release is [v1.0.0](https://github.com/GoGoKo699/Subset-states/releases/tag/v1.0.0), published 23 September 2026. See the [changelog](CHANGELOG.md).

How large should the support of a random equal-positive-amplitude quantum state be to maximize balanced bipartite entanglement? A single label and the full basis both give product states. Random supports in between give high entanglement. This repository develops the mathematical explanation and supports it with reproducible numerical evidence.

## Entanglement maximum

For even $`n`$, set $`N=2^n=d^2`$ and choose a uniformly random support of $`M`$ labels. Let $`M_*`$ be any support size maximizing the ensemble-mean von Neumann entropy $`\overline S_M`$. The [December technical result and derivation](docs/ENTROPY_MAXIMUM.md) establishes the asymptotic laws

```math
M_*\sim\frac{2N^{3/4}}{\sqrt{3\ln N}},\qquad
S_{\mathrm{Page}}-\overline S_{M_*}\sim\sqrt{\frac{\ln N}{3\sqrt N}}.
```

Here entropy is in nats and $`S_{\mathrm{Page}}`$ is the complex Haar Page mean for a balanced cut. With $`p=M/N`$ and $`q=M/d`$, the maximum results from balancing a sparse covariance correction $`1/(3q)`$ against an entropy deficit $`p\ln q`$ due to the uniform product component. The proof controls both terms, including the contribution of eigenvalues near zero, and transfers the independent-entry random matrix analysis to fixed support size.

The technical note also establishes:

- The Page criterion $`\overline S_M-S_{\mathrm{Page}}\to0`$ exactly when $`M/\sqrt N\to\infty`$ and $`M\ln N/N\to0`$.
- A limiting profile determining the asymptotic width of the maximum.
- Concentration simultaneously over all support sizes and all balanced cuts of a random nested support ordering.
- A refined support prediction from the minimum of the first finite-size entropy correction.

[New fixed-size numerical records and verification instructions](data/entropy_maximum/README.md) contain 27,488 sample records, including 984 independent orderings with four prescribed support sizes each. They measure the finite-size discrepancy of the prediction and identify the error of separating the uniform and centred components as its largest contribution at the five tested system sizes. They do not locate the exact finite-size maximum.

The repository also retains its earlier numerical evidence for comparison.

![Released support-size trajectory](outputs/fig1/fig1_concentration.png)

This historical figure shows sampled finite systems. The asymptotic statements above follow from the analytic argument.

## Other established results

| Result | Status |
|---|---|
| Exact ensemble-mean reduced state and average purity | Derived by counting and checked exhaustively at $`n=4`$ |
| Mean entropy at least $`n/2-1-o(1)`$ bits for $`M=cN^\gamma`$, $`1/2<\gamma<3/4`$ | Consequence of the exact purity formula, for fixed $`c>0`$ |
| Purity-minimizing support $`M=2^{-1/3}N^{2/3}+O(1)`$ | Analytic result at a parametrically smaller scale than the entropy maximum |
| Hypergeometric diagonal-entropy bound and low-bit residue ceiling | Exact bounds with stated ensemble and cut assumptions |
| Almost-prime deficits after matching cardinality and residues | Finite comparisons at $`n=14`$, with no unique arithmetic fingerprint established |

## Read the project

| Document | Purpose |
|---|---|
| [Entropy maximum](docs/ENTROPY_MAXIMUM.md) | Asymptotic laws, fixed-size transfer, and covariance entropy correction |
| [Research notes](docs/RESEARCH.md) | Model, exact finite-ensemble identities, legacy approximations and controls |
| [New numerical evidence](data/entropy_maximum/README.md) | Sample records, finite-size predictions and verification |
| [Numerical implementation](subset_states/core.py) | State construction, entropies, and analytical formulas |
| [Data inventory](data/README.md) and [output inventory](outputs/README.md) | Retained tables, samples, summaries, and figures |
| [Sanity check](docs/SANITY_CHECK.md) | September audit findings and later status |
| [Repository review](validation/RELEASE_CHECK.md) | Supporting-materials scope and validation results |
| [Provenance](PROVENANCE.md) | Numerical evidence and missing historical records |
| [Reproducibility](docs/REPRODUCIBILITY.md) | Commands, environments, and computational costs |
| [How to cite](docs/CITING.md) | Public preprint and attribution for the exact code or data used |
| [Reader and LLM guide](llms.md) | Navigation and interpretation limits |

## Run the checks

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/run_smoke_tests.py
python scripts/final_scientific_validation.py
python scripts/validate_entropy_identities.py
python scripts/validate_entropy_maximum.py
python scripts/check_repository.py
```

For new entropy-maximum verification, follow the [numerical evidence guide](data/entropy_maximum/README.md).

Redraw the seven historical figures from released CSV files, without repeating simulations:

```bash
python scripts/reproduce_publication_figures.py
```

The historical command name is retained for compatibility. New outputs go under `generated/`. See [reproducibility](docs/REPRODUCIBILITY.md) for reduced simulations and expensive runs.

## Scope and citation

The analytical asymptotic law leaves the exact finite-size maximizers and their fluctuation law undetermined. Historical estimates through $`n=30`$ are retained as published point estimates. The original global searches, especially $`n=22,24,26,28,30`$, have not been recovered. Local checks and the new paired-size comparisons leave that provenance gap unchanged. See [PROVENANCE.md](PROVENANCE.md) for the recovery record. Internal derivation and numerical validation do not establish priority or replace external peer review.

Please cite the related public preprint when using this work:

> Ruge Lin, Germán Sierra, and José I. Latorre. *Arithmetic sequences as quantum states*. arXiv:2501.06292 [quant-ph] (2025). [doi:10.48550/arXiv.2501.06292](https://doi.org/10.48550/arXiv.2501.06292).

For the implementation, technical notes, or released data, also identify the release tag or repository commit and files used. See [How to cite](docs/CITING.md) and [CITATION.cff](CITATION.cff). The existing [MIT license](LICENSE) and author attribution are preserved.
