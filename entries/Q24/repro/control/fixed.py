import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
def polar(a):
    u,s,v=np.linalg.svd(a,full_matrices=False)
    return u@v
class Control:
    def __init__(self,n,m,rand,rev):
        self.n=n;self.m=m;self.rev=rev
        self.R=polar(rand((n,n)))
        self.B=np.eye(n)
        self.D=polar(rand((n,m,m)))
    def opt(self,T):
        n,m=self.n,self.m
        W=T.reshape(m,n,m,n).transpose(1,0,3,2) if self.rev else T.reshape(n,m,n,m)
        for _ in range(2):
            self.D=polar(np.einsum('it,jt,iajb->tab',self.R.conj(),self.B,W))
            self.R=polar(np.einsum('jt,tab,iajb->it',self.B,self.D.conj(),W))
            self.B=polar(np.einsum('it,tab,iajb->jt',self.R,self.D,W.conj()))
        z=np.einsum('it,jt,tab->iajb',self.R,self.B.conj(),self.D)
        return (z.transpose(1,0,3,2) if self.rev else z).reshape(n*m,n*m)
def run(seed,sh,steps=500,real=False,two=True,N0=None):
    rng=np.random.default_rng(seed)
    def normal(d):
        return rng.normal(size=d)+(0 if real else 1j*rng.normal(size=d))
    a,b,c,d=sh
    M=polar(normal((a*c,a*c)))
    N=N0
    U=normal((2,a,b));V=normal((2,c,d))
    U*=np.sqrt(2)/np.linalg.norm(U);V*=np.sqrt(2)/np.linalg.norm(V)
    mc=Control(a,c,normal,False);nc=Control(d,b,normal,True)
    last=0
    for it in range(steps):
        A,B,C,D=[np.kron(u,v) for u in U for v in V]
        Y=A+C@N;Z=B-D@N
        M=(mc.opt if two else polar)(Y@Z.conj().T)
        X=A+M@B;T=C-M@D

        E=X+T@N
        p=np.linalg.norm(E)**2/16
        if p<last-1.e-11:raise ValueError((p,last))
        if p-last<1.e-13:break
        last=p
        ME=M.conj().T@E
        EN=E@N.conj().T
        MEN=M.conj().T@EN
        W=np.array([[E,ME],[EN,-MEN]]).reshape(2,2,a,c,b,d)
        for _ in range(2):
            U=np.einsum('jkacbd,kcd->jab',W,V.conj())
            U*=np.sqrt(2)/np.linalg.norm(U)
            V=np.einsum('jkacbd,jab->kcd',W,U.conj())
            V*=np.sqrt(2)/np.linalg.norm(V)
    return p,it,U,V,M,N


I=np.eye(2);X=I[::-1];Z=np.diag([1.,-1.]);Y=Z@X
def make(s,c,Ds):
    O=np.array([[0,c,s],[0,s,-c],[1,0,0]])
    return sum(np.kron(E,O@np.diag(np.eye(3)[i])) for i,E in enumerate(Ds))
if __name__=='__main__':
 for Ds in [[I,X,Y],[I,X,Z],[I,Y,X],[I,X,.6*I+.8*Y]]:
    for s,c in [(0,1),(.6,.8),(1,0)]:
        N=make(s,c,Ds)
        rr=[run(i,(3,2,2,3),250,i<6,False,N) for i in range(10)]
        best=max(rr,key=lambda x:x[0])
        print(s,round(float(best[0]),8),np.argmax([r[0] for r in rr]),flush=True)
    print('---')
