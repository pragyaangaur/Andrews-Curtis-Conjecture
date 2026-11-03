"""Transport of a verified AC path through the symmetries of the ac-r2-v1
problem, written from the verifier README only.

A transform tau acts on a state (r0, r1) as
    tau(r0, r1) = (sigma(r0)^e0, sigma(r1)^e1)
where sigma is a signed permutation of the two generators, acting letterwise,
and e_i in {+1,-1} inverts a whole relator.

Why a path transports: every ac-r2-v1 move is a formula in the letters +-x, +-y
(inversions, right multiplications by the other relator, and conjugation by a
letter).  A signed permutation sends a letter to a letter, so it sends a move to
another move of the same table, and sends the path P -> (x, y) to a path
sigma(P) -> (sigma x, sigma y).  A relator inversion is the literal move 0/1.

Cost of tau from sigma(P) to (x, y): (#inverted relators) + canonical suffix.
"""

import acmoves as A

# generator letter -> (which generator, sign);  sigma(letter) = sign * base
# We enumerate the 8 signed permutations as tuples (img_x, img_y).
SIGNED_PERMS = [(a, b) for a in (1, -1, 2, -2) for b in (1, -1, 2, -2)
                if abs(a) != abs(b)]

# canonical short suffixes from the README table, keyed by final state
SUFFIX = {
    (1, 2): (),
    (1, -2): (1,),
    (-1, 2): (0,),
    (-1, -2): (0, 1),
    (-2, 1): (2, 5, 2, 8),
    (2, -1): (3, 4, 3, 10),
    (-2, -1): (2, 0, 4, 3),
    (2, 1): (0, 2, 5, 2, 8),
}


def sigma_letter(letter, spar):
    """Apply the signed permutation spar=(img_x,img_y) to one letter."""
    img = {1: spar[0], 2: spar[1]}[abs(letter)]
    return img if letter > 0 else -img


def sigma_word(w, spar):
    return tuple(sigma_letter(a, spar) for a in w)


def translate_move(m, spar):
    """Move ids under a signed generator permutation."""
    if m < 6:
        return m                      # inversions and products are index-only
    table = {6: 1, 7: -1, 8: 2, 9: -2, 10: 1, 11: -1, 12: 2, 13: -2}[m]
    newletter = sigma_letter(table, spar)
    if m < 10:
        return {1: 6, -1: 7, 2: 8, -2: 9}[newletter]
    return {1: 10, -1: 11, 2: 12, -2: 13}[newletter]


class Tau:
    """tau = (spar, e0, e1)."""

    def __init__(self, spar, e0=1, e1=1):
        self.spar = spar
        self.e0 = e0
        self.e1 = e1

    def __repr__(self):
        return "Tau(%r,%d,%d)" % (self.spar, self.e0, self.e1)

    def cost(self):
        return (self.e0 < 0) + (self.e1 < 0) + len(SUFFIX[self.spar])

    def apply(self, state):
        r0, r1 = state
        a = sigma_word(r0, self.spar)
        b = sigma_word(r1, self.spar)
        if self.e0 < 0:
            a = A.inv(a)
        if self.e1 < 0:
            b = A.inv(b)
        return (a, b)

    def inverse(self):
        """tau^-1 has the same relator inversions and the inverse signed
        permutation: (sigma(r)^e)^e = r, so e is unchanged."""
        inv_map = {}
        for g in (1, 2):
            img = self.spar[g - 1]
            inv_map[abs(img)] = g if img > 0 else -g
        return Tau((inv_map[1], inv_map[2]), self.e0, self.e1)

    def transport(self, moves):
        """A path from tau(start) to (x, y), given a path start -> (x, y)."""
        out = []
        if self.e0 < 0:
            out.append(0)
        if self.e1 < 0:
            out.append(1)
        out.extend(translate_move(m, self.spar) for m in moves)
        out.extend(SUFFIX[self.spar])
        return out


ALL_TAUS = [Tau(sp, e0, e1) for sp in SIGNED_PERMS
            for e0 in (1, -1) for e1 in (1, -1)]

# the identity transform, used for exact duplicates
IDENTITY = Tau((1, 2), 1, 1)
