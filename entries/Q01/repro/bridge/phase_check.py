"""Extra leaf flags and two defects. Uses the companion check.py.
Run python -B phase_check.py from this directory. Python 3.10+.
"""
from math import factorial, perm

import check as base
from check import zero, unit, mul, times, add, bar, inc, enclosure

# The first six pairs are additive corrections to the zero-defect vector.
# The other hundred pairs multiply sqrt(2) in the single-defect vector.
ROWS = [
    (0,0), (2780,25), (-184,-270), (1,6), (-174,273), (2762,8),
    (17,-3473), (19,493), (1819,0), (17,3472), (1824,0), (19,-494),
    (-89,2), (-80,0), (5,0), (-90,-1), (-11,0), (-80,1),
    (-202,-19), (-1432,111), (1436,115), (226,-3), (-1544,145), (3379,243),
    (3374,-228), (-1519,-117), (1298,-284), (-1281,-284), (915,-62), (-127,-57),
    (3327,-2), (-917,-62), (-586,-2), (124,-58), (1444,97), (3082,-262),
    (-3074,-252), (-1411,83), (199,-39), (-1585,-118), (-1589,120), (221,19),
    (-1676,-292), (-1659,291), (922,64), (-144,59), (586,-2), (-920,64),
    (-3327,-2), (146,60), (-3,0), (-3,0), (0,0), (-3,0),
    (0,0), (-3,0), (-44,0), (-46,0), (-1,1), (-44,0),
    (-1,-1), (-46,0), (0,-1), (0,-1), (0,0), (0,-1),
    (0,0), (0,-1), (0,0), (0,0), (0,0), (0,0),
    (0,0), (0,0), (13,-24), (4,0), (4,-17), (0,-2),
    (0,0), (0,0), (0,0), (0,0), (0,13), (3,2),
    (-1,-7), (0,-8), (-81,0), (0,-7), (-3275,0), (-1,-7),
    (0,0), (0,0), (0,0), (0,0), (19,-1), (-2,-17),
    (1,0), (-10,-24), (-5,0), (1,11), (1,7), (0,8),
    (3275,0), (1,7), (81,0), (2,7),
]

# Rows: first exceptional mode, second exceptional mode, real, imaginary.
PAIRS = [
    (6,9,-36,-180), (4,10,-44,169), (6,8,137,3), (11,11,-159,0),
    (4,6,93,-8), (2,3,85,0), (3,23,80,0), (3,19,-80,0),
    (7,7,99,0), (3,11,-66,-2), (3,7,66,-2), (10,16,60,-10),
    (10,21,-59,-13), (7,19,60,0), (5,6,-40,38), (2,11,21,51),
    (2,7,-21,51), (11,23,-55,0), (6,16,51,13), (7,23,50,0),
    (6,21,48,-11), (8,18,45,-2), (11,19,-44,0), (5,18,45,3),
    (5,22,-44,3), (8,22,41,2), (2,2,-55,0), (8,10,-38,4),
    (7,11,-30,0), (2,23,-26,-4), (2,19,26,-4), (5,10,24,-2),
    (9,10,0,8), (4,22,-6,-1), (23,23,-9,0), (9,22,4,4),
]


def toggle():
    for matrix, a, b in ((base.P,6,11), (base.Q,7,11)):
        matrix[a][b] = times(matrix[a][b], -1)
        matrix[b][a] = times(matrix[b][a], -1)


def local():
    """1280 times the local win projection in the rotated flag basis."""
    H0 = base.local()
    toggle()
    try:
        H1 = base.local()
    finally:
        toggle()
    H = {}
    for r,l in H0:
        for f in (0,1):
            col = {}
            for s,h in H0[r,l].keys() | H1[r,l].keys():
                x = H0[r,l].get((s,h), zero)
                y = H1[r,l].get((s,h), zero)
                a = add(times(x, 3-f), times(y, 2+f))
                b = mul(unit(3), add(x, times(y, -1)))
                if a != zero:
                    col[s,h+12*f] = a
                if b != zero:
                    col[s,h+12*(1-f)] = b
            H[r,l+12*f] = col
    for a, col in H.items():
        square = {}
        for b, x in col.items():
            assert x == bar(H[b][a])
            for c, y in H[b].items():
                inc(square, c, mul(x, y))
        assert {c:y for c,y in square.items() if y != zero} == {
            b:times(x, 1280) for b,x in col.items()}
    return H


def vectors(K):
    n = (K+3)//2
    m = K-n
    amplitudes, weights = {}, {}
    pairs = {(i,j): (x,y) for i,j,x,y in PAIRS}
    assert len(pairs) == len(PAIRS) == 36
    assert all(2 <= i <= j < 24 for i,j in pairs)
    cursor = 0
    for labels in [(), *[(i,) for i in range(2,24)], *pairs]:
        t = len(labels)
        u, v = [sum(base.charge[l%12][side] for l in labels) for side in (0,1)]
        for r in base.centres:
            j,b,s = r
            a = (b > 0)+u
            if a != s+v:
                continue
            x = [0]*24
            for h in labels:
                x[h] += 1
            x[1] = n-a
            x[0] = K-sum(x)
            assert min(x) >= 0
            key = (r, tuple(x))
            preferred = b == s*(j+1)
            if t < 2:
                re, im = ROWS[cursor]
                cursor += 1
                if not t and preferred:
                    re += 5000*K
                z = add(unit(0,re), unit(4,im))
                if t:
                    z = mul(unit(1), z)
            else:
                if not preferred:
                    continue
                re, im = pairs[labels]
                z = add(unit(0,re), unit(4,im))
            assert key not in amplitudes
            amplitudes[key] = z
            factor = 2 // (1+(t == 2 and labels[0] == labels[1]))
            weights[key] = factor * perm(n, a) * perm(m+1, 1+t-a)
            assert (weights[key]*factorial(x[0])*factorial(x[1])
                    == factor*factorial(n)*factorial(m+1))
    assert cursor == len(ROWS) == 106
    assert len(amplitudes) == 250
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
            for (s,h), z in H[r,l].items():
                y = list(x)
                y[l] -= 1
                y[h] += 1
                dst = (s, tuple(y))
                if dst in amplitudes:
                    assert mult*count == weights[dst]*y[h]
                    w = mul(mul(bar(amplitudes[dst]), z), v)
                    score = add(score, times(w, mult*count))
    assert norm[0] > 0 and not any(norm[1:])
    assert not any(score[4:])
    # 1280000 (score - (17K/32 + 627/1000) norm) at the common scale.
    return add(times(score, 1000), times(norm, -(680000*K+1280*627)))


def verify():
    H = local()
    for odd in [0,1]:
        seq = [value(H, 214+odd+2*j) for j in range(6)]
        for d in range(5):
            print('parity, order, enclosure:', odd, d, enclosure(seq[0]))
            if d < 4:
                assert enclosure(seq[0])[0] > 0
            else:
                assert seq[0] == zero
            seq = [add(y, times(x, -1)) for x,y in zip(seq,seq[1:])]
        assert seq == [zero]
    # The conjectured score is violated at K=214 and the margin increases.
    assert (1000*214+627*32)**2 > 214*(16000**2)
    print('Strict advantage at all K >= 214.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    verify()
