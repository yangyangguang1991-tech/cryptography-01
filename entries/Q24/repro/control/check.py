"""Exact integer witness and physical projection check for the directional rank theorem."""
import numpy as np
from fractions import Fraction
from itertools import combinations,permutations,product

def det(T):
    n=len(T)
    if n==0:return 1
    if n==1:return int(T[0,0])
    return sum((-1)**i*int(T[0,i])*det(np.delete(T[1:],i,1)) for i in range(n) if T[0,i])
def adj(T):
    n=len(T)
    return np.array([[(-1)**(i+j)*det(np.delete(np.delete(T,j,0),i,1)) for j in range(n)] for i in range(n)],dtype=object)
def rank(T):
    for r in range(min(T.shape),0,-1):
        for i in combinations(range(T.shape[0]),r):
            for j in combinations(range(T.shape[1]),r):
                d=det(T[np.ix_(i,j)])
                if d:return r,i,j,d
    return 0,(),(),0
E=lambda n:np.eye(n,dtype=object)
X=E(2)[::-1];Z=np.diag([1,-1]).astype(object)
K=np.array([[0,0,6,3,3,-5],[0,0,3,1,-1,-3],[-6,-3,0,2,5,1],
            [-3,-1,-2,0,1,2],[-3,1,-5,-1,0,-5],[5,3,-1,-2,5,0]],dtype=object)
A=np.array([[[0,5],[0,6],[-6,0]],[[0,5],[0,-6],[-6,0]]],dtype=object)
B=np.array([[[1,5,-1],[4,-1,4]],[[4,3,-2],[2,-4,-4]]],dtype=object)
D=np.diag([-1,1,1,-1,1,-1])
O=np.array([[0,4,3],[0,3,-4],[5,0,0]],dtype=object)
d=det(9*E(6)-K)
M=(9*E(6)+K)@adj(9*E(6)-K)@D
N=sum(np.kron(U,O@np.diag(E(3)[i])) for i,U in enumerate([E(2),X,Z]))
def pt(T,a,b):
    return T.reshape(a,b,a,b).transpose(2,1,0,3).reshape(a*b,a*b)
def rearr(T,a,b):
    return T.reshape(a,b,a,b).transpose(0,2,1,3).reshape(a*a,b*b)
def chk(P,z):
    return (P@P.T==z*z*E(len(P))).all()
assert chk(M,d) and chk(N,5)
assert chk(pt(N,2,3),5) and not chk(pt(M,3,2),d)
for W,a,b,r in [(M,3,2,4),(N,2,3,3)]:
    res=rank(rearr(W,a,b))
    print('rank minor',res);assert res[0]==r
u=int((A*A).sum());v=int((B*B).sum())
a,b,c,f=[np.kron(j,k) for j in A for k in B]
L=5*d*a+5*M@b+d*c@N-M@f@N
p=Fraction(int((L*L).sum()),4*u*v*(5*d)**2)
print('u v d, p:',u,v,d,p,float(p))
assert p>Fraction(513,1000)
# Standard register order (label k, B, B') on Bob; (label j, C, C') on Charlie.
T=E(6)*0
P=np.block([[T,M],[M.T,T]])
Q=np.block([[T,N.T],[N,T]])
assert chk(P,d) and chk(Q,5)
branches=[np.zeros((12,12),dtype=object) for _ in range(4)]
for z,x in product(range(2),repeat=2):
    R=branches[2*z+x]
    for j,k in product(range(2),repeat=2):
        # Bell ket (|0,z>+(-1)^x |1,1-z>)/sqrt(2), F in X basis
        R[6*k:6*k+6,6*j:6*j+6]=(-1)**(j*x+k*(j^z))*np.kron(A[j],B[k])
mass=won=0
for i,R in enumerate(branches):
    for z,x in product(range(2),repeat=2):
        Y=(d*E(12)+(-1)**z*P)@R@(5*E(12)+(-1)**x*Q.T)
        w=Fraction(int((Y*Y).sum()),64*u*v*d*d*25)
        mass+=w
        if 2*z+x==i:won+=w
assert mass==1 and won==p
print('direct measurement',won)
