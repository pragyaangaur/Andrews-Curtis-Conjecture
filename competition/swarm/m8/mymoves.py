"""My own ac-r2-v1 move implementation, written from the verifier README table only.

State: ordered pair (r0, r1) of freely reduced words over letters 1=x,-1=x^-1,2=y,-2=y^-1.
Table (README "AC moves"):
  0: r0 <- r0^-1                1: r1 <- r1^-1
  2: r0 <- r0 r1                3: r0 <- r0 r1^-1
  4: r1 <- r1 r0                5: r1 <- r1 r0^-1
  6: r0 <- x  r0 x^-1           7: r0 <- x^-1 r0 x
  8: r0 <- y  r0 y^-1           9: r0 <- y^-1 r0 y
 10: r1 <- x  r1 x^-1          11: r1 <- x^-1 r1 x
 12: r1 <- y  r1 y^-1          13: r1 <- y^-1 r1 y
Words are freely reduced after every move (single left-fold, cancel a letter
against the top of the output stack if it is its inverse).
"""
TARGET = ((1,), (2,))
INV_MOVE = (0, 1, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10, 13, 12)


def freduce(w):
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def inv_word(w):
    return tuple(-a for a in reversed(w))


def apply_move(state, m):
    r0, r1 = state
    if m == 0:
        return (inv_word(r0), r1)
    if m == 1:
        return (r0, inv_word(r1))
    if m == 2:
        return (freduce(r0 + r1), r1)
    if m == 3:
        return (freduce(r0 + inv_word(r1)), r1)
    if m == 4:
        return (r0, freduce(r1 + r0))
    if m == 5:
        return (r0, freduce(r1 + inv_word(r0)))
    if m <= 9:
        g = (1, -1, 2, -2)[m - 6]
        return (freduce((g,) + r0 + (-g,)), r1)
    g = (1, -1, 2, -2)[m - 10]
    return (r0, freduce((g,) + r1 + (-g,)))


def replay(state, moves):
    s = state
    for m in moves:
        s = apply_move(s, m)
    return s


# Shortest suffixes from a signed permutation of (x,y) to T, from the README
# canonicalization_table.  Used only as a check, never inside the search.
SUFFIX = {
    ((1,), (2,)): (),
    ((1,), (-2,)): (1,),
    ((-1,), (2,)): (0,),
    ((-1,), (-2,)): (0, 1),
    ((-2,), (1,)): (2, 5, 2, 8),
    ((2,), (-1,)): (3, 4, 3, 10),
    ((-2,), (-1,)): (2, 0, 4, 3),
    ((2,), (1,)): (0, 2, 5, 2, 8),
}
