"""Exact minimax LP vertices and independent enumeration of the hidden first-zero protocol."""
from argparse import ArgumentParser
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,product
from math import prod
from pathlib import Path
import json

def solve(rows,rhs):
    a=[list(map(F,row))+[F(b)] for row,b in zip(rows,rhs)]
    for i in range(len(a)):
        pos=next((j for j in range(i,len(a)) if a[j][i]),None)
        if pos is None:return
        a[i],a[pos]=a[pos],a[i]
        u=a[i][i];a[i]=[x/u for x in a[i]]
        for j,row in enumerate(a):
            if i!=j:
                u=row[i];a[j]=[x-u*y for x,y in zip(row,a[i])]
    return [row[-1] for row in a]

def optimization(payoff):
    n=len(payoff[0]);constraints=[[int(j==i) for j in range(n)]+[0] for i in range(n)]
    constraints += [list(row)+[-1] for row in payoff]
    best=F(-1);weights=None
    for boundary in combinations(constraints,n):
        z=solve([[1]*n+[0],*boundary],[1]+[0]*n)
        if z and all(sum(a*b for a,b in zip(row,z))>=0 for row in constraints) and z[-1]>best:
            best=z[-1];weights=z[:-1]
    assert weights is not None
    return best,weights

def check(m,fam,qs,vs):
    payoff=[tuple(int(bool(A&(1<<i))) for i in range(m)) for A in fam]
    p,weights=optimization(payoff)
    complement=[[1-row[i] for row in payoff] for i in range(m)]
    dual,pi=optimization(complement)
    assert p+dual==1
    cases=0
    for v in vs:
        for q in qs:
            # Under null, maximize over a separate response for each possible challenge time.
            fail_branch=[[F(0) for A in fam] for h in range(v)]
            none=F(0)
            for labels in product(range(m),repeat=v):
                mass=prod(weights[i] for i in labels)
                if not mass:continue
                for bits in product((0,1),repeat=v):
                    pat=mass*q**sum(bits)*(1-q)**(v-sum(bits))
                    if 0 not in bits:none+=pat;continue
                    k=bits.index(0)
                    for j,A in enumerate(fam):
                        if not (A&(1<<labels[k])) and all(bits[k+1:]):fail_branch[k][j]+=pat
            worst=none+sum(max(row) for row in fail_branch)
            assert worst==q**v+v*(1-q)*q**(v-1)*(1-p)
            cases+=1
    return cases,str(1/p)

def run():
    count=0;families=0
    for m in (2,3):
        proper=list(range(1,2**m-1))
        for code in range(1,1<<len(proper)):
            fam=[a for j,a in enumerate(proper) if code & (1<<j)]
            if any(a&b in (a,b) for a,b in combinations(fam,2)):continue
            n,_=check(m,fam,[F(1,3),F(1,2),F(3,4)],(1,2,3))
            families+=1;count+=n
    n,tf=check(4,[3,5,6,8],[F(1,2),F(2,3)],(1,2,3,4))
    assert tf=='5/2'
    from importlib import util
    spec=util.spec_from_file_location('height',Path(__file__).with_name('check-height.py'));height=util.module_from_spec(spec);spec.loader.exec_module(height)
    deep_spec=util.spec_from_file_location('cores',Path(__file__).with_name('check-deep.py'))
    cores=util.module_from_spec(deep_spec);deep_spec.loader.exec_module(cores)
    return dict(verified=True,deep_family_replay=cores.run(optimization),height_replay=height.run(),full_antichain_games=families+1,exact_query_curves_checked=count+n,
                nonintegral_transversal=tf,cheating_response='optimized separately for every first-zero index')
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--write',type=Path);a=p.parse_args();r=run()
    if a.write:a.write.write_text(json.dumps(r,indent=2)+'\n',encoding='utf8')
    print(json.dumps(r))
