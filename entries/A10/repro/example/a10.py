"""Lift every root at infinity for all monic polynomials in selected small fields."""
from itertools import product
def coefficient(y,c,q,t):
    # u^d f(Y/u)-1. Form truncated powers of the current series Y.
    p=[1]+[0]*t
    total=-int(t==0)
    for i,b in enumerate(c):
        j=t-(len(c)-1-i)
        if j>=0:total+=b*p[j]
        p=[sum(p[h]*y[k-h] for h in range(k+1))%q for k in range(t+1)]
    return total%q
for q,d in [(3,2),(5,4),(7,3)]:
    roots=[r for r in range(1,q) if pow(r,d,q)==1]
    assert len(roots)==d
    for lower in product(range(q),repeat=d):
        c=lower+(1,)
        for r in roots:
            y=[r]
            assert coefficient(y,c,q,0)==0
            for t in range(1,7):
                y.append(0)
                deriv=d*pow(r,d-1,q)%q
                assert deriv
                y[t]=(-coefficient(y,c,q,t)*pow(deriv,-1,q))%q
                assert coefficient(y,c,q,t)==0
    print("Prime, degree, polynomials and lifted roots:",q,d,q**d,d*q**d)
