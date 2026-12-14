"""Exact checks of selected constants, symmetry identities, and finite examples.

The corner-word tests and finite boxes are regression tests, not substitutes
for the analytic estimates for arbitrary N. Run with standard Python >=3.10.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial

if not __debug__:
    raise RuntimeError("Enable Python assertions to run this audit.")


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def lattice_shells():
    small = [p for p in product(range(-4, 5), repeat=3)
             if p[0] % 2 == p[1] % 2 == p[2] % 2 and 0 < dot(p,p) <= 17]
    shells = Counter(dot(p, p) for p in small)
    assert shells == {3:8, 4:6, 8:12, 11:24, 12:8, 16:6}
    for a, b in product((3, 4), repeat=2):
        # Largest cosine occurs at the smallest squared pair distance, namely 3.
        assert F((a + b - 3)**2, 4*a*b) <= F(5, 8)**2 < F(1, 2)
    print("Lattice shells through 17 (squared radius -> count):", dict(sorted(shells.items())))


def constants():
    h, eps = F(1, 10**6), F(1, 10**140)
    lo, hi = F(1732, 1000), F(1733, 1000)
    assert lo**2 < 3 < hi**2
    assert 3 * F(9, 10)**2 < F(8, 5)**2 < 3-h
    assert 4 * (4+h) < F(65, 4)
    assert max(factorial(k)*k*10**(k-1)*3*h for k in range(1, 5)) == F(36, 125)
    # k^2 <= 4(k-1)^2 for k>=2, and sum_{n>=1} n^-4 <= 1 + 1/3.
    assert 27 + 104*F(10,9)**6*F(4,3) < 10**5
    assert 343*F(102,100) + 10**5*eps < 400
    for k in range(14):
        assert 14-F(102,100)*k >= F(74,100)*(14-k)
    assert (F(408, 8))**3 <= 10**6
    assert 90 + 50*hi*sum(range(9)) <= 4000
    assert F(1119,1000)**2 > F(5,4)
    assert F(1119,1000) + 4000*h < F(113,100)
    assert 3*4000*h + 150*h*F(3004,1000) < F(2,100)
    assert ((F(145,100)+F(8,10))/F(8,10))**3 < 32
    assert (1+32)*4 < 200
    assert 4000 + 150*F(145,100) < 5000
    # Crude simultaneous bound for the two norms of the two fields.
    assert 2 * (1+4) * 32 * 200 * 5000 < 10**15
    assert 7 + 2*11*1000 < 10**5 and 1000**3 < 40000**2 and 40000 + 2*11*1000 < 10**5
    assert F(4,1000)+102*10**5*10**15*F(1,10**30) < F(1,10)
    assert 2*(hi + F(1,5)) < 4
    # Failed-pair charging. If ell<=112R, then 220Rw/ell>=220/112>1.9.
    # After padding by 0.8, radius <= (220 + 0.8*112)Rw/ell and length <=5.6R.
    assert (220+F(4,5)*112)**2 * F(28,5)/(F(4,3)*F(4,5)**3) < 10**8
    assert (F(14,5)/F(4,5))**3 < 100
    assert 100*276**3 + 113*4*10**11 < 10**20
    # Geometric sum at inverse-sixth power is below 4 as 1/sqrt(2)<3/4.
    assert F(1,2) < F(3,4)**2 and 4*10**80 < 10**85
    assert (10 + 50*hi)**2 < 10**5
    assert 50**2 + F(50**2,2) < 4000 and 4000*hi + 500 < 10**4
    assert F(95,100)*lo > F(8,5)
    assert 10**6+2**7*10**5 < 10**11
    assert 10**85+10**11*26 < 10**90 and 10**96*eps < F(1,12)
    assert 4*(2/hi-10*h) > 4+h
    # Cube the surface-energy constant and use pi<4.
    assert (F(4,3)*F(4,5)**3)**2/(16**3*4) > F(1,100)**3
    assert F(99,100)*F(8,5)>F(3,2) and F(101,100)*F(8,5)<F(165,100)
    assert 3*55**2 < 100**2
    # On 0<r<=1, s=1.4-r lies in [0.4,1.4). For K=exp(-1/s)
    # the magnitude of the negative radial derivative is >= exp(-5/2)/1.4^2.
    # e < 11/4 follows by bounding the tail from 1/4! by (1/24)/(1-1/5).
    assert sum(F(1,factorial(i)) for i in range(4)) + F(5,96) < F(11,4)
    assert F(11,4)**5 * F(7,5)**4 < 25**2
    print("Selected rational inequalities and prefactors passed.")


def words():
    # Each coordinate is independently rounded, so test all one-dimensional
    # displacements of the correct parity, including tie cases.
    tested = 0
    for m in range(1, 129):
        for v in range(-m, m+1, 2):
            coord = [2*((i*(m+v)+m)//(2*m))-i for i in range(m+1)]
            assert coord[0] == 0 and coord[-1] == v
            assert all(abs(b-a)==1 for a,b in zip(coord, coord[1:]))
            assert all(abs(m*p-i*v) <= m for i,p in enumerate(coord))
            tested += 1
    print(f"Balanced words through m=128: {tested} one-coordinate tests passed.")


def frames():
    corners = tuple(product((-1,1), repeat=3))
    frames = tuple(product(permutations(range(3)), corners))
    assert len(frames)==48
    # Define g by g e_j = signs[j] e_perm[j]. For any physical bond of
    # direction t, relabel over g with g s = t. Test all vector and skew bases.
    def apply(g,s):
        perm, signs = g
        t = [0]*3
        for j in range(3):
            t[perm[j]]=signs[j]*s[j]
        return tuple(t)
    for t in corners:
        for s in corners:
            group=[g for g in frames if apply(g,s)==t]
            assert len(group)==6
            for k in range(3):
                vector_sum=tuple(sum(sign[j]*(perm[j]==k) for perm,sign in group)
                                 for j in range(3))
                assert vector_sum==tuple(2*t[k]*sj for sj in s)
            for a,b in ((0,1),(0,2),(1,2)):
                for i,j in ((0,1),(0,2),(1,2)):
                    skew_sum=sum(sign[i]*sign[j]*
                                 (((p[i],p[j])==(a,b))-((p[i],p[j])==(b,a)))
                                 for p,sign in group)
                    assert skew_sum==0
    print("Cubic averaging: 48 frames, all 64 corner pairs and all vector/skew basis elements passed.")


def finite_boxes():
    corners = tuple(product((-1,1), repeat=3))
    axes = tuple(tuple(2*s*(i==j) for i in range(3))
                 for j in range(3) for s in (-1,1))
    print("Unit well depths and zero tail, BCC trial boxes (not optimized):")
    print("k  particles  corner_bonds  axial_bonds  E+7N")
    for k in (1,2,3,4,8,12):
        X={tuple(2*i+t for i in p) for p in product(range(k),repeat=3) for t in (0,1)}
        def count(directions):
            twice=sum(tuple(a+b for a,b in zip(x,v)) in X for x in X for v in directions)
            assert twice%2==0
            return twice//2
        nb, na = count(corners), count(axes)
        assert nb==(2*k-1)**3 and na==6*k**2*(k-1)
        excess=7*len(X)-nb-na
        assert excess==18*k**2-6*k+1
        print(f"{k:2d} {len(X):9d} {nb:13d} {na:12d} {excess:6d}")


if __name__ == "__main__":
    lattice_shells()
    constants()
    words()
    frames()
    finite_boxes()

