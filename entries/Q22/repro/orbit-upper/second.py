"""Independent integer check with symmetrised finite-K correction. Reads only the choice of rows from mobius.py.
This version counts crossings in the unreduced string. It uses the largest
signed orbit word after numbering labels by last occurrence."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction
from mobius import setup
from itertools import permutations
from math import factorial
import json,sys

@lru_cache(None)
def canonical(raw):
    cand=[]
    for word in [raw,raw[::-1]]:
        for change in (1,-1):
            W=[x*change for x in word]
            parity=sum(x<0<y and -x!=y for j,y in enumerate(W) for x in W[:j])
            left=[x for x in W if x>0]
            right=[x for x in W if x<0]
            for u in [left,right]:
                while any(a==b for a,b in zip(u,u[1:])):
                    i=next(i for i in range(len(u)-1) if u[i]==u[i+1])
                    del u[i:i+2]
            A=left+right
            names=list(dict.fromkeys(abs(x) for x in reversed(A)))
            key=tuple((names.index(abs(x))+1)*(1 if x>0 else -1) for x in A)
            cand.append((key,(-1)**parity))
    a,s=max(cand)
    return a,0 if (a,-s) in cand else s

@lru_cache(None)
def images(v,t,d,mask):
    """The marked labels disagree exactly on mask.
    For disjoint injections every private slot is fresh. For the same
    injection, the relative permutation of its t-d slots is uniform.
    Duplicate words retain their multiplicities, including unused slots.
    """
    def place(suffix):
        names=tuple(i+t if (mask>>(i-1))&1 else i for i in range(1,d+1))+suffix
        assert len(names)==len(set(names))==t
        return tuple(names[abs(x)-1]*(1 if x>0 else -1) for x in v)
    private=tuple(range(d+1,t+1))
    fresh=place(tuple(t+i for i in private))
    shared=defaultdict(int)
    for pi in permutations(private):
        shared[place(pi)]+=1
    assert sum(shared.values())==factorial(t-d)
    return fresh, tuple(shared.items())

def check(file):
    with open(file,encoding='utf8') as f:config,D,factors=json.load(f)
    t=config[0]
    blocks=setup(*config)
    assert type(D) is int and D>0 and len(blocks)==len(factors)
    result=defaultdict(int)
    first=defaultdict(int)
    second=defaultdict(int)
    corrections=(2,2,1,1,0,0,0,0,-1,-1,-2,-1,-58,-15,-4,-20,-3,0,-8,2)
    assert t==4 and len(blocks)==len(corrections)
    step=defaultdict(int)
    for word in [(),(1,),(-1,),(1,-1)]:
        a,s=canonical(word)
        result[a]+=D**2*s
    for (d,rows),F,kappa in zip(blocks,factors,corrections):
        assert len(rows)==len(F) and len(set(map(len,F)))==1
        assert all(type(z) is int for vec in F for z in vec)
        for i,row in enumerate(rows):
            for j,col in enumerate(rows[:i+1]):
                h=sum(x*y for x,y in zip(F[i],F[j]))*(1 if i==j else 2)
                if h==0:continue
                for u,a in row:
                    for v,b in col:
                        for w in (u,v):
                            assert len(w)<=t and set(range(1,d+1))<=set(map(abs,w))<=set(range(1,t+1))
                        mult=h*a*b
                        for mask in range(1<<d):
                            z=mult*(-1)**mask.bit_count()
                            fresh,shared=images(v,t,d,mask)
                            key,s=canonical(u[::-1]+fresh)
                            result[key]+=s*z
                            first[key]+=s*z*kappa*factorial(t)
                            if t==d or all(abs(x)<=d for x in u) or all(abs(x)<=d for x in v):
                                continue
                            # Keep one common integer multiplier t! across all blocks.
                            off=s*z*(t-d)*factorial(t)
                            step[key]-=off
                            first[key]-=off
                            second[key]-=kappa*off
                            fac=factorial(t)//factorial(t-d)
                            for image,count in shared:
                                key,s=canonical(u[::-1]+image)
                                on=s*z*(t-d)*fac*count
                                step[key]+=on
                                first[key]+=on
                                second[key]+=kappa*on
    def bound(coeff):
        return Fraction(coeff[()]+sum(abs(x) for w,x in coeff.items() if w),4*D**2)
    base=bound(result)
    correction=bound(step)/factorial(t)
    v1=bound(first)/factorial(t)
    v2=bound(second)/factorial(t)
    print(file,base,correction,v1,v2,flush=True)
    assert v1==Fraction(1220853838866356047977383,3*10**22)
    assert v2==Fraction(1572922928134188611990731,3*10**22)
    C=Fraction(543858479,10**9)
    def penalty(k):
        return k*(Fraction(5,8)-C)+Fraction(1,4)+Fraction(1,k-2)
    for k in range(8,506):assert penalty(k)<=Fraction(41291,1000)
    assert 506*(v1/500+v2/500**2)<=Fraction(41291,1000)
    if file=='fine4.json':
        assert base==Fraction(10877169575227983043199,2*10**22)
        assert correction==Fraction(921633699036682462144671,2*10**22)
        assert correction<Fraction(46082,1000)
if __name__=='__main__':
    for path in sys.argv[1:] or ['fine4.json']: check(path)

