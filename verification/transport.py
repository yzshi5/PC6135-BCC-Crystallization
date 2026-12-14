"""Integer regression tests for Section 5, including arbitrary completions.

We use a synthetic finite graph of BCC corner steps. Retained edges have
first-order vector and skew fields induced by an integer displacement and
an infinitesimal frame rotation. All omitted edges have zero fields.
This checks algebra, not geometric regularity or the full tail lemma.
"""
from itertools import permutations, product


if not __debug__:
    raise RuntimeError("Assertions are required. Run without -O or -OO.")


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]


def sub(a, b):
    return a[0]-b[0], a[1]-b[1], a[2]-b[2]


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def push(g, v):
    perm, signs, _ = g
    z = [0, 0, 0]
    for j in range(3):
        z[perm[j]] = signs[j]*v[j]
    return tuple(z)


def pull(g, v, axial=False):
    perm, signs, det = g
    sign = det if axial else 1
    return tuple(sign*signs[i]*v[perm[i]] for i in range(3))


def displacement(p):
    x, y, z = p
    return (3*x + x*y, 5*y + y*z, 7*z + x*z)


def spin(p):
    x, y, z = p
    return (2*x+z*y, 3*y-x, 4*z+x*y)


def graph():
    corners = tuple(product((-1, 1), repeat=3))
    frames = []
    for perm in permutations(range(3)):
        eps = (-1)**sum(i>j for i,j in ((perm[0],perm[1]),(perm[0],perm[2]),(perm[1],perm[2])))
        for signs in corners:
            frames.append((perm, signs, eps*signs[0]*signs[1]*signs[2]))
    sites = tuple(p for p in product(range(4), repeat=3) if p[0]%2==p[1]%2==p[2]%2)
    active = set(sites) - {(3,1,1), (0,2,2)}
    states = tuple(product(sites, frames))
    index = {state:i for i,state in enumerate(states)}
    zero = (0,0,0)
    edges = {}
    for s in corners:
        data = []
        for x, g in states:
            h = push(g, s)
            y = tuple(a+b for a,b in zip(x,h))
            if x in active and y in active:
                # d/dt at 0 for F_x(t)=exp(t [spin(x)]_cross) g and x(t)=x+t*u(x).
                delta = pull(g, sub(sub(displacement(y), displacement(x)), cross(spin(x), h)))
                omega = pull(g, sub(spin(y), spin(x)), axial=True)
                data.append((index[y,g], delta, omega))
            else:
                data.append((None, zero, zero))
        edges[s] = data
    for s, table in edges.items():
        reverse = edges[tuple(-x for x in s)]
        for i,(j,_,_) in enumerate(table):
            if j is not None:
                assert reverse[j][0]==i
    return states, edges


def complete(edges, variant):
    maps = {}
    for k, (s, data) in enumerate(edges.items()):
        ids = set(range(len(data)))
        used = [j for j,_,_ in data if j is not None]
        assert len(set(used))==len(used)
        spare = sorted(ids-set(used),reverse=bool(variant))
        shift = (k*13 + variant*31 + 1) % len(spare)
        targets = iter(spare[shift:]+spare[:shift])
        maps[s] = [j if j is not None else next(targets) for j,_,_ in data]
        assert sorted(maps[s])==list(range(len(data)))
    return maps


def steps(v):
    m = max(map(abs, v))
    p = (0,0,0)
    for i in range(1, m+1):
        q = tuple(2*((i*(m+z)+m)//(2*m))-i for z in v)
        yield sub(q,p), sub(v,q)
        p = q
    assert p==v


def main():
    states, edges = graph()
    weights = [i*i%103 + 1 for i in range(len(states))]
    # Use the (1,1,1) aggregate to obtain the common scalar.
    alpha = sum(d[0] for _,d,_ in edges[1,1,1])
    assert alpha!=0
    vectors = [v for v in product(range(-4,5), repeat=3)
               if v[0]%2==v[1]%2==v[2]%2 and any(v)]
    assert len(vectors)==188 and len(states)==768
    count = genuine = 0
    # For every start, propagate the word. No reindexing of the sums is used here.
    for variant in (0,1):
        trans = complete(edges, variant)
        for v in vectors:
            word = list(steps(v))
            contributions = []
            for s, remaining in word:
                # Work with |v|*L to keep every operation integral.
                contributions.append((trans[s], [dot(v,d)+dot(v,cross(w,remaining))
                                               for _,d,w in edges[s]], edges[s]))
            total = visits = 0
            for start,(x,g) in enumerate(states):
                pos, linear, real = start, 0, True
                for table, field, data in contributions:
                    linear += field[pos]
                    visits += weights[pos]
                    real = real and data[pos][0] is not None
                    pos = table[pos]
                total += linear
                count += 1
                if real:
                    y, endframe = states[pos]
                    assert g==endframe and sub(y,x)==push(g,v)
                    # The derivative of half the squared endpoint distance.
                    assert linear==dot(sub(y,x), sub(displacement(y),displacement(x)))
                    genuine += 1
            assert total==alpha*dot(v,v)
            assert visits==len(word)*sum(weights)
    assert 0 < genuine < count
    print("Synthetic partial graph: 768 states, 188 vectors, 2 completions.")
    print("State-word tests:",count)
    print("All-real paths checked against endpoint derivatives:",genuine)
    print("Cubic sum, skew cancellation and visit identities passed with alpha =",alpha)


if __name__ == "__main__":
    main()
