"""Check every question tuple, sign tuple and one-site marginal in two rational examples."""
from fractions import Fraction as F
from itertools import product

def test(r,x):
    k = len(x)
    assert sum(t*t for t in sorted(map(abs,x),reverse=True)[:r]) == 1
    def coeff(q,a):
        # Matrix coordinates in the basis I, Gamma_1, ..., Gamma_k, omitting 1/d.
        signs = dict(zip(q,a))
        if any(signs[i]!=b for i,b in zip(q,a)):
            return (F(0),)*(k+1)
        c = F(1,2**len(signs))
        result = (c,)+tuple(c*t*signs.get(i,0) for i,t in enumerate(x))
        assert sum(u*u for u in result[1:]) <= c*c
        return result
    count = 0
    for q in product(range(k),repeat=r):
        for h in range(r):
            tail = q[:h]+q[h+1:]
            for a in product((-1,1),repeat=r-1):
                parts = [coeff(q,a[:h]+(b,)+a[h:]) for b in (-1,1)]
                assert tuple(map(sum,zip(*parts))) == coeff(tail,a)
                count += 1
    for i,t in enumerate(x):
        assert sum(b*coeff((i,)*r,(b,)*r)[1+i] for b in (-1,1)) == t
    print("Receivers, keys and exact marginal identities:",r,k,count)
test(4,[F(1,2)]*5)
test(4,[F(1,3),F(2,3),F(2,3)])
