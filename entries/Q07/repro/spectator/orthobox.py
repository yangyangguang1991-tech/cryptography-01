"""Independent floating point evaluation in the normalized occupation basis.
Requires NumPy and SciPy and ../physical/orthogonal180.py plus the data
files. Run python -B orthobox.py. This does not certify positivity.
"""
from pathlib import Path
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'physical'))
import orthogonal180 as sim
import numpy as np
sim.K,sim.N=179,90

def accumulate():
    keys,V=sim.initial()
    n=len(keys);z=[];p={}
    dot=sim.dot
    for side in range(2):
        L,indices,T=sim.apply(keys,V,side)
        z.append((V+L,indices,T))
    (B,ib,X),(C,ic,Y)=z
    p[0,0]=dot(B,C)/4
    p[1,0]=dot(X[:n],C)/4
    p[0,1]=dot(B,Y[:n])/4
    rmap={x:i for i,x in enumerate(ic)}
    src=[i for i,x in enumerate(ib) if x in rmap]
    tgt=[rmap[ib[i]] for i in src]
    p[1,1]=dot(X[src],Y[tgt])/4
    for side,(L,a,T) in enumerate(z):
        def key(i,j):return (j,i) if side else (i,j)
        F,jx,W=sim.apply(a,T,side,True)
        op=sim.operators(1-side)[0]
        G=np.empty_like(T)
        for e in range(2):
            rows=[i for i,k in enumerate(a) if sum(k[12:])%2==e]
            G[rows]=(op[e]@T[rows].T).T
        p[key(2,0)]=(dot(T,F)+dot(F,G))/8
        p[key(4,0)]=13*dot(W,W)/32
        lookup={w:i for i,w in enumerate(jx)}
        rows=[i for i,k in enumerate(a) if k in lookup]
        p[key(3,0)]=0.
        for begin in range(0,len(rows),2000):
            left=rows[begin:begin+2000]
            right=[lookup[a[i]] for i in left]
            p[key(3,0)]-=dot(T[left]+G[left],W[right])/8
        _,b,T1=z[1-side]
        op=sim.operators(side)[0]
        p[key(2,1)]=0.
        for e in range(2):
            rows=[i for i,k in enumerate(b) if k in lookup and sum(k[12:])%2==e]
            for begin in range(0,len(rows),2000):
                left=rows[begin:begin+2000]
                right=[lookup[b[i]] for i in left]
                p[key(2,1)]-=dot((op[e]@T1[left].T).T,W[right])/8
        del W,G,F
    return p

if __name__=='__main__':
    data=accumulate()
    for k in sorted(data):print(*k,data[k])
    print('unit bounds',sum(v*(-1 if sum(k)==4 else 1) for k,v in data.items()),sum(data.values()))
