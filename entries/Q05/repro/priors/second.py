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

def verify():
    tables=json.load(open('joint.json'))
    factors=[]
    for k,a,b in tables:
        with open('F%d.json'%k if 0<k<=218 else ('K%d.json'%k if k else 'fine4.json')) as f:config,D,X=json.load(f)
        assert type(D) is int and D==10**11 and config==[4,4,"all",4]
        L=defaultdict(int)
        for w in [(),(1,),(-1,),(1,-1)]:
            key,s=canonical(w)
            L[key]+=24*D**2*s
        factors.append((X,L,defaultdict(int)))
    blocks=setup(4)
    for pos,(d,rows) in enumerate(blocks):
        for i,row in enumerate(rows):
            for j,col in enumerate(rows[:i+1]):
                A,B=defaultdict(int),defaultdict(int)
                for u,a in row:
                    for v,b in col:
                        for w in (u,v):
                            assert len(w)<=4 and set(range(1,d+1))<=set(map(abs,w))<=set(range(1,5))
                        for mask in range(1<<d):
                            z=a*b*(-1)**mask.bit_count()
                            fresh,shared=images(v,4,d,mask)
                            key,s=canonical(u[::-1]+fresh)
                            A[key]+=24*s*z
                            if d==4 or all(abs(x)<=d for x in u) or all(abs(x)<=d for x in v):continue
                            B[key]-=24*(4-d)*s*z
                            for target,n in shared:
                                key,s=canonical(u[::-1]+target)
                                B[key]+=(24//factorial(4-d))*(4-d)*n*s*z
                for X,L,J in factors:
                    F=X[pos]
                    assert len(F)==len(rows) and len(F[i])==len(F[j])
                    h=sum(x*y for x,y in zip(F[i],F[j]))*(1+(j<i))
                    for key,z in A.items():L[key]+=z*h
                    for key,z in B.items():J[key]+=z*h
    for (k,a,b),(_,L,J) in zip(tables,factors):
        aa=bb=0
        for w in (set(L)|set(J)|(set(prev) if k else set())):
            x=(k-6)*L[w]+J[w] if k else L[w]
            y=prev[w]-J[w] if k else 0
            aa+=abs(x) if w else x
            bb+=abs(y) if w else y
        assert aa==a and bb==b,(k,aa,bb,a,b)
        print(k,aa,bb,'verified')
        prev=J
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Do not use -O')
    verify()
