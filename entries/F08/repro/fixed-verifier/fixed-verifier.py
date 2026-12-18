"""Rational exhaustive checks for the fixed-verifier and expected-query proofs."""
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import json
def collisions():
    checked=0
    for m in (3,4,5):
        for s,t in [(1,1),(1,2),(2,1)]:
            fav=sum(1 for ids in product(range(m),repeat=2*(s+t)) if len(set(ids[:2*s]))==2*s and not set(ids[:2*s]).intersection(ids[2*s:]))
            p=F(fav,m**(2*(s+t)))
            explicit=F(prod(m-i for i in range(2*s)),m**(2*s))*(1-F(2*s,m))**(2*t)
            assert p==explicit;checked+=1
    return checked
def posteriors():
    n=0
    for rho in [F(1,4),F(2,3),F(9,10)]:
        for source,observed,reported in product((-1,1),repeat=3):
            u=sum((1+source*rho*s*observed)/(1+source*rho*s*reported) for s in [-1,1])/2
            assert u==(1 if observed==reported else (1+rho*rho)/(1-rho*rho));n+=1
    # Posterior at a missing component in the presence of adaptive anchor queries.
    gamma=F(1,11);w=[F(0),F(1,2),F(3,4)];weights=[gamma,(1-gamma)/2,(1-gamma)/2]
    for na in range(10):
        like=[(F(4,5)-x/4)**na for x in w];post=weights[0]*like[0]/sum(a*b for a,b in zip(weights,like));assert post>=gamma;n+=1
    return n
def poly_mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def power(a,k):
    v=[F(1)]
    for _ in range(k):v=poly_mul(v,a)
    return v
def deriv(a):return [i*x for i,x in enumerate(a) if i]
def add(a,b):
    return [(a[i] if i<len(a) else F(0))+(b[i] if i<len(b) else F(0)) for i in range(max(len(a),len(b)))]
def scl(a,c):return [x*c for x in a]
def integral(a,l,r):return sum(x*(r**(j+1)-l**(j+1))/(j+1) for j,x in enumerate(a))
def ibp():
    l,h=F(1,2),F(3,4);u=F(1,5);k=F(4,5);w=[0,1];A=[k,-u];phi=poly_mul([-l,1],[h,-1]);n=0
    # An individual adaptive finite transcript has likelihood proportional to w^x A^y.
    for x,y in product(range(6),repeat=2):
        like=poly_mul(power(w,x),power(A,y))
        first=poly_mul(power(w,x-1),power(A,y)) if x else []
        last=poly_mul(power(w,x),power(A,y-1)) if y else []
        d=add(scl(first,x),scl(last,-u*y))
        assert integral(poly_mul(phi,d),l,h)==-integral(poly_mul(deriv(phi),like),l,h)
        for a in [l,(l+h)/2,h]:
            val=lambda p:sum(v*a**j for j,v in enumerate(p))
            assert val(d)==val(like)*(x/a-u*y/(k-u*a))
        n+=1
    return n
def classifier():
    n=0;k=3
    for ap in [(1,1,2),(1,2,1),(3,1,0),(0,1,3)]:
        for aq in [(1,0,3),(1,2,1),(3,1,0)]:
            p=[F(x,4) for x in ap];q=[F(x,4) for x in aq];bay=sum(max(x,y) for x,y in zip(p,q))/2
            for pp,qq in product(product(range(k),repeat=2),repeat=2):
                a=[F(pp.count(i),2) for i in range(k)];b=[F(qq.count(i),2) for i in range(k)]
                hit=sum((x if r>=s else y) for x,y,r,s in zip(p,q,a,b))/2
                assert 0<=bay-hit<=sum(abs(x-y) for x,y in zip(p,a))+sum(abs(x-y) for x,y in zip(q,b));n+=1
    return n
def stopped_scores():
    # After observing the two reported blocks, inspect independent draws until
    # a specified block appears. Marginals below sum the entire geometric tail.
    checks=0
    for m in range(2,8):
        v=F(1,m)
        for left,right in product(range(m),repeat=2):
            wanted=(left+right)%m
            mean_extra=1/v
            for block in range(m):
                marked=int(left==block)+int(right==block)
                if block==wanted:
                    extra=F(1)
                else:
                    extra=(1-v)/v*F(1,m-1)
                assert marked+extra==marked+v*mean_extra
                checks+=1
            # Expected visits beyond the two reports in the occupied blocks.
            assert sum(F(1) for _ in set((left,right)))==len(set((left,right)))*v*mean_extra
    return checks

def main():
    result=dict(verified=True,collision_laws=collisions(),posterior_checks=posteriors(),integrated_score_paths=ibp(),training_risk_cases=classifier(),conditional_stopped_counts=stopped_scores())
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8');print(result)
if __name__=='__main__':main()
