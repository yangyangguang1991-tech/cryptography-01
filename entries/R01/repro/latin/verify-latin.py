"""Rebuild the source and all analytical comparison channels from Latin squares."""
from fractions import Fraction as F
from math import log2
from pathlib import Path
import json
import random

root=Path(__file__).resolve().parent
rng=random.Random(561264)

def table(q,x):
    # Independent row, column and output relabelings give Latin squares
    # without assuming agreement of the internal labels of the two parties.
    a=list(range(q));b=a[:];c=a[:]
    for v in (a,b,c):rng.shuffle(v)
    cells=[]
    for i in range(2*q):
        for j in range(2*q):
            if max(i,j)<q: z,weight=c[(a[i]+b[j])%q],F(1)
            elif min(i,j)>=q:
                if i!=j:continue
                z,weight=i-q,F(q)
            else:z,weight=q+i*2*q+j,x
            if weight:cells.append((i,j,z,weight))
    return cells

def mutual(m):
    rows=list(map(sum,m));cols=list(map(sum,zip(*m)));total=sum(rows)
    if not total:return 0.
    return sum(float(w/total)*log2(float(w*total/(rows[i]*cols[j])))
               for i,row in enumerate(m) for j,w in enumerate(row) if w)

def h2(t):
    return -sum(float(x)*log2(float(x)) for x in (t,1-t) if x)

def info(q,cells,kernel):
    count=1+max(w for pm in kernel.values() for w in pm)
    m=[[[F(0) for _ in range(2*q)] for _ in range(2*q)] for _ in range(count)]
    for i,j,z,p in cells:
        for w,prob in kernel[z].items():m[w][i][j]+=p*prob
    total=sum(p for i,j,z,p in cells)
    return sum(float(sum(map(sum,mat))/total)*mutual(mat) for mat in m)

def value(q,x):
    t=x/(1+x)
    return float(1-t)*log2(q)/2+(1-h2(t) if t<F(1,2) else 0)

def check_source(q,x):
    cells=table(q,x);alphabet=sorted({z for _,_,z,_ in cells})
    kernel={}
    for k,z in enumerate(alphabet):
        if x<=1 or z<q:kernel[z]={0:F(1)}
        else:kernel[z]={0:1/x,1+k:1-1/x}
    optimum=info(q,cells,kernel)
    assert abs(optimum-value(q,x))<3e-12
    for _ in range(3):
        k={}
        for z in alphabet:
            weights=[rng.randrange(7) for _ in range(3)]
            if not sum(weights):weights=[0,1,0]
            k[z]={i:F(w,sum(weights)) for i,w in enumerate(weights) if w}
        assert info(q,cells,k)+3e-12>=optimum
    return 1

def fisher(q):
    # Directly compare the full (q+1)-input output channels. At fixed light
    # derivative 1 minimize over the heavy derivatives using the closed solution.
    A=[];B=[];C=[]
    k=[F(rng.randrange(1,31),rng.randrange(1,16)) for _ in range(q)]
    mean=lambda v:sum(v,F(0))/len(v)
    kbar=mean(k);p=1/(1+kbar)
    for z in k:
        A.append(1/z+3/(1+z)-9/(3*z+1))
        B.append(3/(z+1)-3/(3*z+1))
        C.append(3/(z+1)-1/(3*z+1))
    e=mean([(4*z-2)/(3*z*z-2*z+1) for z in k])
    assert all(v>0 for v in A) and e<=1
    mult=(mean([b/a for a,b in zip(A,B)])-1)/mean([1/a for a in A])
    w=[(mult-b)/a for a,b in zip(A,B)]
    assert sum(w)==-q
    direct=1-4/(3+kbar)+mean([a*v*v+2*b*v+c for a,b,c,v in zip(A,B,C,w)])
    bound=(kbar+1)**2*(1-e)/((kbar+3)*(kbar+2+e))
    assert direct==bound and bound>=0
    masses=[p]+[p*z/q for z in k]
    deriv=[F(1)]+[v/q for v in w]
    t=F(1,4);be=1-t
    bob=[be*p+t*(1-p)]+[be*z+t*p/q for z in masses[1:]]
    ydot=[be-t]+[be*z+t/q for z in deriv[1:]]
    j=[z+p/q for z in masses[1:]];jdot=[z+F(1,q) for z in deriv[1:]]
    chi=lambda V,P:sum(v*v/p0 for v,p0 in zip(V,P))
    spent=t*chi(deriv,masses)+be*chi(jdot,j)-chi(ydot,bob)
    assert 4*p*spent==bound
    return 1

xs=(F(0), F(1,6), F(1,3), F(1,2), F(1), F(7,5), F(4), F(12))
samples=sum(check_source(q,x) for q in (2,3,4,5,7) for x in xs)
curves=sum(fisher(q) for q in range(2,19) for _ in range(12))
report=dict(latin_source_and_attained_intrinsic_values=samples,
            additional_stochastic_degradations=3*samples,
            exact_rational_fisher_minima=curves,largest_fisher_alphabet=18,
            original_high_noise_examples={'a=1/8':'1/4 bit','a=1/4':'1/6 bit','a=1':'1/18 bit'},
            historical_thresholds={'one_way':'a < 1/24','degraded':'a >= 1/16'},
            all_latin_squares='arbitrary q>=2, x>=0, t=x/(1+x)')
(root/'latin-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
print(json.dumps(report))
