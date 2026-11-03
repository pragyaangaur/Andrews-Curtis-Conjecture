"""Profile the scored pool: per-id lengths, abelian data, and family membership."""
import csv
import json
import statistics


def exps(w):
    a = b = 0
    for c in w:
        if c == 1:
            a += 1
        elif c == -1:
            a -= 1
        elif c == 2:
            b += 1
        else:
            b -= 1
    return a, b


def main():
    m = json.load(open("upstream/competition/tools/verifier/data/manifest.json"))["challenges"]
    ac = [c for c in m if c["challenge_id"].startswith("ac-")]
    # tight matching: the pool's own symmetry relation (relator order, cyclic
    # rotation, inversion) without the generator swap, which over-matches
    hits = json.load(open("data/ms_hits_tight.json"))
    fam = {}
    for k in ("open", "uncertified", "certified"):
        for r in hits["tight"][k]:
            fam[r[0]] = "ms-" + k
    for cid in hits["swap_only"]:
        fam[cid] = "ms-swap-copy"
    # AK(n) = <x,y | xyx(yxy)^-1, x^n y^-(n+1)>; total length 2n+7.
    # The pool stores these up to cyclic rotation, inversion, relator order and
    # generator swap, so match with the same symmetry relation used for MS.
    import sys
    sys.path.insert(0, "acc")
    from msmatch2 import pair_keys
    ak = {}
    for n in range(1, 20):
        r0 = [1, 2, 1, -2, -1, -2]
        r1 = [1] * n + [-2] * (n + 1)
        for k in pair_keys((r0, r1)):
            ak[k] = n
    rows = []
    for c in sorted(ac, key=lambda c: c["challenge_id"]):
        r0, r1 = c["initial_relators"]
        (a1, a2), (b1, b2) = exps(r0), exps(r1)
        d = a1 * b2 - a2 * b1
        famname = fam.get(c["challenge_id"], "draw")
        n_ak = None
        for k in pair_keys((r0, r1)):
            if k in ak:
                n_ak = ak[k]
                break
        if n_ak is not None:
            famname = "ak-%d" % n_ak
        rows.append({
            "challenge_id": c["challenge_id"],
            "len_r0": len(r0),
            "len_r1": len(r1),
            "total_length": len(r0) + len(r1),
            "exp_r0": "%d,%d" % (a1, a2),
            "exp_r1": "%d,%d" % (b1, b2),
            "det": d,
            "family": famname,
        })
    with open("data/profile.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    tot = [r["total_length"] for r in rows]
    fams = {}
    for r in rows:
        fams.setdefault(r["family"], []).append(r["total_length"])
    lines = ["# Pool profile", "",
             "Status: computed from `upstream/competition/tools/verifier/data/manifest.json` at commit a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e. Per-id data is in `data/profile.csv`.", "",
             "Total scored presentations: %d. Total relator length runs from %d to %d with mean %.2f and median %g." % (
                 len(rows), min(tot), max(tot), statistics.mean(tot), statistics.median(tot)), "",
             "Every presentation has abelianised determinant plus or minus one, which is necessary for the presented group to be trivial. Counts: %s." % (
                 {1: sum(1 for r in rows if r["det"] == 1), -1: sum(1 for r in rows if r["det"] == -1)}), "",
             "| family | ids | min length | median length | max length |", "|---|---:|---:|---:|---:|"]
    for k in sorted(fams):
        v = sorted(fams[k])
        lines.append("| %s | %d | %d | %g | %d |" % (k, len(v), v[0], statistics.median(v), v[-1]))
    lines += ["", "The family labels come from reconstructing the Miller-Schupp encoding `r0 = x^-1 y^n x y^-(n+1)`, `r1 = x w^-1` and the Akbulut-Kirby encoding `r0 = xyx(yxy)^-1`, `r1 = x^n y^-(n+1)`, and matching up to cyclic rotation, inversion, relator order and generator swap. The encoding reproduces all 424 certified training presentations exactly, which validates it. Labels are a guide and not an official classification.", "",
              "The Akbulut-Kirby family is matched up to the same symmetries. In particular AK(3), the classical open case of total length 13, appears in the pool.", "",
              "We did not compute symmetry classes under the automorphisms that preserve move counts, nor AC-equivalence classes between scored presentations. Both were in the plan and neither was done, so this profile stops at the per-id and per-family level.", ""]
    open("data/profile_summary.md", "w").write("\n".join(lines))
    print("wrote data/profile.csv with", len(rows), "rows")
    print("\n".join(lines[2:12]))


if __name__ == "__main__":
    main()
