import sys, json
from quotient import screen, read
ROOT="/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"
which = sys.argv[1]; topn = int(sys.argv[2]) if len(sys.argv)>2 else 5
rows = read(f"{ROOT}/data/{which}.in")
print(which, len(rows), "ids")
hits = []
for n in range(2, topn+1):
    hits += [(x[0], f"S{n}") + tuple(x[1:]) for x in screen(rows, n, None, "grp")]
print(which, "total hits:", len(hits), hits[:10])
