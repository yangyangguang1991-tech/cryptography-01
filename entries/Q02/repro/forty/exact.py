"""forty exact certificates for the full anticommuting game for K=8,...,40.
NumPy solves for a candidate inverse only. All acceptance tests are integer tests.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
import numpy as np
from lowmatch import matched,count
from mobius import setup,objective
from math import perm
import json,sys,time
blocks=setup(3)
cells=list(matched(blocks))
words={():0}
for l,i,j,A in cells:
    for w in A:words.setdefault(w,len(words))
m=len(words)
c=np.zeros(m,dtype=object)
for w,x in objective().items():c[words[w]]=x
def vectors(row,d):
    u=v=0
    for w,a in row:
        y=list(map(abs,w))
        a*=(-1)**sum(x>z for i,z in enumerate(y) for x in y[:i])
        odd={x for x in y if y.count(x)%2}
        if not set(range(1,d+1))<=odd:continue
        if len(odd)==d:u+=a
        if len(odd)==d+1:v+=a
    return u,v
def basis(rows,d):
    a,b=map(np.array,zip(*(vectors(row,d) for row in rows)))
    n=len(a)
    pin=[]
    for vec in ([a,b] if d else [a]):
        if any(vec):pin.append(int(np.argmax(abs(vec))))
    I=[i for i in range(n) if i not in pin]
    P=np.eye(n,dtype=int)[:,I]*2;Q=0*P
    if any(a):
        p=pin[0]
        P[p]=-2*a[I]//a[p]
        if not d:Q[p]=-2*b[I]//a[p]
    if d and any(b):
        q=pin[-1]
        P[q]=-2*b[I]//b[q]
    if d:
        assert not any(a@P) and not any(b@P)
    else:assert not any(a@P) and not any(a@Q+b@P) and not any(b@Q)
    return P,Q
from math import isqrt
import sharp
allcells=list(sharp.matched(blocks))
def current_basis(rows,d,K):
    a,b=map(np.array,zip(*(vectors(row,d) for row in rows)))
    e=np.zeros(len(a),dtype=int)
    if d==1 and any(a):
        e[2],e[6],e[9]=2,-2,2
    n=len(a)
    pin=[int(np.argmax(abs(a)))] if any(a) else []
    I=[i for i in range(n) if i not in pin]
    P=np.eye(n,dtype=int)[:,I]*2*(K-d);Q=0*P
    if any(a):
        p=pin[0]
        assert b[p]==e[p]==0
        P[p]=-2*((K-d)*a[I]-e[I])//a[p]
        Q[p]=-2*K*b[I]//a[p]
    return P,Q

def positive(M):
    # Fraction-free elimination, all successive leading minors strictly positive
    a=[row[:] for row in M]
    prev=1
    for k in range(len(a)):
        t=a[k][k]
        assert t>0
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                s=t*a[i][j]-a[i][k]*a[k][j]
                assert s%prev==0
                a[i][j]=s//prev
        prev=t

def cliff(w):
    v=list(map(abs,w))
    odd=sum(v.count(i)%2 for i in set(v))
    s=(-1)**sum(x>y for j,y in enumerate(v) for x in v[:j])
    return [s*(odd==0),s*(odd==1)]
def build(K):
    H=perm(K,5)**4 if K>=38 else perm(K,5)
    denom=4*K*H
    matrices=json.load(open('E%d.json'%K))
    assert len(blocks)==len(matrices)==12
    S=[];T=[];X=[];offset=0
    for l,((d,rows),Y) in enumerate(zip(blocks,matrices)):
        n=len(rows)
        weights,den=sharp.count(d,K) if K>=38 else count(d,K)
        if K>=38:den*=(K-d)**2
        assert H%den==0
        B=np.zeros((n,n,m),dtype=object)
        for k,i,j,A in (allcells if K>=38 else cells)[offset:offset+n*(n+1)//2]:
            assert k==l
            for w,v in A.items():
                B[i,j,words[w]]=B[j,i,words[w]]=sum(x*y for x,y in zip(v,weights))*(H//den)
        offset+=n*(n+1)//2
        P,Q=[U.astype(object) for U in (current_basis(rows,d,K) if K>=38 else basis(rows,d))]
        h=P.shape[1]
        assert len(Y)==h and all(len(row)==h for row in Y)
        assert all(type(z) is int for row in Y for z in row)
        assert Y==[list(row) for row in zip(*Y)]
        positive([[a-400000*(i==j) for j,a in enumerate(row)] for i,row in enumerate(Y)])
        def expand(L,R):
            V=L.T@B.reshape(n,n*m)
            return (R.T@V.reshape(h,n,m).transpose(1,0,2).reshape(n,h*m)).reshape(h,h,m)
        # basis columns are (P+Q/sqrt(K))/2, with an additional divisor K-d for K>=38
        a=K*expand(P,P)+expand(Q,Q)
        b=expand(Q,P)+expand(P,Q)
        for i in range(h):
            for j in range(i+1):
                S.append((1+(i!=j))*a[i,j]);T.append((1+(i!=j))*b[i,j])
                X.append(Y[i][j])
    return np.array(S,dtype=object),np.array(T,dtype=object),np.array(X,dtype=object),denom

def check(K):
    S,T,X,D=build(K)
    assert S.shape==T.shape==((653,176) if K>=38 else (627,176)) and words[()]==0
    # Values of all signed words on the Clifford optimizer.
    u,v=np.array([cliff(w) for w in words],dtype=object).T
    assert c@u==2 and c@v==2
    assert not any(S@u+T@v) and not any(S@v+K*(T@u))
    S=S[:,1:];T=T[:,1:]
    H=10**18;lo=isqrt(K*H**2)
    # Exact l1 residual bound at sqrt(K).
    a=X@S+D*10**12*c[1:]
    b=X@T
    err=sum(abs(a*H+b*lo)+abs(b))
    assert err*10**9<2*D*10**12*H
    # Round the coefficient map to a lattice with mesh 10^(-6).
    M=10**6
    assert int(max(abs(T).ravel()))*M<D*H
    B=((S*H+T*lo)*M//(D*H)).T
    # The following two lines only propose the integer matrix R.
    approx=np.array(B,dtype=float)/M
    guess=np.linalg.solve(approx@approx.T,approx).T
    R=np.array([[int(round(z*M)) for z in row] for row in guess],dtype=object)
    assert sum(x*x for x in R.ravel()) < (20*M)**2
    # Exact product checked via bounded int64.
    ma=int(max(abs(B).ravel()));mb=int(max(abs(R).ravel()))
    assert len(R)*ma*mb+M*M<2**63 and ma+mb<2**63
    diff=B.astype(np.int64)@R.astype(np.int64)-np.eye(175,dtype=np.int64)*M**2
    assert int(np.max(np.abs(diff)))*1000<M*M
    # Frobenius error < .175 + 2e-6*339*20 < .5.
    # Correcting the 175 coordinates costs < 2*20*2e-9 in l2,
    # or < 2*2*20*2e-9 in the full symmetric matrices.
    print(K,'integer tests OK', 'scaled maximum inverse residual',int(np.max(abs(diff))),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Do not run optimized')
    for K in (list(map(int,sys.argv[1:])) or range(8,41)):check(K)
