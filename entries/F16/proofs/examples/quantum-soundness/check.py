"""Numerical checks of the order of adjoints, weighted Gram correction and
degree-two Schur estimates. The proof is analytic in arbitrary dimension."""
import numpy as np
from itertools import product
from math import sqrt
rng=np.random.default_rng(761117)
def cn(d):
 return rng.normal(size=d)+1j*rng.normal(size=d)
def adj(x):return x.conj().T
def ps(x,a):
 w,u=np.linalg.eigh(x)
 assert min(w)>-2e-9
 return (u*(np.maximum(w,0)**a if a>0 else np.where(w>1.e-8, np.maximum(w,1.e-12)**a,0)))@adj(u)
def blocks(x,n):
 return x.reshape(len(x)//n,n,x.shape[1]//n,n).transpose(0,2,1,3)
def col(B):return np.einsum('ijka,ijkb->ab',B.conj(),B)
def row(B):return np.einsum('ijak,ijbk->ab',B,B.conj())
def op(A):return np.linalg.norm(A,2)
def tensor(a,b):return np.kron(a,b)
P=np.array(list(product((-1.,1.),repeat=4)))
Y=np.array([np.kron(x[:2],x[2:]) for x in P])
d=Y.shape[1];l=3
assert np.allclose(Y.T@Y/len(Y),np.eye(d))
def build(n,S):
 # Full answer measurements normalized by the mean effect of the selector.
 E=[]
 for x in P:
  a=cn((n,n,4));b=np.array([z@adj(z) for z in a.transpose(2,0,1)])
  w=ps(b.sum(axis=0),-0.5)
  E.append([w@z@w for z in b[:2]])
 E=np.array(E)
 w=ps(E.sum(axis=1).mean(axis=0),-0.5)
 E=w@E@w
 assert op(np.mean(E.sum(axis=1),axis=0)-np.eye(n))<1e-9
 out=rng.normal(size=(len(E),2,l))
 out/=np.linalg.norm(out,axis=2,keepdims=True)
 U=np.zeros(((d+l)*n,)*2,complex)
 for i,y in enumerate(Y):
  for j,v in enumerate(out[i]):
   a=np.r_[y,v]
   U+=tensor(np.outer(a,a),E[i,j])/len(Y)
 K=U[:d*n,:d*n];L=U[d*n:,d*n:];F=U[:d*n,d*n:]
 V=ps(K,-.5)@F@ps(L,-.5)
 assert op(V)<1.0000001
 assert op(np.trace(blocks(K,n),axis1=0,axis2=1)-d*np.eye(n))<2e-8
 assert op(np.trace(blocks(L,n),axis1=0,axis2=1)-np.eye(n))<2e-8
 # The trace-norm distance tests against the entire opposite matrix algebra.
 Sigma=tensor(np.eye(d),S)
 w=ps(Sigma,.5);R=ps(K,.5)
 a,b,c=np.linalg.svd(R@Sigma)
 U=a@c
 dist=sum(abs(np.linalg.eigvalsh(w@(K-np.eye(n*d))@w)))
 residual=np.linalg.norm((R-U)@w)**2
 assert residual <= dist+1e-7
 J=blocks(adj(U)@V@ps(L,.5),n)
 B=blocks(F,n)
 assert op(col(J))<1.0000001
 assert op(row(J))<d+1.e-7 and op(row(B))<d+1.e-7
 assert np.trace(S@row(B-J)).real<=residual+1.e-7
 return B,J,sqrt(residual)
def score(A,B,phi,c):
 v=0j
 for i in range(d):
  for j in range(l):
   t=tensor(A[i,j],B[i,j])
   v+=c[i]*np.vdot(phi,t@phi)
 return v
err=0;mx=0;wrong=0;tests=0
for a,b in [(2,2),(2,3),(3,2),(3,4),(4,3)]:
 for _ in range(32):
  phi=cn((a,b));phi/=np.linalg.norm(phi)
  S=phi@adj(phi);R=phi.T@phi.conj()
  B,J,e=build(a,S);C,K,f=build(b,R)
  phi=phi.ravel()
  c=rng.random(d)
  x=score(B,C,phi,c)
  y=score(J,K.conj().swapaxes(-1,-2),phi,c)
  assert abs(y)<=max(c)+1e-7
  assert abs(x-y)<=sqrt(d)*(e+f)+1.e-7
  err=max(err,abs(x.imag));mx=max(mx,abs(y))
  wrong+=int(op(row(J))>1 or op(row(K))>1)
  tests+=1
print(dict(noncommuting_examples=tests,imaginary_roundoff=float(err),max_corrected=float(mx),reverse_order_exceeds_one=wrong))
# Force the order issue by an explicit block column with concentrated row mass.
F=np.zeros((2,1,2,2),complex);F[0,0,0,0]=F[1,0,0,1]=1
assert op(col(F))==1 and op(row(F))==2
# Test the nearest-contraction proof with arbitrary unequal vectors, where
# the closest contraction can have one singular value strictly below one.
p=np.diag([3.,1.]);q=np.diag([1.,4.]);U=np.diag([1/3,1])
R=q-U@p;E=np.diag([0.,1.])
assert np.linalg.norm(R)**2<=np.linalg.norm(q@E)**2-np.linalg.norm(p@E)**2
print('adjoint order and nonunitary projection examples passed')
