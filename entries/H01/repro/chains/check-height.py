"""Directly enumerate the honest view distributions, with overlapping maximal positive inputs."""
from collections import Counter
from fractions import Fraction as F
from importlib import util
from itertools import product
from math import prod
from pathlib import Path
HERE=Path(__file__).resolve().parent
sp=util.spec_from_file_location('firstzero',HERE/'verify-nested.py');first=util.module_from_spec(sp);sp.loader.exec_module(first)

def run():
    m=3;v=2;q=F(1,2);games=0;comparable=0;multiple=0
    for code in range(1,128):
        fam=[s for s in range(1,8) if code & (1<<(s-1))]
        if any(s!=u and u!=t and s&u==s and u&t==u for s in fam for u in fam for t in fam):continue
        maximal=[s for s in fam if not any(s!=t and s&t==s for t in fam)]
        views={s:Counter() for s in fam};opt=[]
        for M in maximal:
            indices=[i for i in range(m) if M&(1<<i)]
            atoms=[s for s in fam if s!=M and s&M==s]
            pay=[[int(bool(a&(1<<i))) for i in indices] for a in (atoms or [M])]
            p,weights=first.optimization(pay);opt.append(q**v+v*(1-q)*q**(v-1)*(1-p))
            for s in [M]+atoms:
                header=F(1,sum((s&u)==s for u in maximal))
                for seq in product(range(len(indices)),repeat=v):
                    w=header*prod(weights[j] for j in seq)
                    for h,i in enumerate(seq):
                        if not (s&(1<<indices[i])):
                            views[s][M,seq,h,s]+=w*(1-q);w*=q
                    views[s][M,seq,v,None]+=w
        for s in fam:
            assert sum(views[s].values())==1
            for u in fam:
                if s==u or s&u!=u:continue
                k=sum(u&M==u for M in maximal)
                assert all(a<=k*q**(-v)*views[u][rec] for rec,a in views[s].items())
                comparable+=1
        assert q**v<=max(opt)<=1
        games+=1;multiple+=len(maximal)>1
    return dict(height_at_most_two_families=games,with_multiple_maxima=multiple,
                comparable_likelihood_tests=comparable,labels=m,queries=v)
