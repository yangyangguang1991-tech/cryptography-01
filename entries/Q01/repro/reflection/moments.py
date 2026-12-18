"""Sparse integer contractions. Run from this directory with Python >= 3.10."""
import contextlib,io
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
with contextlib.redirect_stdout(io.StringIO()):
    from verify_clifford import p,q
# centre j,b,s,L,R. Leaf k,t,h. L,R are auxiliary indices in {0,1,2,3}.
def action(M):
    by=defaultdict(list)
    for (x,y),B in M.items():
        for L,l in product(range(4),repeat=2):
            if B[L][l]:by[y,l].append((x,L,B[L][l]))
    return by
U,V=action(p),action(q)
leaf=[(k,t,t*(1+k)) for k,t in product(range(2),repeat=2)]
base={(j,s*(1+j),s,z,z):1 for j,s,z in product(range(2),range(2),range(4))}
def clean(D):return {x:y for x,y in D.items() if y}
def expand(B):return {c+v:x for c,x in B.items() for v in leaf}
def squeeze(B):
    R=defaultdict(int)
    for key,x in B.items():
        if key[5:] in leaf:R[key[:5]]+=x
    return clean(R)
def transform(B,side):
    R=defaultdict(int)
    for key,x in B.items():
        j,b,s,l,r,k,t,h=key
        R[key]+=4*x
        if side==0:
            for y,L,z in U[4*b+2*t+k,l]:
                R[j,y//4,s,L,r,y%2,(y//2)%2,h]+=(-1)**j*z*x
        else:
            for y,L,z in V[6*s+3*j+h,r]:
                R[(y//3)%2,b,y//6,l,L,k,t,y%3]+=(-1)**k*z*x
    return clean(R)
def P(B):return transform(transform(B,0),1) # 64 Pi
def A(B):return squeeze(P(expand(B))) # 256 A
def Ac(B):
    modes={m for m in (key[5:] for key in B)}
    return {key+v:x for v in modes for key,x in A({r[:5]:w for r,w in B.items() if r[5:]==v}).items()}
def scale(a,X):return {r:x*a for r,x in X.items()}
def plus(*args):
    v=defaultdict(int)
    for D in args:
        for r,x in D.items():v[r]+=x
    return clean(v)
def dot(B,C):return sum(x*C.get(k,0) for k,x in B.items())
if __name__=='__main__':
    psi=expand(base)
    Ppsi=P(psi)
    print('central action on initial state',len(A(base)),A(base)==scale(136,base))
    print('base square norm',dot(psi,psi),'Ppsi',len(Ppsi))
    assert transform(transform(psi,0),1)==transform(transform(psi,1),0)
    assert P(Ppsi)==scale(64,Ppsi)
    W=plus(Ppsi,scale(-34,psi))
    print('residual incidence',len(W),'centre marginal',len(squeeze(W)))
    print('moments',F(dot(W,W),64**3),F(dot(W,Ac(W)),64**3*256))
    vec=[W]
    for i in range(10):vec.append(Ac(vec[-1]))
    vals=[F(dot(W,v),64**3*256**i) for i,v in enumerate(vec)]
    print(*vals)
    print('norms',*[len(z) for z in vec])
