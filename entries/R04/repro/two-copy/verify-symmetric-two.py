"""Exhaust the identical deterministic codebooks with an independent NumPy incidence table."""
from itertools import product
from math import isqrt
import json
from pathlib import Path
import numpy as np

root=Path(__file__).resolve().parent
D=1 << 29


def count(n):
    N=4**n
    limit=1<<N
    allmask=limit-1
    edges=[(i,j,0 if (i,j) in ((0,0),(1,1),(2,2)) else
            1 if (i,j) in ((0,1),(1,0),(3,3)) else 2+4*i+j)
           for i,j in product(range(4),repeat=2) if (i,j) not in ((2,3),(3,2))]
    words={}
    neighbors=[0]*N
    for cells in product(edges,repeat=n):
        i=j=0
        for a,b,z in cells: i=4*i+a; j=4*j+b
        word=tuple(z for a,b,z in cells)
        words.setdefault(word,[]).append((1<<i)|(1<<j))
        neighbors[i]|=1<<j
    subsets=np.arange(limit,dtype=np.int32)
    pop=np.array([m.bit_count() for m in range(limit)],dtype=np.uint8)
    # A record with no two vertex-disjoint edges has zero overlap on disjoint books.
    retained=[masks for masks in words.values() if any(not(a&b) for a in masks for b in masks)]
    values=np.array([sum(((subsets&mask)==mask).astype(np.uint8) for mask in masks)
                     for masks in retained],dtype=np.uint8)
    counts=np.array([pop[subsets&m] for m in neighbors])
    width=N//2
    half=(1<<width)-1
    subs=[np.array([x for x in range(1<<width) if (x&m)==x],dtype=np.int32) for m in range(1<<width)]
    maxval=9**n
    roots=np.array([isqrt(r*D*D) for r in range(maxval+1)],dtype=np.int64)
    uncertain=np.array([isqrt(r)**2!=r for r in range(maxval+1)],dtype=np.uint8)
    less=equal=above=0
    for A in range(1,limit):
        comp=allmask^A
        B=((subs[comp>>width][:,None]<<width) | subs[comp&half]).ravel()
        B=B[B>A]
        if not len(B): continue
        active=np.nonzero(values[:,A]*values[:,comp])[0]
        products=values[active,A,None]*values[active[:,None],B]
        lows=roots[products].sum(axis=0)
        nonintegral=uncertain[products].sum(axis=0)
        rows=[i for i in range(N) if A & (1<<i)]
        cross=counts[np.array(rows)[:,None],B].sum(axis=0,dtype=np.int64)*D
        positive=lows>cross
        equality=(lows==cross)&(nonintegral==0)
        negative=(~equality)&(lows+nonintegral.astype(np.int64)<=cross)
        # The per-term integer intervals decide every comparison for these sizes.
        assert np.all(positive|equality|negative)
        above+=int(positive.sum()); equal+=int(equality.sum()); less+=int(negative.sum())
    assert 2*(less+equal+above)==3**N-2*limit+1
    return dict(copies=n,unordered_nonempty_disjoint_pairs=less+equal+above,
                strictly_below=less,equal=equal,strictly_above=above)


if __name__=='__main__':
    records=[count(1),count(2)]
    assert [r['equal'] for r in records]==[6,4306]
    assert all(r['strictly_above']==0 for r in records)
    (root/'symmetric-two-checks.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf8')
    print(json.dumps(records),flush=True)
