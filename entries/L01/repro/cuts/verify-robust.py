"""Compare an exact mass-expanded matching and a vertex program, then reconstruct the full conditional tables."""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import product
from pathlib import Path
import json,random

def value(atoms,dims,n,D):
    by_s=[[i for i,(s,a,w) in enumerate(atoms) if s==t] for t in (0,1)]
    def demand(i,k):
        a,b=atoms[i][1],atoms[k][1]
        if a==b:return D
        return D-n if any(u==v for u,v in zip(a,b)) else 0
    a0,a1=by_s
    l=[i for i in a1 for j in range(atoms[i][2])]
    r=[i for i in a0 for j in range(atoms[i][2])]
    @lru_cache(None)
    def dual(t,mask):
        if t==len(l):return 0
        opts=[dual(t+1,mask)]
        for j,k in enumerate(r):
            d=demand(l[t],k)
            if d and not mask>>j&1:opts.append(d+dual(t+1,mask|1<<j))
        return max(opts)
    optimum=dual(0,0);total=sum(e[2] for e in atoms)
    low=D*total+1;primal=None
    for u1 in product(range(D+1),repeat=len(a1)):
        loss=dict(zip(a1,u1))
        for k in a0:loss[k]=max([0]+[demand(i,k)-loss[i] for i in a1])
        cost=sum(loss[i]*w for i,(_,_,w) in enumerate(atoms))
        if cost<low:low=cost;primal=loss
    assert low==optimum
    t={(s,a):D-primal[i] for i,(s,a,w) in enumerate(atoms)}
    inputs=list(product(*(range(d) for d in dims)))
    marg={}
    for j,d in enumerate(dims):
        for x in range(d):
            domain=[a for a in inputs if a[j]==x]
            h=max(t.get((1,a),0) for a in domain)
            for a in domain:marg[j,a]=max(t.get((1,a),0),h-n)
            assert max(marg[j,a] for a in domain)-min(marg[j,a] for a in domain)<=n
    achieved=0
    for s,a,w in atoms:
        hits=sum(all(int(u<marg[j,a])==s for j in range(len(dims))) for u in range(D))
        assert hits>=t[s,a];achieved+=w*hits
    assert achieved==D*total-optimum
    return achieved

def main():
    rng=random.Random(5973);D=4;cases=exact=concave=0;nonlinear=None
    for dims in ((2,2),(2,2,1),(1,3),(2,1,2)):
        u=list(product(*(range(d) for d in dims)))
        for it in range(35):
            atoms=[]
            for a in u:
                s0=rng.randrange(2)
                for s in (0,1):
                    w=rng.choice((0,1,1,2))
                    if w and (it%3 or s==s0):atoms.append((s,a,w))
            if not atoms:continue
            values=[value(atoms,dims,n,D) for n in range(D+1)]
            total=sum(w for s,a,w in atoms)
            assert values[-1]==D*sum(max([w for s,b,w in atoms if b==a]+[0]) for a in u)
            for n in range(D+1):
                assert values[n]*D<=values[0]*D+n*(total*D-values[0])
            assert all(values[n+1]-values[n]>=values[n+2]-values[n+1]>=0 for n in range(D-1))
            if len({a for s,a,w in atoms})==len(atoms):
                assert all(values[n]*D==values[0]*D+n*(total*D-values[0]) for n in range(D+1));exact+=1
            if any(values[i]*D!=values[0]*(D-i)+values[-1]*i for i in range(1,D)):
                concave+=1
                if nonlinear is None:nonlinear=dict(atoms=atoms,values=values,denominator=D*total)
            cases+=1
    xor=[(a[0]^a[1],a,1) for a in product((0,1),repeat=2)]
    assert [value(xor,(2,2),n,D) for n in range(D+1)]==[2*D+2*n for n in range(D+1)]
    obj=dict(verified=True,source_tables=cases,parameter_values=D+1,complete_primal_dual_comparisons=cases*(D+1),
             deterministic_secret_sources=exact,positive_curvature_examples=concave,curvature_witness=nonlinear,
             sharp_universal_advantage="epsilon/2")
    p=ArgumentParser();p.add_argument('--write',type=Path);args=p.parse_args()
    if args.write:args.write.write_text(json.dumps(obj,indent=2)+'\n',encoding='utf8')
    print(json.dumps(obj))
if __name__=='__main__':main()
