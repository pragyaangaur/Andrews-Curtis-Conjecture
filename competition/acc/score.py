"""Measure the table against the day-4 baseline.

The only number that matters from now on is how many moves a change removes from
ids we already hold. This script records the table's shape and compares it with a
stored baseline, so every saving is measured rather than assumed.
"""
import json
import os
import statistics
import sys

BEST = "runs/best.tsv"
BASE = "runs/baseline-day4.json"


def load():
    rows = {}
    for line in open(BEST):
        p = line.rstrip("\n").split("\t")
        if len(p) < 5 or p[0] == "id":
            continue
        rows[p[0]] = int(p[1])
    return rows


def summarise(rows):
    lens = sorted(rows.values())
    return {
        "ids": len(rows),
        "moves": sum(lens),
        "median": statistics.median(lens),
        "mean": round(statistics.mean(lens), 1),
        "max": lens[-1],
        "min": lens[0],
        "over100": sum(1 for x in lens if x > 100),
        "over400": sum(1 for x in lens if x > 400),
        "under30": sum(1 for x in lens if x <= 30),
        "total": len(lens),
    }


def main():
    rows = load()
    now = summarise(rows)
    if os.path.exists(BASE) and "--set" not in sys.argv:
        base = json.load(open(BASE))
        saved = base["moves"] - now["moves"] if base["ids"] == now["ids"] else None
        print("baseline 4 Nov: %d ids, %d moves, median %g, over100 %d, over400 %d"
              % (base["ids"], base["moves"], base["median"], base["over100"], base["over400"]))
        print("now          : %d ids, %d moves, median %g, over100 %d, over400 %d"
              % (now["ids"], now["moves"], now["median"], now["over100"], now["over400"]))
        if saved is not None:
            print("moves saved since baseline: %d (%.2f%% of %d)"
                  % (saved, 100.0 * saved / base["moves"], base["moves"]))
        else:
            print("ids changed since baseline (%d -> %d), so the totals are not comparable"
                  % (base["ids"], now["ids"]))
    else:
        json.dump(now, open(BASE, "w"), indent=1)
        print("baseline recorded:", now)
    return 0


if __name__ == "__main__":
    sys.exit(main())
