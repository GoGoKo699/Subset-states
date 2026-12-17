#!/usr/bin/env python3
"""Independently recompute the entropy-maximum evidence using the standard library."""
from __future__ import annotations

import argparse
import csv
import math
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/entropy_maximum"
LN2 = math.log(2)
PROFILE_REPEATS = {14: 256, 18: 128}
FIXED_REPEATS = {14: 512, 16: 256, 18: 128, 20: 64, 22: 24}
TAGS = ("half", "lead", "refined", "double")


def read(name: str, directory: Path = DATA) -> list[dict]:
    flat = directory/(name+".csv")
    shards = sorted(directory.glob(name+"_[0-9][0-9].csv"))
    if flat.is_file() and shards:
        raise ValueError(f"both whole and chunked CSVs exist for {name}")
    paths = [flat] if flat.is_file() else shards
    if not paths:
        raise FileNotFoundError(flat)
    rows = []
    header = None
    for path in paths:
        with path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if header is None:
                header = reader.fieldnames
            if header != reader.fieldnames:
                raise ValueError(f"CSV header mismatch at {path}")
            for row in reader:
                if None in row or None in row.values():
                    raise ValueError(f"malformed CSV row at {path}")
                rows.append(row)
    return rows


def close(x, y, *, replay: bool = False) -> None:
    rel, absolute = (2e-9, 3e-11) if replay else (2e-12, 4e-13)
    assert math.isclose(float(x), float(y), rel_tol=rel, abs_tol=absolute), (x, y)


def se(values) -> float:
    return stdev(values)/math.sqrt(len(values))


def check_estimate(measured, err, values) -> None:
    close(measured, mean(values))
    close(err, se(values))


@lru_cache(None)
def page(d: int) -> float:
    # Independent harmonic sum, rather than the simulator's digamma call.
    return math.fsum(1/j for j in range(d+1, d*d+1))-(d-1)/(2*d)


def occupancy_root(d: int) -> float:
    """Independent bisection of the refined stationary-point equation."""
    a, b = math.sqrt(math.e), float(d)
    for _ in range(80):
        q = (a+b)/2
        if q*q*(math.log(q)-.5) < d/3:
            a = q
        else:
            b = q
    return (a+b)/2


def profile_sizes(n: int) -> set[int]:
    d = 2**(n//2)
    if n == 14:
        return {round(2**(14*i/84)) for i in range(85)}
    return {round(d*3*(32/3)**(i/34)) for i in range(35)} | {round(d*occupancy_root(d))}


def check_profiles(directory: Path, expected: dict, *, benchmark: bool) -> None:
    raw, agg = read("profiles_raw", directory), read("profiles", directory)
    groups = defaultdict(list)
    for row in raw:
        n, M = int(row["n"]), int(row["M"])
        groups[n, M].append(row)
        d = 2**(n//2)
        S = float(row["entropy_bits"])
        assert -1e-12 <= S <= math.log2(d)+1e-12
        close(row["gap_bits"], page(d)/LN2-S)
        if M < d*d:
            Y = float(row["centred_bits"])
            assert -1e-12 <= Y <= math.log2(d)+1e-12
            close(row["centred_gap_bits"], page(d)/LN2-Y)
            close(row["difference_bits"], Y-S)
            close(row["gap_bits"], float(row["centred_gap_bits"])+float(row["difference_bits"]))
        else:
            assert n == 14 and M == 16384
            assert all(row[key] == "" for key in ("centred_bits", "centred_gap_bits", "difference_bits"))
            close(S, 0.)
    keys = {(n, M) for n in expected for M in profile_sizes(n)}
    assert set(groups) == keys
    assert len(agg) == len(keys) and {(int(r["n"]), int(r["M"])) for r in agg} == keys
    for row in agg:
        n, M = int(row["n"]), int(row["M"])
        group = groups[n, M]
        count = expected[n]
        assert int(row["trials"]) == len(group) == count
        assert {int(t["trial"]) for t in group} == set(range(count))
        close(row["q"], M/(2**(n//2)))
        for key in ("entropy_bits", "gap_bits", "centred_bits", "centred_gap_bits", "difference_bits"):
            values = [float(t[key]) for t in group if t[key] != ""]
            if values:
                check_estimate(row[key], row[key+"_se"], values)
            else:
                assert row[key] == row[key+"_se"] == ""
    if benchmark:
        assert len(raw) == 23552 and len(agg) == 110
        a, b = [{v["trial"]: float(v["entropy_bits"]) for v in groups[18, M]} for M in (4679, 5012)]
        assert len(a) == 128 and a.keys() == b.keys()
        gains = [b[t]-a[t] for t in a]
        assert abs(mean(gains)) < 1e-6 and round(se(gains), 5) == .00019


def check_fixed(directory: Path, expected: dict, *, benchmark: bool) -> None:
    raw, agg, pairs = (read(name, directory) for name in ("trajectories", "summary", "paired"))
    groups, samples = defaultdict(list), defaultdict(dict)
    for row in raw:
        n, trial, tag = int(row["n"]), int(row["trial"]), row["tag"]
        groups[n, tag].append(row)
        assert tag not in samples[n, trial]
        samples[n, trial][tag] = float(row["entropy_bits"])
    keys = {(n, tag) for n in expected for tag in TAGS}
    assert set(groups) == keys
    assert len(agg) == len(keys) and {(int(r["n"]), r["tag"]) for r in agg} == keys
    assert set(samples) == {(n, t) for n, count in expected.items() for t in range(count)}
    assert all(set(s) == set(TAGS) for s in samples.values())
    for row in agg:
        n, d, M = int(row["n"]), int(row["d"]), int(row["M"])
        assert d == 2**(n//2)
        p, q = M/d**2, M/d
        assert 0 < p < 1
        L = math.log(d)
        m0 = d*math.sqrt(2*d/(3*L))
        sizes = dict(zip(TAGS, map(round, (m0/2, m0, d*occupancy_root(d), 2*m0))))
        assert M == sizes[row["tag"]]
        scale = math.sqrt(2*L/(3*d))
        gd = 1/(3*q)+p*(math.log(q)-1.5)
        pred = (L-.5-gd)/LN2
        close(pred, row["prediction_bits"])
        x = M/m0
        close(gd/scale, (x+1/x)/2+x/L*(math.log(x)-.5*math.log(1.5*L)-1.5))
        group = groups[n, row["tag"]]
        assert len(group) == int(row["trials"]) == expected[n]
        assert {int(t["trial"]) for t in group} == set(range(expected[n]))
        assert all(int(t["M"]) == M and int(t["d"]) == d for t in group)
        h = -p*math.log(p)-(1-p)*math.log1p(-p)
        third = (p+(1-p)*math.log1p(-p))/LN2
        dense = h+(1-p)*(L-.5)
        close(row["page_bits"], page(d)/LN2)
        close(row["dense_bits"], dense/LN2)
        split, second, ent = [], [], []
        for t in group:
            S, Y = float(t["entropy_bits"]), float(t["centred_bits"])
            assert -1e-12 <= S <= math.log2(d)+1e-12 and -1e-12 <= Y <= math.log2(d)+1e-12
            ent.append(S)
            split.append(h/LN2+(1-p)*Y-S)
            c = q*(1-p)*(L-Y*LN2-.5)
            second.append((c-1/3)/(q*LN2))
            close(t["page_bits"], page(d)/LN2)
            close(t["dense_bits"], dense/LN2)
            close(split[-1], -float(t["coherent_split_error_bits"]))
            close(pred-S, split[-1]+second[-1]+third)
            close(c, t["centred_coefficient"])
            close(q*(dense-S*LN2), t["full_coefficient"])
            close(pred, t["prediction_bits"])
            close((page(d)-S*LN2)/scale, t["scaled_gap"])
        for col in ("entropy_bits", "centred_bits", "scaled_gap", "centred_coefficient",
                    "full_coefficient", "coherent_split_error_bits"):
            check_estimate(row[col], row[col+"_se"], [float(t[col]) for t in group])
        error = pred-mean(ent)
        close(row["prediction_minus_mean_bits"], error)
        if row["tag"] == "refined":
            parts = mean(split), mean(second), third
            close(sum(parts), error)
            print(f"n={n}: separation {parts[0]:+.9f}, centred {parts[1]:+.9f}, "
                  f"mixing {parts[2]:+.9f}, total {error:+.9f} bits")
            if benchmark:
                assert abs(parts[0]) > max(abs(parts[1]), abs(parts[2]))
                if n == 22:
                    assert [round(v, 6) for v in (*parts, error)] == [.004362, -.000453, .000050, .003960]
                    assert round(float(row["centred_coefficient"]), 4) == .3280
                    assert round(float(row["centred_coefficient_se"]), 4) == .0038
                    assert round(error/se(ent)) == 12
        elif benchmark and n == 22:
            i = ("half", "lead", "double").index(row["tag"])
            assert round(float(row["scaled_gap"]), 3) == [1.082, .695, .773][i]
            assert round(gd/scale, 3) == [1.026, .643, .719][i]
    contrasts = {(n, tag) for n in expected for tag in ("half", "lead", "double")}
    assert len(pairs) == len(contrasts) and {(int(r["n"]), r["refined_minus_tag"]) for r in pairs} == contrasts
    for row in pairs:
        n, tag = int(row["n"]), row["refined_minus_tag"]
        gains = [v["refined"]-v[tag] for (k, _), v in samples.items() if k == n]
        assert len(gains) == int(row["trials"])
        check_estimate(row["mean_difference_bits"], row["standard_error_bits"], gains)
        if benchmark:
            assert mean(gains) > 0
            if n == 22 and tag == "lead":
                assert [round(mean(gains), 5), round(se(gains), 5)] == [.00177, .00029]
    if benchmark:
        assert (len(raw), len(agg), len(pairs), len(samples)) == (3936, 20, 15, 984)


def check_history(directory: Path) -> None:
    history = read("historical_comparison", directory)
    original = read("table_i_peaks", ROOT/"data")
    assert [int(r["n"]) for r in history] == [int(r["n"]) for r in original] == list(range(10, 31, 2))
    for row, source in zip(history, original):
        n, M = int(row["n"]), int(row["historical_M"])
        assert M == int(source["M_n"])
        close(row["historical_entropy_bits"], source["S_n"])
        d = 2**(n//2)
        q = occupancy_root(d)
        close(row["leading_M"], d*math.sqrt(2*d/(3*math.log(d))))
        close(row["refined_M"], d*q)
        pred = (math.log(d)-.5-1/(3*q)-q/d*(math.log(q)-1.5))/LN2
        close(row["refined_bits"], pred)
        close(row["prediction_minus_historical_bits"], pred-float(source["S_n"]))
        close(row["relative_diff_percent"], 100*(d*q/M-1))
    assert max(abs(float(r["relative_diff_percent"])) for r in history if int(r["n"]) >= 20) < .8
    x = [int(r["n"])-20 for r in history]
    for col, val in (("historical_M", .7035), ("refined_M", .6978)):
        slope = sum(a*math.log2(float(r[col])) for a, r in zip(x, history))/sum(a*a for a in x)
        assert round(slope, 4) == val


def check_replay(directory: Path) -> None:
    """Verify the first two n=14 seeds from both experiments against frozen records."""
    for name, key_fields in (("profiles_raw", ("n", "trial", "M")), ("trajectories", ("n", "trial", "tag"))):
        reference = {
            tuple(row[k] for k in key_fields): row for row in read(name)
            if row["n"] == "14" and int(row["trial"]) < 2
        }
        replay = read(name, directory)
        assert len(replay) == len(reference)
        for row in replay:
            key = tuple(row[k] for k in key_fields)
            truth = reference.pop(key)
            assert truth.keys() == row.keys()
            for k in row.keys()-set(key_fields):
                if truth[k] == "":
                    assert row[k] == ""
                else:
                    close(row[k], truth[k], replay=True)
        assert not reference


def main() -> None:
    if not __debug__:
        raise RuntimeError("run this validation without -O; assertions must be active")
    parser = argparse.ArgumentParser(description=__doc__)
    location = parser.add_mutually_exclusive_group()
    location.add_argument("--data-dir", type=Path, default=DATA, help="full dataset directory, default frozen evidence")
    location.add_argument("--smoke-dir", type=Path, help="two-seed replay directory to validate")
    args = parser.parse_args()
    benchmark = args.smoke_dir is None
    directory = args.data_dir if benchmark else args.smoke_dir
    check_profiles(directory, PROFILE_REPEATS if benchmark else {14: 2}, benchmark=benchmark)
    check_fixed(directory, FIXED_REPEATS if benchmark else {14: 2}, benchmark=benchmark)
    check_history(directory)
    if benchmark:
        print("PASS: 23,552 profile records, 3,936 four-size records, 15 paired contrasts, historical comparison and prediction errors.")
    else:
        check_replay(directory)
        print("PASS: 148 profile records and 8 four-size records match the frozen seed replay.")


if __name__ == "__main__":
    main()
