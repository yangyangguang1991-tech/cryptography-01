"""Two exact integrals of the Jacobi density, in unordered eigenvalues and ordered gaps."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod
from pathlib import Path
import json


def multiply(p, linear):
    out=defaultdict(int)
    for exp,c in p.items():
        for pos,val in linear:
            e=list(exp)
            if pos is not None:
                e[pos]+=1
            out[tuple(e)]+=c*val
    return {e:v for e,v in out.items() if v}


def cube_poly(r,h,shift):
    shifted=[int(j<shift) for j in range(r)]
    p={(0,)*r:1}
    for i in range(r):
        for _ in range(h-r):
            p=multiply(p,[(i,1),(None,shifted[i])])
            p=multiply(p,[(i,-1),(None,1-shifted[i])])
        for j in range(i):
            f=[(i,1),(j,-1),(None,shifted[i]-shifted[j])]
            p=multiply(multiply(p,f),f)
    return p


def unordered(r,h):
    p=cube_poly(r,h,0)
    normal=sum(Q(c,prod(a+1 for a in e)) for e,c in p.items())
    total=Q()
    for k in range((r-1)//2+1):
        cutoff=Q(r,2)-k
        for e,c in cube_poly(r,h,k).items():
            n=r+1+sum(e)
            total+=(-1)**k*comb(r,k)*c*Q(prod(factorial(a) for a in e),factorial(n))*cutoff**n
    return 4*total/normal


@lru_cache(None)
def simplex_average(knots,cutoff):
    # Confluent divided differences of the truncated power on a uniform simplex.
    n=len(knots)
    diffs=[max(Q(),cutoff-t)**n for t in knots]
    for k in range(1,n):
        nxt=[]
        for j in range(n-k):
            if knots[j]==knots[j+k]:
                nxt.append((-1)**k*comb(n,k)*max(Q(),cutoff-knots[j])**(n-k))
            else:
                nxt.append((diffs[j+1]-diffs[j])/(knots[j+k]-knots[j]))
        diffs=nxt
    return (-1)**(n-1)*diffs[0]/n


def ordered(r,h):
    # Integrate over ordered eigenvalues, with nonnegative Bernstein monomials in gaps.
    p={(0,)*(r+1):1}
    for i in range(1,r+1):
        for _ in range(h-r):
            p=multiply(p,[(k,1) for k in range(i)])
            p=multiply(p,[(k,1) for k in range(i,r+1)])
        for j in range(1,i):
            f=[(k,1) for k in range(j,i)]
            p=multiply(multiply(p,f),f)
    mass=val=second=Q()
    for e,c in p.items():
        assert c>0
        w=Q(c*prod(factorial(b) for b in e),factorial(r+sum(e)))
        knots=tuple(k for k,b in enumerate(reversed(e)) for _ in range(1+b))
        mass+=w
        val+=4*w*simplex_average(knots,Q(r,2))
        n=len(knots)
        mean=Q(sum(knots),n)
        moment2=Q(sum(knots)**2+sum(t*t for t in knots),n*(n+1))
        second+=w*(4*moment2-4*r*mean+r*r)
    d=2*h
    assert second/mass==Q(r*(d-r),d*d-1)
    return val/mass


def best_masses(values,d,L):
    # DP over all ordered integer rank partitions (empty effects allowed).
    states={0:(Q(),())}
    for _ in range(L):
        after={}
        for occupied,(score,ranks) in states.items():
            for rank in range(d-occupied+1):
                size=rank+occupied
                cand=(score+values[rank],ranks+(rank,))
                if size not in after or cand>after[size]:
                    after[size]=cand
        states=after
    total,part=states[d]
    return total/d,sorted((i for i in part if i),reverse=True)


def main():
    cases=[]
    integrals=0
    for d in (2,4,6,8):
        vals=[Q()]*(d+1)
        for r in range(1,d//2+1):
            a=unordered(r,d//2)
            assert a==ordered(r,d//2) and a>0
            variance=Q(r*(d-r),d*d-1)
            assert variance/2<=a*a<=variance
            vals[r]=vals[d-r]=a
            integrals+=1
        assert vals[1]==Q(comb(d,d//2),2**d)
        scores=[]
        for L in range(1,d+1):
            b,parts=best_masses(vals,d,L)
            assert b*b<=Q(L-1,d*d-1)
            if L>=2 and d%L==0:
                assert b*b>=Q(L-1,2*(d*d-1))
            scores.append(dict(outcomes=L,bias=str(b),ranks=parts))
        assert scores[-1]['bias']==str(vals[1])
        cases.append(dict(dimension=d,A=[str(x) for x in vals],optima=scores))
    return dict(verified=True,paired_exact_integrals=integrals,rank_partitions_optimized=sum(row['dimension'] for row in cases),
                dimensions=cases)


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--write',type=Path,required=True)
    file=p.parse_args().write
    result=main()
    file.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps({k:v for k,v in result.items() if k!='dimensions'}))
