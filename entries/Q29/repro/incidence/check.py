"""Direct checks of Section 1 and the coherent parity blocks. Only Python 3 and numpy."""
from fractions import Fraction as F
from itertools import product, combinations
import numpy as np
from math import sqrt
def bit(x,i):return x>>i&1
def sign(x):return (-1)**x
def parity(x):return sign(x.bit_count())
cases=0; wrong_phase=0
# Evaluate the uniform-basis block by raw overlaps between all qubit strings.
# The first two flag vectors are Hadamard columns, the others computational.
for r in range(2,13,2):
 D=1<<r;d=F(1,1<<(r//2));t=d/(1+2*d)
 for a in range(D//2):
  vs=[a,D-1-a]*2
  e=parity(a);sgn=[1,e,e,1]
  score=F(0);rawscore=F(0)
  for i,j in product(range(4),repeat=2):
   u=vs[i];v=vs[j]
   if (i<2)==(j<2):
    ov=F(int(u==D-1-v)*parity(v))
    pa=(i==j)-(1-t if i<2 else t)
    qa=(i==j)-(t if i<2 else 1-t)*sgn[i]*sgn[j]
    pq=pa*qa
   else:
    x,z=(u,v) if i<2 else (v,u)
    ov=d*parity(z)*parity(x&(D-1-z))
    pq=t*(1-t)*sgn[i]*sgn[j]
   score+=ov*pq
   rawscore+=ov*pq*(1 if (i<2)==(j<2) else e)
   if i==j:
    score+=pa if i>=2 else qa
    rawscore+=pa if i>=2 else qa
  assert (1+score/4)/4==F(1,2)+d*d/(4*(1+2*d))
  assert (rawscore!=score)==(e==-1)
  wrong_phase+=int(rawscore!=score);cases+=1
# Computational vectors instead of the closed overlap expression.
def kron(mats):
 z=[1.]
 for m in mats:z=np.kron(z,m)
 return z
Z=np.diag([1.,-1.]);X=Z[::-1,::-1]@np.array([[0.,-1.],[1.,0.]])
assert np.all(X==np.array([[0,1],[1,0]]))
bases=[np.array([[1.,1.],[1.,-1.]])/sqrt(2),np.eye(2)]
for r in (2,4,6):
 J=kron([Z@X]*r);ZZ=kron([Z]*r);XX=kron([X]*r)
 d=2.**(-r/2);t=d/(1+2*d)
 for a in range(2**(r-1)):
  b=2**r-1-a;e=parity(a)
  W=np.stack([kron([h[:,bit(s,i)] for i in range(r)]) for h in bases for s in (a,b)],axis=1)
  u=np.sqrt([1-t,1-t,t,t])/sqrt(2)
  v=np.sqrt([t,t,1-t,1-t])*[1,e,e,1]/sqrt(2)
  P=e*(np.eye(4)-2*np.outer(u,u));Q=e*(np.eye(4)-2*np.outer(v,v))
  for B in (P,Q):assert np.allclose(B@B,np.eye(4))
  val=np.diag(P)@np.diag(W.T@ZZ@W)+np.diag(Q)@np.diag(W.T@XX@W)+np.sum(P*Q*(W.T@J@W))
  assert abs(val/4-1-d*d/(1+2*d))<1e-12
 for mask in range(1,2**r-1):
  for a in range(1<<r):
   def raw(b):return kron([bases[bit(mask,i)][:,bit(b,i)] for i in range(r)])
   v=raw(a);w=raw((1<<r)-1-a)
   assert abs(v@ZZ@v)+abs(v@XX@v)<1e-12
   assert abs(w@J@v-parity(a)*parity(mask))<1e-12
# Exact word signs, including commuting edges and isolated labels.
paths=0
for k in range(1,5):
 edges=list(combinations(range(k),2))
 for graph in range(1<<len(edges)):
  c=[0]*k
  for h,(i,j) in enumerate(edges):
   if bit(graph,h): c[i]|=1<<j;c[j]|=1<<i
  for a,b,i in product(range(1<<k),range(1<<k),range(k)):
   def right(z):return parity((c[i]&z)>>(i+1))
   # Flag action on B^b A^a, in contrast with ordered Clifford insertion.
   assert right(a)*parity(c[i]&b)==sign(sum(bit(c[i],j)*(bit(a,j)*(j>i)+bit(b,j)) for j in range(k)))
   assert right(b)==sign(sum(bit(c[i],j)*bit(b,j) for j in range(i+1,k)))
   paths+=1
# Build V0 directly for an irregular commutation graph, with a complex input.
gs=[np.kron(X,np.eye(2)),np.kron(Z,X), np.kron(np.eye(2),1j*X@Z)]
k=len(gs);n=1<<k;c=[2,5,2]
def op(m,z):return kron([m if bit(z,i) else np.eye(2) for i in range(k)])
A=[op(Z,z) for z in c];B=[op(X,1<<i) for i in range(k)]
def word(ops,z):
 a=np.eye(len(ops[0]))
 for i in range(k):
  if bit(z,i):a=a@ops[i]
 return a
xi=np.arange(1,n+1,dtype=float)+1j*np.arange(n)
xi/=np.linalg.norm(xi)
V=np.zeros((n,n,n,4,4),dtype=complex)
for a,b in product(range(n),repeat=2):
 V[a,b]=np.einsum('i,jk->ijk',word(B,b)@word(A,a)@xi,word(gs,a)@word(gs,b))/n
assert np.linalg.norm(V.reshape(-1,4).conj().T@V.reshape(-1,4)-np.eye(4))<1e-11
for a,b,i in product(range(n),range(n),range(k)):
 for h in [0,1]:
  row=V[a^(1<<i),b] if h==0 else V[a,b^(1<<i)]
  lhs=parity(((a,b)[h]&c[i])>>(i+1))*np.einsum('ij,jab->iab',(A,B)[h][i],row)
  assert np.linalg.norm(lhs-V[a,b]@gs[i])<1e-12
print(dict(uniform_blocks=cases,rejected_initial_phase=wrong_phase,word_paths=paths,irregular_graph='direct isometry passed'))
