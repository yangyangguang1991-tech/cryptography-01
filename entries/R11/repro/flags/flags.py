"""Exact arithmetic on the five-letter Gram obstruction."""
from fractions import Fraction as F
from itertools import combinations,product
r=F(31,32)
if not __debug__: raise SystemExit("Enable assertions")
det=(1+2*r**5)*(1+r**5)-6*r**6
assert det>0 and 1-r**5>0
b=(1,1,1,-1,-1)
for mask in product((0,1),repeat=5):
    t=sum(x*y for x,y in zip(b,mask))
    assert sum(b[i]*b[j]*abs(mask[i]-mask[j]) for i,j in combinations(range(5),2))==t*(1-t)<=0
gap=sum(b[i]*b[j]*(1-r**(10 if b[i]==b[j] else 6)) for i,j in combinations(range(5),2))
assert gap>0
print("determinant",det,"cut gap",gap)
print("PASS. Failure of the certificate does not establish a positive key rate.")
