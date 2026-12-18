"""Average over injections excluding only the currently chosen marks."""
from itertools import combinations,permutations
from functools import lru_cache
from mobius import moment
from math import perm
from collections import defaultdict
@lru_cache(None)
def patterns(d):
    pp=[]
    for r in range(4):
        for sub in combinations(range(1,4),r):
            for vals in permutations(range(1,4),r):
                if any(x<=d and y<=d and x!=y for x,y in zip(sub,vals)):continue
                s=sum(x==y and x<=d for x,y in zip(sub,vals))
                q=6-r-2*d+s
                mapping=[0,4,5,6]
                for x,y in zip(sub,vals):mapping[x]=y
                pp.append(((-1)**(d-s),s,q,mapping))
    return pp
@lru_cache(None)
def count(d,K):
    return [sgn*perm(K-2*d+s,q) for sgn,s,q,mapping in patterns(d)],perm(K-d,3-d)**2
def matched(blocks):
    for k,(d,rows) in enumerate(blocks):
        maps=patterns(d)
        for j,col in enumerate(rows):
            for i,row in enumerate(rows[:j+1]):
                out=defaultdict(lambda:[0]*len(maps))
                for u,a in row:
                    for v,b in col:
                        for l,(_,s,q,idx) in enumerate(maps):
                            w,g=moment(u[::-1]+tuple(idx[z] if z>0 else -idx[-z] for z in v))
                            if g:out[w][l]+=a*b*g
                yield k,i,j,{w:v for w,v in out.items() if any(v)}
