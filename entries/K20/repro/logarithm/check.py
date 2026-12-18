"""Exact Bernstein, source and block checks. Python 3.10+, standard library."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod
from random import Random

paths = {0: {"", "2", "3"}, 1: {"", "2", "23", "3", "32", "321", "3211", "31", "312",
                      "33", "330", "3300"}, -1: {"", "1", "13", "133", "1331"}}


def initial(sign):
    # Coefficients of z^i y^j. Verify the expansion separately on a rational grid.
    a = [[0 for _ in range(6)] for _ in range(5)]
    for i, j, v in ((0, 0, 1), (2, 0, -1), (2, 2, 1)):
        a[i][j] += v*(169 if sign == 1 else 100)
        if sign == 1:
            a[i][j+2] -= 69*v
    for i, u in ((1, 1), (2, -1)):
        for l, m, v in ((0, 0, 1), (1, 0, -2), (2, 0, 2+sign), (2, 2, -sign)):
            a[i+l][1+m] -= (1352 if sign == -1 else 800)*u*v
            if sign == -1:
                a[i+l][3+m] += 552*u*v
    for s, t in product(range(1, 6), range(1, 7)):
        z, y = Q(s, 6), Q(t, 7)
        p = z/(1-z)
        u2 = 1-y*y
        A2 = (1+p)**2*((1+p)**2-p*p*u2)/(p*y)
        k = Q(69, 100)
        diag = A2*(1+k*u2)**sign - 8*(1+p*p*(1+sign*u2))
        factor = 100*p*y*(1-z)**4 * ((1+k*u2) if sign == -1 else 1)
        poly = sum(a[i][j]*z**i*y**j for i in range(5) for j in range(6))
        assert diag*factor == poly
    return [[sum(a[i][j]*Q(comb(r, i)*comb(s, j), comb(4, i)*comb(5, j))
                 for i in range(r+1) for j in range(s+1))
             for s in range(6)] for r in range(5)]


def half(row, side):
    row = list(row)
    values = []
    while row:
        values.append(row[-1] if side else row[0])
        row = [(u+v)/2 for u, v in zip(row, row[1:])]
    return values[::-1] if side else values


def certificate(sign):
    splits, leaves = set(), set()

    def visit(address, matrix):
        if address not in paths[sign]:
            assert all(isinstance(v, Q) and v >= 0 for row in matrix for v in row)
            leaves.add(address)
            return
        splits.add(address)
        for i, j in product(range(2), repeat=2):
            horizontal = [half(row, i) for row in matrix]
            vertical = [half(col, j) for col in zip(*horizontal)]
            visit(address+str(i+2*j), list(zip(*vertical)))

    visit("", initial(sign))
    assert splits == paths[sign] and len(leaves) == 3*len(splits)+1
    return len(leaves)


def source(x):
    c = 1/(1+Q(x))
    yield c/2, [(0, 0, Q(1, 4)), (1, 1, Q(1, 4)), (2, 2, Q(1, 2))]
    yield c/2, [(0, 1, Q(1, 4)), (1, 0, Q(1, 4)), (3, 3, Q(1, 2))]
    for i, j in product(range(2), range(2, 4)):
        yield (1-c)/8, [(i, j, Q(1))]
        yield (1-c)/8, [(j, i, Q(1))]


def moments(f, g):
    rows = []
    for p, cells in source(1):
        a = sum(w*f[i] for i, j, w in cells)
        b = sum(w*g[j] for i, j, w in cells)
        d = sum(w*f[i]*g[j] for i, j, w in cells)
        rows.append((p, a, b, d))
    return rows


def check_products():
    rng = Random(6980)
    def scores():
        return [Q(rng.randint(1, 50), rng.randint(1, 50)) for _ in range(4)]
    for _ in range(30):
        prod_l = prod_a = prod_b = Q(1)
        terms = []
        for _site in range(2):
            rows = moments(scores(), scores())
            H = [((a+b)/2)**2/d for _, a, b, d in rows]
            assert H[0]**4*H[1]**4*prod(H[2:]) >= 1  # exp(16 E log H)
            l = sum(p*a*b/d for p, a, b, d in rows)
            a2 = sum(p*a*a/d for p, a, b, d in rows)
            b2 = sum(p*b*b/d for p, a, b, d in rows)
            assert a2*b2 >= max(l, 2-l)**2
            prod_l, prod_a, prod_b = prod_l*l, prod_a*a2, prod_b*b2
            terms.append(rows)
        direct = sum(p*w*(a*A+b*B)**2/(4*d*D)
                     for p, a, b, d in terms[0] for w, A, B, D in terms[1])
        assert direct == (prod_a+2*prod_l+prod_b)/4 and direct >= 1
        assert prod_a*prod_b >= max(prod_l, 2-prod_l)**2


def check_blocks(k, x):
    C = (1, 1, -1, -1)
    nu = Q(x)/(1+x)
    lam = 2*nu-1
    t = Q(1, 3)
    U2 = mean_D = Q(0)
    for row in product(tuple(source(x)), repeat=k):
        mass = prod(p for p, _ in row)
        a = b = d = Q(0)
        for cells in product(*(atoms for _, atoms in row)):
            weight = prod(w for _, _, w in cells)
            f = prod(C[i] for i, _, _ in cells)
            g = prod(C[j] for _, j, _ in cells)
            a += weight*f
            b += weight*g
            d += weight*(1+t*f)*(1+t*g)
        D = prod(-1 if len(atoms) == 1 else 1 for _, atoms in row)
        assert a == -b and d == 1+t*t*D
        assert a*a == int(all(len(atoms) == 1 for _, atoms in row))
        U2 += mass*a*a
        mean_D += mass*D
    assert U2 == nu**k and mean_D == -lam**k


if __name__ == "__main__":
    leaves = [certificate(s) for s in (0, 1, -1)]
    assert leaves == [10, 37, 16]
    check_products()
    for k, x in product((1, 3), (1, Q(3, 2), 3)):
        check_blocks(k, x)
    print(dict(leaves=leaves, coefficients=30*sum(leaves),
               diagonal_grid=90, two_site_products=30, parity_cases=6))
