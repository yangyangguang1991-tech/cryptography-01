"""Build the signed-key action from physical Pauli matrices and test adjoint-sector predictions."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from pathlib import Path
import json
import numpy as np


def kron_all(items):
    ans=np.array([[1]],complex)
    for a in items:
        ans=np.kron(ans,a)
    return ans


def check(k):
    h=k//2
    eye=np.eye(2)
    x=np.array([[0,1],[1,0]])
    y=np.array([[0,-1j],[1j,0]])
    z=np.diag([1,-1])
    gs=[kron_all([z]*t+[u]+[eye]*(h-t-1)) for t in range(h) for u in [x,y]]
    if k%2:
        gs.append(kron_all([z]*h))
    d=2**h
    I=np.eye(d)
    deg=k//2 if k%2 else k
    labels=[S for s in range(deg+1) for S in combinations(range(k),s)]
    def word(S):
        a=I
        for j in S:
            a=a@gs[j]
        return a
    words=[word(S) for S in labels]
    basis=np.stack([a.flatten()/np.sqrt(d) for a in words],axis=1)
    assert np.allclose(basis.conj().T@basis,np.eye(d*d))
    flips=([word([a for a in range(k) if a!=i]) for i in range(k)] if k%2==0
           else [gs[j]@gs[j+1] for j in range(k-1)])
    swaps=[(I+gs[j+1]@gs[j])/np.sqrt(2) for j in range(k-1)]
    def action(u):
        return basis.conj().T@np.stack([(u@v@u.conj().T).flatten()/np.sqrt(d) for v in words],axis=1)
    chars=[]
    for u in flips:
        t=action(u)
        assert np.allclose(t,np.diag(np.diag(t))) and np.allclose(abs(np.diag(t)),1)
        chars.append(np.rint(np.diag(t).real).astype(int))
    assert len(set(zip(*chars)))==d*d
    perms=[]
    for u in swaps:
        t=abs(action(u))
        assert np.allclose(t,t.round()) and np.allclose(t.sum(axis=0),1)
        perms.append(t.argmax(axis=0))
    levels=[[i for i,S in enumerate(labels) if len(S)==j] for j in range(deg+1)]
    for level in levels:
        seen=set(level[:1])
        while True:
            new=seen.union(*(set(int(perm[i]) for i in seen) for perm in perms))
            if new==seen:
                break
            seen=new
        assert seen==set(level)
    # Actual encoded-bit correlation, for independently constructed conjugation channels.
    signed=[]
    for ell,level in enumerate(levels):
        a=Q((-1)**ell*(k-2*ell),k)
        for gamma in gs:
            out=sum(words[j]@gamma@words[j].conj().T for j in level)/len(level)
            assert np.allclose(out,float(a)*gamma)
        signed.append(a)
    eps=Q(1,d*d-1)
    bias=max(abs(a+eps) for a in signed[1:])
    assert bias==(1-eps if k%2==0 else 1-Q(2,k)-eps)
    delta=1-Q(min(map(len,levels[1:])),d*d-1)
    # A two-dimensional spectator with noncommuting conditional blocks.
    rng=np.random.default_rng(100+k)
    n=d*d
    mat=rng.normal(size=(2*n,4))+1j*rng.normal(size=(2*n,4))
    rho=mat@mat.conj().T
    rho/=np.trace(rho)
    branches=np.stack([rho[2*j:2*j+2,2*j:2*j+2] for j in range(n)])
    cuts=[sum(branches[j] for j in level) for level in levels]
    traceless=sum(cuts[1:])
    explicit=np.zeros_like(rho)
    haar=np.zeros_like(rho)
    for ell,level in enumerate(levels):
        for j in level:
            explicit[2*j:2*j+2,2*j:2*j+2]=cuts[ell]/len(level)
            haar[2*j:2*j+2,2*j:2*j+2]=traceless/(n-1) if ell else cuts[0]
    tn=lambda a:np.abs(np.linalg.eigvalsh(a)).sum()
    predicted=sum(tn(cuts[ell]-len(level)*traceless/(n-1)) for ell,level in enumerate(levels) if ell)/2
    assert abs(tn(explicit-haar)/2-predicted)<1e-9 and predicted<=float(delta)+1e-9
    witness=levels[min(range(1,len(levels)),key=lambda j:len(levels[j]))]
    J=sum(np.outer(basis[:,j],basis[:,j].conj()) for j in witness)/len(witness)
    mixed=(np.eye(n)-np.outer(basis[:,0],basis[:,0].conj()))/(n-1)
    assert np.allclose(np.trace(J.reshape(d,d,d,d),axis1=0,axis2=2),I/d)
    assert abs(tn(J-mixed)/2-float(delta))<1e-9
    grade_one=sum(np.outer(basis[:,j],basis[:,j].conj()) for j in levels[1])
    q=Q(k,n-1)
    for t in [Q(),Q(1,5),Q(1,2),Q(3,4),Q(1)]:
        state=float(t)*grade_one/k+float(1-t)*mixed
        retain=np.trace(state@grade_one).real
        assert abs(retain-float(q+t*(1-q)))<1e-9
        if k%2:
            assert abs(tn(state-mixed)/2-float(t*delta))<1e-9
    return dict(keys=k,spinor_dimension=d,grade_sizes=list(map(len,levels)),diamond_distance_half=str(delta),
                aligned_correlation_difference=str(bias),interpolation_points=5)


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--write',type=Path,required=True)
    result=dict(verified=True,examples=[check(k) for k in range(2,8)])
    parser.parse_args().write.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))
