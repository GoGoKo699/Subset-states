#!/usr/bin/env python3
"""Reproduce the December 2026 fixed-cardinality entropy experiments."""
from __future__ import annotations

import os
# Each trajectory has an independent seed. Avoid BLAS thread oversubscription.
for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

import argparse
import csv
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from math import log, log1p, sqrt
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import digamma, lambertw, xlogy

ROOT = Path(__file__).resolve().parents[1]
FIXED_SEED = 2026121709
PROFILE_SEED = 2026121713
FIXED_REPEATS = {128: 512, 256: 256, 512: 128, 1024: 64, 2048: 24}
PROFILE_REPEATS = {14: 256, 18: 128}
TAGS = ("half", "lead", "refined", "double")


def entropy(matrix: np.ndarray) -> float:
    """Entropy in nats, with the original eigensolver and numerical checks."""
    eigen = eigvalsh(matrix @ matrix.T, overwrite_a=True, check_finite=False, driver="evd")
    if not (eigen[0] > -3e-13 and abs(eigen.sum() - 1) < 1e-11):
        raise ArithmeticError("unnormalized or nonpositive reduced state")
    eigen = np.maximum(eigen, 0.)
    return -xlogy(eigen, eigen).sum()


def support_predictions(d: int) -> tuple[float, float]:
    """Leading and refined predictions for the support size at dimension d."""
    if d <= 1:
        raise ValueError("dimension must exceed one")
    return (
        d * sqrt(2*d/(3*log(d))),
        d * sqrt(2*d/(3*lambertw(2*d/(3*np.e)).real)),
    )


def predicted_entropy_bits(d: int, M: float) -> float:
    """Evaluate the refined asymptotic entropy expression in bits."""
    if not (d > 1 and 0 < M < d*d):
        raise ValueError("prediction needs an interior support size")
    p, q = M/(d*d), M/d
    return (log(d)-.5-1/(3*q)-p*(log(q)-1.5))/log(2)


def prediction_error_components(d: int, M: int, entropy_bits: float, centred_bits: float) -> dict:
    """Exact additive contributions to prediction minus observed entropy, in bits."""
    if not (d > 1 and 0 < M < d*d):
        raise ValueError("error decomposition needs an interior support size")
    p, q = M/(d*d), M/d
    h = -p*log(p) - (1-p)*log1p(-p)
    c = q*(1-p)*(log(d)-centred_bits*log(2)-.5)
    return dict(
        separation_bits=h/log(2)+(1-p)*centred_bits-entropy_bits,
        centred_correction_bits=(c-1/3)/(q*log(2)),
        mixing_bits=(p+(1-p)*log1p(-p))/log(2),
    )


def fixed_sample(job: tuple[int, int]) -> list[dict]:
    d, trial = job
    rng = np.random.default_rng([FIXED_SEED, d, trial])
    page = digamma(d*d+1) - digamma(d+1) - (d-1)/(2*d)
    scale = sqrt(2*log(d)/(3*d))
    m0, mb = support_predictions(d)
    sizes = dict(zip(TAGS, map(round, (m0/2, m0, mb, 2*m0))))
    order = rng.choice(d*d, size=max(sizes.values()), replace=False, shuffle=True)
    # Preserve the original sampling algorithm, including its explicit shuffle.
    rng.shuffle(order)
    X = np.zeros((d, d))
    rows = []
    for tag, M in sizes.items():
        X.fill(0.)
        X.flat[order[:M]] = 1
        if X.sum() != M:
            raise ArithmeticError("invalid support cardinality")
        p, q = M/(d*d), M/d
        h = -p*log(p) - (1-p)*np.log1p(-p)
        S = entropy(X/sqrt(M))
        SY = entropy((X-p)/sqrt(M*(1-p)))
        dense = h + (1-p)*(log(d)-.5)
        prediction = predicted_entropy_bits(d, M)
        parts = prediction_error_components(d, M, S/log(2), SY/log(2))
        if abs(sum(parts.values()) - (prediction-S/log(2))) > 1e-11:
            raise ArithmeticError("prediction decomposition failed")
        rows.append(dict(
            d=d, n=2*(d.bit_length()-1), trial=trial, tag=tag, M=M,
            entropy_bits=S/log(2), centred_bits=SY/log(2), page_bits=page/log(2),
            dense_bits=dense/log(2), prediction_bits=prediction,
            scaled_gap=(page-S)/scale, centred_coefficient=q*(1-p)*(log(d)-SY-.5),
            full_coefficient=q*(dense-S), coherent_split_error_bits=(S-h-(1-p)*SY)/log(2),
        ))
    return rows


def profile_grid(n: int) -> np.ndarray:
    d = 2**(n//2)
    if n == 14:
        return np.unique(np.rint(2.**np.linspace(0, 14, 85)).astype(int))
    _, mb = support_predictions(d)
    return np.unique(np.rint(np.r_[d*np.geomspace(3, 32, 35), mb]).astype(int))


def profile_sample(job: tuple[int, int]) -> list[dict]:
    n, trial = job
    d, N = 2**(n//2), 2**n
    rng = np.random.default_rng([PROFILE_SEED, n, trial])
    index = rng.permutation(N)
    page = digamma(N+1)-digamma(d+1)-(d-1)/(2*d)
    rows = []
    X = np.zeros((d, d))
    last = 0
    for M in profile_grid(n):
        X.flat[index[last:M]] = 1.
        last = M
        if X.sum() != M:
            raise ArithmeticError("invalid support cardinality")
        p = M/N
        S = entropy(X/sqrt(M)) if M < N else 0.
        row = dict(n=n, trial=trial, M=M, entropy_bits=S/log(2), gap_bits=(page-S)/log(2))
        if M < N:
            SY = entropy((X-p)/sqrt(M*(1-p)))
            row.update(centred_bits=SY/log(2), centred_gap_bits=(page-SY)/log(2),
                       difference_bits=(SY-S)/log(2))
        else:
            row.update(centred_bits="", centred_gap_bits="", difference_bits="")
        rows.append(row)
    return rows


def mean_and_se(rows: list[dict], key: str) -> dict:
    values = np.array([r[key] for r in rows if r[key] != ""], dtype=float)
    if not len(values):
        return {key: "", key+"_se": ""}
    return {key: values.mean(), key+"_se": values.std(ddof=1)/sqrt(len(values))}


def aggregate_profiles(rows: list[dict]) -> list[dict]:
    groups = defaultdict(list)
    for row in rows:
        groups[row["n"], row["M"]].append(row)
    summary = []
    for (n, M), group in sorted(groups.items()):
        entry = dict(n=n, M=M, q=M/(2**(n//2)), trials=len(group))
        for key in ("entropy_bits", "gap_bits", "centred_bits", "centred_gap_bits", "difference_bits"):
            entry.update(mean_and_se(group, key))
        summary.append(entry)
    return summary


def aggregate_fixed(rows: list[dict]) -> list[dict]:
    groups = defaultdict(list)
    for row in rows:
        groups[row["d"], row["tag"]].append(row)
    summary = []
    for d, tag in sorted(groups, key=lambda key: (key[0], TAGS.index(key[1]))):
        group = groups[d, tag]
        entry = {k: group[0][k] for k in ("d", "n", "tag", "M", "page_bits", "dense_bits", "prediction_bits")}
        entry["trials"] = len(group)
        for key in ("entropy_bits", "centred_bits", "scaled_gap", "centred_coefficient",
                    "full_coefficient", "coherent_split_error_bits"):
            entry.update(mean_and_se(group, key))
        entry["prediction_minus_mean_bits"] = entry["prediction_bits"]-entry["entropy_bits"]
        summary.append(entry)
    return summary


def paired_contrasts(rows: list[dict]) -> list[dict]:
    lookup = defaultdict(dict)
    for row in rows:
        lookup[row["n"]][row["trial"], row["tag"]] = row["entropy_bits"]
    pairs = []
    for n, group in sorted(lookup.items()):
        trials = sorted({trial for trial, tag in group})
        for tag in ("half", "lead", "double"):
            diff = np.array([group[t, "refined"]-group[t, tag] for t in trials])
            pairs.append(dict(n=n, refined_minus_tag=tag, trials=len(diff),
                              mean_difference_bits=diff.mean(), standard_error_bits=diff.std(ddof=1)/sqrt(len(diff))))
    return pairs


def historical_comparison() -> list[dict]:
    """Derive every row from the existing, retained historical peak table."""
    with (ROOT/"data/table_i_peaks.csv").open(newline="", encoding="utf-8") as f:
        data = list(csv.DictReader(f))
    out = []
    for row in data:
        n, M, S = int(row["n"]), int(row["M_n"]), float(row["S_n"])
        d = 2**(n//2)
        # Use identical operation order to the earlier calculation.
        q0 = sqrt(2*d/(3*log(d)))
        q = sqrt(2*d/(3*lambertw(2*d/(3*np.e)).real))
        pred = (log(d)-.5-1/(3*q)-q/d*(log(q)-1.5))/log(2)
        out.append(dict(n=n, historical_M=M, historical_entropy_bits=S, leading_M=d*q0,
                        refined_M=d*q, relative_diff_percent=100*(d*q/M-1), refined_bits=pred,
                        prediction_minus_historical_bits=pred-S))
    return out


def write_csv(output: Path, filename: str, rows: list[dict]) -> None:
    path = output / filename
    if path.is_symlink() or path.exists():
        raise FileExistsError(f"refusing to replace {path}")
    with path.open("x", newline="", encoding="utf-8") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]))
        out.writeheader()
        out.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="repeat the full experiments (expensive)")
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--output-dir", type=Path, help="new directory below generated/")
    args = parser.parse_args()
    if args.workers <= 0:
        parser.error("--workers must be positive")
    mode = "full" if args.full else "smoke"
    generated = ROOT/"generated"
    output = (args.output_dir or generated/"entropy_maximum"/mode).resolve()
    # Check the resolved path against the real repository root, including symlinks.
    if generated.is_symlink() or not output.is_relative_to(generated) or output == generated:
        parser.error("--output-dir must be a new directory below repository generated/")
    output.mkdir(parents=True, exist_ok=False)

    fixed = FIXED_REPEATS if args.full else {128: 2}
    profiles = PROFILE_REPEATS if args.full else {14: 2}
    with ProcessPoolExecutor(args.workers) as pool:
        profile_rows = [row for block in pool.map(profile_sample,
                        [(n, trial) for n, T in profiles.items() for trial in range(T)]) for row in block]
        fixed_rows = [row for block in pool.map(fixed_sample,
                      [(d, trial) for d, T in fixed.items() for trial in range(T)]) for row in block]
    for name, rows in (
        ("profiles_raw.csv", profile_rows), ("profiles.csv", aggregate_profiles(profile_rows)),
        ("trajectories.csv", fixed_rows), ("summary.csv", aggregate_fixed(fixed_rows)),
        ("paired.csv", paired_contrasts(fixed_rows)), ("historical_comparison.csv", historical_comparison()),
    ):
        write_csv(output, name, rows)
    print(f"{mode}: {len(profile_rows):,} profile records, {len(fixed_rows):,} four-size records in {output}")


if __name__ == "__main__":
    main()
