"""priors exact finite-size certificates. Run from finite/ with Python 3.10+."""
from fractions import Fraction as F
from collections import Counter
from math import factorial
from mobius import entries, entry, objective, setup
from permuted import orbit_sum
from pathlib import Path
import json
seq=[0,1024,512,320,218,160,128,96,64,48,32]
files=['F%d.json'%n if 0<n<=218 else ('K%d.json'%n if n else 'fine4.json') for n in seq]
D=10**11
den=96*D**2
u=F(543858479,10**9)
def U(v):
    return v[()]+sum(abs(x) for w,x in v.items() if w)
def load():
    blocks=setup(4)
    data=[]
    for n in seq:
        conf,scale,X=json.loads(Path(files[seq.index(n)]).read_text())
        assert conf==[4,4,'all',4] and type(scale) is int and scale==D
        assert len(X)==len(blocks)==20
        for B,(_,rows) in zip(X,blocks):
            assert len(B)==len(rows) and B[0]
            assert all(len(y)==len(B[0]) and all(type(z) is int for z in y) for y in B)
        data.append((X,Counter({w:a*24*D**2 for w,a in objective().items()}),Counter()))
    return blocks,data
def evaluate():
    blocks,data=load()
    cols=[[orbit_sum(v,d,4) for v in rows] if d<4 else [] for d,rows in blocks]
    for k,i,j,H in entries(blocks):
        d,rows=blocks[k]
        if d==4:C={}
        else:
            R=entry(rows[i],cols[k][j],d,True)
            a=factorial(4-d)
            C={w:(4-d)*(24//a)*(R.get(w,0)-a*H.get(w,0)) for w in R.keys() | H.keys()}
        for X,L,J in data:
            g=sum(x*y for x,y in zip(X[k][i],X[k][j]))*(1 if i==j else 2)
            if g:
                for w,a in H.items():L[w]+=24*g*a
                for w,a in C.items():J[w]+=g*a
    return data
def summarize(data):
    table=[]
    for k,(_,L,J) in zip(seq,data):
        z=k-6 if k else 1
        A=Counter({w:z*L[w]+(J[w] if k else 0) for w in L.keys()|J.keys()})
        a=U(A)
        b=U(Counter({w:prev[w]-J[w] for w in J.keys()|prev.keys()})) if k else 0
        table.append([k,a,b])
        print(k,a,b,float(F(a,den*z)),float(F(b,den)),flush=True)
        prev=J
    return table
levels=[543858479,545246806,546829218,548990945,551136244,554391400,558014780,563398537,576330073,591191096,626367093]
def interp(k,table):
    s=F(1,k-6)
    for n,x,y in table[:len(seq)]:
        right=F(1,n-6) if n else F(0)
        b=F(x,den*(n-6 if n else 1))
        if n and left<=s<=right:
            t=(s-left)/(right-left)
            return (1-t)*bl+t*b+t*(1-t)*(right-left)*F(y,den)
        bl=b;left=right
    raise ValueError('k below smallest anchor')
def validate(table):
    assert [z[0] for z in table]==seq
    for level,(k,x,_) in zip(levels,table):
        assert F(x,den*(k-6 if k else 1))<F(level,10**9)
    for (_,_,y),b in zip(table,[0,475,492,606,879,844,815,1413,2974,3238,7673]):assert F(y,den)<=F(b,1000)
    assert table[1][2]>0
    tail=F(table[1][1],den)-1018*F(table[0][1],den)+F(table[1][2],den)
    assert tail<F(1888,1000) and 1024*tail/1018<F(19,10)
    print('tail',tail)
    from small import evaluate as small_eval
    vals=small_eval()
    best=(0,0);top=F(1)
    for k in range(1,1025):
        if 2<=k<=7:top=F(1,2)+F(1,2*(1 if k<=3 else 2))
        if k in vals:top=min(top,vals[k])
        if k>=32:top=min(top,interp(k,table))
        best=max(best,(k*(top-u),k))
    print('uniform prefactor through 1024',best,float(best[0]))
    assert best[0]<F(196,100) and best[1]==109
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Do not use -O')
    table=summarize(evaluate())
    assert table==json.loads(Path('joint.json').read_text())
    validate(table)
