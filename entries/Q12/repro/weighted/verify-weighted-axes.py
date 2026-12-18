"""Check the signed-axis edge certificates with rational arithmetic, including the transition."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from pathlib import Path
import json

def states(weights):
    kinds=sorted(Counter(weights).items())
    for active in product(*(range(count+1) for _,count in kinds)):
        yield [w for (w,n),k in zip(kinds,active) for _ in range(k)]

def value(weights,positive,L):
    """Construct both end amplitudes directly and sum their ratios over open directions."""
    weights=tuple(map(F,weights))
    pos=Counter(map(F,positive))
    groups=Counter(weights)
    A=sum(weights)
    B=sum(w*w for w in weights)
    a=max(weights)
    u={w:L*w/(L+a-w) for w in groups}
    U=sum(u[w]*n for w,n in groups.items())
    mixed=U<L
    if mixed:
        all_mass=sum(u[w]*n for w,n in groups.items())
        mass=sum(k*u[w] for w,k in pos.items())
        m=2*mass-all_mass
    else:
        scalar=A+B/L
        factors={w:w/(scalar-w) for w in groups}
        total=sum(factors[w]*n for w,n in groups.items())
        assert total<=1
    accum=[]
    for positive_side in (True,False):
        active=pos if positive_side else groups-pos
        if not active:
            accum.append(F(0))
            continue
        if mixed:
            here=L+(m if positive_side else -m)
            other=lambda w:2*(L+u[w])-here
        else:
            here=sum(factors[w]*n for w,n in active.items())
            other=lambda w:total-here+factors[w]
        out=F(0)
        for w,n in active.items():
            back=other(w)
            assert here>0 and back>0 and (back/here)*(here/back)==1
            out+=n*w*(1+back/here)
        accum.append(out)
    if mixed:
        h=(accum[0]+accum[1])/2-A
        z=(accum[0]-accum[1])/2
        assert L*h+m*z==sum(w*u[w] for w in weights)
        assert z*(z-m)<=0
    else:
        assert max(accum)<=scalar
        h,z=scalar-A,F(0)
    assert L*h+z*z<=B
    return h,z,("interior" if mixed else "boundary" if U==L else "scalar")

def join_checks():
    import numpy as np
    I=np.eye(2)
    X=np.array([[0,1],[1,0]],dtype=complex)
    Z=np.diag([1.,-1.])
    Y=1j*X@Z
    kron=np.kron
    refs=[kron(X,I),kron(Y,I),kron(Z,X),kron(Z,Y)]
    bob=[X,(3*X+4*Z)/5,Y,-Y]
    weights=np.array([1.,2.,4.,9.])/16
    t=0
    for angles in product(range(2),repeat=4):
        char=[(3*Z+4*X)/5 if j else Y for j in angles]
        projectors=[]
        for i in range(4):
            r,b,c=refs[i],bob[i],char[i]
            both=(np.eye(16)+kron(kron(r,b),I))@(np.eye(16)+kron(kron(r,I),c))/4
            assert np.linalg.norm(both@both-both)<1e-11
            projectors.append(both)
        top=lambda A: np.linalg.eigvalsh(A)[-1]
        diag=[]
        for group in ((0,1),(2,3)):
            diag.append(2*top(sum(weights[i]*projectors[i] for i in group))-sum(weights[i] for i in group))
        for i,j in product((0,1),(2,3)):
            assert np.linalg.norm(projectors[i]@projectors[j]@projectors[i]-projectors[i]/4)<1e-11
        assert 2*top(sum(w*A for w,A in zip(weights,projectors)))-1<=max(diag)+1e-11
        t+=1
    return t

def check():
    groupchecks=Counter()
    for n in range(1,7):
        for weights in combinations_with_replacement((1,2,3),n):
            for L in map(F,(2,5,8,12,17)):
                for positive in states(weights):
                    h,z,tag=value(weights,positive,L)
                    groupchecks[tag]+=1
    cases={}
    for name,L,blocks in [
        ("three_four_five",F(10),[(3,),(4,)]),
        ("exact_transition",F(8),[(1,)*8,(1,)*5,(1,)*3]),
        ("mixed_branches",F(10),[(1,)*12,(2,3)]),
        ("seventy_eight_keys",F(18),[(1,)*24,(1,)*27,(1,)*25,(1,2)]),
    ]:
        P=sum(sum(t) for t in blocks)
        assert L**2==4*sum(w*w for t in blocks for w in t)
        answers=[]
        for block in blocks:
            answers.append(set(value(block,p,L)[:2] for p in states(block)))
        count=0
        for result in product(*answers):
            h=sum(t[0] for t in result)
            norm2=sum(t[1]**2 for t in result)
            # Largest Bloch eigenvalue <= P+L/2, checked by squaring the positive RHS.
            assert L/2-h>=0 and norm2<=(L/2-h)**2
            count+=1
        cases[name]=dict(keys=sum(map(len,blocks)),prior_weight_sum=P,
                         graph_bound_bias=str(L/(2*P)),distinct_vertex_tuples=count)
    assert all(groupchecks[key]>0 for key in ("interior","boundary","scalar"))
    return dict(verified=True,group_vertices=sum(groupchecks.values()),split_cases=dict(groupchecks),
                tensor_examples=cases,physical_join_examples=join_checks())

if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--write",type=Path)
    args=parser.parse_args()
    result=check()
    if args.write:
        args.write.write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")
    print(json.dumps(result))
