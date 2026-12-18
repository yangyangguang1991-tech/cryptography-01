"""Exact local matrix and finite word checks. Python 3.10+, standard library."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod, sqrt
from random import Random

rng = Random(820055)
counts = dict(local=0, words=0, minors=0, thresholds=0, spikes=0, coefficients=0)
L = (Q(1, 2), Q(1, 2), 0, 0)
H = (0, 0, Q(1, 2), Q(1, 2))
D = (Q(1, 2), -Q(1, 2), 0, 0)
V = [(0, 0, 1, 0), (0, 0, 0, 1)]


def kron(a, b):
    return tuple(x*y for x in a for y in b)


def add(a, b, c=1):
    return tuple(x+c*y for x, y in zip(a, b))


def scale(a, c):
    return tuple(c*x for x in a)


def unit(i):
    return tuple(int(j == i) for j in range(4))


def raw(x):
    c = Q(1, x+1)
    yield c/2, [(0, 0, Q(1, 4)), (1, 1, Q(1, 4)), (2, 2, Q(1, 2))]
    yield c/2, [(0, 1, Q(1, 4)), (1, 0, Q(1, 4)), (3, 3, Q(1, 2))]
    for i, j in product(range(2), range(2, 4)):
        yield (1-c)/8, [(i, j, Q(1))]
        yield (1-c)/8, [(j, i, Q(1))]


def record(x):
    c = Q(1, x+1)
    for e in V:
        m = scale(add(L, e), Q(1, 2))
        yield c, m, m
    yield Q(1, 2)-c, L, H
    yield Q(1, 2)-c, H, L


def mat():
    return [[Q(0) for _ in range(16)] for _ in range(16)]


def outer(A, w, a, b=None):
    if b is None:
        b = a
    for i in range(16):
        for j in range(16):
            A[i][j] += w*(a[i]*b[j]+b[i]*a[j])/2


def pt(A):
    return [[A[(i//4)*4+j%4][(j//4)*4+i%4] for j in range(16)]
            for i in range(16)]


def check_local(x):
    c = Q(1, x+1)
    nu, q = 1-c, Q(1, 2)-c
    M0, N, explicit, Pstar, Qstar = [mat() for _ in range(5)]
    for w, cells in raw(x):
        t = [Q(0)]*16
        for i, j, m in cells:
            t[4*i+j] = m
        outer(M0, w, t)
    for w, a, b in record(x):
        outer(N, w, kron(a, b))
    M = pt(M0)
    assert pt(M) == M0 and pt(N) == N
    p, d = kron(L, L), kron(D, D)
    outer(explicit, c/4, p)
    outer(explicit, c/4, d)
    outer(Pstar, c/4, d)
    for h, e in zip((1, -1), V):
        v, r, s = kron(e, e), kron(L, e), kron(e, L)
        u, w = kron(D, e), kron(e, D)
        outer(explicit, c/8, v)
        outer(explicit, nu/4, r)
        outer(explicit, nu/4, s)
        outer(explicit, c/4, r, s)
        for A in (explicit, Pstar):
            outer(A, nu/4, u)
            outer(A, nu/4, w)
            outer(A, c*h/4, u, w)
        outer(Pstar, c/16, add(add(r, s), add(p, v), -1))
        outer(Qstar, c/8, add(r, s, -1))
    delta = add(V[0], V[1], -1)
    outer(Pstar, q/4, kron(L, delta))
    outer(Pstar, q/4, kron(delta, L))
    assert M == explicit
    G = pt(Qstar)
    for i, j in product(range(16), repeat=2):
        assert M[i][j] == N[i][j]+Pstar[i][j]+G[i][j]
    counts['local'] += 1


def law(n, x, f, g):
    fine, coarse = [], []
    for row in product(list(raw(x)), repeat=n):
        weight = prod(p for p, _ in row)
        a, b, d = Q(0), Q(0), Q(0)
        for cells in product(*(choices for _, choices in row)):
            u = f[tuple(i for i, _, _ in cells)]
            v = g[tuple(j for _, j, _ in cells)]
            p = prod(w for _, _, w in cells)
            a, b, d = a+p*u, b+p*v, d+p*u*v
        fine.append((weight, a, b, d))
    for row in product(list(record(x)), repeat=n):
        p = prod(w for w, _, _ in row)
        a = sum(f[y]*prod(row[i][1][z] for i, z in enumerate(y)) for y in f)
        b = sum(g[y]*prod(row[i][2][z] for i, z in enumerate(y)) for y in g)
        coarse.append((p, a, b, a*b))
    return fine, coarse


def moment(rows, i, j=0):
    return sum(r[0]*r[i]*(r[j] if j else 1) for r in rows)


def minors(fine, coarse):
    I = range(1, 4)
    assert all(moment(fine, i) == moment(coarse, i) for i in I)
    A = [[moment(fine, i, j)-moment(coarse, i, j) for j in I] for i in I]
    check_psd(A)


def check_psd(A):
    assert all(A[i][j] == A[j][i] for i, j in product(range(3), repeat=2))
    for i in range(3):
        assert A[i][i] >= 0
    for i, j in combinations(range(3), 2):
        assert A[i][i]*A[j][j] >= A[i][j]**2
    det = sum(A[0][i]*(A[1][(i+1)%3]*A[2][(i+2)%3]
                       - A[1][(i+2)%3]*A[2][(i+1)%3]) for i in range(3))
    assert det >= 0
    counts['minors'] += 7


def sub(m):
    return [i for i in range(m+1) if i & m == i]


def sos(n, x, f, g):
    c = Q(1, x+1)
    full = (1 << n)-1
    total = Q(0)
    for S in sub(full):
        p = full ^ S
        for T in sub(S):
            k = S ^ T
            mass = ((c/4)**S.bit_count()*((1-c)/8)**p.bit_count()
                    / 2**T.bit_count())
            for d, h in product(sub(k), sub(T)):
                values = {}
                for o, b, l in product(sub(p), repeat=3):
                    u, v = 0, 0
                    for w in sub(k):
                        left, right = [], []
                        for i in range(n):
                            j = 1 << i
                            if j & T:
                                a = z = 2+bool(h & j)
                            elif j & k:
                                a = z = int(bool(w & j))
                            else:
                                a, z = int(bool(l & j)), 2+bool(b & j)
                                if o & j:
                                    a, z = z, a
                            left.append(a)
                            right.append(z)
                        sign = (-1)**((w & d).bit_count())
                        u += sign*f[tuple(left)]
                        v += sign*g[tuple(right)]
                    values[o, b, l] = Q(u*v, 4**k.bit_count())
                for (o, b, l), val in values.items():
                    for t in sub(p):
                        total += mass*val*values[o ^ t, b, l ^ (b & t)]*Q(1, 2*x)**t.bit_count()
    return total


def thresholds(fine, coarse):
    r = moment(fine, 3)
    if r <= 0:
        return
    h = sorted({abs(v[3]) for v in fine} | {Q(0)})
    t0 = max(t for t in h if sum(p*abs(z) for p, _, _, z in fine
                                  if abs(z) >= t) >= r/2)
    assert t0 >= r/2
    K = moment(fine, 3, 3)/(r*t0)
    cap = min(.5, 1/sqrt(K))
    for a, b in [(0, 0), (1, 1), (2, -1)]:
        w = r-a*moment(fine, 1)-b*moment(fine, 2)
        def residual(data):
            return sum(p*(z-a*u-b*v-w)**2 for p, u, v, z in data)
        assert residual(coarse) <= residual(fine)
        cap = max(cap, .5/sqrt(1+2*residual(fine)/(r*t0)))
    for t in h:
        tail = sum(p*abs(z) for p, _, _, z in fine if abs(z) > t)
        gain = sum(float(p)*min(float(z), sqrt(z*t))
                   for p, _, _, z in coarse if z > 0)
        assert float(tail)+gain+1e-10 >= float(r)*cap
        counts['thresholds'] += 1


def noised(f, rho):
    out = f.copy()
    for i, a in enumerate(rho):
        temp = out.copy()
        for w in out:
            if w[i] < 2:
                twin = w[:i]+(1-w[i],)+w[i+1:]
                temp[w] = ((1+a)*out[w]+(1-a)*out[twin])/2
        out = temp
    return out


def check_noise(n, x, f, g):
    # Recover all coefficients, even and odd, by tensor Lagrange interpolation.
    grid = [Q(i, 2) for i in range(-2, 3)]
    poly = {}
    base, coarse = law(n, x, f, g)
    mean = [moment(base, i) for i in range(1, 4)]
    for rho in product(grid, repeat=n):
        raw_rho, coarse_rho = law(n, x, noised(f, rho), noised(g, rho))
        assert coarse_rho == coarse
        assert [moment(raw_rho, i) for i in range(1, 4)] == mean
        poly[rho] = tuple(moment(raw_rho, i+1, j+1)-mean[i]*mean[j]
                          for i in range(3) for j in range(3))
        if not any(rho):
            minors(raw_rho, coarse)
    basis = {}
    for a in grid:
        p = [Q(1)]
        for b in grid:
            if a != b:
                p = [(v-b*u)/(a-b) for v, u in zip([0]+p, p+[0])]
        basis[a] = p
    for i in range(n):
        new = {}
        for idx in product(range(5), repeat=i+1):
            for rest in product(grid, repeat=n-i-1):
                terms = [(basis[a][idx[i]], poly[idx[:i]+(a,)+rest]) for a in grid]
                new[idx+rest] = tuple(sum(t*row[k] for t, row in terms)
                                      for k in range(9))
        poly = new
    for powers, row in poly.items():
        if any(k % 2 for k in powers):
            assert not any(row)
        else:
            if 4 in powers:
                assert not any(row[:8])
            check_psd([row[i:i+3] for i in (0, 3, 6)])
        counts['coefficients'] += 1
    # Boundary of the unequal-noise region with a=0.
    # x=13/10 gives b=12/13. Also test interior opposite-sign parameters.
    for a, b in [(Q(0), Q(12, 13)), (Q(1, 5), Q(-1, 5))]:
        x0 = Q(13, 10)
        original, _ = law(n, x0, f, g)
        smoothed, _ = law(n, x0, noised(f, (a,)*n), noised(g, (b,)*n))
        minors(original, smoothed)


def check_failure():
    # x=3, a=1, b=0, h=+1. A negative direction is (1,-1/6).
    e = Q(1, 12)
    f = dict(zip(product(range(4), repeat=1), (e, -e, Q(-1, 6), 0)))
    g = dict(zip(product(range(4), repeat=1), (e, -e, 1, 0)))
    original, _ = law(1, 3, f, g)
    smoothed, _ = law(1, 3, f, noised(g, (Q(0),)))
    assert moment(original, 3) == moment(smoothed, 3)
    assert moment(original, 3, 3) < moment(smoothed, 3, 3)


def check_spikes():
    for n in (1, 2, 3):
        f = {u: int(u == (2,)*n) for u in product(range(4), repeat=n)}
        fine, coarse = law(n, 3, f, f)
        assert moment(fine, 1) == Q(1, 4)**n
        assert moment(fine, 3) == Q(1, 16)**n
        assert moment(fine, 1, 1) == Q(7, 32)**n
        for i in (1, 2, 3):
            assert moment(fine, i, 3) == Q(1, 32)**n
        assert moment(fine, 1, 2) == Q(1, 32)**n
        for a, b in ((3, 1), (Q(5, 2), Q(5, 2))):
            def shifted(rows):
                return [(p, 1+a**n*u, 1+b**n*v,
                         1+a**n*u+b**n*v+(a*b)**n*z) for p, u, v, z in rows]
            thresholds(shifted(fine), shifted(coarse))
            counts['spikes'] += 1


def main():
    for x in [1, 2, 3, 7]:
        check_local(x)
    for x in (2, 3, 7):
        for n in (1, 2, 3):
            for mode in (0, 1, 2):
                def random_word():
                    return {w: rng.randrange(-3, 4) for w in product(range(4), repeat=n)}
                f, g = random_word(), random_word()
                if mode == 1:
                    g = f.copy()
                if mode == 2:
                    f = {w: int(w[0] == 0)-int(w[0] == 1) for w in f}
                    g = {w: int(w[0] < 2) for w in g}
                fine, coarse = law(n, x, f, g)
                minors(fine, coarse)
                assert moment(fine, 3, 3) == sos(n, x, f, g)
                if mode == 2:
                    assert all(a*b == z == 0 for _, a, b, z in fine+coarse)
                if x == 3 and mode == 0 and n <= 2:
                    check_noise(n, x, f, g)
                thresholds(fine, coarse)
                counts['words'] += 1
    check_spikes()
    check_failure()
    print(counts)


if __name__ == '__main__':
    main()
