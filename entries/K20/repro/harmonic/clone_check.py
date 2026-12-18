"""Finite exact checks of the replica and weighted estimates."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random
from collections import defaultdict

def source(x):
    c = 1/(1+x)
    for h in (0, 1):
        yield c/2, [(0, h, Q(1, 4)), (1, 1-h, Q(1, 4)), (2+h, 2+h, Q(1, 2))], [(h, Q(1))]
    for i, j in product(range(2), range(2, 4)):
        yield (1-c)/8, [(i, j, Q(1))], [(j-2, 1/x), (2, 1-1/x)]
        yield (1-c)/8, [(j, i, Q(1))], [(j-2, 1/x), (3, 1-1/x)]



def replica(cells, key):
    """Act only on the label, using its list of possible cells."""
    if key >= 2:
        return (0, 1) if key == 2 else (2, 3)
    if len(cells) > 1:
        return (key+2,)
    i, j, _ = cells[0]
    return (0, 1) if i < 2 else (j ^ key,)


def one_site(x):
    joint, mass, marginal, pairs = (defaultdict(Q) for _ in range(4))
    for p, cells, masks in source(x):
        for r, w in masks:
            copies = replica(cells, r)
            for k in copies:
                for i, j, v in cells:
                    t = p*w*v/len(copies)
                    joint[r, i, k, j] += t
                    mass[r] += t
                    marginal[r, i] += t
                    pairs[r, i, k] += t
    assert sum(mass.values()) == 1
    for r, i, k in product(range(4), repeat=3):
        assert pairs[r, i, k]*mass[r] == marginal[r, i]*marginal[r, k]
        for j in range(4):
            assert joint[r, i, k, j] == joint[r, k, i, j]


def spectral(x, F, n):
    c, lam = 1/(x+1), (x-1)/(x+1)
    values = [(1, 1, 1, 1), (1, 1, -1, -1), (0, 0, 1, -1)]
    weights = [1, lam, 2*c]
    a2 = Q(0)
    for t in product(range(3), repeat=n):
        coeff = sum((u-1)*prod(values[h][i] for h, i in zip(t, w))
                    for w, u in F.items())/4**n
        a2 += prod(weights[h] for h in t)*coeff**2
    return a2


def words_check(x, n, F, G):
    delta = min(1/x, (x-1)/(2*x))
    eps = max(abs(t-1) for t in F.values())
    assert sum(F.values()) == 4**n and eps <= Q(1, 200)
    sig2 = sum((v-1)**2 for v in F.values())/4**n
    H = risk = r = W = J = U2 = f2g = weighted = Q(0)
    coarse = defaultdict(lambda: [Q(0)]*6)
    fine = []
    for row in product(tuple(source(x)), repeat=n):
        p = prod(w for w, _, _ in row)
        a = b = d = Q(0)
        for atoms in product(*(cells for _, cells, _ in row)):
            w = prod(t[2] for t in atoms)
            u = F[tuple(t[0] for t in atoms)]
            v = G[tuple(t[1] for t in atoms)]
            a += w*u
            b += w*v
            d += w*u*v
            f2g += p*w*(u-1)**2*v
        s = (a+b)/2
        H += p*s*s/d
        risk += p*(s-d)**2/d
        r += p*(d-a-b+1)
        W += p*(b-1)**2/(1+b)
        weighted += p*(d-b)**2/(1+b)
        J += p*(1+b)
        masks = {}
        for flags in product(*(m for _, _, m in row)):
            key = tuple(t[0] for t in flags)
            copies = [replica(cell[1], k) for cell, k in zip(row, key)]
            fp = sum(F[w]-1 for w in product(*copies))/prod(map(len, copies))
            wt = prod(t[1] for t in flags)
            masks[key] = wt
            fp2 = sum((F[w]-1)**2 for w in product(*copies))/prod(map(len, copies))
            U2 += p*wt*fp2*(1+b)
            for j, v in enumerate((1, a-1, b-1, d, fp, fp*(b-1))):
                coarse[key][j] += wt*p*v
        fine.append((p, s, d, masks))
    assert H-1 == risk-r
    assert weighted <= f2g == U2-sig2
    assert U2 <= 2*sig2 or (U2-2*sig2)**2 <= eps**2*U2*W
    left, right = 4*(1+eps)*risk, 4*eps**2*J
    assert W <= left+right or (W-left-right)**2 <= 4*left*right
    meanD = a2 = T2 = linear = Q(0)
    A, t = {}, {}
    for k, (p, f, g, d, fp, prodp) in coarse.items():
        assert f == fp
        a, b = f/p, g/p
        D = d/p-(1+a)*(1+b)
        assert D == prodp/p-a*b
        meanD += p*D
        a2 += p*a*a
        T2 += p*a*a*(2+b)
        A[k] = a
        t[k] = 1/(1+a)
        linear += p*D*t[k]**2
    assert meanD == 0 and a2 == spectral(x, F, n) <= sig2
    assert r*r <= T2*W
    assert T2 <= 2*a2 or (T2-2*a2)**2 <= eps*eps*T2*W
    assert linear**2 <= (Q(41, 10)*eps)**2*T2*W
    residual = var = Q(0)
    for p, s, d, masks in fine:
        avg = sum(prob*A[k] for k, prob in masks.items())
        var += p*sum(prob*(A[k]-avg)**2 for k, prob in masks.items())
        residual += p*sum(prob*(s-d*t[k])**2 for k, prob in masks.items())/d
    assert residual >= Q(95, 100)*var >= Q(95, 100)*delta*a2
    assert H-1 == residual-linear
    if a2 == 0 or delta**2*a2 >= (100*eps)**2*sig2:
        assert H >= 1 and (not a2 or eps <= Q(1, 300))
        return 1
    return 0


if __name__ == '__main__':
    e = Q(1, 300)
    upper = Q(1415, 1000)
    assert upper**2 >= 2
    assert 1+(4+2*e)*upper <= 14*(Q(1, 2)-(4+2*e)*e)
    assert upper+14*e <= Q(147, 100)
    assert 2*(2+e)/(1-e)**2 <= Q(41, 10)
    assert Q(41, 10)*Q(147, 100)*14 < 85
    assert (1-e)**3/(1+e)**5 >= Q(95, 100)
    rng = Random(810427)
    tests = covered = zero = 0
    for x in [Q(11, 10), Q(2), Q(4)]:
        one_site(x)
        for n in (1, 2):
            words = list(product(range(4), repeat=n))
            seed = {w: Q(rng.randrange(-8, 9), 16) for w in words}
            avg = sum(seed.values())/len(seed)
            for shift in (8, 20, 0):
                if shift:
                    F = {w: 1+(u-avg)/2**shift for w, u in seed.items()}
                else:
                    F = {w: 1+Q((1, -1, 0, 0)[w[0]], 256) for w in words}
                    assert spectral(x, F, n) == 0
                    zero += 1
                for G in ({w: Q(rng.randint(1, 500), 200) for w in words},
                          {w: Q(10**12 if w == words[-1] else 1, 10**5) for w in words},
                          {w: 1+(u-avg)/2**14 for w, u in seed.items()}):
                    covered += words_check(x, n, F, G)
                    tests += 1
    print("Replica laws verified at 3 parameters.")
    print(dict(words=tests, covered=covered, zero=3*zero))
