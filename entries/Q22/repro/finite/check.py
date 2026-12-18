"""Arithmetic and direct matrix checks for finite transition obstruction."""
from fractions import Fraction as Q
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from numpy.linalg import norm,eigvalsh,eigh
from functools import reduce
rng=np.random.default_rng(931101)
I2=np.eye(2)
Z=np.diag([1.,-1.]);X=np.array([[0.,1.],[1.,0.]])
def word(A,i,n):return reduce(np.kron,[A if j==i else I2 for j in range(n)])
def reflection():
    H=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    U,_=np.linalg.qr(H)
    return U@Z@U.conj().T
def sym(A,B):return (A@B+B@A)/2
def comm(A,B):return A@B-B@A
def check(n):
    B=[np.kron(word(Z,i,n),np.kron(reflection(),I2)) for i in range(n)]
    C=[np.kron(word(X,i,n),np.kron(I2,reflection())) for i in range(n)]
    I=np.eye(len(B[0]))
    A=sum(B)/n; E=sum(C)/n;AA=A@A;EE=E@E
    U=[2*sym(A,b) for b in B]
    M=sum(u@u for u in U)/n
    T=sum(c@EE@c for c in C)/n
    T4=sum(c@EE@EE@c for c in C)/n
    L=4*sym(AA,E)-4*E/n
    W=M-4*AA@AA
    assert norm(sym(E,L)-4*sym(AA,EE)+comm(E,comm(E,AA))+4*EE/n)<1e-10
    for u,c in zip(U,C):assert norm(sym(u,c)-2*c/n)<1e-11
    for t in [-1.5,0.,.125,.75,1.,3.]:
        F=2*AA+t*E
        var=sum((u+t*c-F)@(u+t*c-F) for u,c in zip(U,C))/n
        assert norm(var-W+t*L-t*t*(I-EE))<1e-10
    penalty=3*(13/n)**(2/3)+76/n
    gap=eigvalsh(4*AA@AA+sym(4*AA-I,T)+T4-M)[-1]
    assert gap<=penalty
    return gap
def smooth(n,sig):
    h=rng.uniform(-1,1,n)
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    R=x+x.conj().T
    D=R*np.exp(-(h[:,None]-h[None,:])**2/(8*sig**2))
    a=1+11*sig;N=5000
    t=np.linspace(-a,a,N+1)
    F=np.exp(-(t[:,None]-h)**2/(4*sig**2))/((2*np.pi)**.25*np.sqrt(sig))
    for j,G in enumerate([D,sym(np.diag(h),D)]):
        H=(F.T@(F*t[:,None]**j))*(2*a/N)*R
        assert norm(H-G)<1e-10
    err=norm(D-R,2)
    assert err<=norm(comm(np.diag(h),R),2)/(np.sqrt(2*np.pi)*sig)+1e-12
if __name__=='__main__':
    assert Q(13,525)**2 < ((Q(2,5)-Q(76,525))/3)**3
    assert 2>(1+Q(2,5)+Q(4,300))**2
    assert 64**2 < 26**2*2*Q(314,100)
    for sig in [.03,.1,.5,1.,2.]:smooth(9,sig)
    gaps=[check(n) for n in range(1,6) for _ in range(4)]
    print('constants exact, 5 quadratures, 20 matrix cases. Max raw gap',max(gaps))
