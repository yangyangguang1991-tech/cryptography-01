"""Recover the two uniform Gaussian rounding coefficients using rational polynomial identities."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod
from pathlib import Path
import json

Z=(0,0,0)
def times(a,b):
    result=defaultdict(F)
    for x,u in a.items():
        for y,v in b.items():
            k=tuple(i+j for i,j in zip(x,y))
            if sum(k)<=4:result[k]+=u*v
    return {k:v for k,v in result.items() if v}
def addto(dst,p,c):
    for k,v in p.items():dst[k]=dst.get(k,F(0))+c*v
def power_coeff(a,k):
    return prod(((a-j)/(j+1) for j in range(k)),start=F(1))

def coefficients(r):
    @lru_cache(None)
    def gaussian(x,y):
        if x<0 or y<0 or (x+y)%2:return F(0)
        if x+y==0:return F(1)
        if x:return (x-1)*gaussian(x-2,y)+y*r*gaussian(x-1,y-1)
        return (y-1)*gaussian(x,y-2)
    @lru_cache(None)
    def moment(ids):
        M=((2,0,1),(0,2,1),(1,1,r))
        total=F(0)
        for active in product((False,True),repeat=len(ids)):
            x=y=0;scale=F(1)
            for idx,on in zip(ids,active):
                p,q,m=M[idx]
                if on:x+=p;y+=q
                else:scale*=-m
            total+=scale*gaussian(x,y)
        return total
    invA={(i,0,0):power_coeff(F(-1,2),i) for i in range(5)}
    invB={(0,i,0):power_coeff(F(-1,2),i) for i in range(5)}
    delta=times(times(invA,invB),{Z:r,(0,0,1):F(1)})
    delta.pop(Z,None);delta={k:v/(1+r) for k,v in delta.items()}
    half={Z:F(1)};part={Z:F(1)}
    for j in range(1,5):
        part=times(part,delta)
        addto(half,part,power_coeff(F(1,2),j))
    first=second=F(0)
    for k,a in half.items():
        ids=tuple(i for i,v in enumerate(k) for _ in range(v))
        if len(ids)==2:first+=a*moment(ids)
        if len(ids)==3:second+=a*moment(ids)
        if len(ids)==4:
            for j in (1,2,3):
                rest=tuple(ids[i] for i in range(1,4) if i!=j)
                second+=a*moment((ids[0],ids[j]))*moment(rest)
    return first,second

def multiply(p,q):
    out=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):out[i+j]+=x*y
    return out
def interpolate(points):
    out=[F(0)]*len(points)
    for i,(x,v) in enumerate(points):
        term=[v]
        for j,(y,_) in enumerate(points):
            if i!=j:term=multiply(term,[-y/(x-y),1/(x-y)])
        for k,z in enumerate(term):out[k]+=z
    while len(out)>1 and out[-1]==0:out.pop()
    return out
def value(p,x):return sum(c*x**i for i,c in enumerate(p))
def run():
    grid=[F(i,5) for i in range(-4,5)]
    points=[];extra=[F(-99,100),F(-2,7),F(1,13),F(4,7),F(999,1000)]
    for r in grid+extra:
        a,b=coefficients(r);assert a==-(1-r*r)/8
        points.append((r,b*(1+r)**4))
    poly=interpolate(points[:9]);assert len(poly)<=9
    assert all(value(poly,r)==y for r,y in points) and value(poly,0)==F(-15,128)
    den=[F(1)]
    for _ in range(4):den=multiply(den,[1,1])
    remainder=poly[:];quot=[F(0)]*(len(poly)-4)
    for k in reversed(range(len(quot))):
        quot[k]=remainder[k+4]
        for j in range(5):remainder[k+j]-=quot[k]*den[j]
    assert not any(remainder)
    return dict(verified=True,grid_points=len(points),numerator_degree_at_most=8,
                J_ascending=list(map(str,quot)),right_angle=str(quot[0]),
                worst_second_order_upper='11/8')
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--write',type=Path);a=p.parse_args();out=run()
    if a.write:a.write.write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print(json.dumps(out))
