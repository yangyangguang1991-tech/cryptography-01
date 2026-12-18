"""Exhaustive Bernoulli table rounding under a binary posterior channel."""
from fractions import Fraction as F
from itertools import product
for m in range(1,4):
    words=list(product((0,1),repeat=m))
    p=F(1,3)
    rho=F(5,9)
    for z in words:
        w=[F(2**sum(a==b for a,b in zip(x,z)),3**m) for x in words]
        assert sum(w)==1 and sum(t*t for t in w)==rho**m
        mean=variance=error=0
        for table in product((0,1),repeat=len(words)):
            s=sum(table)
            mass=p**s*(1-p)**(len(words)-s)
            value=sum(a*b for a,b in zip(w,table))
            mean+=mass*value
            variance+=mass*(value-p)**2
            error+=mass*abs(value-p)
        assert mean==p and variance==p*(1-p)*rho**m
        assert error**2<=variance<=rho**m/4
    print("Table length, Eve words and deterministic choices:",m,len(words),2**len(words))
