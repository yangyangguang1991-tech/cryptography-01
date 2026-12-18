"""Exact left regular Clifford matrices represented by signed permutations."""
from itertools import product
from math import isqrt

for n,a in [(2,[1,2,2]),(3,[1,2,2,2,2,4,4])]:
    d=1<<len(a)
    norm=isqrt(sum(x*x for x in a))
    assert norm*norm==sum(x*x for x in a)
    def g(i,k):
        return k^(1<<i),(-1)**((k&((1<<i)-1)).bit_count())
    for k,i,j in product(range(d),range(len(a)),range(len(a))):
        y,s=g(i,k)
        assert y!=k and g(i,y)==(k,s)
        y,t=g(j,y)
        z,u=g(j,k)
        z,v=g(i,z)
        assert y==z and s*t==u*v*(1 if i==j else -1)
    def ch(s,x):return (-1)**((s&x).bit_count())
    # After multiplying the state by d the identity coefficient is one.
    for s in range(1,1<<n):
        for j,w in enumerate(a,1):
            observed=sum(ch(s,x)*w*ch(j,x)for x in range(1<<n))
            assert observed==((1<<n)*w if s==j else 0)
    print("Input length, ancillary dimension and attained distance numerator/denominator:",
          n,d,norm,2*sum(a))
