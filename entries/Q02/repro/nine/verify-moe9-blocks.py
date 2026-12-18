"""Pure-standard-library exact verifier for the fixed K9 compressed blocks.

Run: python verify-moe9-blocks.py [certificate.json] [blocks.json]
Default inputs: moe9-rational-certificate.json, moe9-symmetry-blocks.json,
both beside this script. No NumPy, floating point, solver, or discovery step.
Do not use python -O: exact checks use assertions.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction
from math import lcm
from collections import defaultdict
import json
import sys
import time

ROOT=Path(__file__).resolve().parent; start=time.time(); K=9
certificate=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'moe9-rational-certificate.json'
blocks_file=Path(sys.argv[2]) if len(sys.argv)>2 else ROOT/'moe9-symmetry-blocks.json'
data=json.loads(certificate.read_text()); blocks=json.loads(blocks_file.read_text())
assert data['K']==blocks['K']==9
Z=[[int(x) for x in row] for row in data['dual_numerator']]
zd=int(data['dual_denominator']);n=len(Z)
assert n==244 and zd>0 and all(len(row)==n for row in Z)
assert all(Z[i][j]==Z[j][i] for i in range(n) for j in range(n))

def canonical(word):
    b=[];c=[]
    for kind,j in word:
        a=b if kind=='b' else c
        if a and a[-1]==j:a.pop()
        else:a.append(j)
    return tuple(('b',j) for j in b)+tuple(('c',j) for j in c)

generators=[(kind,j) for kind in ('b','c') for j in range(K)]
basis={()}
for degree in (1,2):basis.update(canonical(w) for w in product(generators,repeat=degree))
basis=sorted(basis,key=lambda w:(len(w),w));index={w:i for i,w in enumerate(basis)}
assert len(basis)==n
for j in range(8):
    perm=list(range(K));perm[j],perm[j+1]=perm[j+1],perm[j]
    p=[index[tuple((kind,perm[k]) for kind,k in w)] for w in basis]
    assert all(Z[p[i]][p[k]]==Z[i][k] for i in range(n) for k in range(n))

def signature(u,v):
    names={}
    def one(w):return tuple((kind,names.setdefault(j,len(names))) for kind,j in w)
    return one(u),one(v)

orbits=defaultdict(list)
for i,u in enumerate(basis):
    for j,v in enumerate(basis):orbits[min(signature(u,v),signature(v,u))].append((i,j))
orbits=list(orbits.values());assert len(orbits)==85

def transpose(A):return [list(row) for row in zip(*A)]
def matmul(A,B):
    assert A and B and len(A[0])==len(B)
    BT=transpose(B)
    return [[sum(a*b for a,b in zip(row,col)) for col in BT] for row in A]

def psd_schur(A,strict=False):
    a=[[Fraction(v) for v in row] for row in A];r=len(a);pivots=[]
    assert all(len(row)==r for row in a)
    assert all(a[i][j]==a[j][i] for i in range(r) for j in range(r))
    for k in range(r):
        p=next((i for i in range(k,r) if a[i][i]!=0),None)
        if p is None:
            assert not strict
            assert all(a[i][j]==0 for i in range(k,r) for j in range(k,r))
            break
        a[k],a[p]=a[p],a[k]
        for row in a:row[k],row[p]=row[p],row[k]
        pivot=a[k][k];assert pivot>0
        pivots.append(pivot)
        for i in range(k+1,r):
            for j in range(k+1,r):a[i][j]-=a[i][k]*a[k][j]/pivot
    if strict:assert len(pivots)==r
    return pivots

def inverse_integer(G):
    r=len(G)
    A=[[Fraction(G[i][j]) for j in range(r)]+[Fraction(i==j) for j in range(r)] for i in range(r)]
    for k in range(r):
        p=next(i for i in range(k,r) if A[i][k]);A[k],A[p]=A[p],A[k]
        pivot=A[k][k];A[k]=[a/pivot for a in A[k]]
        for i in range(r):
            if i!=k:
                factor=A[i][k];A[i]=[a-factor*b for a,b in zip(A[i],A[k])]
    inv=[row[r:] for row in A];den=lcm(*(a.denominator for row in inv for a in row))
    num=[[a.numerator*(den//a.denominator) for a in row] for row in inv]
    assert matmul(G,num)==[[den*int(i==j) for j in range(r)] for i in range(r)]
    return num,den

reconstructed=[Fraction(0)]*len(orbits);results=[]
assert len(blocks['blocks'])==4
for block,weight,size in zip(blocks['blocks'],[1,8,27,28],[7,9,3,3]):
    assert block['irreducible_dimension']==weight and block['block_size']==size
    V=[[int(a) for a in row] for row in block['basis_numerator']]
    assert len(V)==n and all(len(row)==size for row in V)
    VT=transpose(V);G=matmul(VT,V);N=matmul(VT,matmul(Z,V))
    assert G==[[int(a) for a in row] for row in block['basis_gram']]
    assert N==[[int(a) for a in row] for row in block['compressed_numerator']]
    assert int(block['compressed_denominator'])==zd
    psd_schur(G,strict=True);pivots=psd_schur(N)
    J,jd=inverse_integer(G)
    VJ=matmul(V,J);lifted=matmul(matmul(VJ,N),transpose(VJ));den=jd*jd*zd
    for o,orbit in enumerate(orbits):
        reconstructed[o]+=Fraction(weight*sum(lifted[i][j] for i,j in orbit),den*len(orbit))
    results.append({'block_size':size,'positive_reconstruction_weight':weight,
                    'exact_psd_rank':len(pivots),'exact_psd_positive_pivots':[str(a) for a in pivots]})
    print('Exact block passed:',size,'rank',len(pivots),flush=True)

for actual,orbit in zip(reconstructed,orbits):
    assert all(actual==Fraction(Z[i][j],zd) for i,j in orbit)
out={'K':9,'input_matrix_size':n,'adjacent_transposition_checks':8,
     'entry_orbits':len(orbits),'exact_reconstruction_entries_checked':n*n,
     'exact_reconstruction_residual_entries':0,'blocks':results,
     'floating_point_used':False,'numpy_required':False,
     'status':'All fixed-column exact congruence, PSD, symmetry, and reconstruction checks passed',
     'scope':'Positivity of the supplied Gram matrix; use the original verifier for its noncommutative target identity.',
     'elapsed_seconds':time.time()-start}
(ROOT/'moe9-blocks-verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(out['status'],flush=True)
