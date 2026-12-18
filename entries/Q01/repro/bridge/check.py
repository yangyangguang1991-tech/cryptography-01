"""Exact all-K lower certificate, bridge. Run python -B check.py, Python 3.10+.

The code uses integers in Z[i,sqrt(2),sqrt(3)]. A single centre and
a single leaf suffice for computing the local matrix. The occupation
counts are handled by exact multiplicities and forward differences.
"""
from itertools import product
from math import isqrt

# In each basis index bit 0 selects sqrt(2), bit 1 sqrt(3), bit 2 i.
zero = (0,)*8
def unit(k, x=1):
    return tuple(x*(k == j) for j in range(8))

def add(a, b):
    return tuple(x+y for x, y in zip(a, b))

def times(a, n):
    return tuple(x*n for x in a)

def bar(a):
    return a[:4]+times(a[4:], -1)

def mul(a, b):
    out = [0]*8
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i^j] += x*y*(1, 2, 3, 6, -1, -2, -3, -6)[i&j]
    return tuple(out)

def inc(table, key, value):
    table[key] = add(table.get(key, zero), value)

def matrix(items):
    cols = [{} for _ in range(12)]
    for w, positions in items:
        for i, j in positions:
            assert 0 <= i < j < 12 and j not in cols[i]
            if type(w) is int:
                w = unit(0, w)
            cols[j][i], cols[i][j] = w, bar(w)
    for i, j in product(range(12), repeat=2):
        x = zero
        for r, v in cols[i].items():
            x = add(x, mul(cols[j].get(r, zero), bar(v)))
        assert x == unit(0, 16*(i == j))
    return cols

# Columns of 4P and 4Q in the bridge convention.
Y, R, N = unit(4, -4), unit(3), unit(3, -1)
P=matrix([(Y,[(0,1)]),(2,[(2,3)]),(R,[(2,5),(2,9),(3,8)]),
          (N,[(3,4)]),(3,[(4,5)]),(-1,[(4,9)]),(1,[(5,8)]),
          (4,[(6,11),(7,10)]),(-3,[(8,9)])])
Q=matrix([(Y,[(0,3)]),(3,[(1,4)]),(-1,[(1,5)]),(N,[(1,9)]),
          (1,[(2,4)]),(-3,[(2,5)]),(R,[(2,9),(4,6),(5,6)]),
          (2,[(6,9)]),(-4,[(7,11)]),(4,[(8,10)])])

centres = list(product(range(2), range(3), range(2)))
# Each centre label (j,b,s) represents |j,b,2s+j>.
# Each raw leaf (k,t,h) represents |x_k,2t+k,h>.
# Modes are stored with coefficients of 2|v_l>.
modes = []
for sign in (1, -1):
    for t in (0, 1):
        modes.append({(0,t,t): unit(1), (1,t,2*t): unit(1, sign)})
for k,t,h in product(range(2), range(2), range(3)):
    if h != t*(1+k):
        modes.append({(k,t,h): unit(0, 2)})
assert len(modes) == 12
charge = []
for mode in modes:
    labels = {(t, int(h > 0)) for k,t,h in mode}
    assert len(labels) == 1
    charge.append(labels.pop())
for i, j in product(range(12), repeat=2):
    s = zero
    for h, a in modes[i].items():
        s = add(s, mul(a, modes[j].get(h, zero)))
    assert s == unit(0, 4*(i == j))


def local():
    """Compute 256 Pi on the 12 x 12 reduced space."""
    result = {}
    for r, l in product(centres, range(12)):
        j, b, s = r
        out = {}
        for (k,t,h), value in modes[l].items():
            # Apply (4I+4J)(4I+4T) in the raw leaf basis.
            for u, x in [(4*b+2*t+k, unit(0, 4)), *P[4*b+2*t+k].items()]:
                b1, rem = divmod(u, 4)
                t1, k1 = divmod(rem, 2)
                if u != 4*b+2*t+k:
                    assert k1 != k
                    x = times(x, (-1)**j)
                for w, y in [(6*s+3*j+h, unit(0, 4)), *Q[6*s+3*j+h].items()]:
                    rem, h1 = divmod(w, 3)
                    s1, j1 = divmod(rem, 2)
                    if w != 6*s+3*j+h:
                        assert j1 != j
                        y = times(y, (-1)**k)
                    # The ZZ factor sees j1; the XX factor sees k.
                    phase = (-1)**((k1 != k)*(j1 != j))
                    assert (b > 0)+t == (b1 > 0)+t1
                    assert s+(h > 0) == s1+(h1 > 0)
                    for i, row in enumerate(modes):
                        coeff = row.get((k1,t1,h1))
                        if coeff is not None:
                            v = mul(mul(x, y), mul(bar(coeff), value))
                            inc(out, ((j1,b1,s1), i), times(v, phase))
        result[r,l] = {a:x for a,x in out.items() if x != zero}
    for a, col in result.items():
        square = {}
        for b, x in col.items():
            assert x == bar(result[b][a])
            for c, y in result[b].items():
                inc(square, c, mul(x, y))
        assert {c:y for c,y in square.items() if y != zero} == {
            b:times(x, 256) for b,x in col.items()}
    return result

real=[500, 500, 0, 500, 0, 500, 3, 4, 250, 3, 250, 4, -17, -15, 0, -17, 0, -15, -29, -136, 136, 29, -159, 350, 350, -159, 117, -117, 92, -13, 259, -92, -259, 13, 134, 302, -302, -134, 25, -162, -162, 25, -183, -183, 92, -13, 259, -92, -259, 13]
imag=[0, 0, 0, 0, 0, 0, -345, 49, 0, 345, 0, -49, 0, 0, 0, 0, 0, 0, 2, 13, 13, 2, 12, 24, -24, -12, -33, -33, -8, -7, 0, -8, 0, -7, 13, -24, -24, 13, 2, -13, 13, -2, -33, 33, 8, 7, 0, 8, 0, 7]

def vectors(K):
    n = K//2+1
    m = K-n
    amplitudes, weights = {}, {}
    for l in [None, *range(2, 12)]:
        t, h = (0,0) if l is None else charge[l]
        for r in centres:
            j, b, s = r
            a = (b > 0)+t
            if a != s+h:
                continue
            x = [0]*12
            x[1] = n-a
            if l is not None:
                x[l] = 1
            x[0] = K-sum(x)
            assert min(x) >= 0
            key = (r, tuple(x))
            # Weight = orbit size times (m+1)/binom(K,n).
            if l is None:
                weights[key] = (m+1, n)[a]
                factor = unit(0, K+(1-K%2)*(b == 0))
            else:
                weights[key] = (m*(m+1), n*(m+1), n*(n-1))[a]
                factor = unit(1)
            i = len(amplitudes)
            amplitudes[key] = mul(add(unit(0, real[i]), unit(4, imag[i])), factor)
    assert len(amplitudes) == len(real) == len(imag) == 50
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
    # 256000 (score - (17K/32 + 599/1000) norm) at the common scale.
    return add(times(score, 1000), times(norm, -(136000*K+256*599)))


def enclosure(v):
    """Bounds for an element of the real subfield."""
    assert not any(v[4:])
    lower = upper = 0
    scale = 10**20
    for a, rad in zip(v, [1,2,3,6]):
        r = isqrt(rad*scale**2)
        s = r+(r*r < rad*scale**2)
        lower += min(a*r, a*s)
        upper += max(a*r, a*s)
    return lower//scale, -(-upper//scale)


def verify():
    H = local()
    for odd in [0,1]:
        seq = [value(H, 216+odd+2*j) for j in range(6)]
        for d in range(5):
            print('parity, order, enclosure:', odd, d, enclosure(seq[0]))
            if d < 4:
                assert enclosure(seq[0])[0] > 0
            else:
                assert seq[0] == zero
            seq = [add(y, times(x, -1)) for x,y in zip(seq,seq[1:])]
        assert seq == [zero]
    # The conjectured score is violated at K=216 and the margin increases.
    assert (1000*216+599*32)**2 > 216*(16000**2)
    print('Strict advantage at all K >= 216.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    verify()
