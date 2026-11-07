import sys, json, glob, os
sys.path.insert(0, 'work')
import certlib as C

REPO = '/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo'
CERT = os.path.join(REPO, '.ultramath/smw10xhmu/m10/.scratch/ac-certificates')

def load_pool():
    out = {}
    for line in open(os.path.join(REPO, 'data/scored.in')):
        p = line.rstrip('\n').split('\t')
        out[p[0]] = (tuple(map(int, p[1].split(','))), tuple(map(int, p[2].split(','))))
    return out

def load_train():
    out = {}
    for line in open(os.path.join(REPO, 'data/train.in')):
        p = line.rstrip('\n').split('\t')
        out[p[0]] = (tuple(map(int, p[1].split(','))), tuple(map(int, p[2].split(','))))
    return out

def load_ms_list(fn):
    out = []
    for line in open(os.path.join(CERT, 'targets', fn)):
        v = [int(x) for x in line.strip().strip('[]').split(',')]
        a = tuple(x for x in v[:18] if x != 0)
        b = tuple(x for x in v[18:] if x != 0)
        out.append((a, b))
    return out

def index(states):
    d = {}
    for k, s in states:
        d.setdefault(C.canon(s), []).append(k)
    return d
