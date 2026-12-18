"""Exact local check for CRY-01-H02.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
from fractions import Fraction as F
import json


def require(ok):
    if not ok:
        raise ArithmeticError("Exact check failed")


# Coefficients are in the basis (a^t,b^t,c^t).
a,b,c=F(1,3),F(1,2),F(3,4)
def update(row,q,loss):
    return tuple(q*x+(1-q)*y for x,y in zip(row,loss,strict=True))
def gap(row,target):
    return tuple(x-p*y for x,p,y in zip(row,(a,b,c),target,strict=True))
A=(-9,0,64)
B=(0,4,80)
V=(-9,-44,192)
require((sum(A),sum(B))==(55,84))
require(gap(update(A,a,(0,0,40)),A)==gap(update(A,c,(15,0,0)),A)==(0,0,0))
require(gap(update(B,b,(0,0,40)),B)==(0,0,0))
require(gap(update(B,c,(0,44,0)),B)==(0,12,0))
def value(row,t):
    return sum(x*p**t for x,p in zip(row,(a,b,c),strict=True))
losses=[(0,4,120),(-9,0,104),(15,44,0)]
costs=[p*139+(1-p)*value(w,0) for p,w in zip((a,b,c),losses)]
require(costs==[129,117,119])
two=[p*x+(1-p)*value(w,1) for p,x,w in zip((a,b,c),costs,losses)]
require(two==[F(313,3),96,96] and min(two)==value(V,2))
diff=[gap(update(V,p,w),V) for p,w in zip((a,b,c),losses)]
require(diff==[(0,10,0),(-6,0,4),(0,0,0)])
require(4*c>6*a and c>a>0 and c>b>0)
margin=F(V[-1],139)-F(352,255)
require(margin==F(32,35445)>0)
result=dict(one_call=list(map(str,costs)),two_calls=list(map(str,two)),
            restricted_coefficient="192/139",strict_gap=str(margin))
print(json.dumps(result,indent=2,sort_keys=True))
