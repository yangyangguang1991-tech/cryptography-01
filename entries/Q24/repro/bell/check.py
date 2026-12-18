"""Independent numerical consistency checks for the matrix paper. python -B check.py."""
import numpy as np
from numpy.linalg import norm, svd, eigh
rng=np.random.default_rng(492871)
H=lambda x:x.conj().T
def polar(x):
    u,_,v=svd(x,full_matrices=False)
    return u@v
def rand(s):return rng.normal(size=s)+1j*rng.normal(size=s)
def unit(n):return polar(rand((n,n)))
def pair(n,m):
    u=rand((2,n,m))
    return u*np.sqrt(2)/norm(u)
def chk(x,y):np.testing.assert_allclose(x,y,atol=2e-9,rtol=2e-9)
def controlled(n,m):
    a,b=unit(n),unit(n)
    return sum(np.kron(np.outer(a[:,i],b[:,i].conj()),unit(m)) for i in range(n))
def one(U,V,M,N):
    b,h=U[0].shape
    e,f=V[0].shape
    chk(H(M)@M,np.eye(b*e))
    chk(H(N)@N,np.eye(h*f))
    w=np.array([[np.kron(u,v) for v in V] for u in U])
    def J(x):
        return np.array([[(-1)**j*(M if k==0 else H(M))@x[j,1-k] for k in range(2)] for j in range(2)])
    def T(x):
        return np.array([[(-1)**k*x[1-j,k]@(N if j==0 else H(N)) for k in range(2)] for j in range(2)])
    chk(J(T(w)),T(J(w)))
    chk(J(J(w)),w);chk(T(T(w)),w)
    z=(w+J(w))/2
    p=norm((z+T(z))/4)**2
    out=w[0,0]+M@w[0,1]+w[1,0]@N-M@w[1,1]@N
    chk(norm(out)**2,16*p)
    W=np.hstack(U);F=np.kron(W,np.eye(e))
    G=np.kron(H(W)@W,np.eye(e));Z=H(F)@M@F
    a,c=[np.kron(np.eye(h),v) for v in V]
    A,B=np.vstack([a,a@N]),np.vstack([c,-c@N])
    chk(F@A+M@F@B,out)
    chk(np.trace(H(A)@G@A+H(B)@G@B+2*H(A)@Z@B).real,16*p)
    assert np.linalg.eigvalsh(np.block([[G,Z],[H(Z),G]])).min()>-1e-8
    X,Y=F@A,F@B
    opt=norm(X+polar(X@H(Y))@Y)**2
    chk(opt,norm(X)**2+norm(Y)**2+2*sum(svd(Y@H(X),compute_uv=False)))
    assert opt>=16*p-1e-9
    L=[np.kron(np.eye(b),V[0])+(-1)**j*M@np.kron(np.eye(b),V[1]) for j in (0,1)]
    R,S=[l@np.kron(u,np.eye(f)) for l,u in zip(L,U)]
    chk(R+S@N,out)
    def k(l,D):return np.einsum('ipjp->ij',(H(l)@D@l).reshape(b,f,b,f))
    D=rand((b*e,b*e));D=H(D)@D/(b*e)+np.eye(b*e)
    dual=2*max(norm(k(l,np.eye(b*e)+d),2) for l,d in zip(L,[D,np.linalg.inv(D)]))
    assert 16*p<=dual+1e-9
    return p
for i in range(48):
    b,h,e,f=rng.integers(1,5,4)
    U,V=pair(b,h),pair(e,f)
    M,N=unit(b*e),unit(h*f)
    one(U,V,M,N)
    assert one(U,V,M,controlled(h,f))<=.5+1e-9
    C=controlled(e,b).reshape(e,b,e,b).transpose(1,0,3,2).reshape(b*e,b*e)
    assert one(U,V,C,N)<=.5+1e-9
    U=np.array([np.outer(rand(b),rand(h)) for j in range(2)])
    U*=np.sqrt(2)/norm(U)
    assert one(U,V,M,N)<=.5+1e-9
# unlabelled example: verify the zero linear coefficient for all W by matrix identity
V=np.array([[[1.,1.]],[[1j,1j]]])/np.sqrt(2)
Z=np.diag([1.,-1.])
A=np.vstack([V[0],V[0]@Z]);B=np.vstack([V[1],-V[1]@Z])
chk(A@H(A)+B@H(B),2*np.eye(2));chk(A@H(B)+B@H(A),0)
chk(one(np.array([[[np.sqrt(2)]],[[0]]]),V,np.array([[-1j]]),Z),.5)
# exact target uses the fixed finite witness, grouping the recorded bits separately
U=np.zeros((2,3,2));V=np.zeros((2,2,3))
for j in (0,1):
    U[j,0,0]=U[j,1+j,1]=V[j,0,0]=V[j,1,1+j]=np.sqrt(.5)
def tab(entries):
    z=np.zeros((12,12),complex)
    for a,row in zip([-1j,1,-1,.5,np.sqrt(3/8),-np.sqrt(3/8),.75,-.75,.25,-.25],entries):
        for i,j in row:z[i,j]=a
    return z+H(z)
P=tab([[(0,1)],[(6,11),(7,10)],[],[(2,3)],[(2,5),(2,9),(3,8)],[(3,4)],[(4,5)],[(8,9)],[(5,8)],[(4,9)]])
Q=tab([[(0,3)],[(8,10)],[(7,11)],[(6,9)],[(2,9),(4,6),(5,6)],[(1,9)],[(1,4)],[(2,5)],[(2,4)],[(1,5)]])
M=P[::2,1::2];N=Q[np.ix_([0,1,2,6,7,8],[3,4,5,9,10,11])].T
chk(one(U,V,M,N),17/32)
print('48 general, 96 controlled, 48 rank-one, 2 fixed examples, all checks passed')

from fractions import Fraction
import numpy as np
# Exact threshold for physical operator Schmidt rank
A=np.array([[[-2,0],[0,-2],[1,11]],[[0,0],[-4,4],[1,6]]],dtype=object)
L=np.array([[-1,-1],[3,4],[7,4],[5,-6],[0,5],[3,-2]],dtype=object)
def witness(A,L,verbose=False):
    g=L.T@L
    a,b,c=g[0,0],g[0,1],g[1,1]
    D=a*c-b*b
    mt=2*L@np.array([[c,-b],[-b,a]],dtype=object)@L.T-D*np.eye(6,dtype=object)
    nt=-mt.reshape(3,2,3,2).transpose(1,0,3,2).reshape(6,6)
    assert (mt==mt.T).all() and (nt==nt.T).all()
    for m in [mt,nt]: assert (m@m==D*D*np.eye(6,dtype=object)).all()
    B=[A[0].T,-A[1].T]
    S=int((A*A).sum())
    W=np.array([[np.kron(u,v) for v in B] for u in A],dtype=object)
    Z=D*D*W[0,0]+D*mt@W[0,1]+D*W[1,0]@nt-mt@W[1,1]@nt
    p=Fraction(int((Z*Z).sum()),4*S*S*D**4)
    # Independent evaluation using signed flips on all four matrices
    j=t=jt=0
    for i in (0,1):
        for k in (0,1):
            j+=(-1)**i*(W[i,k]*(mt@W[i,1-k])).sum()
            t+=(-1)**k*(W[i,k]*(W[1-i,k]@nt)).sum()
            jt-=(-1)**(i+k)*(W[i,k]*(mt@W[1-i,1-k]@nt)).sum()
    j=Fraction(j,S*S*D);t=Fraction(t,S*S*D);jt=Fraction(jt,S*S*D*D)
    assert (1+j+t+jt)/4==p
    if verbose:print('OSR',S,D,g.tolist(),j,t,jt,p,float(p))
    return p
assert witness(A,L,True)>Fraction(1,2)
