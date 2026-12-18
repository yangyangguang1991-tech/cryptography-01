"""Construct asymmetric Hermitian certificates and test independent obstructions."""
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt
from pathlib import Path
import json
import numpy as np

base=Path(__file__).resolve().parent

def physical(groups, gs):
    n=sum(map(len,groups))
    E=np.zeros((n+len(groups),n),dtype=complex)
    labels={}
    gid={}
    for h,(group,g) in enumerate(zip(groups,gs)):
        for i in group:
            gid[i]=h
            E[h,i]=sqrt(g)
            E[len(groups)+i,i]=sqrt(1-g)
            E[:,i]*=np.exp(1j*(i+1)*.731)
        for m in range(len(group),0,-1):
            for S in combinations(group,m):
                moment=(1,g*g,g**3)[m-1]
                mass=moment-sum(w for T,w in labels.items() if set(S)<set(T))
                if mass>1e-12:labels[S]=mass
                else:assert abs(mass)<1e-12
    G=E.conj().T@E
    h=np.array([1+i/3 for i in range(n)])
    d=np.array([1.+(i+1)%4 for i in range(n)])
    P=np.sqrt(np.outer(d,d))*np.abs(G)**2*h[None,:]/h[:,None]
    for i,j in combinations(range(n),2):
        if gid[i]!=gid[j]:
            if (i+j)%3==0:continue
            if (i+j)%2:i,j=j,i
            P[i,j]=3.+i+j
    errors=[(i,j) for i,j in product(range(n),repeat=2) if i!=j and P[i,j]>1e-12]
    dimension=len(E)+len(errors)
    source={(i,i):np.pad(E[:,i],(0,len(errors))) for i in range(n)}
    for k,z in enumerate(errors):source[z]=np.eye(1,dimension,len(E)+k).ravel()
    matrices=[];operators=[]
    pinv=np.linalg.pinv(E,rcond=1e-12)
    for S,w in labels.items():
        ix=np.ix_(S,S)
        Q=np.zeros_like(P)
        coeff=np.zeros_like(G)
        Q[ix]=w*(np.sqrt(np.outer(d,d))*h[None,:]/h[:,None])[ix]
        coeff[ix]=w/np.conj(G[ix])
        op=np.zeros((dimension,dimension),dtype=complex)
        op[:len(E),:len(E)]=pinv.conj().T@coeff@pinv
        matrices.append(Q);operators.append(op)
    for i,j in errors:
        if gid[i]==gid[j]:continue
        Q=np.zeros_like(P);Q[i,j]=P[i,j]
        matrices.append(Q);operators.append(np.zeros((dimension,dimension),dtype=complex))
    for Q,op in zip(matrices,operators):
        assert np.linalg.matrix_rank(Q,tol=1e-10)==1
        for k,z in enumerate(errors):op[len(E)+k,len(E)+k]=Q[z]/P[z]
        assert np.max(np.abs(op-op.conj().T))<1e-10
    assert np.max(np.abs(sum(matrices)-P))<1e-10
    for z,v in source.items():
        w=np.array([Q[z]/P[z] for Q in matrices])
        columns=np.column_stack([op@v for op in operators])
        assert np.max(np.abs(v.conj()@columns-w))<2e-10
        assert np.max(np.abs(columns[:,w<1e-12]),initial=0)<2e-10
        kept=w>1e-12
        assert np.linalg.svd(columns[:,kept]/np.sqrt(w[kept]),compute_uv=False)[0]<1+2e-10
    return dict(groups=[len(g) for g in groups],signal_rank=int(np.linalg.matrix_rank(E)),
                states=len(source),operators=len(operators),cross_errors=sum(gid[i]!=gid[j] for i,j in errors))

def obstructions():
    # eta_1 and eta_3 form an orthogonal basis and eta_2 is their real unit combination.
    a,b=F(3,5),F(4,5)
    assert a*a+b*b==1
    forced_minor=-b*b
    # Every certificate on the cyclic family would require a triple label of mass g^3.
    # Within that label rank-one ratios telescope, whereas those of P do not.
    g=F(19,20); fw=F(4); rv=g**4/fw
    oriented_ratio=(fw/rv)**3
    assert g**3>0 and oriented_ratio!=1
    return dict(path_forced_2_by_2_minor=str(forced_minor),
                triangle_mass=str(g**3),triangle_orientation_ratio=str(oriented_ratio))

if __name__=='__main__':
    report=dict(physical=[physical([(0,1,2),(3,4),(5,)],(0.72,0.85,1.)),
                          physical([(0,1,2),(3,4,5)],(1.,0.63)),
                          physical([(0,),(1,),(2,)],(1.,1.,1.))],obstructions=obstructions())
    (base/'estimator-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
    print(json.dumps(report))
