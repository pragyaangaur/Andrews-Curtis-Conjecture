"""Ingest solutions produced by swarm members into the engine result format.

Accepts two shapes:
  submission lines        id: [m1, m2, ...]
  tab separated           id <TAB> oldlen <TAB> newlen <TAB> m1,m2,...
Every ingested path is later replayed by merge_best.check_path and, at the end,
by the official verifier, so a malformed line cannot survive.
"""
import glob
import os
import re
import sys


def parse_sub_lines(path):
    out = []
    for line in open(path, errors="replace"):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        m = re.match(r"^(ac-\d{5}|sac-\d{5})\s*:\s*\[([-0-9,\s]*)\]", s)
        if m:
            out.append((m.group(1), m.group(2).replace(" ", "")))
    return out


def parse_tsv(path):
    out = []
    for line in open(path, errors="replace"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 4 or not re.match(r"^ac-\d{5}$", p[0]):
            continue
        moves = p[3].strip()
        if moves.startswith("["):
            moves = moves[1:-1]
        out.append((p[0], moves.replace(" ", "")))
    return out


def main():
    made = 0
    for path in sys.argv[1:]:
        if not os.path.exists(path):
            continue
        rows = parse_sub_lines(path) if path.endswith(".txt") else parse_tsv(path)
        rows = [(i, m) for i, m in rows if i.startswith("ac-")]
        if not rows:
            print("no ac rows in", path)
            continue
        dst = "runs/ingest-%s.out" % os.path.basename(os.path.dirname(path) or "root").replace("/", "_")
        with open(dst, "w") as f:
            for cid, moves in rows:
                n = len([x for x in moves.split(",") if x])
                f.write("%s\t%d\t0\t[%s]\t-\n" % (cid, n, moves))
        print("%-60s %4d rows -> %s" % (path, len(rows), dst))
        made += 1
    print("files ingested:", made)


if __name__ == "__main__":
    main()
