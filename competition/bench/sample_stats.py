#!/usr/bin/env python3
"""Is the benchmark sample representative of the pool it was drawn from?

    python3 bench/sample_stats.py                        # sample200 vs runs/unsolved.in
    python3 bench/sample_stats.py --ids bench/train424.txt --from data/train.in

For every id it computes the initial total relator length, the only intrinsic
difficulty covariate the manifest carries, and reports mean, median, deciles,
a two-sample Kolmogorov-Smirnov statistic with its asymptotic p-value, and the
per-length-bin counts. A sample that is not representative on this covariate
makes every cross-member comparison of solve rates unreliable, so this is the
check that licenses using the sample at all.

Writes JSON to bench/results/sample_stats.json unless --stdout is given.
"""

import argparse
import json
import math
import sys
from pathlib import Path

BENCH = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCH))
import run as H  # noqa: E402


def lengths_of(ids, rels):
    out = []
    for i in ids:
        if i in rels:
            out.append(sum(len(w) for w in rels[i]))
    return out


def quantiles(xs, qs=(0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0)):
    s = sorted(xs)
    if not s:
        return {}
    out = {}
    for q in qs:
        k = min(len(s) - 1, max(0, int(round(q * (len(s) - 1)))))
        out[f"q{q:g}"] = s[k]
    return out


def ks_two_sample(a, b):
    """Two-sample KS statistic and the asymptotic p-value.

    Equal values are consumed from both sides before the statistic is measured,
    so two identical samples give D = 0 even though the data are discrete.
    """
    a, b = sorted(a), sorted(b)
    n, m = len(a), len(b)
    if not n or not m:
        return 0.0, 1.0
    i = j = 0
    d = 0.0
    while i < n and j < m:
        v = a[i] if a[i] <= b[j] else b[j]
        while i < n and a[i] == v:
            i += 1
        while j < m and b[j] == v:
            j += 1
        d = max(d, abs(i / n - j / m))
    ne = math.sqrt(n * m / (n + m))
    lam = (ne + 0.12 + 0.11 / ne) * d
    if lam < 1e-12:
        return d, 1.0
    p = 2.0 * sum((-1) ** (k - 1) * math.exp(-2.0 * k * k * lam * lam)
                  for k in range(1, 101))
    return d, min(1.0, max(0.0, p))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", default=str(BENCH / "sample200.txt"))
    ap.add_argument("--from-file", default=None,
                    help="population file (default runs/unsolved.in)")
    ap.add_argument("--out", default=None,
                    help="JSON output (default bench/results/sample_stats_<ids stem>.json)")
    ap.add_argument("--stdout", action="store_true")
    a = ap.parse_args()

    pool_ids = H.read_ids(a.from_file) if a.from_file else H.read_ids(H.ROOT / "runs/unsolved.in")
    sample_ids = H.read_ids(a.ids)
    scored = H.read_in_file(H.ROOT / "data/scored.in")
    train = H.read_in_file(H.ROOT / "data/train.in")
    rels = {}
    rels.update(scored)
    rels.update(train)

    pop = lengths_of(pool_ids, rels)
    smp = lengths_of(sample_ids, rels)
    missing = [i for i in sample_ids if i not in rels]
    d, p = ks_two_sample(smp, pop)

    bins = {}
    for name, xs in (("pool", pop), ("sample", smp)):
        b = {}
        for x in xs:
            lo = (x // 5) * 5
            b[f"{lo}-{lo+4}"] = b.get(f"{lo}-{lo+4}", 0) + 1
        bins[name] = b

    res = {
        "sample": a.ids,
        "population": a.from_file or "runs/unsolved.in",
        "n_sample": len(smp),
        "n_pool": len(pop),
        "missing_from_data": missing,
        "mean_pool": round(sum(pop) / len(pop), 3) if pop else 0,
        "mean_sample": round(sum(smp) / len(smp), 3) if smp else 0,
        "quantiles_pool": quantiles(pop),
        "quantiles_sample": quantiles(smp),
        "ks_statistic": round(d, 4),
        "ks_pvalue": round(p, 4),
        "bins_pool": dict(sorted(bins["pool"].items())),
        "bins_sample": dict(sorted(bins["sample"].items())),
    }
    text = json.dumps(res, indent=1)
    if a.stdout:
        print(text)
    else:
        dest = Path(a.out) if a.out else (BENCH / "results" /
                                          ("sample_stats_" + Path(a.ids).stem + ".json"))
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text + "\n")
        print(f"wrote {dest}", file=sys.stderr)
        print(f"n={res['n_sample']} of {res['n_pool']}  "
              f"mean pool {res['mean_pool']} sample {res['mean_sample']}  "
              f"median pool {res['quantiles_pool']['q0.5']} sample {res['quantiles_sample']['q0.5']}  "
              f"KS D={res['ks_statistic']} p={res['ks_pvalue']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
