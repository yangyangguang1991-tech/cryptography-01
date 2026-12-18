"""Sparse second-order Rayleigh search for K=179 using the initial coordinate tables."""
import sys,os
from pathlib import Path
from math import factorial,prod,sqrt
from itertools import product
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from scipy.sparse import coo_matrix, csc_matrix, eye, hstack
from scipy.sparse.linalg import eigsh
from scipy.optimize import minimize
D=Path(__file__).resolve().parent
legacy=D/'initial'
sys.path.insert(0,str(legacy))
import orthogonal180 as sim
from orthogonal180 import report,R,num,length,leaf
centres=list(product(range(2),range(3),range(2)))
def load():
    return {f:complex(int(g),int(h)) for f,g,h in [l.split() for l in (legacy/'state.dat').read_text().splitlines()]}
def norm(x):return np.linalg.norm(x)
def scores(a,A):return np.vdot(a,A@a).real

class Family:
 def __init__(self,K=179,N=90,words=None):
    self.K=sim.K=K;self.N=sim.N=N
    self.occ={}
    self.words=load() if words is None else words
    self.n=len(self.words)
    self.build()
    self.ops=[sim.operators(side) for side in range(2)]
 def build(self):
    rows=[];cols=[];data=[]
    initial=[];units=[]
    for index,(f,z) in enumerate(self.words.items()):
        j,b,a=centres[ord(f[0])-65]
        n=[f[1:].count(chr(97+i)) for i in range(24)]
        n[1]=self.N-(b>0)-sum(m*num[i%12][0] for i,m in enumerate(n))
        n[0]=self.K-sum(n)
        assert sum(m*num[i%12][1] for i,m in enumerate(n))+a==self.N
        assert min(n)>=0 and max(n[12:])<=1
        scale2=(factorial(self.K)//prod(map(factorial,n)))<<sum(v for i,v in enumerate(n) if length[i%12]==2)
        initial.append(z*sqrt(scale2));units.append(sqrt(scale2))
        for q,c in enumerate(n):
            if not c:continue
            l=q%12; flag=q//12
            w=tuple(v-(k==q) for k,v in enumerate(n))
            h=self.occ.setdefault(w,len(self.occ))
            val=sqrt(c/self.K)*(-1)**(flag*sum(n[12:q]))
            for i in np.flatnonzero(R[:,l]):
                k,u,v=leaf[i]
                rows.append(288*h+144*flag+12*(4*b+2*u+k)+6*a+3*j+v)
                cols.append(index);data.append(val*R[i,l])
    self.Z=coo_matrix((data,(rows,cols)),shape=(288*len(self.occ),self.n),dtype=complex).tocsc()
    self.L0=list(self.occ)
    assert norm((self.Z.conj().T@self.Z-eye(self.n)).data)<1e-9
    self.a0=np.asarray(initial)/norm(initial)
    self.unit=np.asarray(units)
    report('state',self.n,len(self.occ),self.Z.nnz)
 def save(self,name,v):
    x=(v*np.exp(-1j*np.angle(v[np.argmax(abs(v))])))/self.unit
    x*=1e18/max(abs(x))
    (D/name).write_text(''.join(f'{f} {round(a.real)} {round(a.imag)}\n' for f,a in zip(self.words,x)))
 def pack(self,A):
    C=A.tocoo()
    p=C.row//288
    x,i=np.unique(C.col.astype(np.int64)*len(self.occ)+p,return_inverse=True)
    V=coo_matrix((C.data,(C.row%288,i)),shape=(288,len(x))).tocsc()
    return x//len(self.occ),x%len(self.occ),V
 def merge(self,arr):
    v,d,r,c=zip(*arr)
    z=coo_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c))),shape=(288*len(self.occ),self.n)).tocsc()
    z.data[abs(z.data)<1e-14]=0;z.eliminate_zeros()
    return z
 def diag(self,A,side,plus=False):
    col,oi,V=self.pack(A)
    odd=np.array([sum(x[12:])%2 for x in self.occ])
    out=[]
    for e,M in enumerate(self.ops[side][0]):
        J=np.where(odd[oi]==e)[0]
        if plus:M=M+eye(288)
        T=(M@V[:,J]).tocoo()
        pos=J[T.col]
        out.append((T.data,None,288*oi[pos]+T.row,col[pos]))
    return self.merge(out)
 def linear(self,side,flag=None):
    col,oi,V=self.pack(self.Z)
    out=[]
    for e in range(2):
        ops=self.ops[side][1]
        for m,T,M in ops:
            if flag is not None and m!=flag:continue
            changes=[(l+12*f,h+12*(f^m),T[h,l]) for h,l in zip(*np.nonzero(T)) for f in range(2)]
            rows=[];vals=[]
            for n,x in enumerate(self.L0):
                if sum(x[12:])%2!=e:continue
                for l,h,val in changes:
                    if not x[l] or (h>=12 and x[h] and l!=h):continue
                    t=list(x);t[l]-=1
                    p=(sum(t[12:l])+sum(t[12:h])+side*m*(e^(l//12)))%2
                    t[h]+=1
                    y=self.occ.setdefault(tuple(t),len(self.occ))
                    rows.append((n,y));vals.append((-1)**p*sqrt(x[l]*t[h])*val)
            a,b=np.array(rows).T
            weights=np.array(vals)
            X=(M[e]@V).tocoo()
            J=np.argsort(oi[X.col])
            positions=oi[X.col[J]]
            lo,hi=np.searchsorted(positions,a),np.searchsorted(positions,a+1)
            r=np.repeat(np.arange(len(a)),hi-lo)
            idx=J[lo[r]+np.arange(len(r))-np.repeat(np.cumsum(hi-lo)-(hi-lo),hi-lo)]
            out.append((weights[r]*X.data[idx],None,288*b[r]+X.row[idx],col[X.col[idx]]))
    return self.merge(out)
 def quad(self):
    X=self.linear(0);report('X',X.shape,X.nnz)
    Y=self.linear(1);report('Y',Y.shape,Y.nnz)
    for T in (X,self.Z):T.resize(Y.shape)
    B=self.diag(self.Z,0,True);C=self.diag(self.Z,1,True)
    M={(0,0):B.conj().T@C,(1,0):X.conj().T@C,(0,1):B.conj().T@Y,(1,1):X.conj().T@Y}
    report('cross',M[1,1].nnz)
    for side,T in enumerate([X,Y]):
        F=self.diag(T,side)
        G=self.diag(T,1-side,True)
        report('quad',side,F.nnz,G.nnz)
        M[2-2*side,2*side]=(F.conj().T@G)*.5
        del F,G
    for k,A in M.items():
        M[k]=(A+A.conj().T)/8
        report(k,A.nnz,scores(self.a0,M[k]))
    self.coef=M
 def solve(self,s=1.,t=1.,x=None):
    if x is None:x=self.a0
    A=sum(B*(s**i*t**j) for (i,j),B in self.coef.items())
    val,V=eigsh(A,k=1,v0=x,which='LA',tol=1e-11,ncv=40)
    v=V[:,0]
    report('solve',s,t,'score',val[0],'c',self.K*(val[0]-17/32),'diff',self.K*(val[0]-.5)-.5*sqrt(self.K),'overlap',abs(np.vdot(x,v)))
    return v
 def scale(self,x):
    p={k:scores(x,A) for k,A in self.coef.items()}
    Y=np.array([[-2*p[2,0],-p[1,1]],[-p[1,1],-2*p[0,2]]])
    return np.linalg.solve(Y,[p[1,0],p[0,1]])
if __name__=='__main__':
    u=Family()
    u.quad()
    v=u.solve()
    u.save('v1.dat',v)
    for i in range(6):
        s,t=u.scale(v)
        v=u.solve(s,t,v)
    u.save('v2.dat',v)
