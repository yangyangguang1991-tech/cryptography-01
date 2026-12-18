"""Verify label-rectangle packing and the strict GGK threshold without square roots."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

root=Path(__file__).resolve().parent
maps=[p for p in product((0,1,2),repeat=4) if 0 in p and 1 in p]
perms=({0:0,1:1,2:2},{0:1,1:0,3:3})
weights=[([1,1,1,1],[1,1,1,1],1),
         ([1,4,2,7],[8,2,5,3],F(13,12)),
         ([F(1,7),1,0,4],[5,1,F(2,9),1],F(3,2))]
count=0;equalities=0;checks=0
for a,b in product(maps,repeat=2):
    rects=[[],[]]
    for perm in perms:
        ic=[[i for i,j in perm.items() if a[i]==k==b[j]] for k in (0,1)]
        jc=[[perm[i] for i in idx] for idx in ic]
        for k in (0,1):
            cells=set(product(ic[k],jc[1-k]))
            assert all(a[i]==k and b[j]==1-k and (min(i,j)<2 or i==j) for i,j in cells)
            rects[k].append(cells)
    assert all(not (u&v) for u,v in rects)
    count+=1
    for r,s,v in weights:
        right=[0,0];correct=[[0,0],[0,0]]
        for i,j in product(range(4),repeat=2):
            if max(a[i],b[j])==2 or i>=2 and j>=2 and i!=j:continue
            m=r[i]*s[j]
            if (i<2)!=(j<2):m*=v
            if a[i]!=b[j]:right[a[i]]+=m
            elif i<2 and j<2:correct[i^j][a[i]]+=m
            elif i==j:correct[i-2][a[i]]+=m
        f,g=(z[0]*z[1] for z in correct)
        gap=right[0]*right[1]-f-g
        assert gap>=0 and gap*gap>=4*f*g
        equalities+=int(gap*gap==4*f*g and right[0]*right[1]>0)
        checks+=1
report=dict(assignment_pairs=count,weighted_exact_inequalities=checks,
            nonzero_saturated_tests=equalities,one_copy_GGK_positive='a < sqrt(2)/8')
(root/'single-filter-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
print(json.dumps(report))
