"""Shared Clifford auxiliary pair. Python 3.10+, python -B syndrome_check.py.
Uses only the companion check.py. No enumeration exponential in K.
"""
from itertools import product
from math import factorial, perm

import check as base
from check import zero, unit, mul, times, add, bar, inc, enclosure

# Distinct single-site mode numbers. The upper half carries a Clifford mark.
PAIRS = [
    (4,6), (4,10), (6,9), (6,14), (9,10), (10,14),
    (14,18), (14,19), (14,22), (14,23), (16,18), (16,22),
    (17,18), (17,22), (18,19), (18,20), (18,21), (18,23),
    (19,22), (20,22), (21,22), (22,23),
]
# Gaussian integer coefficient pairs, in the order of vectors().
ROWS = [
    (0,0), (242,0), (0,-196), (0,0), (0,196), (242,0), (0,0),
    (0,0), (0,0), (0,0), (0,0), (0,0), (0,0), (0,0),
    (0,0), (0,0), (0,0), (0,0), (-82,-82), (-897,897), (897,897),
    (82,-82), (-864,864), (1861,1861), (1861,-1861), (-864,-864), (1180,-1180), (-1180,-1180),
    (0,-25), (0,-23), (0,0), (0,-25), (0,0), (0,-23), (864,864),
    (1861,-1861), (-1861,-1861), (-864,864), (82,-82), (-897,-897), (-897,897), (82,82),
    (-1180,-1180), (-1180,1180), (0,25), (0,23), (0,0), (0,25), (0,0),
    (0,23), (0,0), (0,0), (0,0), (0,0), (0,0), (0,0),
    (0,0), (0,0), (0,0), (0,0), (0,0), (0,0), (0,-8223),
    (0,6), (4468,0), (0,8223), (4468,0), (0,-6), (0,2), (0,0),
    (-1,0), (0,-2), (-1,0), (0,0), (-136,136), (-901,-901), (901,-901),
    (136,136), (-872,-872), (1929,-1929), (1929,1929), (-872,872), (962,962), (-962,962),
    (3118,0), (12,0), (0,5794), (-3118,0), (0,5794), (-12,0), (872,-872),
    (1929,1929), (-1929,1929), (-872,-872), (136,136), (-901,901), (-901,-901), (136,-136),
    (-962,962), (-962,-962), (3118,0), (12,0), (0,5794), (-3118,0), (0,5794),
    (-12,0), (-125,0), (-111,0), (0,-8), (-125,0), (0,8), (-111,0),
    (0,125), (0,111), (-8,0), (0,125), (8,0), (0,111), (0,-125),
    (0,-111), (8,0), (0,-125), (-8,0), (0,-111), (28,28), (-28,28),
    (-125,0), (-111,0), (0,-8), (-125,0), (0,8), (-111,0), (28,-28),
    (28,28), (-33,33), (33,33), (0,-40), (0,70), (0,0), (0,-40),
    (0,0), (0,70), (-33,-33), (-33,33), (0,-40), (0,70), (0,0),
    (0,-40), (0,0), (0,70), (107,0), (90,0), (0,7), (107,0),
    (0,-7), (90,0), (0,107), (0,90), (-7,0), (0,107), (7,0),
    (0,90), (0,192), (0,192), (-7,0), (0,192), (7,0), (0,192),
    (-192,0), (-192,0), (0,-7), (-192,0), (0,7), (-192,0), (23,23),
    (23,-23), (192,0), (192,0), (0,7), (192,0), (0,-7), (192,0),
    (0,107), (0,90), (-7,0), (0,107), (7,0), (0,90), (23,23),
    (23,-23), (23,-23), (-23,-23), (0,-192), (0,-192), (7,0), (0,-192),
    (-7,0), (0,-192), (107,0), (90,0), (0,7), (107,0), (0,-7),
    (90,0), (-23,23), (23,23),
]


def phase(k):
    return (unit(0), unit(4), unit(0,-1), unit(4,-1))[k%4]


def branch(neg):
    P = [dict(col) for col in base.P]
    Q = [dict(col) for col in base.Q]

    def rotate(M, a, b, k):
        M[b][a] = mul(M[b][a], phase(k))
        M[a][b] = bar(M[b][a])

    for (i,j), (a,b), k in zip([(0,1),(6,11),(7,10)],
                               [(0,3),(7,11),(8,10)],
                               [(0,2)[neg],(-1,1)[neg],(-1,1)[neg]]):
        rotate(P, i, j, k)
        rotate(Q, a, b, -k)
    if neg:
        d, e = (0,0,2), (0,-1,1)
        left = [d[b]+e[t*(k+1)]
                for b,t,k in product(range(3),range(2),range(2))]
        right = [-d[s*(j+1)]-e[h]
                 for s,j,h in product(range(2),range(2),range(3))]
        for M, w in [(P,left),(Q,right)]:
            for j, col in enumerate(M):
                for i in col:
                    col[i] = mul(col[i], phase(w[i]-w[j]))
    for M in (P,Q):
        for i,j in product(range(12), repeat=2):
            dot = zero
            for k,w in M[i].items():
                assert M[k][i] == bar(w)
                dot = add(dot, mul(bar(w), M[j].get(k,zero)))
            assert dot == unit(0,16*(i == j))
    return P,Q


def local():
    """Column tables for the four blocks scaled by 512."""
    branches = [branch(0),branch(1)]
    old = base.P,base.Q
    raw = {}
    try:
        for a,b in product(range(2),repeat=2):
            base.P,base.Q = branches[a][0],branches[b][1]
            raw[a,b] = base.local()
    finally:
        base.P,base.Q = old
    H = {}
    for e,d in product(range(2),repeat=2):
        for src, u in raw[0,e].items():
            v = raw[1,e^1][src]
            col = {}
            for dst in u.keys() | v.keys():
                w = add(u.get(dst,zero), times(v.get(dst,zero),(-1)**d))
                if w != zero:
                    col[dst] = w
            H[e,d,src] = col
    for (e,d,src), col in H.items():
        for dst,w in col.items():
            assert H[e,d,dst][src] == bar(w)
    return H


def vectors(K):
    n = (K+1)//2
    m = K-n
    amplitudes, weights = {}, {}
    assert len(set(PAIRS)) == 22 and all(2 <= a < b < 24 for a,b in PAIRS)
    for labels in [(), *[(i,) for i in range(2,24)], *PAIRS]:
        t = len(labels)
        u, v = [sum(base.charge[l%12][side] for l in labels) for side in (0,1)]
        for r in base.centres:
            j,b,s = r
            a = (b > 0)+u
            if a != s+v:
                continue
            x = [0]*24
            for l in labels:
                x[l] += 1
            x[1] = n-a
            x[0] = K-sum(x)
            assert min(x) >= 0
            key = (r,tuple(x))
            re, im = ROWS[len(amplitudes)]
            if not t and b == s*(j+1):
                re += 5000*K
            z = add(unit(0,re), unit(4,im))
            if t == 1:
                z = mul(unit(1), z)
            assert key not in amplitudes
            amplitudes[key] = times(z, 183 if t == 2 else K)
            weights[key] = perm(n, a)*perm(m+1, 1+t-a)
            assert (weights[key]*factorial(x[0])*factorial(x[1])
                    == factorial(n)*factorial(m+1))
    assert len(amplitudes) == len(ROWS) == 206
    return amplitudes, weights


def value(H, K):
    amplitudes, weights = vectors(K)
    score, norm = zero, zero
    for (r, x), v in amplitudes.items():
        if v == zero:
            continue
        mult = weights[r,x]
        norm = add(norm, times(mul(v, bar(v)), mult))
        for l, count in enumerate(x):
            if not count:
                continue
            f,c = divmod(l,12)
            e = (sum(x[12:])-f)%2
            for g in (0,1):
                for (s,b), z in H[e,f^g,(r,c)].items():
                    h = b+12*g
                    y = list(x)
                    y[l] -= 1
                    y[h] += 1
                    dst = (s,tuple(y))
                    if dst in amplitudes:
                        assert mult*count == weights[dst]*y[h]
                        sign = (-1)**(sum(x[12:l])+sum(y[12:h]))
                        w = mul(mul(bar(amplitudes[dst]), z), v)
                        score = add(score, times(w, mult*count*sign))
    assert norm[0] > 0 and not any(norm[1:])
    assert not any(score[4:])
    # 512000 times the gap from (17K/32 + 1046/1000), times the norm.
    return add(times(score, 1000), times(norm, -(272000*K+512*1046)))


def verify():
    H = local()
    for first in (183,184):
        seq = [value(H, first+2*j) for j in range(8)]
        for d in range(7):
            print('first, order, enclosure:', first, d, enclosure(seq[0]))
            if d < 6:
                assert enclosure(seq[0])[0] > 0
            else:
                assert seq[0] == zero
            seq = [add(y, times(x, -1)) for x,y in zip(seq,seq[1:])]
        assert seq == [zero]
    assert (1000*183+1046*32)**2 > 183*(16000**2)
    print('Strict advantage at all K >= 183.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    verify()
