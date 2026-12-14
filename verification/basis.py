#!/usr/bin/env python3
"""Exhaustive integer certificate for the two-shell BCC star lemma."""

from collections import Counter
from itertools import combinations_with_replacement, permutations, product

if not __debug__:
    raise RuntimeError("Enable Python assertions to run this certificate.")

SHELLS = (3, 4)
DISTANCES = (3, 4, 8, 11, 12, 16)


def dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def adjugate_and_determinant(diagonal, off_diagonal):
    a, b, c = diagonal
    x, y, z = off_diagonal
    aa, bb, cc = b*c-z*z, a*c-y*y, a*b-x*x
    ab, ac, bc = y*z-c*x, x*z-b*y, x*y-a*z
    adjugate = ((aa, ab, ac), (ab, bb, bc), (ac, bc, cc))
    determinant = a*aa + x*ab + y*ac
    return adjugate, determinant


def reference_signatures():
    corners = tuple(product((-1, 1), repeat=3))
    axes = tuple(
        tuple(sign * 2 * (i == j) for j in range(3))
        for i in range(3)
        for sign in (-1, 1)
    )
    signatures = set()
    for u, v, w in permutations(corners + axes, 3):
        norms = tuple(dot(x, x) for x in (u, v, w))
        if norms != tuple(sorted(norms)):
            continue
        off_diagonal = (2*dot(u,v), 2*dot(u,w), 2*dot(v,w))
        _, determinant = adjugate_and_determinant(
            tuple(2*n for n in norms), off_diagonal
        )
        if determinant > 0:
            signatures.add((norms, off_diagonal))
    return signatures


def enumerate_bases():
    allowed = {
        (a, b): tuple(a+b-d for d in DISTANCES if (a+b-d)**2 <= 4*a*b)
        for a, b in product(SHELLS, repeat=2)
    }
    histogram = Counter()
    equality_signatures = set()
    for norms in combinations_with_replacement(SHELLS, 3):
        a, b, c = norms
        diagonal = (2*a, 2*b, 2*c)
        for off_diagonal in product(allowed[a,b], allowed[a,c], allowed[b,c]):
            x, _, _ = off_diagonal
            adjugate, determinant = adjugate_and_determinant(diagonal, off_diagonal)
            if 4*a*b-x*x <= 0 or determinant <= 0:
                continue
            count = 0
            for s in SHELLS:
                for h in product(*(allowed[s,n] for n in norms)):
                    adjugate_h = tuple(dot(row, h) for row in adjugate)
                    count += dot(h, adjugate_h) == 2*s*determinant
            histogram[count] += 1
            if count == 11:
                equality_signatures.add((norms, off_diagonal))
    return histogram, equality_signatures


if __name__ == "__main__":
    hist, equality = enumerate_bases()
    assert hist == {0:61, 1:75, 2:65, 3:71, 4:2, 5:6, 6:1, 9:16, 11:13}
    assert sum(hist.values()) == 310
    assert max(hist) == 11
    assert len(equality) == 13
    assert equality == reference_signatures()
    signs = tuple(product((-1,1), repeat=2))
    table = {((3,3,3), u) for u in permutations((2,2,-2))}
    table.add(((3,3,3), (-2,-2,-2)))
    table.update(((3,3,4), (2*a*b,4*a,4*b)) for a,b in signs)
    table.update(((3,4,4), (4*a,4*b,0)) for a,b in signs)
    table.add(((4,4,4), (0,0,0)))
    assert equality == table
    print("Positive definite bases:", sum(hist.values()))
    print("Candidate counts per positive-definite basis:", dict(sorted(hist.items())))
    print("All 13 equality signatures are realized by the reference BCC star.")
