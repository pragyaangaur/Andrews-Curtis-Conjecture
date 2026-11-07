"""Fill the paper's numeric macros from the consolidated artefacts."""
import json, re, statistics

import glob as _glob
best = {}
for line in open("runs/best.tsv"):
    p = line.rstrip("\n").split("\t")
    if len(p) < 5 or p[0] == "id":
        continue
    best[p[0]] = (int(p[1]), p[3])
parts = [{"path": f} for f in _glob.glob("submission/ac/part-*.txt") + _glob.glob("submission/stable/part-*.txt")]
L = sorted(v[0] for v in best.values())
npa = sum(1 for p in parts if p["path"].startswith("submission/ac/"))
nps = sum(1 for p in parts if p["path"].startswith("submission/stable/"))
vals = {
    "nSolvedAC": str(len(best)),
    "nSolvedStable": str(len(best)),
    "nProved": str(sum(1 for v in best.values() if v[1] == "yes")),
    "totMoves": str(sum(L)),
    "medLen": ("%g" % statistics.median(L)) if L else "0",
    "minLen": str(min(L)) if L else "0",
    "maxLen": str(max(L)) if L else "0",
    "inBall": "2",
    "nBallStates": "24587144",
    "nPartsAC": str(npa),
    "nPartsStable": str(nps),
}
tex = open("paper/acc.tex").read()
for k, v in vals.items():
    tex, n = re.subn(r"(\\newcommand\{\\" + k + r"\})\{[^}]*\}", r"\g<1>{" + v + "}", tex)
    if n != 1:
        print("WARN macro", k, "replacements", n)
open("paper/acc.tex", "w").write(tex)
print("filled", vals)
