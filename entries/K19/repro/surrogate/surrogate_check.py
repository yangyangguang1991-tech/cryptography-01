"""Exact local checks for no-surrogate.tex and the surrogate example in SEARCH.md."""
from fractions import Fraction as F
from itertools import product
from math import prod

letters = range(4)
cells = list(product(letters, repeat=2))
lights = (0, 1)
heavies = (2, 3)
sets = [set(), {2}, {3}, {2, 3}]
supports = [(X, Y) for X, Y in product(sets, repeat=2)
            if all(a == b for a in X for b in Y)]
assert len(supports) == 9


def raw_entries(tau):
    for a, b in cells:
        if max(a, b) < 2:
            yield a, b, a ^ b, F(1)
        elif min(a, b) < 2:
            yield a, b, (a, b), tau
        elif a == b:
            yield a, b, a - 2, F(1)


def contractions(u, v, tau):
    out = {}
    for a, b, z, w in raw_entries(tau):
        out[z] = out.get(z, F()) + w * u[a] * v[b]
    return out


def draws(t):
    for i, j, flip in product(lights, repeat=3):
        h = 2 + (i ^ j)
        u, v = [F()] * 4, [F()] * 4
        u[i], v[j] = ((-1, 1) if flip else (1, -1))
        u[h], v[h] = ((1/t, t) if flip else (t, 1/t))
        yield h, flip, u, v


def lower(a, b, t):
    if max(a, b) < 2:
        return F()
    if min(a, b) < 2:
        return (1/t - t)/8
    return F(int(a == b), 2)


def local(t):
    tau = (1 - t*t)/(4*t)
    num = sum(w * lower(a, b, t) for a, b, z, w in raw_entries(tau))
    den = tau * (1/t + t)
    assert num == 1 + tau*(1/t - t)
    assert (num/den)**2 == 1 + 1/(4*tau*tau)
    for u, v in [((1, -1, 0, 0), (1, 1, 0, 0)),
                 ((1, 1, 0, 0), (1, -1, 0, 0))]:
        assert not any(contractions(u, v, tau).values())
    for _, _, u, v in draws(t):
        raw = contractions(u, v, tau)
        assert not raw[0] and not raw[1]
        assert sum(map(abs, raw.values())) == den
    for X, Y in supports:
        B = {ab: F() for ab in cells}
        for h, flip, u, v in draws(t):
            s = 1 if h in (X if flip else Y) else -1
            for a, b in cells:
                B[a, b] += F(s*u[a]*v[b], 8)
        av = sum(B[a, b] for a, b in product(lights, repeat=2))/4
        assert 4*av == 1 - F(len(X) + len(Y), 2)
        for a, b in product(lights, repeat=2):
            B[a, b] = av
        for a, b in product(X.union(lights), Y.union(lights)):
            assert B[a, b] >= lower(a, b, t)


def nonproduct(t):
    # A rank-one summand on pairs of length-two words. Both within-word
    # weights couple their coordinates, with uniform light slices.
    words = list(product((0, 1, 2), (0, 1, 3)))
    def wt(w, c):
        return 1 + c*int(w == (2, 3))
    def dot(pair, c):
        return sum(wt(w, c)*prod(u[a] for a, u in zip(w, pair))
                   for w in words)
    lhs = F()
    for (_, _, u, v), (_, _, r, s) in product(draws(t), repeat=2):
        lhs += abs(dot((u, r), 7)*dot((v, s), 5))/64
    rhs = sum(wt(x, 7)*wt(y, 5)*prod(lower(a, b, t) for a, b in zip(x, y))
              for x, y in product(words, repeat=2))
    assert lhs >= rhs


def h79():
    # Original table at x=2. Number pairs encode a + b sqrt(2).
    U = [(0, 0), (-2, 0), (0, 0), (0, F(-1, 2))]
    V = [(1, 0), (0, 0), (0, 0), (0, -1)]
    def term(i, j):
        a, b = U[i]
        c, d = V[j]
        return (a*c+2*b*d, a*d+b*c)
    def outer(u, v, w):
        return {(i, j): w*u[i]*v[j] for i, j in cells}
    def moment(T):
        return tuple(sum(T.get(ij, 0)*term(*ij)[k] for ij in cells)
                     for k in (0, 1))
    def absolute_sum(terms):
        assert all(a*b >= 0 for a, b in terms)
        return tuple(sum(abs(z[k]) for z in terms) for k in (0, 1))
    light = [1, 1, 0, 0]
    heavy = [0, 0, 1, 1]
    atoms = [outer(v, v, F(1, 2)) for v in ([1, 1, 2, 0], [1, 1, 0, 2])]
    atoms += [outer(light, heavy, 1), outer(heavy, light, 1)]
    raw = {}
    for i, j, z, w in raw_entries(2):
        raw.setdefault(z, {})[i, j] = 2 if i == j >= 2 else w
    for ij in cells:
        assert sum(T[ij] for T in atoms) == sum(T.get(ij, 0) for T in raw.values())
    assert moment(raw[0]) == moment(raw[1]) == (0, 0)
    assert absolute_sum(list(map(moment, raw.values()))) == (0, 5)
    vals = list(map(moment, atoms))
    assert vals == [(-1, 0), (1, F(3, 2)), (0, 2), (0, F(-1, 2))]
    assert absolute_sum(vals) == (2, 4)


points = sorted({F(a, b) for b in range(2, 15) for a in range(1, b)})
for t in points:
    local(t)
for t in [F(1, 2), F(1, 5), F(4, 5)]:
    nonproduct(t)
h79()
print(f"{len(points)} optimizers, {9*len(points)} support checks, "
      "3 coupled two-site summands, surrogate at x=2 verified")
