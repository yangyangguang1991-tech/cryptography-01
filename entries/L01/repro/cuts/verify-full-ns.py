"""Solve the full binary-output no-signalling polytope by exact simplex; no graph or threshold constraints are used."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,random

def solve(dims,w):
    m=len(dims);inputs=list(product(*(range(d) for d in dims)));out=list(product((0,1),repeat=m))
    # Full correlators with a label for the observed inputs at each nonempty subset.
    sub=[tuple(j for j in range(m) if mask>>j&1) for mask in range(1,1<<m)]
    columns=[(J,z) for J in sub for z in product(*(range(dims[j]) for j in J))]
    n=len(columns)
    rows=[];cost=[0]*n
    for a in inputs:
        for b in out:
            sign=[(-1)**sum(b[j] for j in J) if all(a[j]==x for j,x in zip(J,z)) else 0 for J,z in columns]
            rows.append([-v for v in sign])
            if len(set(b))==1:
                for j,v in enumerate(sign):cost[j]+=w.get((b[0],a),0)*v
    h=len(rows)
    tab=[[F(x) for x in (v+[-x for x in v]+[int(j==i) for j in range(h)]+[1])] for i,v in enumerate(rows)]
    tab.append([F(x) for x in ([-x for x in cost]+cost+[0]*(h+1))])
    basic=list(range(2*n,2*n+h));pivots=0
    while True:
        enter=next((j for j,v in enumerate(tab[-1][:-1]) if v<0),None)
        if enter is None:break
        candidates=[i for i in range(h) if tab[i][enter]>0]
        leave=min(candidates,key=lambda i:(tab[i][-1]/tab[i][enter],basic[i]))
        scale=tab[leave][enter];pivot=[x/scale for x in tab[leave]]
        nz=[(j,v) for j,v in enumerate(pivot) if v]
        for i,row in enumerate(tab):
            if i==leave or not row[enter]:continue
            t=row[enter]
            for j,v in nz:row[j]-=t*v
        tab[leave]=pivot;basic[leave]=enter;pivots+=1
    x=[F() for _ in range(2*n+h)]
    for i,j in enumerate(basic):x[j]=tab[i][-1]
    corr=[x[i]-x[n+i] for i in range(n)];y=tab[-1][2*n:2*n+h]
    assert all(x>=0 for x in y)
    assert all(sum(y[i]*rows[i][j] for i in range(h))==cost[j] for j in range(n))
    assert sum(y)==sum(z*c for z,c in zip(corr,cost))==tab[-1][-1]
    boxes=[(1-sum(z*c for z,c in zip(row,corr)))/(1<<m) for row in rows]
    assert all(z>=0 for z in boxes)
    for i in range(len(inputs)):assert sum(boxes[(i<<m):((i+1)<<m)])==1
    # Check all individual and joint no-signalling marginals on reconstructed probabilities.
    for J in sub:
        seen={}
        for i,a in enumerate(inputs):
            marg={}
            for t,b in enumerate(out):
                k=tuple(b[j] for j in J);marg[k]=marg.get(k,F())+boxes[(i<<m)+t]
            key=tuple(a[j] for j in J)
            assert seen.setdefault(key,marg)==marg
    value=(sum(w.values())+sum(y))/(1<<m)
    best=max(sum(v for (s,a),v in w.items() if all((f[j]>>a[j])&1==s for j in range(m)))
             for f in product(*(range(1<<d) for d in dims)))
    assert value==best
    return dict(alphabets=dims,probability_positivity_constraints=h,independent_correlators=n,
                exact_pivots=pivots,value=str(value/sum(w.values())),largest_primal_denominator=max(z.denominator for z in boxes))
def main():
    rng=random.Random(807392);results=[]
    for dims,count in [((2,),2),((2,2),5),((2,3),4),((2,2,2),4),((2,2,1,1),1)]:
        for it in range(count):
            w={(s,a):(rng.randrange(5) if it else 1+int(all(x==s for x in a))) for s in (0,1)
               for a in product(*(range(d) for d in dims))}
            results.append(solve(dims,w))
    doc=dict(verified=True,exact_full_NS_programs=len(results),max_observers=max(len(k['alphabets']) for k in results),
             independently_verified_primal_and_dual=True,cases=results)
    p=ArgumentParser();p.add_argument('--write',type=Path);args=p.parse_args()
    if args.write:args.write.write_text(json.dumps(doc,indent=2)+'\n',encoding='utf8')
    print(json.dumps({k:v for k,v in doc.items() if k!='cases'}))
if __name__=='__main__':main()
