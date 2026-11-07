"""Summarise benchmark runs."""
import glob
import sys


def load(prefix):
    rows = []
    for f in sorted(glob.glob(prefix + "*.tsv")):
        if "floor" in f:
            continue
        fl = f.replace(".tsv", "-floor.tsv")
        floors = {}
        if glob.glob(fl):
            for line in open(fl).read().strip().split("\n")[1:]:
                c = line.split("\t")
                floors[c[1]] = (int(c[2]), int(c[3]))
        for line in open(f).read().strip().split("\n")[1:]:
            c = line.split("\t")
            if len(c) < 5:
                continue
            rows.append((c[0], c[1], int(c[2]), float(c[3]), int(c[4]), floors.get(c[1], (0, 0))))
    return rows


def table(rows, label):
    from collections import defaultdict
    g = defaultdict(list)
    for r in rows:
        g[r[0]].append(r)
    print("\n== %s ==" % label)
    print("method\tn\tsolved\trate\tmedian_len\tmean_len\tcpu_s\tmed_floor\tmean_floor\tmed_floor1")
    for m, rs in g.items():
        n = len(rs)
        sol = [r[4] for r in rs if r[2]]
        secs = sum(r[3] for r in rs)
        ft = sorted(r[5][0] for r in rs)
        fs = sorted(r[5][1] for r in rs)
        print("%s\t%d\t%d\t%.3f\t%s\t%s\t%.1f\t%d\t%.2f\t%d" % (
            m, n, len(sol), len(sol) / n,
            (sorted(sol)[len(sol) // 2] if sol else "-"),
            ("%.1f" % (sum(sol) / len(sol)) if sol else "-"),
            secs,
            ft[len(ft) // 2] if ft else 0, sum(ft) / n if ft else 0,
            fs[len(fs) // 2] if fs else 0))


if __name__ == "__main__":
    table(load(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else sys.argv[1])
