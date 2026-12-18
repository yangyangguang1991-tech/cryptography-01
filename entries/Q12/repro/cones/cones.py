"""Reconstruct receiver measurements and a pure three-party winning strategy."""
from itertools import product
from pathlib import Path
import json
import numpy as np

I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
rng=np.random.default_rng(120204)
tol=8e-8


def paulis(factors):
    u=np.array([[1.]])
    for f in factors:
        u=np.kron(u,f)
    return u


def clifford(k):
    if k==1:
        return [Z]
    m=k//2
    out=[paulis([Z]*j+[v]+[I]*(m-1-j)) for j in range(m) for v in (X,Y)]
    if k%2:
        out.append(paulis([Z]*m))
    return out


def sign(u):
    vals,basis=np.linalg.eigh((u+u.conj().T)/2)
    return (basis*np.where(vals>=0,1,-1))@basis.conj().T


def value(p,weights,sizes):
    total=1.
    for h,(w,n) in enumerate(zip(weights,sizes)):
        t=1/np.sqrt(n)
        bias=sum(e[h]*prob for e,prob in p.items())
        tilted={}
        for e,prob in p.items():
            tau=e[:h]+e[h+1:]
            tilted[tau]=tilted.get(tau,0.)+(1+t*e[h])*prob
        score=sum(np.sqrt(max(0,v*tilted[tuple(-s for s in u)])) for u,v in tilted.items())
        total+=w*(t*bias+score)
    return total/4


def main():
    physical=upper=closed=prjs=angles=outcomes=0
    for sizes in ((1,1),(2,2),(3,3),(1,3),(3,1),(1,2,1),(2,2,2),(1,1,1,1),(2,1,1,2),(4,)):
        m=len(sizes)
        a0=clifford(sum(sizes))
        b0=clifford(m+1)
        A=[np.kron(a,np.eye(len(b0[0]))) for a in a0]
        B=[np.kron(np.eye(len(a0[0])),b) for b in b0[:m]]
        dim=len(A[0])
        eye=np.eye(dim)
        assigned=[h for h,n in enumerate(sizes) for _ in range(n)]
        E=[sum(A[i]@B[h] for i,g in enumerate(assigned) if g==h)/np.sqrt(n) for h,n in enumerate(sizes)]
        for i,h in enumerate(assigned):
            j=A[i]@B[h]
            assert np.linalg.norm(j@E[h]+E[h]@j-2*eye/np.sqrt(sizes[h]))<tol
            angles+=1
        eps=list(product((-1,1),repeat=m))
        sectors={}
        for e in eps:
            v=eye
            for s,k in zip(e,E):
                v=v@(eye+s*k)/2
            sectors[e]=v
            assert np.linalg.norm(v@v-v)<tol
            assert abs(v.trace()-dim/len(eps))<tol
            prjs+=1
        ranks=dim/len(eps)
        for mode in range(8):
            weights=np.array(sizes,dtype=float) if mode%2==0 else np.arange(1,m+1,dtype=float)
            weights/=sum(weights)
            if mode < 6:
                freq=rng.integers(0,12,size=len(eps)).astype(float)
                if mode==0:
                    freq[:]=1
                if mode==1:
                    freq[:]=0;freq[-1]=1
                if mode==4 and m==2 and sizes[0]==sizes[1]:
                    t=1/np.sqrt(sizes[0])
                    v=t*(3+5*t)/((1+2*t)*(1+3*t))
                    freq=np.array([0.,(1-v)/2,(1-v)/2,v])
                p=dict(zip(eps,freq/sum(freq)))
                root=sum(np.sqrt(v/ranks)*sectors[e] for e,v in p.items())
            else:
                u=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
                root=u@u.conj().T
                root/=np.linalg.norm(root)
                rho=root@root
                p={e:float(np.trace(rho@v).real) for e,v in sectors.items()}
            game=0.
            for i,h in enumerate(assigned):
                ct=sign(root@(A[i]+B[h])@root)
                for s in (-1,1):
                    # The canonical purification is vec(root); right multiplication
                    # implements the transposed Charlie projector on its Schmidt space.
                    term=((eye+s*A[i])/2)@((eye+s*B[h])/2)@root@((eye+s*ct)/2)
                    game+=weights[h]/sizes[h]*np.linalg.norm(term)**2
                    outcomes+=1
            prediction=value(p,weights,sizes)
            if mode < 6:
                assert abs(prediction-game)<tol
                physical+=1
            else:
                assert game<=prediction+tol
                upper+=1
            if mode==4 and m==2 and sizes[0]==sizes[1]:
                n=sizes[0]
                assert abs(game-0.5-1/(n+3*np.sqrt(n)))<tol
                closed+=1
    data=dict(verified=True,central_purifications=physical,arbitrary_state_upper_bounds=upper,
              two_group_closed_form_optima=closed,joint_sectors=prjs,clifford_angle_checks=angles,
              physical_three_party_outcome_probabilities=outcomes,tolerance="8e-8")
    Path(__file__).with_suffix(".json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps(data))


if __name__=="__main__":
    main()
