from itertools import combinations,permutations
from math import prod
from collections import Counter
from mobius import entry,setup,objective
from functools import lru_cache

def falling(n,k):return prod(range(n-k+1,n+1))
@lru_cache(None)
def count(d,K):
    r=3-d
    return [falling(K-2*d-r,r-g) for g in range(r+1)],falling(K-2*d,r)

def images(col,d,g):
    out=Counter()
    S=list(range(d+1,4))
    for sub in combinations(S,g):
        for targets in permutations(S,g):
            mapping={k:k+3 for k in S}
            mapping.update(zip(sub,targets))
            for v,a in col:
                img=tuple((1 if x>0 else -1)*mapping.get(abs(x),abs(x)) for x in v)
                out[img]+=a
    return tuple((v,x) for v,x in out.items() if x)

def matched(blocks):
    for k,(d,rows) in enumerate(blocks):
        for j,col in enumerate(rows):
            columns=[images(col,d,g) for g in range(4-d)]
            for i,row in enumerate(rows[:j+1]):
                coef={}
                for g,column in enumerate(columns):
                    for w,a in entry(row,column,d,True).items():
                        if w not in coef:coef[w]=[0]*(4-d)
                        coef[w][g]=a
                yield k,i,j,coef
