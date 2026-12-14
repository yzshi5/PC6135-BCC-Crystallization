#!/usr/bin/env python3
"""Independent integer check of the rounded BCC star in Section 2.

Run with python3 -I cayley_menger.py. Only the standard library is used.
This starts with exact, rounded distances. The passage from perturbed data
to a positive semidefinite Gram matrix of rank at most three is analytic.

For a full-dimensional star choose three independent vectors, ordered by
length. With the origin they form a tetrahedron. A fifth point in R^3
forces the five-point Cayley-Menger determinant to vanish. Its four
squared distances to the tetrahedron determine it uniquely by subtracting
the squared distance to the origin from the other three equations.
Therefore counting all zero determinants gives an upper bound, even if
some candidates are mutually incompatible. In every maximal case this
program compares the entire set of four-distance tuples with the tuples
of the eleven remaining points of an explicit BCC star.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product


if not __debug__:
    raise RuntimeError("This verifier requires assertions. Run without -O or -OO.")


RADII = (3, 4)  # Squared lengths throughout.
DISTANCES = (3, 4, 8, 11, 12, 16)
ORIGIN = (0, 0, 0)


def determinant(matrix):
    """Bareiss elimination with row pivoting and checked exact division."""
    a = [list(row) for row in matrix]
    n = len(a)
    previous = sign = 1
    for k in range(n - 1):
        pivot_row = next((i for i in range(k, n) if a[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value = pivot * a[i][j] - a[i][k] * a[k][j]
                a[i][j], remainder = divmod(value, previous)
                assert remainder == 0
        previous = pivot
    return sign * a[-1][-1]


def cayley_menger(squared):
    border = [[0] + [1] * len(squared)]
    return determinant(border + [[1] + list(row) for row in squared])


def tetrahedron(signature):
    a, b, c, d, e, f = signature
    return [[0, a, b, c], [a, 0, d, e], [b, d, 0, f], [c, e, f, 0]]


def nondegenerate(squared):
    # A triangle has negative determinant and a tetrahedron positive.
    for face in combinations(range(4), 3):
        if cayley_menger([[squared[i][j] for j in face] for i in face]) >= 0:
            return False
    return cayley_menger(squared) > 0


def squared_distance(x, y):
    return sum((a - b) ** 2 for a, b in zip(x, y))


def bcc_witnesses():
    # Every lattice vector of squared length at most 17 is in this box.
    points = [
        p for p in product(range(-4, 5), repeat=3)
        if p[0] % 2 == p[1] % 2 == p[2] % 2
        and 0 < squared_distance(p, ORIGIN) <= 17
    ]
    shells = Counter(squared_distance(p, ORIGIN) for p in points)
    assert shells == {3: 8, 4: 6, 8: 12, 11: 24, 12: 8, 16: 6}
    assert tuple(sorted(shells)) == DISTANCES
    star = [p for p in points if squared_distance(p, ORIGIN) in RADII]
    assert len(star) == 14
    assert all(squared_distance(p, q) in DISTANCES for p, q in combinations(star, 2))
    witnesses = {}
    for p, q, r in permutations(star, 3):
        base = (ORIGIN, p, q, r)
        key = tuple(squared_distance(u, v) for u, v in combinations(base, 2))
        if key[:3] != tuple(sorted(key[:3])):
            continue
        # Six times oriented volume, evaluated directly from coordinates.
        volume6 = sum(
            p[i] * (q[(i + 1) % 3] * r[(i + 2) % 3]
                    - q[(i + 2) % 3] * r[(i + 1) % 3])
            for i in range(3)
        )
        assert cayley_menger(tetrahedron(key)) == 8 * volume6**2
        if volume6 == 0:
            continue
        tuples = {tuple(squared_distance(x, u) for u in base)
                  for x in star if x not in base}
        assert len(tuples) == 11
        assert witnesses.setdefault(key, tuples) == tuples
    return witnesses


def main():
    # In dimension at most two each angle exceeds pi/4. This leaves at
    # most seven vectors on a circle. The smallest squared distance is 3.
    for a, b in product(RADII, repeat=2):
        assert 2 * (a + b - min(DISTANCES)) ** 2 < 4 * a * b

    witnesses = bcc_witnesses()
    histogram = Counter()
    maximal = {}
    tested = 0
    for radii in combinations_with_replacement(RADII, 3):
        for edges in product(DISTANCES, repeat=3):
            signature = radii + edges
            base = tetrahedron(signature)
            if not nondegenerate(base):
                continue
            candidates = set()
            for radius in RADII:
                for other in product(DISTANCES, repeat=3):
                    ds = (radius,) + other
                    five = [row + [d] for row, d in zip(base, ds)]
                    five.append(list(ds) + [0])
                    tested += 1
                    if cayley_menger(five) == 0:
                        candidates.add(ds)
            histogram[len(candidates)] += 1
            if len(candidates) >= 11:
                maximal[signature] = candidates

    assert max(histogram) == 11
    assert maximal == witnesses
    assert histogram == {0: 61, 1: 75, 2: 65, 3: 71, 4: 2, 5: 6, 6: 1, 9: 16, 11: 13}
    assert tested == 133920
    print("Nondegenerate tetrahedron signatures:", sum(histogram.values()))
    print("Five-point determinant tests:", tested)
    print("Additional points per signature:", dict(sorted(histogram.items())))
    print(f"All {len(maximal)} maximal signatures match all 11 remaining BCC distance tuples.")
    print("Rounded star verified. Maximum 14, unique up to orthogonal maps.")


if __name__ == "__main__":
    main()
