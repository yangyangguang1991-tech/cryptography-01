"""Stochastic separation and the two deterministic auxiliary blocks."""
from fractions import Fraction as F
if not __debug__: raise SystemExit("Enable assertions")
ds=(432053,567947)
cs=(21371,152588,205564,101231)
edges=[(a,b) for a in (-9,23) for b in (-4,4)]
for i,h in enumerate((-9,23)):
    margins=[]
    for c,(u,v) in zip(cs,edges):
        a=4*c+ds[i]
        b=-4*h*c-ds[i]*(u+v)
        z=c*(2*h*h+32*(-1)**i)+ds[i]*u*v
        assert 4*a*z-b*b>0
        margins.append(4*a*z-b*b)
    print("four discriminant margins",margins)
cols=list(range(1,32))*2
assert all(sum((c&m).bit_count()%2 for c in cols)==32 for m in range(1,32))
x=F(26,25)
lower=(sum(ds)-2*x*sum(cs))/(8*(1+x))
assert lower==F(33,17)
cost=F(1024*432053,113)
delta=62*F(26,51)**32
# Conditional covariances change by at most 3 times the average conditional TV.
# The Eve laws are identical and a channel on the flags cannot increase this TV.
assert lower/cost-3*delta>0
print("margin after perturbation",lower/cost-3*delta)
print("PASS")
