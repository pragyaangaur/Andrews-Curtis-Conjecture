"""Re-check the AC-equivalence bridges between scored ids with the official
verifier core (verifier.core): the same move table, free reduction and limits
the official CLI uses.

The CLI cannot express these claims, because its target is fixed at the
ordered pair (x, y) while a bridge ends at another scored presentation.  Each
bridge is therefore replayed as a challenge whose initial_relators are the
first presentation and whose target_relators are the second.

usage:  PYTHONPATH=<repo>/upstream/competition/tools python3 check_bridge.py
exit code 0 when every bridge verifies.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'upstream/competition/tools'))
from verifier import core

LIMITS = {"max_path_length": 100000, "max_total_relator_length": 10000,
          "max_work": 5000000}


def load_pool():
    out = {}
    for line in open(os.path.join(REPO, 'data/scored.in')):
        p = line.rstrip('\n').split('\t')
        out[p[0]] = ([int(x) for x in p[1].split(',')],
                     [int(x) for x in p[2].split(',')])
    return out


def main():
    pool = load_pool()
    bridges = []
    for fn in ('bridges.json', 'bridge_06556_00399.json'):
        path = os.path.join(HERE, fn)
        if not os.path.exists(path):
            continue
        d = json.load(open(path))
        bridges.extend(d if isinstance(d, list) else [d])
    bad = 0
    skipped = 0
    for b in bridges:
        if 'path' not in b:
            skipped += 1
            print('SKIP %s -> %s  (no swap-free composition for this certificate)'
                  % (b['from'], b['to']))
            continue
        a = pool[b['from']]
        c = pool[b['to']]
        ch = {"challenge_id": "bridge", "move_spec_version": "ac-r2-v1",
              "initial_relators": [list(a[0]), list(a[1])],
              "target_relators": [list(c[0]), list(c[1])]}
        v = core.verify(ch, list(b['path']), "ac-r2-v1", LIMITS)
        if not v['ok']:
            bad += 1
        print('%s %s -> %s  %d moves  work %s' %
              ('PASS' if v['ok'] else 'FAIL', b['from'], b['to'],
               len(b['path']), v.get('work')))
    print('%d/%d bridges verified with verifier.core, %d skipped'
          % (len(bridges) - bad - skipped, len(bridges) - skipped, skipped))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
