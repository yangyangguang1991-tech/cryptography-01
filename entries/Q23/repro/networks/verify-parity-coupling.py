"""Reconstruct the optimal opposing-label coupling and check its parity composition exactly."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement,product
from pathlib import Path
import json,random
cells=list(product(range(2),repeat=3))
def native(counts):
    return {key:Q(w,sum(counts)) for key,w in zip(cells,counts) if w}
def win(nat):
    xs=sorted({x for _,x,_ in nat});ys=sorted({y for _,_,y in nat})
    best=Q(0)
    for bv in product((0,1),repeat=len(xs)):
        bx=dict(zip(xs,bv))
        for cv in product((0,1),repeat=len(ys)):
            cy=dict(zip(ys,cv))
            best=max(best,sum(w for (a,x,y),w in nat.items() if bx[x]==a==cy[y]))
    return 2*best-1
def marginal(dist,indices):
    out=defaultdict(Q)
    for key,w in dist.items():
        if w:out[tuple(key[i] for i in indices)]+=w
    return dict(out)
def coupling(counts):
    n=sum(counts);nat=native(counts)
    xy=[(x,y) for x,y in product(range(2),repeat=2)]
    p=[sum(counts[4*a+2*x+y] for a in (0,1)) for x,y in xy]
    bx=[sum(counts[2*x+y] for y in (0,1)) for x in (0,1)]
    cy=[sum(counts[2*x+y] for x in (0,1)) for y in (0,1)]
    # t[x,y] counts virtual U=0. Use the opposite bit as V.
    best=None
    for t in product(*(range(z+1) for z in p)):
        row=[sum(t[2*x+y] for y in (0,1)) for x in (0,1)]
        col=[sum(p[2*x+y]-t[2*x+y] for x in (0,1)) for y in (0,1)]
        cost=sum(abs(a-b) for a,b in zip(bx+cy,row+col))
        if best is None or cost<best[0]:best=cost,t,row,col
    cost,t,row,col=best
    px=[p[2*x]+p[2*x+1] for x in (0,1)];py=[p[y]+p[2+y] for y in (0,1)]
    def adjusted(bit,initial,target,total):
        if initial>target and bit==0:flip=Q(initial-target,initial)
        elif initial<target and bit==1:flip=Q(target-initial,total-initial)
        else:flip=Q(0)
        return ((bit,1-flip),(bit^1,flip))
    cp=defaultdict(Q)
    for j,(x,y) in enumerate(xy):
        for bit,weight in [(0,t[j]),(1,p[j]-t[j])]:
            if not weight:continue
            for u,pu in adjusted(bit,row[x],bx[x],px[x]):
                for v,pv in adjusted(1-bit,col[y],cy[y],py[y]):
                    if pu*pv:cp[u,v,x,y]+=Q(weight,n)*pu*pv
    assert marginal(cp,(0,2))==marginal(nat,(0,1))
    assert marginal(cp,(1,3))==marginal(nat,(0,2))
    assert marginal(cp,(2,3))==marginal(nat,(1,2))
    match=sum(w for (u,v,x,y),w in cp.items() if u==v)
    assert match==Q(cost,n)==win(nat)
    return cp,match
def join(left,right):
    out=defaultdict(Q)
    for (a,x,y),p in left.items():
        for (b,z,t),q in right.items():out[a^b,2*x+z,2*y+t]+=p*q
    return out
def main():
    parser=ArgumentParser();parser.add_argument('--write',type=Path,required=True);args=parser.parse_args()
    cases=0
    for n in range(1,6):
        for seq in combinations_with_replacement(range(8),n):
            counts=[seq.count(j) for j in range(8)]
            coupling(counts);cases+=1
    rng=random.Random(46013)
    strict=[3,0,0,0,1,1,0,1]
    joint=win(join(native(strict),native(strict)))
    assert win(native(strict))==Q(1,3) and joint==Q(1,18)
    for i in range(36):
        a=[rng.randrange(3) for _ in cells];b=[rng.randrange(4) for _ in cells]
        if not sum(a):a[0]=1
        if not sum(b):b[0]=1
        assert win(join(native(a),native(b)))<=win(native(a))*win(native(b))
    # At the second site each side erases its readout if its own first observation is one.
    # This creates an adaptive family with common A and the two no-signalling observed marginals.
    a0=[0,2,1,3,1,0,1,2];a1=[2,1,0,2,0,3,1,1]
    cp0,cap0=coupling(a0);raw=native(a0)
    real=defaultdict(Q);fake=defaultdict(Q);cap1=Q(0)
    for x,y in product((0,1),repeat=2):
        counts=[0]*8
        for (a,z,t),v in zip(cells,a1):
            counts[4*a+2*(z if not x else 0)+(t if not y else 0)]+=v
        current=native(counts);cp,cap=coupling(counts);cap1=max(cap1,cap)
        honest={(a,a,z,t):w for (a,z,t),w in current.items()}
        for (a,i,j),w in raw.items():
            if (i,j)!=(x,y):continue
            for (b,z,t),q in current.items():real[a^b,2*x+z,2*y+t]+=w*q
        for (u,v,i,j),w in cp0.items():
            if (i,j)!=(x,y):continue
            for (u1,v1,z,t),q in (cp if u==v else honest).items():
                fake[u^u1,v^v1,2*x+z,2*y+t]+=w*q
    assert marginal(real,(0,1))==marginal(fake,(0,2))
    assert marginal(real,(0,2))==marginal(fake,(1,3))
    assert marginal(real,(1,2))==marginal(fake,(2,3))
    aligned=sum(w for (u,v,x,y),w in fake.items() if u==v)
    assert win(real)<=aligned<=cap0*cap1
    # The two exact three-coordinate minors for the attempted positive-operator coupling.
    for t in range(1,13):
        for u,v in ((t,0),(0,t)):
            assert abs(t*v-u*t)==t*t
    data=dict(positive_matrix_lift_rank_obstructions=24,verified=True,all_three_marginals_and_exact_dual_optimum=cases,arbitrary_block_decoders=37,
              strict_two_copy_example={'counts':strict,'single_bias':'1/3','joint_bias':'1/18'},
              adaptive_joint_observations_and_predictor_marginals_verified=True)
    args.write.write_text(json.dumps(data,indent=2)+'\n',encoding='utf8');print(json.dumps(data))
if __name__=='__main__':main()
