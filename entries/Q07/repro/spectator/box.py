"""Two-sided fourth-moment certificate for the fixed 179-key search.
Run python -B box.py. Needs only the Python standard library and the
sibling physical/{check.py,state.dat,rot.dat}. No file modifications.
"""
from pathlib import Path
import sys
sys.dont_write_bytecode=True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "physical"))
import check as a
from math import comb, isqrt
from fractions import Fraction as F
from collections import defaultdict
from hashlib import sha256

def coefficients(K=179, N=90):
    a.K, a.N=K,N
    a.H = H = 4*a.D*a.D*a.R*K
    for f in ('check.py','state.dat','rot.dat'):
        print('input',f,sha256((a.root/f).read_bytes()).hexdigest(),flush=True)
    inner,merge=a.inner,a.merge
    z=a.initial()
    W=H**4*inner(z,z)
    assert W>0 and type(W) is int
    B,C=[a.apply(d,z,True,False) for d in range(2)]
    X,Y=[a.apply(d,z) for d in range(2)]
    u,v=merge(z,B,H),merge(z,C,H)
    total=defaultdict(int)
    total[0,0]=8*H**2*inner(u,v)
    total[1,0]=8*H**2*inner(X,v)
    total[0,1]=8*H**2*inner(u,Y)
    total[1,1]=8*H**2*inner(X,Y)
    del z,B,C,u,v
    a.log('first actions',a.size(X),a.size(Y))
    for d,(P,Q) in enumerate([(X,Y),(Y,X)]):
        def key(i,j):
            return (j,i) if d else (i,j)
        Lp=a.apply(d,P,True,False)
        Mp=a.apply(1-d,P,True,False)
        total[key(2,0)]=4*(H*inner(P,Lp)+inner(Lp,Mp))
        del Lp
        Lq=a.apply(d,Q,True,False)
        P2=a.apply(d,P)
        total[key(3,0)]=-4*(H*inner(P2,P)+inner(P2,Mp))
        total[key(2,1)]=-4*inner(P2,Lq)
        total[key(4,0)]=13*inner(P2,P2)
        a.log('second action',d,a.size(P2))
        del Lq,Mp,P2
    assert all(type(v) is int for v in total.values())
    return W,dict(total)

def bernstein(p,i,j,r):
    return sum(v*r**(u+w)*F(comb(i,u),comb(4,u))*F(comb(j,w),comb(4,w))
               for (u,w),v in p.items() if i>=u and j>=w)

def split(p,x,y,w):
    q=defaultdict(F)
    for (u,v),c in p.items():
        for j in range(v+1):
            for i in range(u+1):
                q[i,j]+=c*comb(u,i)*comb(v,j)*x**(u-i)*y**(v-j)*w**(i+j)
    return q

def show(W,p,K=179):
    upper={k:F(v,32*W) for k,v in p.items()}
    lower={k:v*(-1 if sum(k)==4 else 1) for k,v in upper.items()}
    print('W',W)
    for i,j in sorted(p):
        print(i,j,p[i,j])
    bounds=sum(lower.values()),sum(upper.values())
    print('bounds at unit scales',*(float(v) for v in bounds))
    print('scaled c',*(float(K*(v-F(17,32))) for v in bounds))
    print('target',.5+.5/K**.5)
    for side in bounds:
        print('floor 10^15',10**15*side//1)
    for end in [2,3,4]:
        n=16
        step=F(end,n)
        best=F(0)
        for a in range(n):
            for b in range(n):
                q=split(upper,a*step,b*step,step)
                best=max(best,max(bernstein(q,i,j,1) for i in range(5) for j in range(5)))
        good= best<F(1,2) or K*(2*best-1)**2<1
        print('box',end,n,float(best), 'ceil15',-((-10**15*best)//1),good,flush=True)
        if end==2:assert good

if __name__=='__main__':
    if not __debug__:raise RuntimeError('run without optimization')
    show(*coefficients())
