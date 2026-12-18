"""Repeat the weighted bound with integer enclosures and direct Hermitian edge matrices."""
from argparse import ArgumentParser
from fractions import Fraction as F
from importlib import util
from itertools import combinations
from math import isqrt
from pathlib import Path
import json
import numpy as np

here=Path(__file__).resolve().parent
spec=util.spec_from_file_location("graph",here/"verify-local-graph.py")
graph=util.module_from_spec(spec)
spec.loader.exec_module(graph)
S=10**13

def intervals(N,p):
    total=sum(p)
    rad=4*sum(a*a for a in p)*S*S
    low=isqrt(rad)
    high=low+(low*low!=rad)
    def ev(i,u,L,upper):
        mass=sum(u[j] for j in N[i])
        squares=sum(u[j]**2 for j in N[i])
        den=(L+mass)**2-squares
        nom=p[i]*S*L*(L+mass)
        return (nom+den-1)//den if upper else nom//den
    lo=[0]*len(p)
    hi=[a*S for a in p]
    for _ in range(1200):
        ll=[ev(i,hi,low,False) for i in range(len(p))]
        hh=[ev(i,lo,high,True) for i in range(len(p))]
        assert all(x<=y<=z<=w for x,y,z,w in zip(lo,ll,hh,hi))
        if lo==ll and hi==hh:
            break
        lo,hi=ll,hh
    assert max(y-x for x,y in zip(lo,hi))<=80
    vertex=[]
    negative=0
    for i,a in enumerate(p):
        local=sum(hi[j]**2 for j in N[i])
        vertex.append(a*a-F(hi[i]**2,S**2)-F(hi[i]*local,S**2*(low+sum(lo[j] for j in N[i]))))
        upper=a*a-F(lo[i]**2,S**2)-F(lo[i]*sum(lo[j]**2 for j in N[i]),S**2*(high+sum(hi[j] for j in N[i])))
        negative+=int(upper<0)
    edge_lower=F(0)
    for i,hood in enumerate(N):
        for j in hood:
            if j<=i:
                continue
            ti=F(high+p[i]*S+hi[i],low+sum(lo[k] for k in hood))
            tj=F(high+p[j]*S+hi[j],low+sum(lo[k] for k in N[j]))
            bracket=p[i]+p[j]+F(lo[i]+lo[j],S)-ti*F(hi[j],S)-tj*F(hi[i],S)
            assert bracket>0
            edge_lower+=F(lo[i]*lo[j],high**2)*bracket
    gap=sum(vertex)*F(S,high)
    assert gap>0 if any(N) else gap==0
    # Both independent sums use lower enclosures of the same homogeneous quantity.
    assert abs(edge_lower-gap)<=F(1+sum(p),10**8)
    gap=max(gap,edge_lower)
    pairs=sum(hi[i]*hi[j] for i,j in combinations(range(len(p)),2))
    stars=sum(hi[i]*sum(hi[j]*hi[k] for j,k in combinations(hood,2)) for i,hood in enumerate(N))
    slope=F(2*pairs,low*S)+F(4*stars,low*low*S)
    allowance=gap/slope if slope else F(0)
    return lo,hi,gap/total,allowance,negative

def direct(N,p,u,gap):
    p=np.asarray(p,dtype=float)
    total=sum(p)
    lam=2*np.linalg.norm(p)
    n=len(p)
    nom=graph.menus(N)
    I=np.eye(2**n)
    count=nonexact=0
    for deform in ([False,True] if n>=2 else [False]):
        matrices=nom.copy()
        if deform:
            sign=np.diag([(-1)**((x&3).bit_count()) for x in range(2**n)])
            beta=1/71
            matrices[0]=((1-beta**2)*nom[0]+2j*beta*sign@nom[0])/(1+beta**2)
        err=np.zeros((n,n))
        for i,j in combinations(range(n),2):
            eta=1 if j in N[i] else -1
            err[i,j]=err[j,i]=np.linalg.norm(matrices[i]@matrices[j]-eta*matrices[j]@matrices[i],2)/2
        assert (err.max()>0.001) if deform else (err.max()<1e-12)
        d=sum(u[i]*u[j]*err[i,j] for i,j in combinations(range(n),2))
        local=sum(u[i]*sum(u[j]*u[k]*err[j,k] for j,k in combinations(hood,2)) for i,hood in enumerate(N))
        bound=total+lam/2-total*float(gap)+2*d/lam+4*local/lam**2
        for x in range(2**n):
            X=[a*(-1)**((x & ~(1<<i)).bit_count()) for i,a in enumerate(matrices)]
            H=np.zeros((2**n,2**n),dtype=complex)
            for i,hood in enumerate(N):
                P=(I+X[i])/2
                T=sum((u[j]*X[j] for j in hood),start=0*I)
                J=(T+X[i]@T@X[i])/2
                L=lam+sum(u[j] for j in hood)
                A=np.linalg.solve(L*I+J,L*I-J)
                H+=p[i]*(P+P@A@P)
            assert np.linalg.eigvalsh(H)[-1]<=bound+1e-8
            count+=1
            nonexact+=int(deform)
    return count,nonexact

def decimal_floor(z):
    return str(F((z*10**10).__floor__(),10**10))

def check():
    total=neg=vertices=perturbed=0
    casecount=0
    for n in range(1,6):
        pairs=list(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            N=graph.graph(n,[e for j,e in enumerate(pairs) if mask>>j&1])
            if any(N[i]&N[j] for i,j in pairs if j in N[i]):
                continue
            total+=1
            for p in ([i+1 for i in range(n)], [31]+[1]*(n-1), [1+(i*7+mask)%13 for i in range(n)]):
                lo,hi,gap,_,negative=intervals(N,p)
                casecount+=1
                neg+=int(negative>0)
                if n<=3 or (n==4 and mask%13==3):
                    hits,near=direct(N,p,(np.array(lo)+np.array(hi))/(2*S),gap)
                    vertices+=hits
                    perturbed+=near
    ex={}
    for name,N,p in [
        ("cycle_65",graph.cycle(65),[1+(19*i)%37 for i in range(65)]),
        ("uneven_star",graph.graph(80,[(0,j) for j in range(1,80)]),[1]+[5+i%7 for i in range(79)]),
        ("complete_bipartite",graph.multipartite([19,26]),[1+(17*i)%29 for i in range(45)])]:
        _,_,gap,tol,negative=intervals(N,p)
        ex[name]=dict(normalized_gap_at_least=decimal_floor(gap),uniform_defect_allowed=decimal_floor(tol),
                      strictly_negative_vertices=negative)
    assert neg>0 and all(F(x["uniform_defect_allowed"])>0 for x in ex.values())
    return dict(verified=True,triangle_free_graphs=total,weighted_instances=casecount,operator_vertices=vertices,
                perturbed_vertices=perturbed,instances_with_certified_negative_vertex=neg,examples=ex)

if __name__=="__main__":
    ap=ArgumentParser()
    ap.add_argument("--write",type=Path)
    args=ap.parse_args()
    value=check()
    if args.write:
        args.write.write_text(json.dumps(value,indent=2)+"\n",encoding="utf8")
    print(json.dumps(value))
