"""Per-depth layer minima of the exhaustive abstract ball (own code)."""
import sys, time
sys.path.insert(0, '/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo/swarm/m6')
from acabst import abstract_successors, start_key
from bfs import load, tl
data = load('data/ms.in')
for cid in sys.argv[1:]:
    r0, r1 = data[cid]
    start = start_key(r0, r1)
    seen = {start}
    front = [start]
    t0 = time.time()
    print(cid, 'L0', tl(start), flush=True)
    for d in range(1, 9):
        nxt = []
        for k in front:
            for kind, nk in abstract_successors(k):
                if nk in seen:
                    continue
                seen.add(nk)
                nxt.append(nk)
        front = nxt
        if not front:
            break
        print('  d=%d ball=%d layer_min_total=%d layer_min_single=%d' % (
            d, len(seen), min(tl(k) for k in front),
            min(min(len(k[0]), len(k[1])) for k in front)), flush=True)
    print('  %.1fs' % (time.time() - t0))
