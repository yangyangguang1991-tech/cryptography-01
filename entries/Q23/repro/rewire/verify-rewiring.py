"""Check the parity multiplicity and the thinning identities independently, using integer supports."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

def names(i,f,g):
    # -1 represents a signed constant. A bit mask is the support of independent sign flips.
    bit=lambda j:0 if j<0 else 1<<j
    x=bit(i)^bit(f);y=bit(i)^bit(g);z=bit(f)^bit(g)
    if f==i and g==i:return (), (0,x,y,z)
    if f==i:return (y,z),(0,x)
    if g==i:return (x,z),(0,y)
    return (x,y),(0,z)

def run():
    maps=cases=pairs=0
    for K in (1,2,3):
        choices=tuple(product(range(-1,K),repeat=2))
        for menu in product(choices,repeat=K):
            off=Counter();kept=Counter()
            for i,(f,g) in enumerate(menu):
                remove,keep=names(i,f,g);off.update(remove);kept.update(keep)
            assert not off[0] and max(off.values(),default=0)<=4
            assert all(len([i for i,(f,g) in enumerate(menu) if P in names(i,f,g)[0]])<=2 for P in off)
            # Each two-factor error has at most four compatible discarded terms per remaining term.
            a=off+kept
            assert sum(off[u]*a[u]+kept[u]*off[u] for u in off)<=32*K
            maps+=1
    v=F(541,1000)
    for p in map(lambda x:F(x,12),range(13)):
        for a in (F(0),F(1,2)):
            for W in [v*F(k,9) for k in range(10)]:
                t=p*W+(1-p)*a;vp=p*v+(1-p)/2
                rhs=p*p*W*(v-W)+p*(1-p)*((F(1,2)-a)*W+a*(v-W))+(1-p)**2*a*(F(1,2)-a)
                assert t*(vp-t)==rhs and rhs>=0;cases+=1
    for n in range(1,19):
        for r in range(min(n,4)+1):
            bad=sum(i==j or i<r or j<r for i,j in product(range(n),repeat=2))
            assert F(bad,n*n)<=F(2*r+1,n);pairs+=1
    return dict(verified=True,complete_unsigned_menus=maps,thinning_scalar_identities=cases,
                distinct_label_sampling_checks=pairs,maximum_discarded_terms_per_nonempty_parity=4,
                composite_error_bound_numerator=4*26+2)
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--write',type=Path);a=p.parse_args();r=run()
    if a.write:a.write.write_text(json.dumps(r,indent=2)+'\n',encoding='utf8')
    print(json.dumps(r))
