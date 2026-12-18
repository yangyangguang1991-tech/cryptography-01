"""Finite checks for one-sided harmonic estimates, using only exact fractions."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random

rng = Random(810413)
totals = dict(words=0, tails=0, sufficient=0, product=0, dual=0)


def source(x):
    c = 1/(1+x)
    for h in (0, 1):
        yield c/2, [(0, h, Q(1, 4)), (1, 1-h, Q(1, 4)), (2+h, 2+h, Q(1, 2))], [(h, Q(1))]
    for i, j in product(range(2), range(2, 4)):
        yield (1-c)/8, [(i, j, Q(1))], [(j-2, 1/x), (2, 1-1/x)]
        yield (1-c)/8, [(j, i, Q(1))], [(j-2, 1/x), (3, 1-1/x)]


def posteriors(x, n, F, G):
    for row in product(tuple(source(x)), repeat=n):
        mass = prod(p for p, _, _ in row)
        a = b = d = Q(0)
        for cells in product(*(atom for _, atom, _ in row)):
            w = prod(r for _, _, r in cells)
            u = F[tuple(i for i, _, _ in cells)]
            v = G[tuple(j for _, j, _ in cells)]
            a += w*u
            b += w*v
            d += w*u*v
        masks = {}
        for flags in product(*(rs for _, _, rs in row)):
            key = tuple(i for i, _ in flags)
            masks[key] = prod(p for _, p in flags)
        yield mass, a, b, d, masks


def energy(x, n, G):
    c, nu = 1/(1+x), x/(1+x)
    q, omega = (nu-c)/2, nu/2-c*c/(8*nu)
    L, H = (0, 1), (2, 3)
    records = [(c, (0, 1, 2, 2)), (c, (0, 1, 3, 3)), (q, H), (q, L), (omega, L)]
    result = Q(0)
    for v in product(range(5), repeat=n):
        if 4 not in v:
            continue
        lists = [records[j][1] for j in v]
        value = Q(0)
        for y in product(*lists):
            sign = (-1)**sum(y[i] for i in range(n) if v[i] == 4)
            value += sign*(G[y]-1)
        value /= prod(map(len, lists))
        result += prod(records[j][0] for j in v)*value*value
    return result


def check_one(x, n, F, G):
    delta = min(1/x, (x-1)/(2*x))
    eps = max(abs(v-1) for v in F.values())
    assert sum(F.values()) == len(F) and eps <= Q(1, 4)
    e = energy(x, n, G)
    fine = list(posteriors(x, n, F, G))
    coarse = {}
    H = residue = norm = r = Q(0)
    for p, alpha, beta, gamma, masks in fine:
        s = (alpha+beta)/2
        H += p*s*s/gamma
        norm += p*(gamma-s)**2
        residue += p*(gamma-s)**2/gamma
        r += p*(gamma-alpha-beta+1)
        for key, prob in masks.items():
            row = coarse.setdefault(key, [Q(0)]*4)
            for i, z in enumerate((1, alpha-1, beta-1, gamma-alpha-beta+1)):
                row[i] += p*prob*z
    assert H-1 == residue-r
    A = {}
    a2 = d2 = lower = mean = linear = Q(0)
    for key, (p, u, v, w) in coarse.items():
        a, b, D = u/p, v/p, w/p-u*v/p**2
        A[key] = a
        mean += p*a*b
        a2 += p*a*a
        d2 += p*D*D
        lower += p*((a+b)/2+a*b)**2
        linear += p*(a*a*b-a**3*(1+b)+(2*a-a*a)*D)
    assert mean == r
    assert norm >= lower+(Q(1, 2)-eps)**2*e and d2 <= eps**2*e
    gap = var = Q(0)
    for p, alpha, beta, gamma, masks in fine:
        s = (alpha+beta)/2
        avg = sum(v*A[k] for k, v in masks.items())
        var += p*sum(v*(A[k]-avg)**2 for k, v in masks.items())
        gap += p*sum(v*(s-gamma*(1-A[k]))**2 for k, v in masks.items())/gamma
    assert gap >= var/3 >= delta*a2/3
    if eps <= Q(1, 50):
        assert gap >= Q(92, 100)*var
    assert H-1 == gap+linear
    for M in (Q(1), Q(2), Q(4), Q(8)):
        T2 = sum(p*b*b for p, _, b, _, _ in fine if b > M)
        assert norm <= Q(5, 4)*M*residue+T2
        if eps <= Q(1, 50):
            assert norm <= Q(102, 100)*M*residue+T2
        slack = delta-17*M*eps
        if not a2 or (slack >= 0 and slack*slack*a2 >= (10*eps)**2*T2):
            assert H >= 1
            totals['sufficient'] += 1
        totals['tails'] += 1
    totals['words'] += 1


def dual_check():
    x = Q(640, 207)
    f = (Q(24, 13), Q(2, 13), Q(1), Q(1))
    g = (Q(12, 11), Q(12, 11), Q(6, 11), Q(6, 11))
    residual = [Q(0)]*4
    h = []
    capacity = value = Q(0)
    for p, cells, flags in source(x):
        a = sum(w*f[i] for i, j, w in cells)
        b = sum(w*g[j] for i, j, w in cells)
        d = sum(w*f[i]*g[j] for i, j, w in cells)
        t = (a+b)/(2*d)
        h.append(t)
        if len(cells) > 1:
            assert t == Q(10, 9)
        for i, j, w in cells:
            residual[j] += p*w*(t-f[i]*t*t)
        capacity += p*a*t
        value += p*(a+b)**2/(4*d)
    assert not any(residual) and capacity == value and value > 1
    totals['dual'] += 1
    return capacity


def product_checks():
    for x in (Q(1), Q(2), Q(3)):
        n = 2
        words = list(product(range(4), repeat=n))
        for _ in range(5):
            factors = [[Q(rng.randint(1, 40), 16) for i in range(4)] for j in range(n)]
            F = {w: prod(row[i] for i, row in zip(w, factors)) for w in words}
            G = {w: Q(rng.randint(1, 60), 21) for w in words}
            score = sum(p*(a+b)**2/(4*d) for p, a, b, d, _ in posteriors(x, n, F, G))
            assert score >= 1
            totals['product'] += 1


if __name__ == '__main__':
    print("Exact one-site capacity", dual_check())
    product_checks()
    for x in (Q(101, 100), Q(2), Q(7)):
        delta = min(1/x, (x-1)/(2*x))
        for n in (1, 2, 3):
            words = list(product(range(4), repeat=n))
            seed = {w: Q(rng.randint(-6, 6), 12) for w in words}
            mean = sum(seed.values())/len(words)
            G = {w: Q(rng.randint(1, 60), 8) for w in words}
            for eps in (Q(1, 4), delta/4096):
                F = {w: 1+eps*(v-mean) for w, v in seed.items()}
                check_one(x, n, F, G)
    print(totals)
