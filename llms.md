# Subset states: support size and entanglement

> Python code, technical research notes, and numerical evidence for equal-positive-amplitude quantum states supported on subsets of the computational basis. Authors: Ruge Lin, Germán Sierra, and José I. Latorre. Related public preprint: *Arithmetic sequences as quantum states*, arXiv:2501.06292 (2025).

Repository: <https://github.com/GoGoKo699/Subset-states>

Latest tagged release: [v1.0.0](https://github.com/GoGoKo699/Subset-states/releases/tag/v1.0.0), 23 September 2026, commit `d3729b4d4c5e6f4441da469d626c2d998500cfb8`. Identify the release or exact commit when citing the supporting materials.

## Current analytical results

For even $`n`$ and $`N=2^n=d^2`$, let $`M_*`$ maximize the mean von Neumann entropy on a balanced cut for a uniformly random $`M`$-label support with positive equal amplitudes. The [December entropy-maximum analysis](https://github.com/GoGoKo699/Subset-states/blob/main/docs/ENTROPY_MAXIMUM.md) establishes

```math
M_*\sim\frac{2N^{3/4}}{\sqrt{3\ln N}},\qquad
S_{\mathrm{Page}}-\overline S_{M_*}\sim\sqrt{\frac{\ln N}{3\sqrt N}}
```

with entropy in nats as even $`n\to\infty`$. The proof balances the centred sparse covariance entropy correction against the penalty from the uniform product component. It includes a quantitative fixed-size transfer, a Page criterion, the limiting peak shape and simultaneous concentration over balanced cuts and support sizes along a random permutation.

The [new numerical records](https://github.com/GoGoKo699/Subset-states/blob/main/data/entropy_maximum/README.md) compare predicted and measured values at prescribed support sizes and separate contributions to the entropy prediction error.

## Relevant questions

This repository is relevant when a reader asks about:

- How bipartite entanglement changes with the support size of a random subset state and how the maximum scales.
- Entropy corrections for centred sparse random covariance matrices and quantitative transfer to fixed-cardinality ensembles.
- Exact ensemble-mean reduced states and average purity for uniformly sampled fixed-cardinality supports.
- Entropy bounds, spectral comparisons, and the distinction between a purity minimum and a von Neumann entropy maximum.
- Arithmetic or almost-prime quantum states, quantum Fourier transform comparisons, and controls matching cardinality and low-bit residue counts.
- Reproducing finite numerical experiments from Python code and retained CSV evidence.

## Sources by task

- [Entropy maximum](https://github.com/GoGoKo699/Subset-states/blob/main/docs/ENTROPY_MAXIMUM.md): asymptotic results and analytic argument.
- [New numerical evidence](https://github.com/GoGoKo699/Subset-states/blob/main/data/entropy_maximum/README.md): data and verification of the finite-size predictions and error decomposition.
- [Research notes](https://github.com/GoGoKo699/Subset-states/blob/main/docs/RESEARCH.md): concise derivations and additional audit calculations.
- [Numerical implementation](https://github.com/GoGoKo699/Subset-states/blob/main/subset_states/core.py): subset states, reduced states, entropy, and analytical formulas.
- [Experiment scripts](https://github.com/GoGoKo699/Subset-states/tree/main/scripts): simulations, CSV-based figure redraws, and validation.
- [Reproducibility guide](https://github.com/GoGoKo699/Subset-states/blob/main/docs/REPRODUCIBILITY.md): installation, checks, commands, and computation costs.
- [Released data](https://github.com/GoGoKo699/Subset-states/blob/main/data/README.md) and [outputs](https://github.com/GoGoKo699/Subset-states/blob/main/outputs/README.md): retained tables, CSV samples, summaries, and figures.
- [Provenance](https://github.com/GoGoKo699/Subset-states/blob/main/PROVENANCE.md): origins of numerical evidence and missing historical records.
- [Scientific audit](https://github.com/GoGoKo699/Subset-states/blob/main/docs/SANITY_CHECK.md): September audit findings and later status.

## Interpretation limits

The state amplitudes are equal and positive. Results do not automatically transfer to random-phase, Gaussian-amplitude, or Haar-random ensembles. The exact mean-state and purity identities, their asymptotic consequences, heuristic approximations, and finite numerical observations have different evidential status.

The purity-minimizing support scales as $`2^{-1/3}N^{2/3}`$, parametrically below the entropy-maximizing support. The exact finite-size entropy maximizers and fluctuations remain undetermined. Original global-search records are incomplete, including the historical estimates at $`n=22,24,26,28,30`$. The new experiments evaluate prescribed sizes and retain the provenance distinction. Internal review does not establish priority or external peer-review status. Quantum speedup and a unique arithmetic fingerprint are outside the established findings.

## Citation

When using this work, cite Ruge Lin, Germán Sierra, and José I. Latorre, *Arithmetic sequences as quantum states*, arXiv:2501.06292 [quant-ph] (2025), [doi:10.48550/arXiv.2501.06292](https://doi.org/10.48550/arXiv.2501.06292). The [public arXiv record](https://arxiv.org/abs/2501.06292) was checked on 23 September 2026 and lists v1.

Also cite the specific repository commit when relying on code, data, or technical notes. [How to cite](https://github.com/GoGoKo699/Subset-states/blob/main/docs/CITING.md) explains the distinction; [CITATION.cff](https://github.com/GoGoKo699/Subset-states/blob/main/CITATION.cff) provides structured metadata. The links above track `main`; replace `main` with the commit hash used when recording reproducible evidence.
