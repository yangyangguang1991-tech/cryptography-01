"""Small slice checks plus a test of the two-block attaining sequence."""
from math import comb,log2,sqrt,cos,pi
from itertools import combinations
import numpy as np

def h(x):return -x*log2(x)-(1-x)*log2(1-x) if 0<x<1 else 0
def g(r):
    lo,hi=0.,.5
    for _ in range(55):
        x=(lo+hi)/2
        if h(x)<r:lo=x
        else:hi=x
    return hi*(1-hi)
def ratio(n,s,d):
    v=sum(comb(n,i) for i in range(d+2))
    return d/n+g(min(1,log2(s*v)/n))/cos(pi/(2*d+3))**2
def layer(n,m):
    return [sum(1<<j for j in u) for u in combinations(range(n),m)]
def step(n,m):
    x=layer(n,m)
    y=layer(n,m+1)
    return np.array([[int(a&b==a) for a in x] for b in y],float).reshape(len(y),len(x))
cases=0
for n in range(1,11):
    prev=np.zeros((1,0))
    for m in range(n+1):
        A=step(n,m)
        l=A.shape[1]
        J=np.zeros((l,l))
        vect=layer(n,m)
        for i,x in enumerate(vect):
            for j,y in enumerate(vect):
                J[i,j]=((x^y).bit_count()==2)
        assert (A.T@A==J+(n-m)*np.eye(l)).all()
        assert (A.T@A-prev@prev.T==(n-2*m)*np.eye(l)).all()
        if 1<=l<=11 and m<n:
            upper=[0]+[min(ratio(n,s,d) for d in range(n))*n*n for s in range(1,l+1)]
            for size in range(1,l+1):
                for support in combinations(range(l),size):
                    value=np.linalg.norm(A[:,support],ord=2)**2
                    assert value<upper[size]+1e-8
                    cases+=1
        prev=A
print('full commutators / Johnson identities through 10. restricted one-sided norms',cases)
# Exact enumeration of two-block degrees, not leading-order Taylor formulas.
def test(n,a,b):
    N=[n//2,n-n//2]
    m=n//2
    w=int(n**.5)
    lo=N[0]//8-w
    hi=lo+2*w
    z=0
    for j in range(lo,hi+1):
        p=[j,m-j]
        for aa in range(a+1):
            for bb in range(b+1):
                if not lo<=j+bb-aa<=hi:continue
                weight=1
                for s,t,r,l in zip(N,p,[aa,a-aa],[bb,b-bb]):
                    u=t-r+l
                    weight*=comb(t,r)*comb(s-t,l)*comb(u,l)*comb(s-u,r)
                z+=sqrt(weight)
    return z/((hi-lo+1)*n**(a+b))
from math import factorial
for a,b in [(0,1),(2,0),(1,1),(2,2),(1,2)]:
    target=sqrt(7/64)**(a+b)/factorial(a)/factorial(b)
    values=[test(n,a,b) for n in (4096,65536,1048576)]
    print('a,b',a,b,'values',values,'limit',target)
    assert abs(values[-1]/target-1)<.002
print('PASS')
