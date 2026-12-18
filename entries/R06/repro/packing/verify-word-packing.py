"""Independently enumerate Eve records for every length-two Alice codebook."""
from itertools import product,combinations
from pathlib import Path
from collections import Counter
import json

root=Path(__file__).resolve().parent
letters=tuple(range(4))
def label(x,y):
    if max(x,y)<2:return x^y
    if x==y:return x-2
    if min(x,y)>=2:return None
    return 2+4*x+y

def nonzero(li):return all(v is not None for v in li)
def weight_power(x,y):return int((x<2)!=(y<2))

local={}
for x,y in product(letters,repeat=2):
    available={label(x,j) for j in letters}-{None}
    choices={xx for xx in letters if label(xx,y) in available}
    assert len(choices)<=2 and (not choices or x in choices)
    local[(x,y)]=choices
switches=0
for i,j,k,l in product(letters,repeat=4):
    z=label(i,j)
    if z is None or label(k,l)!=z:continue
    assert label(i,l) is not None and label(k,j) is not None
    assert weight_power(i,j)+weight_power(k,l)<=weight_power(i,l)+weight_power(k,j)
    switches+=1

words=list(product(letters,repeat=2))
records={}
for u,v in product(range(16),repeat=2):
    z=tuple(label(i,j) for i,j in zip(words[u],words[v]))
    if nonzero(z):records[u,v]=z
available=[{z for (i,j),z in records.items() if i==u} for u in range(16)]
other={}
for u,v in product(range(16),repeat=2):
    alternative={i for i in range(16) if i!=u and records.get((i,v)) in available[u]}
    direct={i for i in range(16) if i!=u and all(a in local[x,y]
            for a,x,y in zip(words[i],words[u],words[v]))}
    assert alternative==direct
    other[u,v]=sum(1<<i for i in alternative)

bad_triples=[sum(1<<i for i in c) for c in combinations(range(16),3)
             if all(len({words[i][k] for i in c})<3 for k in range(2))]
hist=Counter();small=Counter();rects=0
for mask in range(1,1<<16):
    size=mask.bit_count()
    is_hash=all(mask&trip!=trip for trip in bad_triples)
    if not is_hash and size>4:continue
    code=[u for u in range(16) if mask>>u&1]
    if size<=4:
        full=any(len({words[i][k] for i in code})==4 for k in range(2))
        if full:assert size==4 and is_hash
        small['injective_coordinate' if full else 'all_coordinate_alphabets_proper']+=1
    if is_hash:
        hist[size]+=1
        for u in code:
            for v in range(16):
                assert (mask&other[u,v]).bit_count()<=1
                rects+=1
report=dict(local_switch_relations=switches,
            two_copy_Eve_cells=len(records),nonempty_codebooks=2**16-1,
            all_small_codebooks=dict(sorted(small.items())),small_total=sum(small.values()),
            all_3_perfect_hash_codebooks={str(k):v for k,v in sorted(hist.items())},
            exact_cross_cell_list_checks=rects,classified_hash_codebooks=sum(hist.values()))
(root/'word-packing-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
print(json.dumps(report))
