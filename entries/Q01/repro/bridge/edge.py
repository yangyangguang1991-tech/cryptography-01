"""K=182 supplement. Run python -B edge.py using Python 3.10+."""
from itertools import product
from math import factorial, perm, prod
from pathlib import Path

import check as base
import syndrome_check as syn
from check import zero, unit, mul, times, add, bar, inc, enclosure

K = 182
pden = 3*180**2+1
qden = 3*220**2+1


def pieces(M, n, rows, cols):
    """Exact affine expansion of the rotated observable."""
    T = [dict(col) for col in M]
    U = [dict(col) for col in M]
    for i, j in product(rows, cols):
        w = M[j][i]
        sq = mul(w, bar(w))
        if sq == unit(0,6):
            U[j][i] = times(w,-1)
        elif sq == unit(0,4):
            T[j][i] = times(w,-1)
        elif sq == unit(0,9):
            assert all(a%3 == 0 for a in w)
            T[j][i] = tuple(a//3 for a in w)
        else:
            assert sq == unit(0)
            T[j][i] = times(w,3)
        T[i][j] = bar(T[j][i])
        U[i][j] = bar(U[j][i])
    for Z in (M,T,U):
        for i,j in product(range(12),repeat=2):
            dot = zero
            for h,w in Z[i].items():
                assert Z[h][i] == bar(w)
                dot = add(dot, mul(bar(w), Z[j].get(h,zero)))
            assert dot == unit(0,16*(i == j))
    return [(3*n*n-1-2*n,M),(1+3*n,T),(1-n,U)]


def local():
    branches = []
    for f in (0,1):
        P,Q = syn.branch(f)
        branches.append((pieces(P,180,[2,4,8],[3,5,9]),
                         pieces(Q,220,[1,2,6],[4,5,9])))
    old = base.P,base.Q
    H = {}
    try:
        for a,b in product(range(2),repeat=2):
            for q,base.P in branches[a][0]:
                for r,base.Q in branches[b][1]:
                    L = base.local()
                    for src,col in L.items():
                        for d in (0,1):
                            D = H.setdefault((a^b,d,src),{})
                            for dst,v in col.items():
                                inc(D,dst,times(v,q*r*(-1)**(d*a)))
    finally:
        base.P,base.Q = old
    for (e,d,src),col in H.items():
        for dst,v in col.items():
            assert H[e,d,dst][src] == bar(v)
    return H


def vectors():
    weights, amplitudes = {}, {}
    data = Path(__file__).with_name('edge.dat').read_text('ascii')
    for line in data.splitlines():
        word,u,v = line.split()
        r = base.centres['ABCDEFGHIJKL'.index(word[0])]
        j,b,s = r
        labels = ['abcdefghijklmnopqrstuvwx'.index(c) for c in word[1:]]
        assert len(labels)<=5 and labels==sorted(labels) and all(l>=2 for l in labels)
        x = [0]*24
        for l in labels:
            x[l] += 1
        assert max(x[12:]) <= 1
        a = (b>0)+sum(base.charge[l%12][0] for l in labels)
        assert a == s+sum(base.charge[l%12][1] for l in labels)
        x[1] = 92-a
        x[0] = K-sum(x)
        assert min(x) >= 0
        key = (r,tuple(x))
        assert key not in amplitudes
        amplitudes[key] = add(unit(0,int(u)),unit(4,int(v)))
        w = perm(92,a)*perm(91,1+len(labels)-a)
        weights[key] = w//prod(factorial(c) for c in x[2:])
        assert weights[key]*prod(factorial(c) for c in x) == factorial(92)*factorial(91)
    return amplitudes, weights


def verify():
    H = local()
    amplitudes, weights = vectors()
    score, norm = zero, zero
    for (r, x), v in amplitudes.items():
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
    # Compare against sum of wins K*17/32 + 1.0579.
    D = 512*pden*qden
    gap = add(times(score,10000),
              times(norm,-D*(170000*K//32+10579)))
    print('classes',len(amplitudes))
    print('N',norm[0])
    print('T',score[:4])
    print('gap bounds',enclosure(gap))
    assert enclosure(gap)[0] > 0
    assert (10000*K+32*10579)**2 > K*(160000**2)
    print('Strict advantage at K = 182.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    verify()
