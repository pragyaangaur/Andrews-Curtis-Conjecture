"""Everything the paper and the report need to state, computed from artefacts."""
import json
import statistics
import sys


def main():
    m = json.load(open("upstream/competition/tools/verifier/data/manifest.json"))["challenges"]
    lens = {c["challenge_id"]: len(c["initial_relators"][0]) + len(c["initial_relators"][1])
            for c in m if c["challenge_id"].startswith("ac-")}
    best = {}
    for line in open("results/best_ac.tsv"):
        p = line.rstrip("\n").split("\t")
        if p[0] == "challenge_id":
            continue
        best[p[0]] = (int(p[1]), p[2])

    solved = sorted(best)
    L = [best[c][0] for c in solved]
    proved = [c for c in solved if best[c][1] == "P"]
    print("POOL: %d scored presentations, total relator length %d..%d, mean %.2f"
          % (len(lens), min(lens.values()), max(lens.values()), statistics.mean(lens.values())))
    print("SOLVED AC: %d, total moves %d" % (len(solved), sum(L)))
    if L:
        print("  length min %d, median %.1f, mean %.1f, max %d" % (min(L), statistics.median(L), statistics.mean(L), max(L)))
        print("  proved optimal: %d ; of those lengths %s" % (len(proved), sorted(best[c][0] for c in proved)[:20]))
    print("SOLVED STABLE (same ids, path +2): %d, total moves %d" % (len(solved), sum(L) + 2 * len(solved)))

    # by initial total relator length band
    bands = [(0, 19), (20, 24), (25, 29), (30, 34), (35, 40)]
    print("BY INITIAL TOTAL RELATOR LENGTH:")
    for lo, hi in bands:
        tot = sum(1 for c in lens if lo <= lens[c] <= hi)
        sol = sum(1 for c in solved if lo <= lens[c] <= hi)
        print("  %2d-%2d : solved %4d of %4d  (%.1f%%)" % (lo, hi, sol, tot, 100.0 * sol / max(tot, 1)))

    # Miller-Schupp subset
    try:
        hits = json.load(open("data/ms_hits.json"))
        ms_ids = {r[0] for k in ("open", "uncertified") for r in hits[k]}
        open_ids = {r[0] for r in hits["open"]}
        ms_solved = [c for c in solved if c in ms_ids]
        open_solved = [c for c in solved if c in open_ids]
        print("MS SUBSET: %d ids (of which %d are the 550 open MS-1190 sequences, appearing as %d ids)"
              % (len(ms_ids), len({r[1] for r in hits["open"]}), len(open_ids)))
        print("  solved %d ; of the open ones solved %d" % (len(ms_solved), len(open_solved)))
        print("  open solved ids: %s" % sorted(open_solved)[:20])
    except FileNotFoundError:
        print("MS SUBSET: data/ms_hits.json missing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
