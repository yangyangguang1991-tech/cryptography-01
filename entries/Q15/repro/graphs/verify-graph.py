"""Realize prescribed orthogonal representations with actual receiver measurements."""
from itertools import combinations
from pathlib import Path
import json
import numpy as np

root=Path(__file__).resolve().parent
rng=np.random.default_rng(5563)
px=np.array([[0,1],[1,0]],complex)
py=np.array([[0,-1j],[1j,0]],complex)
pz=np.diag([1.,-1.])

def tensor(ops):
    a=np.array([[1]],complex)
    for g in ops:a=np.kron(a,g)
    return a

def gammas(k):
    n=(k+1)//2
    return [tensor([pz]*(i//2)+[(px,py)[i%2]]+[np.eye(2)]*(n-1-i//2)) for i in range(k)]

def direction(v,g):
    return sum(a*b for a,b in zip(v,g))

def draw(k):
    g=gammas(k);ref=len(g[0])
    r=3;h=gammas(r);aux=len(h[0])
    v=rng.integers(-2,3,size=(k,r)).astype(float)
    for i in range(k):
        if not np.any(v[i]):v[i,0]=1
    v/=np.linalg.norm(v,axis=1)[:,None]
    u=rng.normal(size=r);u/=np.linalg.norm(u)
    _,eig=np.linalg.eigh(direction(u,h))
    handle=eig[:,-1]
    phi=np.kron(np.eye(ref).flatten()/np.sqrt(ref),handle)
    bs=[np.kron(gi.T,direction(vi,h)) for gi,vi in zip(g,v)]
    pairs=0
    for i,j in combinations(range(k),2):
        comm=bs[i]@bs[j]-bs[j]@bs[i]
        expected=2*(v[i]@v[j])*np.kron(g[i].T@g[j].T,np.eye(aux))
        assert np.max(abs(comm-expected))<2e-13
        pairs+=int(abs(v[i]@v[j])<1e-12)
    # Apply the measurement to the three registers without forming a
    # (ref*ref*aux)-square matrix.
    for i in range(k):
        psi=phi.reshape(ref,ref*aux)
        observed=np.vdot(psi,g[i]@psi@bs[i].T).real
        assert abs(observed-v[i]@u)<2e-12
    return pairs

def split():
    # Two keys in each half, with no required in-half commutations. The
    # receiver state is two EPR pairs, and the referee also holds a tag.
    g=(px,pz)
    weights=[2,3,1,4]
    a,b=sum(weights[:2]),sum(weights[2:])
    eig,U=np.linalg.eigh(a*pz+b*px)
    tag=U[:,-1]
    # Registers: tag, referee-I, Bob, referee-J, Charlie.
    pair=np.eye(2).reshape(-1)/np.sqrt(2)
    phi=np.kron(np.kron(tag,pair),pair)
    I=np.eye(2)
    values=[]
    for i in range(4):
        m=g[i%2]
        action=tensor([pz,m,m.T,I,I] if i<2 else [px,I,I,m,m.T])
        values.append(np.vdot(phi,action@phi).real)
    assert abs(np.dot(values,weights)-np.hypot(a,b))<1e-12
    return dict(weights=weights,unnormalized_optimum_squared=a*a+b*b)

cases=0;edges=0
for k in range(2,8):
    for _ in range(12):edges+=draw(k);cases+=1
# Five-cycle at uniform weights. The Gram eigenvalues are nonnegative;
# the cyclically averaged optimum has one free off-diagonal value.
s=np.sqrt(5);c=(s-1)/2
M=np.eye(5)
for i in range(5):M[i,(i+2)%5]=M[(i+2)%5,i]=c
assert np.linalg.eigvalsh(M)[0]>-1e-13 and abs(M.sum()/25-1/s)<1e-12
report=dict(physical_single_receiver_states=cases,commuting_pairs_checked=edges,
            complete_commutator_identities=sum(12*k*(k-1)//2 for k in range(2,8)),
            split=split(),five_cycle_uniform_single_bias='5^(-1/4)')
(root/'graph-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
print(json.dumps(report))
