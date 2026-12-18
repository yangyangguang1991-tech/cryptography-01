"""Exact finite checks for the masked-origin note. Run with python -B check.py."""
from fractions import Fraction as F
from itertools import product
from math import comb as C, prod


def B(b, x):
    m = len(b) - 1
    return sum(C(m, i) * x**i * (1-x)**(m-i) * v for i, v in enumerate(b))


def alt(b):
    return sum((-1)**i * C(len(b)-1, i) * x for i, x in enumerate(b))


def map_ok(b):
    m = len(b) - 1
    return all(sum(C(m-v, z)*(b[v+z]-b[j+z]) for z in range(m-v+1)) >= 0
               for v in range(1, m+1) for j in range(v))


def witness(a, m, h, gain):
    b = [((m-i)*a[i] + i*a[i-1])/m for i in range(m+1)]
    assert alt(b) == gain(b) == 0 and map_ok(b)
    i = h % 2
    eps = F(1, 2**(2*m+6))
    b[i] += eps
    b[h] -= eps * F(C(m, i), C(m, h))
    assert alt(b) == 0 and gain(b) > 0 and map_ok(b)
    for j in range(1, 160):
        u = b[:]
        delta = eps / 2**j if b[0] == 0 else 0
        u[h] -= (-1)**h * delta / C(m, h)
        grid = 2**(4*m + 2*j + 20)
        u = [F(int(v*grid), grid) for v in u]
        u[0] -= alt(u)
        if 0 < u[0] < 1 and gain(u) > 0 and map_ok(u):
            assert alt(u) == 0 and all(0 <= x <= 1 for x in u)
            assert all(grid % x.denominator == 0 for x in u)
            return u
    raise AssertionError("dyadic approximation")


def check_facets():
    tested = failed = 0
    params = [(F(i, 12), F(j, 12)) for i in range(6, 11)
              for j in range(i+1, 12)] + [(F(3, 4), F(99, 100))]
    for m in range(1, 11):
        d = m-1
        D = d-d%2
        for p, r in params:
            def H(i):
                return ((1-p)*((1-p)/p)**i - (1-r)*((1-r)/r)**i)/(r-p)

            def P(z):
                return z**(d-D)*(z**(D+1)+(1-z)**(D+1))

            assert P(r)/r**d-P(p)/p**d == (r-p)*(1-H(D))
            if (m, p, r) == (3, F(3, 4), F(99, 100)):
                assert (P(p), P(r)) == (F(7, 16), F(9703, 10000))
            any_gain = False
            for h in range(m):
                tested += 1
                lam = (r/p)**h * ((1-r)/(1-p))**(d-h)
                w = [r**i*(1-r)**(m-i)-lam*p**i*(1-p)**(m-i)
                     for i in range(m+1)]
                co = [x-(-1)**((i-h)%2)*w[h] for i, x in enumerate(w)]
                assert co[h] == co[h+1] == 0
                assert all(x >= 0 for x in co[h+2:])
                assert any(x > 0 for x in co[:h]) == (H(h-h%2) < 1)
                if H(h-h%2) >= 1:
                    continue
                failed += 1
                any_gain = True
                a = [F((i > h)+(i >= h), 2) for i in range(m)] + [F(0)]
                M = B(a[:-1], r)-lam*B(a[:-1], p)
                b = witness(a, m, h, lambda b: B(b, r)-lam*B(b, p)-M)
                assert 0 < B(b, p) < B(b, r) < 1
            assert any_gain == (H(D) < 1)
    return tested, failed


def check_masks():
    count = 0
    for m in range(1, 8):
        t = 1-m%2
        signs = list(product((-1, 1), repeat=m))
        for y in signs:
            coeff = mass = 0
            for g in signs:
                products = [i*j for i, j in zip(y, g)]
                law = sum(y == g[:t]+tuple(r*i for i in g[t:])
                          for r in (-1, 1))
                even = sum(prod(products[i] for i in range(t, m) if mask >> i & 1)
                           for mask in range(0, 2**m, 2**t)
                           if bin(mask).count('1') % 2 == 0)
                assert F(law, 2) == F(prod(1+x for x in products[:t])*even, 2**m)
                coeff += prod(g)*law
                mass += law
                count += 1
            assert coeff == 0 and mass == 2
    return count


def check_local():
    keys = 0
    for l in range(2, 6):
        for x, y in product(product((0, 1), repeat=l), repeat=2):
            a = {(j, x[:j], x[j], 1-x[j]) for j in range(l)} | {(l, x)}
            b = {(j, y[:j], 1-y[j], y[j]) for j in range(l)} | {(l, y)}
            joint = a & b
            assert len(joint) == 1
            key, = joint
            assert (key[0] == l) == (x == y)
            if x != y:
                assert (key[2] > key[3]) == (x > y)
            keys += 1
    for L in range(2, 9):
        for R in (F(5, 3), F(3), F(73, 7)):
            for side in (-1, 1):
                signed = [F(0)]*(L+1)
                weights = [F(0)]*(L+1)
                for h, sig in product(range(L), (-1, 1)):
                    i = h+int(sig == side)
                    mass = R**(-h)*R**h/(2*L)
                    signed[i] += sig*mass
                    weights[i] += mass
                assert weights[0]+weights[-1] == F(1, L)
                assert not any(signed[1:-1]) and sum(signed) == 0
    return keys


if __name__ == "__main__":
    tested, failed = check_facets()
    print("facet tests", tested, "strict dyadic witnesses", failed)
    print("mask input-output pairs", check_masks())
    print("key pairs", check_local(), "centered-input checks passed")

# Exact check of extremal pair ratios for all exterior slopes
ratios=0
for m in range(1,19):
    for p,r in [(F(1,2),F(2,3)),(F(3,4),F(99,100)),(F(6,11),F(10,11)),(F(9,10),F(99,100))]:
        def rate(z,i,j):return z**i*(1-z)**(m-i)+z**j*(1-z)**(m-j)
        d=m-1
        t=m-2*(d//2)-1
        vals=[rate(r,i,j)/rate(p,i,j) for i in range(1,m+1) for j in range(i) if (i-j)%2]
        assert min(vals)==((1-r)/(1-p))**d
        assert max(vals)==max((r/p)**d,rate(r,m,t)/rate(p,m,t))
        ratios+=len(vals)
print('exterior slope pairs',ratios)
