"""Verify every move log in the certificate artifact with the official
verifier's own core (verifier.core), build bridges between scored ids, and
report the accounting.

For a trivialisation certificate the official CLI applies (target fixed at
(x,y)); for an equivalence certificate the claim is that the log reaches a
state in the target's symmetry orbit, so the CLI has no way to state it.  We
therefore replay with verifier.core.verify and let the challenge's
target_relators be the certificate's own declared endpoint, which is the
strongest check the official engine can be asked to make of that claim.
"""
import sys, os, json, glob
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
CERT = os.path.join(HERE, '..', '.scratch/ac-certificates')
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'upstream/competition/tools'))
import certlib as C, transport as T, bestfirst as B
from verifier import core

LIMITS = {"max_path_length": 100000, "max_total_relator_length": 10000,
          "max_work": 5000000}

def official_replay(initial, target, path):
    ch = {"challenge_id": "synthetic", "move_spec_version": "ac-r2-v1",
          "initial_relators": [list(initial[0]), list(initial[1])],
          "target_relators": [list(target[0]), list(target[1])]}
    return core.verify(ch, list(path), "ac-r2-v1", LIMITS)

def orbit_members(target, state):
    return tuple(state) in C.orbit(target[0], target[1])

def swap_needed(S, Q):
    """Does matching Q to S need a relator-order swap?"""
    sg = T.find_sigma(S, Q)
    return None if sg is None else sg[0]

def path_between(S, Q):
    """Explicit official path from S to Q when Q is an orbit image of S and no
    relator swap is involved; None otherwise."""
    S = (tuple(S[0]), tuple(S[1])); Q = (tuple(Q[0]), tuple(Q[1]))
    if S == Q:
        return []
    if swap_needed(S, Q) is not False:
        return None
    # find the sigma (swap False) with sigma(S) == Q, then build S -> Q forwards
    for i0 in (0, 1):
        for i1 in (0, 1):
            for k0 in range(len(S[0])):
                for k1 in range(len(S[1])):
                    cand = (tuple(C.rot(C.winv(S[0]) if i0 else S[0], k0)),
                            tuple(C.rot(C.winv(S[1]) if i1 else S[1], k1)))
                    if cand == Q:
                        # go from cand back to S: unrotate then un-invert
                        mv = []
                        st = cand
                        for j, (ij, kj) in enumerate(((i0, k0), (i1, k1))):
                            if kj:
                                m2, st = T.unrotate(st, j, kj)
                                mv += m2
                            if ij:
                                m3 = 0 if j == 0 else 1
                                st = C.apply_official(st, m3)
                                mv.append(m3)
                        # mv maps cand -> S; invert the sequence for S -> cand
                        rev = []
                        for m in reversed(mv):
                            rev.append({0: 0, 1: 1, 2: 3, 3: 2, 4: 5, 5: 4, 6: 7,
                                        7: 6, 8: 9, 9: 8, 10: 11, 11: 10, 12: 13,
                                        13: 12}[m])
                        return rev
    return None

def path_between2(A, B, mid, S, E):
    """Explicit official path from A to B, where mid maps presentation S to
    presentation E and A, B are symmetry images of S, E.  A relator-order swap
    is never an AC move, but the 14-move set is invariant under exchanging r0
    and r1, so an index-swapped mid can be used instead; both parities are
    tried and the result is checked by replay."""
    A = (tuple(A[0]), tuple(A[1])); B = (tuple(B[0]), tuple(B[1]))
    for flip in (False, True):
        m = [T.IDX_SWAP[x] for x in mid] if flip else list(mid)
        S0 = (S[1], S[0]) if flip else (S[0], S[1])
        E0 = (E[1], E[0]) if flip else (E[0], E[1])
        pre = T.transport_path(S0, A)
        if pre is None:
            continue
        post = T.sigma_forward_path(E0, B)
        if post is None:
            continue
        full = pre + m + post
        if C.replay(A, full) == B:
            return full
    return None

def main():
    pool = B.load_pool()
    sys.path.insert(0, HERE)
    import index as I
    ip = I.index(pool.items())
    report = []
    for fn in sorted(glob.glob(os.path.join(CERT, 'certs/*.json'))):
        c = json.load(open(fn))
        tag = os.path.basename(fn)
        S = (tuple(c['initial'][0]), tuple(c['initial'][1]))
        path, end = C.classical_to_official(list(S), c['moves'])
        rec = {'cert': tag, 'claim': c.get('claim', 'AC_trivialisation'),
               'artifact_moves': len(c['moves']), 'official_moves': len(path),
               'initial': [list(S[0]), list(S[1])], 'end': [list(end[0]), list(end[1])],
               'pool_initial': ip.get(C.canon(S), [])}
        if c.get('claim') == 'AC_equivalence':
            tgt = (tuple(c['target'][0]), tuple(c['target'][1]))
            rec['reached_matches_declared'] = (end == tuple(tuple(r) for r in c['reached']))
            rec['reached_in_target_orbit'] = orbit_members(tgt, end)
            rec['pool_target'] = ip.get(C.canon(tgt), [])
            v = official_replay(S, end, path)
            rec['core_verdict'] = v['ok']
            rec['core_work'] = v.get('work')
            # bridge between the two scored presentations, if both are scored
            if rec['pool_initial'] and rec['pool_target']:
                A = pool[rec['pool_initial'][0]]
                Bp = pool[rec['pool_target'][0]]
                pre = path_between(A, S)          # A -> cert initial
                post = path_between(end, Bp)      # cert endpoint -> B presentation
                rec['bridge'] = None
                if pre is not None and post is not None:
                    full = pre + list(path) + post
                    v2 = official_replay(A, Bp, full)
                    rec['bridge'] = {'from': rec['pool_initial'][0],
                                     'to': rec['pool_target'][0],
                                     'length': len(full), 'ok': v2['ok'],
                                     'work': v2.get('work')}
        else:
            suf = C.SUFFIX.get(end)
            full = list(path) + list(suf or ())
            rec['trivial_up_to_sign'] = C.is_trivial_up_to_sign(end)
            rec['suffix'] = list(suf) if suf else None
            rec['full_length'] = len(full)
            for cid in rec['pool_initial']:
                v = official_replay(pool[cid], ((1,), (2,)), full)
                rec.setdefault('pool_verdicts', []).append(
                    {'id': cid, 'ok': v['ok'], 'work': v.get('work'),
                     'length': len(full)})
            rec['path_to_target'] = full
        report.append(rec)
        print(tag, rec.get('official_moves'), 'core', rec.get('core_verdict', '-'),
              'bridge', rec.get('bridge'), 'pool', rec['pool_initial'],
              rec.get('pool_target', ''), flush=True)
    json.dump(report, open(os.path.join(HERE, 'certcheck.json'), 'w'), indent=1)

if __name__ == '__main__':
    main()
