"""Independent floating-point cross-check of the exact integer proof.
Orthonormal modes, central Clifford exponent instead of branch projections,
occupation-space sparse matrices.  Requires NumPy and SciPy.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix
from math import factorial,prod,sqrt
from collections import defaultdict
from itertools import product
from time import perf_counter
import sys
d=Path(__file__).resolve().parent
K,N=180,91
stamp=perf_counter()
def report(*x):print(round(perf_counter()-stamp,1),*x,flush=True)
r,s,t=range(2),range(3),range(4)
U=np.eye(12)
leaf=list(product(r,r,s))
common=[(i,j,j*(1+i)) for i in r for j in r]
R=[]
for a in (1,-1):
 for j in r:
    R.append(U[leaf.index(common[j])]+a*U[leaf.index(common[j+2])])
R.extend(U[i] for i,w in enumerate(leaf) if w not in common)
R=np.array(R).T
length=(R**2).sum(0).astype(int)
R=R/np.sqrt(length)
assert np.allclose(R.T@R,U)
num={h:(leaf[i][1],int(leaf[i][2]!=0)) for i,h in zip(*np.nonzero(R))}
def initial():
    data={}
    for line in (d/'state.dat').read_text().splitlines():
        f,g,h=line.split()
        j,b,a=list(product(r,s,r))[ord(f[0])-65]
        n=[f[1:].count(chr(97+i)) for i in range(24)]
        n[1]=N-(b>0)-sum(m*num[i%12][0] for i,m in enumerate(n))
        n[0]=K-sum(n)
        assert sum(m*num[i%12][1] for i,m in enumerate(n))+a==N
        assert min(n)>=0 and max(n[12:])<=1
        scale2=(factorial(K)//prod(map(factorial,n)))<<sum(v for i,v in enumerate(n) if length[i%12]==2)
        for q,c in enumerate(n):
            if c==0:continue
            l=q%12; flag=q//12
            w=tuple(v-(k==q) for k,v in enumerate(n))
            Z=data.setdefault(w,np.zeros((2,12,12),complex))
            value=complex(int(g),int(h))*sqrt(scale2*c/K)*(-1)**(flag*sum(n[12:q]))
            for i in np.flatnonzero(R[:,l]):
                k,u,v=leaf[i]
                Z[flag,4*b+2*u+k,6*a+3*j+v]+=value*R[i,l]
    V=np.array(list(data.values())).reshape(len(data),-1)
    return list(data),V/np.linalg.norm(V)

def refl(side,a):
    v=[(0,1,-387j),(2,3,191),(2,5,238),(2,9,238),(3,4,-238),(3,8,238),(4,5,289),(4,9,-98),(5,8,98),(6,11,-387j),(7,10,-387j),(8,9,-289)] if not side else [(0,3,-387j),(1,4,289),(1,5,-98),(1,9,-238),(2,4,98),(2,5,-289),(2,9,238),(4,6,238),(5,6,238),(6,9,191),(7,11,-387j),(8,10,387j)]
    M=np.zeros((12,12),complex)
    for i,j,c in v:M[i,j]=c/387
    M=M+M.conj().T
    if a:
        p=[1,1,-1];z=[1,-1j,1j]
        diag=[p[b]*z[h*(1+k)] for b,h,k in product(s,r,r)] if not side else [np.conj(p[b*(1+j)]*z[h]) for b,j,h in product(r,r,s)]
        M=np.diag(diag)@M.conj()@np.diag(diag).conj()
    assert np.allclose(M@M,U)
    return M
def watch(side,word):
    i=int(word[1]); A=np.zeros((4-side,4-side),complex)
    if word[0]=='d':A[i,i]=1
    else:
        j,k=[(0,1),(0,2),(1,2)][i] if side else (i,i+2)
        A[j,k]=1j if word[0]=='y' else 1
        A[k,j]=np.conj(A[j,k])
    def entry(u,v):
        k,a,b=u; l,c,g=v
        if k!=l:return 0
        return (A[b,g]*(a==c) if side else A[2*a+k,2*c+k]*(b==g))
    T=R.T@np.array([[entry(u,v) for v in leaf] for u in leaf])@R
    assert np.allclose(T,T.conj().T)
    T[np.abs(T)<1e-12]=0
    return T
def operators(side):
    raw=defaultdict(lambda:np.zeros((2,12,12),complex))
    for row in (d/'rot.dat').read_text().splitlines():
        player,m,w,a,i,j,x,y=row.split()
        if int(player)==side:raw[int(m),w][int(a),int(i),int(j)]=complex(int(x),int(y))
    B=np.array([refl(side,a) for a in r])
    def lift(F,m,e):
        out=np.zeros((288,288),complex)
        for a in r:
            h=(-1)**(a+e*side)
            P=np.array([[1,h],[h,1]])/2
            if m and not side:P[1]*=-1
            active=np.kron(np.diag([1,-1]*6),F[a]) if side else np.kron(F[a],np.diag([1]*3+[-1]*3+[1]*3+[-1]*3))
            out+=np.kron(P,active)
        return csr_matrix(out)
    ops=[]
    for (m,w),A in raw.items():
        if m:A[1]=A[0].conj().T
        T=np.array([(A[a]-B[a^m]@A[a]@B[a])/(20000*K) for a in r])
        assert np.allclose(T[m],T[0].conj().T)
        ops.append((m,watch(side,w),[lift(T,m,e) for e in r]))
    return [lift(B,0,e) for e in r],ops
def apply(keys,V,side,second=False):
    diagonal,ops=operators(side)
    odd=np.array([sum(x[12:])%2 for x in keys])
    base=np.empty_like(V)
    dst={} if second else {w:i for i,w in enumerate(keys)}
    records=[]
    for e in r:
        cols=np.flatnonzero(odd==e)
        base[cols]=(diagonal[e]@V[cols].T).T
        for m,T,M in ops:
            changes=[(l+12*f,h+12*(m^f),T[h,l]) for h,l in zip(*np.nonzero(T)) for f in r]
            rows=[];idx=[];vals=[]
            for col in cols:
                x=keys[col]
                for l,h,val in changes:
                    if not x[l] or (h>=12 and x[h] and l!=h):continue
                    t=list(x);t[l]-=1
                    p=(sum(t[12:l])+sum(t[12:h])+side*m*(e^(l//12)))%2
                    t[h]+=1
                    rows.append(dst.setdefault(tuple(t),len(dst)))
                    idx.append(col)
                    vals.append((-1)**p*sqrt(x[l]*t[h])*val)
            records.append((rows,idx,vals,M[e]))
    report('occupations',side,len(keys),len(dst))
    Y=np.zeros((len(dst),288),complex)
    for rows,idx,vals,M in records:
        if len(idx)==0:continue
        A=coo_matrix((vals,(rows,idx)),shape=(len(dst),len(V))).tocsr()
        J=np.unique(rows)
        for lo in range(0,len(J),1024):
            c=J[lo:lo+1024]
            Y[c]+=(M@(A[c]@V).T).T
    return base,list(dst),Y
def dot(X,Y):return np.vdot(X,Y).real
def main():
    ix,V=initial()
    report('start',V.shape)
    lin=[];b2=b4=a1=a3=0.
    for side in r:
        L,jx,X=apply(ix,V,side)
        n=len(V)
        c=V+L+X[:n]
        lin.append((jx,c,X))
        b2+=dot(X,X)
        report('B2',side,K*dot(X,X)/4)
    keys,c,X=lin[0];other,h,Y=lin[1]
    rev={x:i for i,x in enumerate(other)}
    I=[i for i in range(n,len(keys)) if keys[i] in rev]
    J=[rev[keys[i]] for i in I]
    a0=dot(c,h)+dot(X[I],Y[J])
    report('base',a0)
    for side,(keys,c,T) in enumerate(lin):
        F,jx,W=apply(keys,T,side,True)
        op=operators(1-side)[0]
        G=np.empty_like(T)
        for e in r:
            rows=[i for i,k in enumerate(keys) if sum(k[12:])%2==e]
            G[rows]=(op[e]@T[rows].T).T
        a1+=dot(T,F)+dot(F,G)
        lookup={w:i for i,w in enumerate(jx)}
        def common_rows(other):
            return [(j,lookup[x]) for j,x in enumerate(other) if x in lookup]
        for R0,R1 in [(T,T),(G,T)]:
            rows=common_rows(keys)
            for begin in range(0,len(rows),2000):
                left,right=map(list,zip(*rows[begin:begin+2000]))
                a3+=dot(R0[left],W[right])
        rkeys,_,A=lin[1-side]
        op=operators(side)[0]
        for e in r:
            rows=[(i,j) for i,j in common_rows(rkeys) if sum(rkeys[i][12:])%2==e]
            for begin in range(0,len(rows),2000):
                left,right=map(list,zip(*rows[begin:begin+2000]))
                a3+=dot((op[e]@A[left].T).T,W[right])
        b4+=dot(W,W)
        report('B4',side,K*dot(W,W)/4)
        del W,G,F
    bound=(a0+.5*(a1-a3)-13*b4/8)/4
    report('C3',a3,'scaled',a3*K/4)
    report('A0 A1 B2 B4',a0,a1,b2,b4)
    report('bound',bound,'target',(1+K**(-.5))/2,'advantage',bound-(1+K**(-.5))/2)
    assert bound>(1+K**(-.5))/2
if __name__=='__main__':main()
