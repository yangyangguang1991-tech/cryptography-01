"""Exact eight-bit erasure envelope, by slicing shifted upsets and summing ternary faces."""
import json
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb, lcm
from pathlib import Path

import numpy as np

HERE=Path(__file__).resolve().parent


def extend(previous,n,balanced=False):
    size=1<<(n-1)
    half=size//2
    mask=(1<<half)-1
    buckets=defaultdict(list)
    for v in previous:
        buckets[v.bit_count()].append(v)
    for low in previous:
        hi_last=(low>>half)&mask
        possible=buckets[size-low.bit_count()] if balanced else previous
        for high in possible:
            if (low & ~high)==0 and (high & mask & ~hi_last)==0:
                yield low | (high<<size)


def profiles(masks,n):
    size=1<<n
    scores=defaultdict(int)
    levels=np.array([sum(x!=2 for x in face) for face in product(range(3),repeat=n)])
    indices=[np.flatnonzero(levels==k) for k in range(n+1)]
    def process(batch):
        data=np.frombuffer(b''.join(v.to_bytes(size//8,'little') for v in batch),dtype=np.uint8)
        bits=np.unpackbits(data,bitorder='little').reshape((len(batch),)+(2,)*n).astype(np.int16)
        a=2*bits-1
        for axis in range(1,n+1):
            a=np.concatenate((a,a.sum(axis=axis,dtype=np.int16,keepdims=True)),axis=axis)
        vals=np.abs(a.reshape(len(batch),-1))
        sums=np.stack([vals[:,cols].sum(axis=1,dtype=np.int32) for cols in indices],axis=1)
        for row,mask in zip(sums.tolist(),batch):
            scores.setdefault(tuple(row),mask)
    batch=[]
    total=0
    for mask in masks:
        total+=1
        batch.append(mask)
        if len(batch)==256:
            process(batch)
            batch=[]
    if batch: process(batch)
    return total,scores


def bernstein(poly):
    n=len(poly)-1
    den=lcm(*(comb(n,k) for k in range(n+1)))
    return tuple(sum(int(poly[k])*comb(j,k)*(den//comb(n,k)) for k in range(j+1)) for j in range(n+1))


def split(v):
    n=len(v)-1
    left=[v[0]<<n]
    right=[v[-1]<<n]
    for m in range(n-1,-1,-1):
        v=tuple(a+b for a,b in zip(v,v[1:]))
        left.append(v[0]<<m)
        right.append(v[-1]<<m)
    return tuple(left),tuple(reversed(right))


def dominates(polys,depth=0):
    if any(min(v)>=0 for v in polys): return depth
    if depth>=18: raise AssertionError('Envelope candidate needs refinement')
    a,b=zip(*(split(v) for v in polys))
    return max(dominates(a,depth+1),dominates(b,depth+1))


def exact_eval(w,u,v):
    n=len(w)-1
    return sum(int(a)*u**i*v**(n-i) for i,a in enumerate(w))


def maj(m):
    return [comb(m,k)*sum(comb(k,j)*abs(2*sum(comb(m-k,z) for z in range(max(0,(m+1)//2-j),m-k+1))-(1<<(m-k))) for j in range(k+1)) for k in range(m+1)]


def run():
    tables=[0,2,3]
    layers=[len(tables)]
    for n in range(2,8):
        tables=list(extend(tables,n))
        layers.append(len(tables))
    n=8
    count,lookup=profiles(extend(tables,n,balanced=True),n)
    print('balanced, distinct',count,len(lookup),flush=True)
    values=sorted(lookup)
    rows=np.array(values,dtype=np.int64)
    # Rational sampling only identifies potential extremizers. The following
    # integer Bernstein pass certifies them on the entire continuum.
    winners={}
    for u in range(1,502):
        x=u/502.
        v=rows@(x**np.arange(n+1))
        best=float(v.max())
        near=np.flatnonzero(v>=best-5e-9)
        exact=[exact_eval(values[t],u,502) for t in near]
        peak=max(exact)
        indices=[int(t) for t,score in zip(near,exact) if score==peak]
        if len(indices)==1:
            winners.setdefault(indices[0],(u,502))
    order=list(winners)
    B=np.array([bernstein(w) for w in values],dtype=np.int64)
    covered=np.zeros(len(values),dtype=bool)
    for i in order: covered |= (B[i]>=B).all(axis=1)
    depth=0
    for j in np.flatnonzero(~covered):
        diffs=[tuple(map(int,B[i]-B[j])) for i in order]
        depth=max(depth,dominates(diffs))
    active=[]
    for i in order:
        u,v=winners[i]
        target=exact_eval(values[i],u,v)
        assert all(j==i or exact_eval(w,u,v)<target for j,w in enumerate(values))
        active.append(dict(a=values[i],table=format(lookup[values[i]],'x'),wins_at_p=str(Fraction(u,u+v))))
    comparisons=[]
    for m in range(9,82,2):
        mcoef=maj(m)
        fails=None
        differences=[]
        for a in active:
            v=a['a']
            diff=[mcoef[k]-(1<<(m-n))*sum(v[j]*comb(m-n,k-j) for j in range(max(0,k-m+n),min(n,k)+1)) for k in range(m+1)]
            differences.append(diff)
            for num,den in [(x,128) for x in range(1,128)]+[(9999,10000)]:
                if exact_eval(diff,num,den)<0:
                    fails=dict(table=a['table'],at_p=str(Fraction(num,num+den)))
                    break
            if fails: break
        if fails: comparisons.append(dict(m=m,strict_failure=fails))
        else:
            comparisons.append(dict(m=m,dominates=True,max_subdivision=max(dominates([bernstein(d)]) for d in differences)))
            break
    assert comparisons[-1].get('dominates')
    return dict(n=n,all_shifted_counts=layers,balanced_shifted=count,different_polynomials=len(values),
                degree_eight_envelope=active,subdivision_depth=depth,majority=comparisons)


if __name__=='__main__':
    result=run()
    print(json.dumps(result),flush=True)
    (HERE/'erasure-eight.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
