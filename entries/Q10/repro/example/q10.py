"""Exact finite trace-control tests for noncommuting integer matrix coefficients."""
from fractions import Fraction as F
from itertools import product

def psd(a):
    a = [list(map(F, row)) for row in a]
    while a:
        t = a[0][0]
        assert t >= 0
        if not t:
            assert not any(a[0])
            a = [r[1:] for r in a[1:]]
        else:
            a = [[a[i][j]-a[i][0]*a[0][j]/t for j in range(1,len(a))]
                 for i in range(1,len(a))]

def gamma(i,x):
    # Real Clifford tuple Z, X tensor Z, X tensor X on two bits.
    return [(x, (-1)**(x>>1)), (x^2, (-1)**(x&1)), (x^3, 1)][i]

count = 0
for b,c,d in product(range(-2,3), repeat=3):
    blocks = [[[1,b],[b,c]], [[b,c],[c,d]], [[d,-1],[-1,b]]]
    trace = sum(v*v for block in blocks for row in block for v in row)
    a = [[0]*8 for _ in range(8)]
    for i,block in enumerate(blocks):
        for x in range(4):
            y,s = gamma(i,x)
            for u,v in product(range(2),repeat=2):
                a[2*y+u][2*x+v] += s*block[u][v]
    assert a == list(map(list,zip(*a)))
    psd([[2*trace*(j==k)-sum(a[j][l]*a[l][k] for l in range(8))
          for k in range(8)] for j in range(8)])
    count += 1
print("Exact tests of the squared norm bound 2t:",count)
