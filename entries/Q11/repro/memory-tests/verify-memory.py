"""Direct Clifford matrices, Schmidt decompositions, and optimal qubit readouts."""
from itertools import product
from pathlib import Path
import json
import numpy as np

base=Path(__file__).resolve().parent
I=np.eye(2); X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1])

def tensor(ms):
    out=np.array([[1]])
    for a in ms:out=np.kron(out,a)
    return out

def gammas(k):
    n=k//2
    result=[tensor([Z]*j+[m]+[I]*(n-j-1)) for j in range(n) for m in (X,Y)]
    if k%2:result.append(tensor([Z]*n))
    return np.array(result)

def rank_two(k,rows):
    G=gammas(k);D=G.shape[1]
    assert np.max(abs(rows@rows.T-np.eye(3)))<2e-12
    A=np.einsum('ak,kij->aij',rows,G)
    omega=1j*A[0]@A[1]@A[2]
    for sign in (1,-1):
        proj=(np.eye(D)+sign*omega)@(np.eye(D)+A[2])/4
        if np.trace(proj).real>.5:break
    alpha=proj[:,np.argmax(proj.diagonal().real)]
    alpha=alpha/np.linalg.norm(alpha)
    W=np.column_stack((alpha,A[0]@alpha))
    assert np.max(abs(W.conj().T@W-I))<2e-11
    reference=np.sqrt((rows*rows).sum(axis=0))
    joint=W.ravel()/np.sqrt(2)
    for g,h in zip(G,reference):
        sigma=W.conj().T@g@W
        assert np.max(abs(sigma@sigma-h*h*I))<2e-10
        if h>1e-8:
            B=sigma.T/h
            assert np.max(abs(B@B-I))<2e-9
            assert abs(np.vdot(joint,np.kron(g,B)@joint)-h)<2e-10
    return True

def mixed_checks(rng):
    stats={}
    for k in range(2,10):
        G=gammas(k);D=G.shape[1]
        for r in range(1,min(D,6)+1):
            for _ in range(9):
                U=np.linalg.qr(rng.normal(size=(D,r))+1j*rng.normal(size=(D,r)))[0]
                p=rng.random(r);p/=p.sum()
                W=U*np.sqrt(p)
                H=W.conj().T@G@W
                hs=np.sum(abs(H)**2).real
                biases=abs(np.linalg.eigvalsh(H)).sum(axis=1)
                assert hs<=2-p@p+2e-11
                assert biases@biases<=r*(2-p@p)+3e-11
                stats[str(r)]=stats.get(str(r),0)+1
    return stats

def projection(h):
    """A finite real projection with a prescribed diagonal and integer trace."""
    q=np.flatnonzero((h>1e-11)&(h<1-1e-11))
    if len(q)==0:return np.diag(np.round(h))
    assert len(q)>=2
    i,j=q[:2];total=h[i]+h[j]
    t=h.copy();t[i]=0 if total<=1 else 1;t[j]=total-t[i]
    P=projection(t)
    c=np.sqrt(np.clip((h[i]-t[j])/(t[i]-t[j]),0,1))
    s=np.sqrt(1-c*c)
    U=np.eye(len(h));U[np.ix_([i,j],[i,j])]=[[c,-s],[s,c]]
    return U@P@U.T

if __name__=='__main__':
    rng=np.random.default_rng(54121)
    examples=[]
    for k in range(3,12):
        angles=2*np.pi*np.arange(k)/k
        equi=np.array([np.ones(k),np.sqrt(2)*np.cos(angles),np.sqrt(2)*np.sin(angles)])/np.sqrt(k)
        assert rank_two(k,equi) and np.max(abs((equi**2).sum(axis=0)-3/k))<2e-13
        for _ in range(6):
            rows=np.linalg.qr(rng.normal(size=(k,3)))[0].T
            assert rank_two(k,rows)
        # Coordinate and sparse frames exercise zero diagonal entries.
        assert rank_two(k,np.eye(k)[:3])
        for _ in range(5):
            h=sum(np.eye(k)[rng.choice(k,3,replace=False)].sum(axis=0) for _ in range(8))/8
            P=projection(h)
            assert np.max(abs(np.diag(P)-h))<2e-10 and np.max(abs(P@P-P))<2e-10
            vals,Q=np.linalg.eigh(P)
            assert sum(vals>.5)==3 and rank_two(k,Q[:,vals>.5].T)
        examples.append(dict(keys=k,qubit_frames=13))
    report=dict(raw_marginal_examples=mixed_checks(rng),actual_qubit_strategies=examples)
    (base/'memory-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
    print(json.dumps(report))
