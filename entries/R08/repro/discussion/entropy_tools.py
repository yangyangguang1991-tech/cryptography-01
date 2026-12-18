from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product,permutations
from math import lcm
from pathlib import Path
import json
import random

base=Path(__file__).resolve().parent

@cache
def factors(n):
    p=2;out={}
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,0)+1;n//=p
        p+=1
    if n>1:out[n]=1
    return out

def combine(*terms):
    out=Counter()
    for scale,value in terms:
        for k,v in value.items():out[k]+=scale*v
    return {k:v for k,v in out.items() if v}

def logform(x):
    x=F(x)
    return combine((1,factors(x.numerator)),(-1,factors(x.denominator)))

def nonnegative(logs):
    denom=lcm(*(v.denominator for v in logs.values())) if logs else 1
    pos=neg=1
    for k,v in logs.items():
        n=int(v*denom)
        if n>0:pos*=k**n
        else:neg*=k**(-n)
    return pos>=neg

def entropy(masses):
    t=sum(masses)
    if not t:return {}
    return combine(*[(-F(p,t),logform(F(p,t))) for p in masses if p])

def marginal(law,ids):
    d=Counter()
    for atom,w in law.items():d[tuple(atom[i] for i in ids)]+=w
    return d

def cmi(law,a,b,c=()):
    def value(ids):return entropy(list(marginal(law,ids).values()))
    return combine((1,value(a+c)),(1,value(b+c)),(-1,value(c)),(-1,value(a+b+c)))
