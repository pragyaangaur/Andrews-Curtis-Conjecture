"""Turn a dlab output TSV (id, length, [moves]) into a submission file and
run the official verifier on it."""
import re
import subprocess
import sys

root = '/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo'


def main(tsv, sub, manifest, ids_ok=None):
    n = 0
    with open(tsv) as f, open(sub, 'w') as g:
        for line in f:
            p = line.rstrip('\n').split('\t')
            if len(p) < 3:
                continue
            cid, moves = p[0], p[2]
            if ids_ok is not None and cid not in ids_ok:
                continue
            if not moves.startswith('['):
                moves = '[' + moves + ']'
            g.write('%s: %s\n' % (cid, moves))
            n += 1
    print('%s: %d lines' % (sub, n))
    r = subprocess.run(
        ['python3', '-m', 'verifier', '--manifest', manifest, '--submission', sub],
        cwd=root, capture_output=True, text=True,
        env={'PYTHONPATH': root + '/upstream/competition/tools', 'PATH': '/usr/bin:/bin'})
    out = r.stdout
    print('exit', r.returncode)
    try:
        import json
        j = json.loads(out)
        res = j.get('results', [])
        ok = [x for x in res if x.get('ok')]
        bad = [x for x in res if not x.get('ok')]
        print('accepted', j.get('accepted'), 'results', len(res), 'ok', len(ok), 'failed', len(bad))
        if bad:
            print('first failures:')
            for x in bad[:5]:
                print(' ', x)
        lens = sorted(x['length'] for x in ok)
        if lens:
            import statistics
            print('lengths: n=%d min=%d median=%s max=%d' % (
                len(lens), lens[0], statistics.median(lens), lens[-1]))
    except Exception as e:
        print('raw:', out[:2000], r.stderr[:1000], e)
    return r.returncode


if __name__ == '__main__':
    main(*sys.argv[1:])
