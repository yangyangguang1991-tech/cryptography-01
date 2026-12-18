"""Exact column arithmetic for certificates with real quadratic weights."""
from fractions import Fraction as F
from itertools import product
from math import lcm


def add(p,q): return p[0]+q[0],p[1]+q[1]
def sub(p,q): return p[0]-q[0],p[1]-q[1]
def mul(p,q): return p[0]*q[0]+2*p[1]*q[1],p[0]*q[1]+p[1]*q[0]
def inv(p):
    d=p[0]*p[0]-2*p[1]*p[1]
    return F(p[0],d),F(-p[1],d)
def sign(p):
    a,b=p
    if not a: return (b>0)-(b<0)
    if not b or (b>0)==(a>0): return (a>0)-(a<0)
    return ((a>0)-(a<0))*(1 if a*a>2*b*b else -1)
def unpack(triple): return F(triple[0],triple[2]),F(triple[1],triple[2])
def pack(p):
    d=lcm(p[0].denominator,p[1].denominator)
    return [int(d*p[0]),int(d*p[1]),d]


def symbol(i,j):
    if i<2 and j<2: return (i+j)%2
    if i>=2 and j>=2: return i-2 if i==j else None
    return 2+2*i+j-2 if i<2 else 6+2*(i-2)+j


def cells(n,weighted):
    result=[(0,0,0,(1,0))]
    for _ in range(n):
        result=[(4*a+i,4*b+j,10*z+h,mul(w,(0,1) if weighted and i>=2 else (1,0)))
                for a,b,z,w in result for i,j in product(range(4),repeat=2)
                if (h:=symbol(i,j)) is not None]
    return result


def check(a,b,theta,n=2,weighted=True):
    rows=cells(n,weighted)
    active={z for i,j,z,_ in rows if a>>i&1}&{z for i,j,z,_ in rows if b>>i&1}
    if set(theta)!=active or not all(sign(t)>0 for t in theta.values()): return False
    reciprocal={z:inv(t) for z,t in theta.items()}
    A,B,L,R=([ (0,0) for j in range(4**n)] for _ in range(4))
    for i,j,z,w in rows:
        if a>>i&1:
            A[j]=add(A[j],w)
            if z in active: L[j]=add(L[j],mul(w,theta[z]))
        if b>>i&1:
            B[j]=add(B[j],w)
            if z in active: R[j]=add(R[j],mul(w,reciprocal[z]))
    return all(sign(sub(mul(B[j],A[k]),mul(L[j],R[k])))>=0 for j,k in product(range(4**n),repeat=2))
