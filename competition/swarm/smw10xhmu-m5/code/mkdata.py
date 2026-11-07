"""Build the two fixed id sets and the published-length baseline."""
import json
import random
import os

ROOT = "../../.."
os.chdir(os.path.dirname(os.path.abspath(__file__)))

unsolved = [l.split("\t")[0] for l in open(ROOT + "/runs/unsolved.in") if l.strip()]
print("unsolved", len(unsolved))
rng = random.Random(20261104)
sample = sorted(rng.sample(unsolved, 200))
with open("sample200.txt", "w") as f:
    f.write("\n".join(sample) + "\n")

d = json.load(open(ROOT + "/upstream/competition/examples/training_424.json"))
train = [i["training_id"] for i in d["instances"]]
pub = {i["training_id"]: i["length"] for i in d["instances"]}
with open("train424.txt", "w") as f:
    f.write("\n".join(train) + "\n")
with open("train424_published.tsv", "w") as f:
    for t in train:
        f.write("%s\t%d\n" % (t, pub[t]))
print("train", len(train), "published median",
      sorted(pub.values())[len(pub) // 2], "mean", sum(pub.values()) / len(pub))
print("sample head", sample[:3])

# states for the sample, from the scored pool
pool = {}
for line in open(ROOT + "/data/scored.in"):
    a = line.split("\t")
    if len(a) >= 3:
        pool[a[0]] = (tuple(int(x) for x in a[1].split(",") if x),
                      tuple(int(x) for x in a[2].split(",") if x))
print("pool", len(pool), "sample covered", sum(1 for s in sample if s in pool))
