"""Independent finite audit of memory. Uses NumPy for physical channels, no SDP solver."""
from math import sqrt, comb
from pathlib import Path
from itertools import product, combinations
import numpy as np
from check import P,Q,uv,proj,act,X,Z
eye=np.eye
bitsets=lambda n: product([0,1],repeat=n)
norm=lambda v:np.linalg.norm(v.ravel())
def test_channel(n):
    # Spin Pauli realization. A0 is the last generator.
    l=(n+1)//2
    As=[]
    for j in range(l):
        for A in (X,1j*X@Z):
            As.append(np.kron(np.kron(np.diag([(-1.)**sum(t) for t in bitsets(j)]),A),eye(1<<(l-j-1))))
    A=As[:n]
    d=1<<l
    a0=As[n] if len(As)>n else np.diag([(-1.)**sum(t) for t in bitsets(l)])
    for i in range(n):
        assert norm(A[i]@a0+a0@A[i])<1e-10
    Dbranch=np.array([[16,0,0,0],[0,15,3,0],[0,3,15,0],[0,0,0,16]])/32
    rng=np.random.default_rng(957+n)
    dimB,dimC=3*4**n,4*3**n
    trials=0
    for state in range(3):
        w=rng.normal(size=2**(n+1))+1j*rng.normal(size=2**(n+1))
        if state==1:
            w[[sum(t)!=(n+1)//2 for t in bitsets(n+1)]]=0
        if state==2:
            w=np.ones_like(w)
        w/=norm(w)
        W=np.zeros([dimB,dimC,d,d],complex)
        for s,*t in bitsets(n+1):
            z=w[int(''.join(map(str,[s]+t)),2)]/sqrt(2*2**n)
            for j,*k in bitsets(n+1):
                ib,ic=s*(1+j),2*s+j
                T=eye(d,dtype=complex)
                for i,b in enumerate(k):
                    if b: T=T@A[i]
                    ib=4*ib+2*t[i]+b
                    ic=3*ic+t[i]*(1+b)
                if j:T=T@(-1j*a0)
                W[ib,ic]+=z*T
        Wr=W.reshape(-1,d)
        assert norm(Wr.conj().T@Wr-eye(d))<1e-10
        # Ranks from actual maximally-mixed-output marginals.
        Bmat=W.reshape(dimB,-1)
        Cmat=W.transpose(1,2,0,3).reshape(dimC*d,-1)
        if n<=3:
            rb,rc=[(np.linalg.eigvalsh(M@M.conj().T)>1e-10).sum() for M in (Bmat,Cmat)]
            f=[v for v,z in zip(bitsets(n+1),w) if z!=0]
            assert rb==2**n*sum(1+x[0] for x in f)
            cl=d*sum(2**sum(x[1:]) for x in f)
            assert cl<=rc<=2*cl
        for i in range(n):
            def apply(W,which):
                # Each map is applied directly to the two output label registers.
                axes=[0,i+1] if which==0 else [n+1,n+2+i]
                dims=[3]+[4]*n+[4]+[3]*n+[d,d]
                vec=np.moveaxis(W.reshape(dims),axes,[0,1])
                R=P if which==0 else Q
                arr=np.moveaxis((R@vec.reshape(12,-1)).reshape(vec.shape),[0,1],axes)
                if which==0:
                    for j in range(i+1,n):
                        sh=[1]*len(dims)
                        sh[j+1]=4
                        arr=arr*np.array([1,-1,1,-1]).reshape(sh)
                else: arr=np.einsum('xy,...yz->...xz',1j*A[i]@a0,arr)
                return arr.reshape(W.shape)
            w2=np.moveaxis(w.reshape([2]*(n+1)),i+1,1).reshape(4,-1)
            formula=np.vdot(w2,Dbranch@w2).real
            for sig in (-1,1):
                Y=(W+sig*apply(W,0))/2
                Y=(Y+sig*apply(Y,1))/2
                score=norm(Y@(eye(d)+sig*A[i])/2)**2*2/d
                assert abs(score-formula)<1e-10,(n,i,state,sig,score,formula)
                if state==2: assert abs(score-17/32)<1e-10
                trials+=1
    print('physical K',n,'joint probabilities',trials)
def inspect_rot(p):
    cnt=[0,0]
    for l in p.read_text().splitlines():
        side,d,kind,branch,i,j,x,y=l.split()
        side=int(side)
        assert (int(i)//(1 if not side else 3))%2 != (int(j)//(1 if not side else 3))%2
        if not side: assert kind in ['d0','d1','d2','d3','x0','x1','y0','y1']
        cnt[side]+=1
    print(p.parent.name,'rotation entries by party',cnt)
if __name__=='__main__':
    V=np.zeros((576,4),complex)
    for s,t in product(range(2),repeat=2):
        for j,k in product(range(2),repeat=2):
            B=s*(j+1);C=2*s+j
            for f in [0,1]:
                V[np.ravel_multi_index((j,B,C,f,2*t+k,t*(1+k)),(2,3,4,2,4,3)),2*s+t]+=(-1)**(k*f)/sqrt(8)
    branch=V.conj().T@proj(V)
    assert norm(branch*32-np.array([[16,0,0,0],[0,15,3,0],[0,3,15,0],[0,0,0,16]]))<1e-10
    print('branch 32x',np.rint(branch.real*32).astype(int).tolist())
    for n in (2,3):test_channel(n)
    work=Path(__file__).resolve().parent
    for n,tail in [(83,'physical/rot.dat'),(84,'physical/big/rot.dat')]:
        inspect_rot(work/('input'+str(n))/tail)
    print('PASS')
