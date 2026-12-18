"""Direct signed-permutation ciphertext experiment, no use of the word identities.
Integers are numerator amplitudes. Local 48 by 48 matrices are used directly.
"""
from itertools import product
from collections import defaultdict
from fractions import Fraction as F
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from verify_clifford import p,q

def columns(T):
    C=defaultdict(list)
    for (to,fr),block in T.items():
        for i,j in product(range(4),repeat=2):
            if block[i][j]:C[fr,j].append((to,i,block[i][j]))
    return C
P,Q=columns(p),columns(q)

def gamma(u,i):
    return u^(1<<i),(-1)**((u>>(i+1)).bit_count()%2)

def encoded(n,i,sigma,u):
    # u has bit i zero. The two entries of an unnormalised +/- eigenvector
    # of the i-th signed shift are sent through the actual isometry.
    v,r=gamma(u,i)
    y=defaultdict(int)
    for j,s in product([0,1],repeat=2):
        for d in product(range(4),repeat=n):
            b=(s*(1+j),)+d
            c=(2*s+j,)+tuple((h//2)*(1+h%2) for h in d)
            for src,z in [(u,1),(v,sigma*r)]:
                v0=src
                for k in reversed(range(n)):
                    if d[k]%2:
                        v0,sign=gamma(v0,k)
                        z*=sign*(-1)**j
                for aux in range(4):y[b,c,aux,aux,v0]+=z
    return y

def projector_num(vec,i,sigma,bob):
    out=defaultdict(int)
    for key,w in vec.items():
        if not w:continue
        b,c,l,r,v=key
        out[key]+=4*w
        if bob:
            phase=(-1)**sum(h%2 for h in b[i+2:])
            for z,ll,val in P[4*b[0]+b[i+1],l]:
                B=(z//4,)+b[1:i+1]+(z%4,)+b[i+2:]
                out[B,c,ll,r,v]+=sigma*w*val*phase
        else:
            vv,phase=gamma(v,i)
            for z,rr,val in Q[3*c[0]+c[i+1],r]:
                C=(z//3,)+c[1:i+1]+(z%3,)+c[i+2:]
                out[b,C,l,rr,vv]+=sigma*w*val*phase
    return {k:w for k,w in out.items() if w}

def norm(vec):return sum(v*v for v in vec.values())
count=0
for n in [2,3]:
    for i in range(n):
        for sigma in [-1,1]:
            for u in range(2**n):
                if u&(1<<i):continue
                v=encoded(n,i,sigma,u)
                assert norm(v)==2*4*4*4**n  # input pair, central labels, shared four-level pair, leaves
                l=projector_num(v,i,sigma,True)
                r=projector_num(v,i,sigma,False)
                both=projector_num(l,i,sigma,False)
                assert both==projector_num(r,i,sigma,True)
                assert F(norm(l),64*norm(v))==F(19,32)
                assert F(norm(r),64*norm(v))==F(19,32)
                assert F(norm(both),4096*norm(v))==F(17,32)
                count+=1
print('PASS signed basis ciphertext experiments',count,'local 19/32, joint 17/32')
