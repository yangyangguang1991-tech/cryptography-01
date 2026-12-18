"""Direct linear-algebra check, independent of the word lift and of memory verify.py."""
from itertools import product
from math import sqrt
import numpy as np

I=np.eye
X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1])
def reflection(s):
    left,right,A,edges=s
    P=np.zeros((12,12),complex)
    P[np.ix_(left,right)]=A
    for j,k,z in edges: P[j,k]=z
    P+=P.conj().T.copy()
    assert np.allclose(P@P,I(12))
    return P
a=sqrt(6)/4
P=reflection(([2,4,8],[3,5,9],[[.5,a,a],[-a,.75,-.25],[a,.25,-.75]],[(0,1,-1j),(6,11,1),(7,10,1)]))
Q=reflection(([1,2,6],[4,5,9],[[.75,-.25,-a],[.25,-.75,a],[a,a,.5]],[(0,3,-1j),(8,10,1),(7,11,-1)]))
assert all((i^j)&1 for i,j in zip(*np.nonzero(P)))
# r,b,c | f,d,e
U=np.zeros((2,3,4))
V=np.zeros((2,4,3,2))
for j,t in product(range(2),repeat=2):
    U[j,t*(1+j),j+2*t]=.5
    V[:,j+2*t,t*(1+j),t]=[.5,(-1)**j*.5]
def act(A,B,C,D,Y):
    Y=Y.reshape(2,3,4,2,4,3,-1).transpose(0,3,1,4,2,5,6).reshape(2,2,12,12,-1)
    for i,M in enumerate([A,B,C,D]):
        Y=np.moveaxis(np.tensordot(M,Y,axes=(1,i)),0,i)
    return Y.reshape(2,2,3,4,4,3,-1).transpose(0,2,4,1,3,5,6).reshape(576,-1)
def J(Y):return act(Z,Z,P,I(12),Y)
def T(Y):return act(X,X,I(12),Q,Y)
def proj(Y):
    ZY=Y+J(Y)
    return (ZY+T(ZY))/4
u=U.ravel()
v=V.reshape(24,2)
uv=np.kron(u[:,None],v)
B=np.kron(I(24),v)
w=proj(uv)
assert np.allclose(proj(w),w)
D=B.T@w
leak=w-B@D
np.set_printoptions(precision=9,suppress=True)
if __name__=='__main__':
    for y in (J(uv),T(uv),J(T(uv)),w,leak):
        print('compression\n',uv.T@y,'\nGram\n',y.conj().T@y)
    print('D')
    for i,r in enumerate(D):
        if np.linalg.norm(r)>1e-13:print(i//2,i%2,r)
    print('plus leak',np.linalg.norm(leak.sum(axis=1))**2/2)
