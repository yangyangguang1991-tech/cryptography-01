"""Independent eight-bit check by branching on the prefix order and counting seven-bit face intersections."""
if not __debug__:
    raise RuntimeError('Run without Python optimization')

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import json
import numpy as np

root=Path(__file__).resolve().parent
n=8
size=1<<n
prefix=[tuple((x&((1<<k)-1)).bit_count() for k in range(1,n+1)) for x in range(size)]
up=[sum(1<<y for y in range(size) if all(a<=b for a,b in zip(prefix[x],prefix[y]))) for x in range(size)]
down=[sum(1<<y for y in range(size) if up[y]>>x&1) for x in range(size)]
order=sorted(range(size),key=lambda x:(-min(up[x].bit_count(),down[x].bit_count()),x))
full=(1<<size)-1
def visit(yes,no,k=0):
    a,b=yes.bit_count(),no.bit_count()
    if max(a,b)>128:return
    if a==128:yield yes;return
    if b==128:yield full^no;return
    used=yes|no
    while used>>order[k]&1:k+=1
    x=order[k]
    yield from visit(yes|up[x],no,k+1)
    yield from visit(yes,no|down[x],k+1)

face_lists=[[] for _ in range(8)]
for kept in range(128):
    bucket={}
    for x in range(128):
        key=x&kept
        bucket[key]=bucket.get(key,0)|(1<<x)
    face_lists[kept.bit_count()].extend(bucket.values())
faces=[(f,f.bit_count()) for group in face_lists for f in group]
cuts=np.cumsum([0]+[len(group) for group in face_lists])[:-1]
cache={}
def subtable(mask):
    if mask not in cache:
        sums=np.fromiter((2*(mask&f).bit_count()-s for f,s in faces),dtype=np.int16,count=len(faces))
        cache[mask]=(sums,np.add.reduceat(abs(sums),cuts,dtype=np.int32))
    return cache[mask]

def complement_mask(mask):
    # The truth table of -f(-x) is the complement of the bit-reversed table.
    v=int(format(mask,'0256b')[::-1],2)
    return full ^ v

def checked():
    doc=json.loads((root/'erasure-eight.json').read_bytes())
    winners=[tuple(v['a']) for v in doc['degree_eight_envelope']]
    lookup={v:i for i,v in enumerate(winners)}
    all_counts,odd_counts=Counter(),Counter()
    odd_total=0
    best_odd_by_witness=[None]*len(winners)
    scores=[Fraction(row['wins_at_p']) for row in doc['degree_eight_envelope']]
    integer_weights=[]
    for p in scores:
        u=(p/(1-p)).numerator;v=(p/(1-p)).denominator
        integer_weights.append([u**k*v**(8-k) for k in range(9)])
    def consume(batch):
        nonlocal odd_total
        low=[subtable(x&((1<<128)-1)) for x in batch]
        high=[subtable(x>>128) for x in batch]
        hidden=np.add.reduceat(abs(np.stack([v[0] for v in low])+np.stack([v[0] for v in high])),cuts,axis=1,dtype=np.int32)
        given=np.stack([a[1]+b[1] for a,b in zip(low,high)])
        results=np.zeros((len(batch),9),dtype=np.int32)
        results[:,:8]+=hidden;results[:,1:]+=given
        for raw,mask in zip(results.tolist(),batch):
            v=tuple(raw)
            all_counts[v]+=1
            if complement_mask(mask)==mask:
                odd_total+=1
                odd_counts[v]+=1
                for j,weights in enumerate(integer_weights):
                    val=sum(a*b for a,b in zip(v,weights))
                    if best_odd_by_witness[j] is None or val>best_odd_by_witness[j]:
                        best_odd_by_witness[j]=val
    batch=[]
    for mask in visit(0,0):
        batch.append(mask)
        if len(batch)==192:
            consume(batch);batch=[]
    if batch:consume(batch)
    assert sum(all_counts.values())==222132 and len(all_counts)==56257 and odd_total==2470
    # Integer Bernstein coefficients for A-B on x=p/(1-p) in [0,1], scaled
    # by 8! to avoid fractions. Bisection uses the interval endpoints directly.
    def transform(x0,x1,den):
        # Coefficient of t^j in ((x0+x1*t)/(den*(1+t)))^k (1+t)^8.
        return np.array([[sum(comb(k,r)*x0**(k-r)*x1**r*comb(8-k,j-r)
            for r in range(max(0,j+k-8),min(k,j)+1))*den**(8-k) for j in range(9)] for k in range(9)],dtype=np.int64)
    V=np.array(list(all_counts),dtype=np.int64)
    for lo,hi in ((0,1),(1,2)):
        T=transform(lo,hi,2)
        transformed=V@T
        assert np.logical_or.reduce([np.all(np.array(w,dtype=np.int64)@T>=transformed,axis=1) for w in winners]).all()
    for i,w in enumerate(winners):
        weights=integer_weights[i]
        pivot=sum(a*b for a,b in zip(w,weights))
        assert all(v==w or sum(a*b for a,b in zip(v,weights))<pivot for v in all_counts)
        assert (best_odd_by_witness[i]==pivot)==bool(odd_counts[w])
    oddV=np.array(list(odd_counts),dtype=np.int64)
    odd_winner=winners[1]
    odd_bound=True
    for lo,hi in ((0,1),(1,2)):
        trans=transform(lo,hi,2)
        odd_bound=odd_bound and bool((np.array(odd_winner)@trans>=oddV@trans).all())
    assert odd_bound, 'Second curve failed the odd-family comparison'
    weights=[9,8,7,6,6,5,4,4]
    dots=[sum(w*(2*(x>>i&1)-1) for i,w in enumerate(weights)) for x in range(256)]
    assert 0 not in dots
    assert sum(1<<x for x,d in enumerate(dots) if d>0)==int(doc['degree_eight_envelope'][1]['table'],16)
    return dict(total=sum(all_counts.values()),polynomials=len(all_counts),odd_shifted=odd_total,
        second_curve_bounds_all_odd=odd_bound,second_curve_weights=weights,
        attained=[dict(all_tables=all_counts[w],odd_tables=odd_counts[w],p=doc['degree_eight_envelope'][i]['wins_at_p'],
                       strict_over_all_odd=not bool(odd_counts[w])) for i,w in enumerate(winners)])

if __name__=='__main__':
    result=checked()
    (root/'independent-eight.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result),flush=True)
