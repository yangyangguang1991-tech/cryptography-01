"""Build all classical degradation kernels and explicit separable quantum summands."""
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import json
import numpy as np

root=Path(__file__).resolve().parent
alphabet=tuple(range(4))
subsets=[s for size in range(1,5) for s in combinations(alphabet,size)]


def raw_label(i,j):
    if i<2 and j<2:return i^j
    if i==j:return i-2
    return (i,j)


def classical(rows,cols,t):
    transposed=len(rows)==4
    r,c=(cols,rows) if transposed else (rows,cols)
    missing=next(i for i in alphabet if i not in r)
    if missing<2:
        light=1-missing
        rectangles=[((light,2),(light,2)),((light,3),(1-light,3))]
    else:
        active=(0,1,5-missing)
        rectangles=[(active,active)]
    kernel={}
    matrices={}
    for i,j in product(r,c):
        if i>=2 and j>=2 and i!=j:continue
        l=raw_label(i,j)
        crossed=(i<2)!=(j<2)
        weight=t if crossed else F(1)
        targets=[k for k,(a,b) in enumerate(rectangles) if i in a and j in b]
        assert len(targets)<=1
        probabilities={}
        if targets: probabilities[targets[0]]=1/weight
        if (rest:=1-sum(probabilities.values())):
            assert crossed
            probabilities[(i,j)]=rest
        assert sum(probabilities.values())==1 and min(probabilities.values())>=0
        assert kernel.setdefault(l,probabilities)==probabilities
        for w,prob in probabilities.items():
            matrices.setdefault(w,{})[i,j]=prob*weight
    for cells in matrices.values():
        for i,k in combinations(r,2):
            for j,l in combinations(c,2):
                assert cells.get((i,j),0)*cells.get((k,l),0)==cells.get((i,l),0)*cells.get((k,j),0)
    return len(matrices)


vec=np.eye(4,dtype=complex)
def outer(x):return np.outer(x,x.conj())
def prod(a,b):return np.kron(a,b)
def error_weight(t):
    return sum(t*outer(prod(vec[i],vec[j])) for i,j in product(alphabet,repeat=2) if (i<2)!=(j<2))


def rotated_state(t):
    raw=[]
    for h in (0,1):
        raw.append(sum(prod(vec[l],vec[l^h]) for l in (0,1))+prod(vec[h+2],vec[h+2]))
    U=np.eye(4)
    U[:2,:2]=np.array([[1,1],[1,-1]])/np.sqrt(2)
    W=prod(U,U)
    return W@(sum(outer(v) for v in raw)+error_weight(t))@W.T


def dephased_pair(a,e,k,b,f,m):
    target=outer(a*prod(e,k)+b*prod(f,m))+outer(prod(e,m))+outer(prod(f,k))
    terms=[prod(np.sqrt(a)*e+z*np.sqrt(b)*f,np.sqrt(a)*k+z.conjugate()*np.sqrt(b)*m)
           for z in (1,1j,-1,-1j)]
    actual=sum(outer(v) for v in terms)/4
    assert np.max(abs(actual-target))<2e-12
    return actual,outer(prod(e,m))+outer(prod(f,k))


def check_projection(t,sector,v):
    light=vec[0:2];heavy=vec[2:4]
    kept=(light if sector=='L' else heavy)
    other=(heavy if sector=='L' else light)
    s=v@kept
    P=outer(s)+sum(outer(q) for q in other)
    U=prod(P,np.eye(4))
    target=U@rotated_state(t)@U.conj().T
    explicit=[]
    if sector=='L':
        for h in range(2):
            k=v[0].conj()*light[0]+(-1)**h*v[1].conj()*light[1]
            explicit.append(dephased_pair(1,s,k,1,heavy[h],heavy[h]))
    else:
        for l in range(2):
            m=v[0].conj()*heavy[0]+(-1)**l*v[1].conj()*heavy[1]
            explicit.append(dephased_pair(np.sqrt(2),light[l],light[l],1/np.sqrt(2),s,m))
    residual=U@error_weight(t)@U.conj().T-sum(e for _,e in explicit)
    assert np.linalg.eigvalsh(residual)[0]>-2e-12
    assert np.max(abs(sum(a for a,_ in explicit)+residual-target))<4e-12
    # The two residual error blocks are classical on the unprojected
    # two-dimensional sector or supported on a rank-one local projection.
    return 1

cases=0
for threshold in (F(1),F(9,8),F(2),F(10)):
    for r,c in product(subsets,repeat=2):
        if len(r)==len(c)==4:continue
        classical(r,c,threshold);cases+=1
rng=np.random.default_rng(5511)
angles=[np.array([1,0],complex),np.array([0,1],complex)]
for _ in range(24):
    v=rng.normal(size=2)+1j*rng.normal(size=2)
    angles.append(v/np.linalg.norm(v))
physical=sum(check_projection(t,s,v) for t,s,v in product((1.,1.25,3.),('L','H'),angles))
groups=[]
for t in (.5,1,1.5,3):
    rho=rotated_state(t)
    pt=rho.reshape(4,4,4,4).transpose(0,3,2,1).reshape(16,16)
    values=np.linalg.eigvalsh(pt)
    closed=sorted([2,2,1,1]+[0]*4+[t-1,t+1]*4)
    assert np.allclose(values,closed)
    diag=[0,5,10,15]
    A=rho[np.ix_(diag,diag)]
    assert abs(abs(A[:2,2:]).sum()-4)<1e-12
    groups.append({'t':t,'negative_PT_eigenvalues':int(sum(values < -1e-9))})
report=dict(proper_rectangles=cases,complex_sector_projections=physical,PT_spectra=groups,
            coherence_sum=4,squared_separable_bound=8,range='all real t >= 1')
(root/'restriction-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
print(json.dumps(report))
