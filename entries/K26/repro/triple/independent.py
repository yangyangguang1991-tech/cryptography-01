"""Independent check using exponentials, integrated endpoint basis
functions and rational upper bounds with a different denominator."""
from fractions import Fraction as Q
from itertools import product
from functools import cache
from math import prod
scale=10**12
@cache
def data(i):
    e=Q(1000+i,1000-i)
    return (e-1/e)/2,(e+1/e)/2,e
def ceil(q):
    return -((-scale*q.numerator)//q.denominator)
def basis(m):
    # Integrate each linear endpoint basis on its own cell via
    # integral 1/R^3 = z/R and integral z/R^3 = -1/R.
    ids=[i for i in range(m) if i%10==0]+[m]
    weights={i:Q(0) for i in ids}
    for i,j in zip(ids,ids[1:]):
        a,b,_=data(i);c,d,_=data(j)
        M=c/d-a/b
        R=1/b-1/d
        weights[i]+=(c*M-R)/(c-a)
        weights[j]+=(R-a*M)/(c-a)
    weights[m]+=1-data(m)[0]/data(m)[1]
    assert min(weights.values())>=0 and sum(weights.values())==1
    return {i:ceil(x) for i,x in weights.items()}
@cache
def estimate(triple):
    a,b,c=(data(i)[2] for i in triple)
    return ceil(sum(abs(w-1/w) for w in (a*b*c,b*c/a,a*c/b,a*b/c))/8)
def audit(m):
    w=basis(m)
    acc=sum(w[i]*w[j]*w[k]*estimate(tuple(sorted((i,j,k)))) for i,j,k in product(w,repeat=3))
    slack=1-data(m-1)[2]**(-3)-Q(acc,scale**4)
    assert slack>Q(3,2000)
    return slack
if not __debug__:raise RuntimeError()
print('independent rational check',min((audit(m),m) for m in range(237,295)))
