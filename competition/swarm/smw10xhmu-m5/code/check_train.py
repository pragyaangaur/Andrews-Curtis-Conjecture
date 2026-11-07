"""Check my ac.py engine against the 424 published training paths."""
import json
import sys

sys.path.insert(0, ".")
import ac

d = json.load(open("../../../upstream/competition/examples/training_424.json"))
bad = 0
for inst in d["instances"]:
    init = (tuple(inst["initial_relators"][0]), tuple(inst["initial_relators"][1]))
    moves = inst["moves"]
    s = (ac.free_reduce(init[0]), ac.free_reduce(init[1]))
    if s != init:
        print("initial not reduced", inst["training_id"])
        bad += 1
    for m in moves:
        s = ac.apply_move(s, m)
    if s != ac.TARGET:
        print("bad final", inst["training_id"], s)
        bad += 1
    # my shortest finish from the state just before the last move?  no: check canon_state
    k = ac.canon_state(s)
    assert k == ac.canon_state(ac.TARGET), (inst["training_id"], k)

print("instances", len(d["instances"]), "bad", bad)
