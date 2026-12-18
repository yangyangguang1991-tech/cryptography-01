"""Exact Boolean and binomial evidence for perturbations of majority."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json


def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0


def level_spectra(n,rule):
    """The rule is permutation-invariant within a head and a tail; enumerate head words exactly."""
    head,table=rule;tail=n-head;size=1<<n
    spectrum=[Q(0)]*(n+1)
    for j in range(tail+1):
        polys=[sum((-1)**u*choose(j,u)*choose(tail-j,w-u) for u in range(j+1)) for w in range(tail+1)]
        partial=[sum(v*p for v,p in zip(row,polys)) for row in table]
        for bit in range(head):
            stride=1<<bit
            for k in range(1<<head):
                if not k&stride:
                    a,b=partial[k],partial[k|stride];partial[k]=a+b;partial[k|stride]=a-b
        for k,v in enumerate(partial):spectrum[k.bit_count()+j]+=Q(comb(tail,j)*v*v,size*size)
    assert sum(spectrum)==1
    return spectrum


def table(n,k,L):
    h=n//2;d=1<<k
    return (k,[[1 if x>=d-L else -1 if x<L else 1 if w+x.bit_count()>h else -1 for w in range(n-k+1)] for x in range(d)])


def override(n,k,L):
    h=n//2;t=n-k;d=1<<k;size=1<<n
    # The positive trigger U forces only the wrong old-majority side. Exchange of
    # all signs furnishes the matching lower trigger and equal contributions to Chow.
    per_head=[0]*k;single_tail=0;errors=0;weighted=0
    for x in range(d-L,d):
        for w in range(max(0,min(t,h-x.bit_count())+1)):
            multiplicity=comb(t,w);s=2*(x.bit_count()+w)-n
            errors+=2*multiplicity;weighted+=2*(-s)*multiplicity
            for j in range(k):per_head[j]+=2*(2*(x>>j&1)-1)*multiplicity
            single_tail+=2*(choose(t-1,w-1)-choose(t-1,w))
    majority=Q(comb(n-1,h),1<<(n-1))
    coef=[majority+Q(2*v,size) for v in per_head]
    last=majority+Q(2*single_tail,size)
    mass=sum(v*v for v in coef)+t*last*last
    return Q(errors,size),mass,Q(weighted,size)


def oddsymmetric():
    tests=0
    for n in (1,3,5,7,9,11,13):
        h=n//2
        for mask in range(1<<(h+1)):
            f=[0]*(n+1)
            for j in range(h+1):f[h+1+j]=2*(mask>>j&1)-1;f[h-j]=-f[h+1+j]
            for k in range(n+1):
                m=n-k
                for q in range(k+1):
                    a=sum(comb(m,z)*f[q+z] for z in range(m+1))
                    b=sum(comb(m,z)*(1 if q+z>h else -1) for z in range(m+1))
                    assert abs(a)<=abs(b);tests+=1
    return tests


def run():
    record=[]
    for n,k,L in ((7,3,1),(9,4,2),(13,4,2),(19,5,2),(29,6,3)):
        spec=level_spectra(n,table(n,k,L));mu,w,_=override(n,k,L)
        assert spec[0]==0 and spec[1]==w
        record.append(dict(n=n,head=k,trigger=L,distance=str(mu),degree_one=str(w)))
    return dict(finite_trigger_crosschecks=record,pointwise_symmetric_checks=oddsymmetric())


if __name__=='__main__':
    value=run();where=Path(__file__).with_name('radius-evidence.json')
    where.write_text(json.dumps(value,indent=2)+'\n',encoding='utf8');print(value,flush=True)
