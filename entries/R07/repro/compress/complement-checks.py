"""Direct matrix tests of complementary Schmidt supports and attainable boundary points."""
from pathlib import Path
import json
import numpy as np

root=Path(__file__).resolve().parent
rng=np.random.default_rng(961101)
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],dtype=complex)
Y=np.array([[0,-1j],[1j,0]],dtype=complex)
Z=np.diag([1.,-1.]).astype(complex)

def kron(factors):
    out=np.ones((1,1),complex)
    for f in factors:out=np.kron(out,f)
    return out

def generators(k):
    m=k//2
    gs=[kron([Z]*j+[p]+[I]*(m-j-1)) for j in range(m) for p in (X,Y)]
    if k%2:gs.append(kron([Z]*m))
    if len(gs[0])<4:gs=[np.kron(g,I) for g in gs]
    return gs

def values(gs,frame):
    return np.array([np.abs(np.linalg.eigvalsh(frame.conj().T@g@frame)).sum()
                     for g in gs])/frame.shape[1]

def close(a,b):
    error=float(np.max(np.abs(a-b)))
    assert error<2e-10, (error,a,b)
    return error

def main():
    arbitrary=constructed=0
    max_error=0.
    for k in range(2,11):
        gs=generators(k)
        D=len(gs[0])
        for _ in range(4):
            U,_=np.linalg.qr(rng.standard_normal((D,D))+1j*rng.standard_normal((D,D)))
            for s in range(1,D):
                p=values(gs,U[:,s:]);q=values(gs,U[:,:s])
                max_error=max(max_error,close((D-s)*p-s*q,D-2*s))
                arbitrary+=1
        for _ in range(9):
            O,_=np.linalg.qr(rng.standard_normal((k,k)))
            t=[sum(o*g for o,g in zip(row,gs)) for row in O[:3]]
            u=np.linalg.eigh(t[0])[1][:,-1:]
            full,_=np.linalg.qr(u,mode='complete')
            p=values(gs,full[:,1:])
            max_error=max(max_error,close(p,(D-2+np.abs(O[0]))/(D-1)))
            constructed+=1
            if k<3:continue
            omega=1j*t[0]@t[1]@t[2]
            for sign in (1,-1):
                proj=(np.eye(D)+sign*omega)@(np.eye(D)+t[2])/4
                index=np.argmax(np.linalg.norm(proj,axis=0))
                v=proj[:,index]
                if np.linalg.norm(v)>0.3/np.sqrt(D):break
            v=v/np.linalg.norm(v)
            sub=np.column_stack((v,t[0]@v))
            U,_=np.linalg.qr(sub,mode='complete')
            p=values(gs,U[:,2:])
            target=(D-4+2*np.linalg.norm(O[:3],axis=0))/(D-2)
            max_error=max(max_error,close(p,target))
            constructed+=1
    result=dict(keys=list(range(2,11)),arbitrary_complementary_splits=arbitrary,
                explicit_boundary_subspaces=constructed,numerical_tolerance='2e-10',
                all_below_tolerance=True)
    (root/'complement-checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)

if __name__=='__main__':main()
