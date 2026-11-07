import sys, ast, statistics, collections
sys.path.insert(0, '/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/.ultramath/smw3oz0yy/m4')
from ac import apply_move, TARGET
root = '/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo'
rows = []
with open(root + '/runs/best.tsv') as f:
    f.readline()
    for line in f:
        p = line.rstrip('\n').split('\t')
        rows.append((p[0], int(p[1]), p[2], p[4]))
init = {}
with open(root + '/data/scored.in') as f:
    for line in f:
        p = line.rstrip('\n').split('\t')
        init[p[0]] = (tuple(int(x) for x in p[1].split(',')), tuple(int(x) for x in p[2].split(',')))

# distance from the end: what total length is reached k moves before the end
K = [5, 10, 15, 20, 30, 50]
acc = collections.defaultdict(list)
worst = []
for cid, L, method, path in rows:
    moves = ast.literal_eval(path)
    s = init[cid]
    tots = []
    for m in moves:
        s = apply_move(s, m)
        tots.append(len(s[0]) + len(s[1]))
    assert s == TARGET
    pre = tots[:-1]           # states strictly before the target
    if not pre:
        continue
    # minimum prefix length before reaching target (i.e. min over all but last)
    flo = min(pre)
    flo_pos = len(pre) - 1 - pre[::-1].index(flo)   # last position attaining it
    worst.append((L - 1 - flo_pos, cid, L, flo, method))
    for k in K:
        if L >= k:
            acc[k].append(tots[L - 1 - k])
print('n', len(worst))
print('moves from end to the last minimal-total-length state: median', statistics.median(w[0] for w in worst),
      'p90', sorted(w[0] for w in worst)[int(0.9*len(worst))])
print('floor (min total before target) median', statistics.median(w[3] for w in worst))
for k in K:
    v = acc[k]
    print('total relator length %2d moves before the end: n=%4d median %5.1f  p10 %3d' % (k, len(v), statistics.median(v), sorted(v)[len(v)//10]))
worst.sort(reverse=True)
print('hardest tails:', worst[:5])
