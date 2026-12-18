"""Certified quadrature for the three-copy comparison. No external packages."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as choose
from functools import lru_cache
Q=10**13
def upward(x):
    return -((-x.numerator*Q)//x.denominator)
def pair(i):
    t=F(i,1000)
    return 2*t/(1-t*t),(1+t*t)/(1-t*t)
def envelope(i):
    u,r=pair(i)
    return r-u
def triple(i,j,k):
    x,a=pair(i); y,b=pair(j); z,c=pair(k)
    return max(z*a*b,(x*b*c+y*a*c+z*a*b-x*y*z)/2)
@lru_cache(None)
def g(i,j,k):
    return upward(triple(i,j,k))
def check(n):
    nodes=[*range(0,n,10),n]
    p=[1]+[(envelope(a)-envelope(b))/(pair(b)[0]-pair(a)[0]) for a,b in zip(nodes,nodes[1:])]+[0]
    w={x:upward(a-b) for x,a,b in zip(nodes,p,p[1:])}
    assert min(w.values())>=0
    s=0
    for i,j,k in choose(nodes,3):
        mult=6 if i<j<k else 1 if i==k else 3
        s+=mult*w[i]*w[j]*w[k]*g(i,j,k)
    target=1-envelope(n-1)**3
    diff=target-F(s,Q**4)
    assert diff>0,(n,float(diff))
    return diff
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions needed')
    assert pair(236)[0]<F(1,2)<pair(237)[0]
    gaps=[(check(n),n) for n in range(237,295)]
    print('intervals',len(gaps),'minimum margin',min(gaps),'lower units of 1e-7',min(gaps)[0]*10**7//1)
    print('last l',pair(gaps[-1][1])[0],g.cache_info())
