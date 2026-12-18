"""Auxiliary numerical checks of the operator proof. Requires only NumPy.
The inequalities for arbitrary dimensions are established analytically in optimality.tex.
"""
import os
for k in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"):
    os.environ[k]="1"
import numpy as np
from itertools import product
rng=np.random.default_rng(170032)
idx=list(product(range(2),repeat=2))
def rand(d,n):
    return rng.normal(size=(d,n))+1j*rng.normal(size=(d,n))
def unit(r):
    Q,_=np.linalg.qr(rand(r,r))
    return Q
def source():
    A=np.zeros((2,3,4));B=np.zeros((2,4,3))
    for j in (0,1):
        A[j,0,j]=A[j,1+j,j+2]=.5
        B[:,j,0]=B[:,j+2,j+1]=np.array([1,(-1)**j])/np.sqrt(8)
    return np.kron(A,B)
def mat(M,indices,r):
    H=np.zeros((12,r,12,r),complex)
    H[np.ix_(indices[1],range(r),indices[0],range(r))]=M.reshape(6,r,6,r)
    H=H.reshape(12*r,12*r)
    return H+H.conj().T
def onescore(M,N,d,e,omega,check_optimum=False):
    MM=M.reshape(3,2,d,3,2,d)
    NN=N.reshape(2,3,e,2,3,e)
    P=mat(M,[np.array([4*a+2*t+k for a in range(3) for t in range(2)]) for k in range(2)],d)
    Q=mat(N,[np.array([6*s+b+3*j for s in range(2) for b in range(3)]) for j in range(2)],e)
    psi=np.kron(source(),omega[np.newaxis,:,:])
    z=np.array([1,-1,-1,1])[:,None,None]
    W=(psi+z*(P@psi))/2
    W=(W+W[::-1]@Q.T)/2
    fullscore=np.linalg.norm(W)**2
    def E(x=None,y=None):
        c=omega
        if x is not None:c=x@c
        if y is not None:c=c@y.T
        return np.vdot(omega,c)
    def op(a,b):return E(a,b).real
    def cost(x,side,wh,wl):
        y=x.conj().T
        C=.5*(wh*x@y+wl*y@x)
        return (E(C) if side==0 else E(None,C)).real
    def terms(h,l):
        a,b=h
        s,t=l
        X0=MM[2*a,b,:,s,t,:];X1=MM[a,b,:,2*s,t,:]
        Y0=NN[a,2*b,:,s,t,:];Y1=NN[s,t,:,a,2*b,:].conj().T
        return op(X1,Y1)-op(X0,Y0)
    def budget(h,l):
        a,b=h
        s,t=l
        wh=.5+.5*(h==(0,0));wl=.5+.5*(l==(0,0))
        Mpart=sum(cost(MM[i,b,:,j,t,:],0,wh,wl) for i,j in product(range(3),repeat=2)
           if (i>0)==a and (j>0)==s)
        Npart=sum(cost(NN[a,i,:,s,j,:],1,wh,wl) for i,j in product(range(3),repeat=2)
           if (i>0)==b and (j>0)==t)
        return Mpart+Npart
    left=E(MM[1,0,:,1,0,:]-MM[2,0,:,2,0,:]).real
    right=E(None,NN[0,1,:,0,1,:]-NN[0,2,:,0,2,:]).real
    cross={(h,l):terms(h,l) for h,l in product(idx,repeat=2)}
    budgets={(h,l):budget(h,l) for h,l in product(idx,repeat=2)}
    assert abs(sum(budgets.values())-7)<1e-11
    assert abs(fullscore-(1+(left+right+sum(cross.values()))/8)/4)<1e-12
    margins=[]
    for i,h in enumerate(idx):
        for j,l in enumerate(idx[:i+1]):
            margin=budgets[h,l]-cross[h,l]
            if i!=j:margin+=budgets[l,h]-cross[l,h]
            elif i==1:margin+=1-right
            elif i==2:margin+=1-left
            assert margin>=-1e-11
            margins.append(margin)
    assert abs(sum(margins)-32*(17/32-fullscore))<1e-11
    if check_optimum:
        assert abs(fullscore-17/32)<1e-12
        assert max(margins)<1e-11
    return fullscore
def opt():
    q=np.sqrt(6)/4
    A=np.array([[.5,-q,q],[q,.75,.25],[q,-.25,-.75]])
    M=np.zeros((6,6),complex);N=M.copy()
    M[0,0]=N[0,0]=1j
    M[np.ix_([1,2,4],[1,2,4])]=N[np.ix_([3,1,2],[3,1,2])]=A
    M[3,5]=M[5,3]=N[4,5]=1
    N[5,4]=-1
    return M,N
if __name__=="__main__":
    count=0
    for d,e in [(1,1),(2,2),(2,3),(4,3),(3,5)]:
        for trial in range(50):
            psi=rand(d,e);psi/=np.linalg.norm(psi)
            if trial==0:
                M,N=opt()
                val=onescore(np.kron(M,np.eye(d)),np.kron(N,np.eye(e)),d,e,psi,True)
            else:
                val=onescore(unit(6*d),unit(6*e),d,e,psi)
            count+=1
    print("Consistent sector, budget and direct probabilities in",count,"tests")

if __name__=="__main__":
    # Negative control for an incorrect preliminary trace argument.
    # The two block matrices are PSD but the indicated trace is the flip.
    eye=np.eye(2)
    C=[[np.kron(np.outer(eye[i],eye[j]),eye) for j in range(2)] for i in range(2)]
    D=[[np.kron(eye,np.outer(eye[i],eye[j])) for j in range(2)] for i in range(2)]
    assert min(np.linalg.eigvalsh(np.block(C)))>-1e-12
    assert min(np.linalg.eigvalsh(np.block(D)))>-1e-12
    tr=sum(C[i][j]@D[j][i] for i,j in product(range(2),repeat=2))
    anti=np.array([0,1,-1,0])/np.sqrt(2)
    def expected(a):return anti@a@anti
    assert np.allclose(tr,np.eye(4)[[0,2,1,3]])
    assert abs(expected(tr)+1)<1e-12
    y=D[0][1]
    lhs=abs(expected(C[0][1]@y.T+C[1][0]@y))
    wrong=expected(C[0][0]@y@y.T+C[1][1]@y.T@y)
    right=expected(C[0][0]@y.T@y+C[1][1]@y@y.T)
    assert np.allclose([lhs,wrong,right],[1,0,1])
    print("Swap on antisymmetric state and old versus new pairing",expected(tr),lhs,wrong,right)
