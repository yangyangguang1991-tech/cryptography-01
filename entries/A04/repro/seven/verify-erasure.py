"""Exhaust shifted balanced truth tables and certify domination by a larger majority on [0,1/2]."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
import json

def bit_indices(bits):
    while bits:
        b=bits&-bits
        yield b.bit_length()-1
        bits^=b

def profiles(n):
    d=1<<n
    xs=list(range(d))
    def prefix(x):
        return tuple((x&((1<<j)-1)).bit_count() for j in range(1,n+1))
    pre=list(map(prefix,xs))
    down=[sum(1<<y for y in xs if all(a<=b for a,b in zip(pre[y],pre[x]))) for x in xs]
    up=[sum(1<<y for y in xs if down[y]>>x&1) for x in xs]
    faces=[[] for _ in range(n+1)]
    for obs in xs:
        k=obs.bit_count()
        buckets={}
        for x in xs:buckets[x&obs]=buckets.get(x&obs,0)|(1<<x)
        faces[k].extend(buckets.values())
    winners={}
    count=0
    def process(bits):
        nonlocal count
        count+=1
        nums=tuple(sum(abs(2*(bits&face).bit_count()-(1<<(n-k))) for face in seq) for k,seq in enumerate(faces))
        winners[nums]=bits
    def rec(pos,und):
        a=pos.bit_count()
        if a>d//2 or a+und.bit_count()<d//2:return
        if a==d//2:
            process(pos);return
        if a+und.bit_count()==d//2:
            process(pos|und);return
        pivot=max(bit_indices(und),key=lambda i:min((down[i]&und).bit_count(),(up[i]&und).bit_count()))
        rec(pos,und&~down[pivot])
        rec(pos|(und&up[pivot]),und&~up[pivot])
    rec(0,(1<<d)-1)
    pareto=[]
    for k in sorted(winners,key=sum,reverse=True):
        if not any(all(u<=v for u,v in zip(k,j)) for j in pareto):pareto.append(k)
    return count,len(winners),pareto,winners

def basis(n,nums):
    b=[F(v,(1<<n)*comb(n,k)) for k,v in enumerate(nums)]
    return [sum(comb(k,j)*b[j] for j in range(k+1))/(1<<k) for k in range(n+1)]

@lru_cache(None)
def majority(N):
    def u(k):
        unknown=N-k
        return comb(N,k)*sum(comb(k,j)*abs(2*sum(comb(unknown,z) for z in range(max(0,(N+1)//2-j),unknown+1))-(1<<unknown)) for j in range(k+1))
    return basis(N,[u(k) for k in range(N+1)])

def elevate(b,N):
    n=len(b)-1
    return [sum(b[j]*comb(n,j)*comb(N-n,k-j) for j in range(max(0,k-(N-n)),min(n,k)+1))/comb(N,k) for k in range(N+1)]

def cover(d,level=0):
    if min(d)>=0:return level
    if d[0]<0 or d[-1]<0 or level==10:return None
    left=[d[0]];right=[d[-1]]
    while len(d)>1:
        d=[(x+y)/2 for x,y in zip(d,d[1:])]
        left.append(d[0]);right.append(d[-1])
    a=cover(left,level+1);b=cover(right[::-1],level+1)
    return None if a is None or b is None else max(a,b)

def run():
    rows=[]
    for n in (1,3,5,7):
        count,distinct,front,truth=profiles(n)
        accepted=[]
        for nums in front:
            b=basis(n,nums)
            for N in (3,5,7,9,11,15,21,31,51,81):
                if N<n:continue
                difference=[x-y for x,y in zip(majority(N),elevate(b,N))]
                depth=cover(difference)
                if depth is not None:
                    accepted.append(dict(profile=list(nums),example=hex(truth[nums]),comparison_majority=N,subdivision_depth=depth));break
            else:
                accepted.append(dict(profile=list(nums),example=hex(truth[nums]),comparison_majority=None))
        rows.append(dict(n=n,balanced_shifted_tables=count,distinct_profiles=distinct,pareto_profiles=accepted))
        print(n,count,distinct,len(accepted),[v['comparison_majority'] for v in accepted],flush=True)
    return rows

if __name__=='__main__':
    data=run()
    (Path(__file__).parent/'erasure-frontier.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
