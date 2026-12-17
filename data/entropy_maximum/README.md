# Entropy maximum experiments (17 December 2026)

The two new experiments measure the original and centred states on the same randomly ordered support. They test the predicted support scale, the correction to the centred covariance entropy and the finite-size entropy error. All records here are new and separate from the retained September 2026 evidence.

## Data inventory

| CSV | Records | Contents |
|---|---:|---|
| `profiles_raw_01.csv` through `profiles_raw_13.csv` | 23,552 | Entropies and gaps for the full-range and near-maximum trajectories |
| [profiles.csv](profiles.csv) | 110 | Mean and standard error for each sampled support size |
| `trajectories_01.csv` through `trajectories_04.csv` | 3,936 | Four prescribed sizes on each of 984 independent random orderings |
| [summary.csv](summary.csv) | 20 | Size-by-size entropy and prediction diagnostics |
| [paired.csv](paired.csv) | 15 | Within-ordering comparisons of the refined size with the other three sizes |
| [historical_comparison.csv](historical_comparison.csv) | 11 | Predictions compared with the retained [historical table](../table_i_peaks.csv) |

The large input tables were partitioned into consecutively numbered CSVs with repeated headers for transport. Records retain their original field values and row order. The verifier accepts either these chunks or the complete unpartitioned CSVs produced by the experiment script. Both sets retain the original seeds and trial numbers. The package versions used to generate the new evidence were Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.

## Validate and reproduce

From the repository root, install the ordinary Python requirements and run the independent standard-library data verifier.

```bash
python scripts/validate_entropy_maximum.py
```

It verifies all individual quantities, recomputes means, standard errors, error decompositions and paired contrasts, checks the prediction equations independently and compares historical rows against the actual retained table. Use Python without `-O` so the assertions remain active.

A small seeded replay repeats two of the 14-qubit orderings in each experiment.

```bash
python scripts/entropy_maximum_experiment.py
python scripts/validate_entropy_maximum.py --smoke-dir generated/entropy_maximum/smoke
```

The replay evaluates 148 profile records and eight four-size records. The verifier compares them with the corresponding frozen records, allowing numerical roundoff. For the full experiments, use

```bash
python scripts/entropy_maximum_experiment.py --full --workers 2
python scripts/validate_entropy_maximum.py --data-dir generated/entropy_maximum/full
```

The full runs use dense eigensolvers and can be expensive. Each worker restricts the matrix libraries to one thread. Seed assignment is independent of scheduling. Choose a new path below `generated/` with `--output-dir` if repeating an experiment. The script refuses to replace existing outputs or write to the frozen evidence tree. Depending on the numerical library version and platform, regenerated floating-point values may vary at roundoff level.

See [the experiment script](../../scripts/entropy_maximum_experiment.py) for the seed and size grids, and [the verifier](../../scripts/validate_entropy_maximum.py) for the numerical acceptance checks.

## Profile sampling

The first experiment draws a uniform permutation of all $`N=2^n`$ labels using NumPy's default random generator with seed `[2026121713, n, trial]`. Each row uses the prefix of length $`M`$. Trial indices start at zero in each system size.

- At 14 qubits, 256 orderings share the grid of 74 support sizes. The grid consists of distinct rounded powers of two from 85 evenly spaced exponents from zero to 14.
- At 18 qubits, 128 orderings share the grid of 36 sizes obtained by rounding $`dq`$ at 35 logarithmically spaced occupancies $`q`$ from 3 to 32 and adding the rounded refined support.

The `entropy_bits` field is the original state's entropy and `centred_bits` is that of the centred state. The two gap fields subtract the corresponding entropies from the complex Haar Page mean. The `difference_bits` field is the centred entropy minus the original entropy on the same support. At full support the centred matrix is undefined, so its entropy, gap and difference are empty. The profile summary includes the occupancy $`q=M/d`$ and one standard error per quantity.

## Four fixed-size choices

The second experiment uses seed `[2026121709, d, trial]`, with runs at 14, 16, 18, 20 and 22 qubits consisting of 512, 256, 128, 64 and 24 independent orderings, respectively. Each ordering is sampled uniformly without replacement up to the largest required prefix and then explicitly shuffled with the same generator.

Let $`d=2^{n/2}`$, $`p=M/d^2`$, $`q=M/d`$ and $`\kappa=q(1-p)`$. The tags `half`, `lead`, `refined` and `double` represent the nearest integers to $`M_0/2`$, $`M_0`$, $`d\bar q`$ and $`2M_0`$, where

```math
\begin{aligned}
M_0 &= d\sqrt{\frac{2d}{3\ln d}},\\
\bar q^2(\ln\bar q-1/2)&=d/3,\qquad \bar q>\sqrt{\mathrm e}.
\end{aligned}
```

Every support size is specified before observing its entropy. The four sizes use the same random ordering within each trial. The paired standard errors therefore use the actual entropy differences between two sizes on each ordering.

The `page_bits` field is the complex Haar mean. The `dense_bits` field contains the separated entropy expression with a Page-like centred term. The `centred_coefficient` field measures $`\kappa[\ln d-S(Y)-1/2]`$, with centred entropy $`S(Y)`$ in nats. The `full_coefficient` field is the difference of the dense prediction and measured entropy in nats multiplied by $`q`$. The `scaled_gap` field divides the Page gap in nats by $`\sqrt{2\ln d/(3d)}`$. The entropy prediction in nats is

```math
\ln d-\frac12-\frac{1}{3q}-p(\ln q-3/2).
```

The prediction error E is the prediction minus the measured entropy. Writing $`h(p)=-p\ln p-(1-p)\ln(1-p)`$ and $`c=\kappa[\ln d-S(Y)-1/2]`$, the exact decomposition in nats is

```math
\begin{aligned}
E &= R_{\mathrm{sep}}+\frac{c-1/3}{q}+p+(1-p)\ln(1-p),\\
R_{\mathrm{sep}} &= h(p)+(1-p)S(Y)-S(C).
\end{aligned}
```

Here $`S(C)`$ is the original state's entropy. The stored `coherent_split_error_bits` field has the opposite sign to the separation term and contains its value in bits. All fields ending in `_bits` use bits. Standard errors in the summaries divide the sample standard deviation by the square root of the number of independent orderings. The prediction at a fixed size is deterministic, so the standard error of its difference from the measured mean equals that of the mean.

At 22 qubits and the refined size 34,993 the mean separation error is +0.004362 bits, the centred correction is −0.000453 bits and the mixing expansion contributes +0.000050 bits. Their unrounded sum is +0.003960 bits. The separation term is the largest of the three contributions in absolute value at each tested dimension.

## Historical comparison and scope

The comparison table derives from [the retained historical peak estimates](../table_i_peaks.csv) in Table I of [arXiv:2501.06292v1](https://arxiv.org/abs/2501.06292v1). The relative difference is 100 times the refined support divided by the historical support, minus 100. It is below 0.8 percent for each retained even system size from 20 to 30 qubits. These estimates are used only for comparison. Neither experiment constitutes a global numerical peak search. The original global-search records, including those at 22, 24, 26, 28 and 30 qubits, remain unavailable. See the [provenance record](../../PROVENANCE.md).
