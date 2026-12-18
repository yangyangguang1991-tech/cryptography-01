"""Audit an exact physical key certificate in a clean directory, regenerating all word products."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from importlib import util
from math import lcm
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import shutil
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.set_int_max_str_digits(100000)

def read(p):
    return json.loads(p.read_bytes())

@lru_cache(None)
def word(code):
    digits=[]
    while code>1:
        code,t=divmod(code,16)
        digits.append(('bc'[t//8],t%8))
    assert code==1
    return tuple(reversed(digits))

from concurrent.futures import ProcessPoolExecutor
from time import perf_counter
from math import isqrt
from zipfile import ZipFile
def packfile(K):
    if not 41<=K<=70:raise ValueError(K)
    a=41+10*((K-41)//10)
    return HERE/f'proofs-{a}-{a+9}.zip'

def sign(a,b,K):
    if not a:return (b>0)-(b<0)
    if a<0:return -sign(-a,-b,K)
    if b>=0:return 1
    return (a*a>K*b*b)-(a*a<K*b*b)

def positive(U,V,R,K):
    n=len(U)
    def trans(A):
        M=[[sum(x*y for x,y in zip(i,j) if x and y) for j in zip(*A)] for i in R]
        return [[sum(x*y for x,y in zip(i,j) if x and y) for j in R] for i in M]
    for t in (U,V):
        assert t==list(map(list,zip(*t)))
    A,B=trans(U),trans(V)
    for i in range(n):
        a,b=A[i][i],B[i][i]
        for j in range(n):
            if i==j:continue
            e=sign(A[i][j],B[i][j],K)
            a-=e*A[i][j];b-=e*B[i][j]
        assert sign(a,b,K)>0,(K,i)

def datafiles(K):
    return [f'npa{K}-degree4-exact-dual.json',f'moe{K}-level4-reduction.json']
def verify(K):
    start=perf_counter()
    with TemporaryDirectory(dir=HERE) as path:
        tmp=Path(path)
        certpath,basispath=[tmp/f for f in datafiles(K)]
        with ZipFile(packfile(K)) as z:
            for p in (certpath,basispath):p.write_bytes(z.read(p.name))
        location=tmp
        subprocess.run(['node',str(HERE/'expand-products.cjs'),str(basispath),str(tmp)],check=True)
        cert=read(certpath);basis=read(basispath)
        assert K==cert['K']==basis['K'] and cert['level']==basis['level']==4
        assert len(cert['Z'])==len(cert['N'])==len(cert['R_integer'])==len(basis['meta'])==24
        residual=defaultdict(lambda:[F(0),F(0)]);terms=rows_checked=0
        for s,(Z,N,R) in enumerate(zip(cert['Z'],cert['N'],cert['R_integer'],strict=True)):
            q=len(N);m=len(basis['orbit_columns'][s])
            assert len(Z)==len(R)==q and all(len(h)==q for h in Z+R)
            pairs=[[(F(a),F(b)) for a,b in row] for row in Z]
            den=lcm(*(c.denominator for row in pairs for y in row for c in y))
            A=[[int(a*den) for a,b in row] for row in pairs];B=[[int(b*den) for a,b in row] for row in pairs]
            r=[[int(c) for c in row] for row in R]
            assert all(all(type(x) is int for x in row) for row in r)
            positive(A,B,r,K)
            assert all(len({u for u,pair in col})==len(col) and all(0<=u<m for u,pair in col) for col in N)
            H=[[0]*m for _ in range(m)];J=[[0]*m for _ in range(m)]
            for i,left in enumerate(N):
                for j,right in enumerate(N):
                    for u,(x,y) in left:
                        for v,(e,f) in right:
                            h=x*e+K*y*f;t=x*f+y*e
                            H[u][v]+=h*A[i][j]+K*t*B[i][j];J[u][v]+=h*B[i][j]+t*A[i][j]
            grouped=read(location/f'block-{s}.json');ordered=[];sub=defaultdict(lambda:[0,0])
            assert [(i,j) for i,j,c in grouped]==[(i,j) for i in range(m) for j in range(i,m)]
            for i,j,cell in grouped:
                assert len({code for code,c in cell})==len(cell)
                entries=sorted((word(code),c) for code,c in cell)
                ordered.append([i,j,entries]);terms+=len(entries)
                factor=1 if i==j else 2
                for name,c in entries:
                    sub[name][0]+=factor*c*H[i][j];sub[name][1]+=factor*c*J[i][j]
            assert sha256(json.dumps(ordered,separators=(',',':')).encode()).hexdigest()==basis['block_coefficient_sha256'][s],s
            for key,(a,b) in sub.items():residual[key][0]+=F(a,den);residual[key][1]+=F(b,den)
            rows_checked+=q
        target={():[K,2],(('b',0),):[-2*K,0],(('b',0),('c',0)):[-K,0]}
        assert {k:v for k,v in residual.items() if any(v)}==target
        assert len(residual)==3099
        assert rows_checked==610
        assert terms>0
        record=dict(K=K,terms=terms,identities=len(residual),strict_rows=rows_checked,
           factors=sha256(certpath.read_bytes()).hexdigest(),basis=sha256(basispath.read_bytes()).hexdigest())
        print(K,terms,len(residual),rows_checked,round(perf_counter()-start,2),flush=True)
        return record
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    ks=list(map(int,sys.argv[1:])) or list(range(41,70))
    with ProcessPoolExecutor(max_workers=min(len(ks),4)) as ex:
        records=list(ex.map(verify,ks))
    if len(sys.argv)==1:
        if (HERE/'history.json').exists():assert read(HERE/'history.json')==records
        else:(HERE/'history.json').write_text(json.dumps(records,indent=2))
    print('PASS',len(records))
