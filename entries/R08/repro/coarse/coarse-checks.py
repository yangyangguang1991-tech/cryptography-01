"""Verify coarse-source optima and interactive information bounds with prime-log arithmetic."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product,permutations
from math import lcm
from pathlib import Path
import json
import random

base=Path(__file__).resolve().parent

@cache
def factors(n):
    p=2;out={}
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,0)+1;n//=p
        p+=1
    if n>1:out[n]=1
    return out

def combine(*terms):
    out=Counter()
    for scale,value in terms:
        for k,v in value.items():out[k]+=scale*v
    return {k:v for k,v in out.items() if v}

def logform(x):
    x=F(x)
    return combine((1,factors(x.numerator)),(-1,factors(x.denominator)))

def nonnegative(logs):
    denom=lcm(*(v.denominator for v in logs.values())) if logs else 1
    pos=neg=1
    for k,v in logs.items():
        n=int(v*denom)
        if n>0:pos*=k**n
        else:neg*=k**(-n)
    return pos>=neg

def entropy(masses):
    t=sum(masses)
    if not t:return {}
    return combine(*[(-F(p,t),logform(F(p,t))) for p in masses if p])

def marginal(law,ids):
    d=Counter()
    for atom,w in law.items():d[tuple(atom[i] for i in ids)]+=w
    return d

def cmi(law,a,b,c=()):
    def value(ids):return entropy(list(marginal(law,ids).values()))
    return combine((1,value(a+c)),(1,value(b+c)),(-1,value(c)),(-1,value(a+b+c)))

def parts(n):
    if n==0:yield ();return
    for t in parts(n-1):
        for v in range(2+max(t,default=-1)):yield t+(v,)

def atoms(latin,x):
    q=len(latin)
    for i,j in product(range(2*q),repeat=2):
        if max(i,j)<q:z,w=('s',latin[i][j]),F(1)
        elif min(i,j)>=q:
            if i!=j:continue
            z,w=('s',i-q),F(q)
        else:z,w=('p',i,j),F(x)
        if w:yield i,j,z,w

def outcomes(i,j,z,q,x,heavy):
    if z[0]=='s':return [(('g',heavy[z[1]]),F(1))]
    h=max(i,j)-q
    keep=min(F(1),1/x) if x else F(1)
    out=[(('g',heavy[h]),keep)]
    if keep<1:out.append((z,1-keep))
    return out

def formula(latin,light,heavy,x):
    q=len(latin);t=x/(1+x)
    base_term=combine((1,{2:F(1)}),(-1,entropy([t,1-t]))) if x<1 else {}
    info={}
    for j in range(q):
        pair=Counter((light[i],heavy[latin[i][j]]) for i in range(q))
        info=combine((1,info),(F(1,q),cmi(pair,(0,),(1,))))
    return combine((1,base_term),((1-t)/2,info)),info

def law_of(latin,light,heavy,x):
    q=len(latin);law=Counter()
    for i,j,z,w in atoms(latin,x):
        u=('L',light[i]) if i<q else ('H',heavy[i-q])
        for v,m in outcomes(i,j,z,q,x,heavy):law[u,j,v]+=w*m
    return law

def verify_coarsening():
    cases=zeros=0
    for q in (2,3,4,5,6):
        latin=tuple(tuple((i+j)%q for j in range(q)) for i in range(q))
        if q==6:
            group=list(permutations(range(3)))
            latin=tuple(tuple(group.index(tuple(g[h[t]] for t in range(3))) for h in group) for g in group)
        if q==4:
            latin=tuple(tuple(i^j for j in range(4)) for i in range(4))
        partitions=list(parts(q))
        configs=list(product(partitions,repeat=2)) if q<=4 else random.Random(318+q).sample(
            list(product(partitions,repeat=2)),30)
        for light,heavy in configs:
            balanced=all(len([i for i in range(q) if light[i]==l and heavy[latin[i][j]]==h])*q
                         ==light.count(l)*heavy.count(h)
                         for l,h,j in product(set(light),set(heavy),range(q)))
            for x in (F(0),F(2,3),F(1),F(8,5)):
                law=law_of(latin,light,heavy,x)
                value=cmi(law,(0,),(1,),(2,))
                expected,internal=formula(latin,light,heavy,x)
                assert value==expected and (not internal)==balanced
                assert (not value)==(balanced and x>=1)
                cases+=1;zeros+=not value
    return cases,zeros

def verify_protocols():
    rng=random.Random(826033)
    steps=cases=costly=0
    for x in (F(1,2),F(1),F(3,2),F(2)):
        for variant in range(30):
            latin=((0,1),(1,0)); heavy=(0,1);light=(0,0)
            # Store the independent local tapes explicitly. One party's messages may
            # depend on every input symbol. Other schedules hide either or both light digits.
            tables=[{(s,r,h):rng.randrange(2) for s,r,h in product(range(4),range(2),range(1<<l))}
                    for l in range(4)]
            law=Counter()
            for i,j,z,w in atoms(latin,x):
                u=i if i>=2 else 0
                for v,m in outcomes(i,j,z,2,x,heavy):
                    for ra,rb in product(range(2),repeat=2):
                        hist=0;pieces=[]
                        for l in range(4):
                            if l%2:
                                s=j if variant%4!=3 or j>=2 else 0;r=rb
                            else:
                                s=u if variant%3==0 else i;r=ra
                            value=tables[l][s,r,hist]
                            pieces.append(value);hist=2*hist+value
                        law[(u,i,(j,rb),v,*pieces)]+=w*m/4
            J=(3,);U=(0,);X=(1,);Y=(2,)
            start=cmi(law,U,Y,J)
            transcript=()
            total={}
            for l in range(4):
                msg=(4+l,)
                before=cmi(law,U,Y,J+transcript)
                after=cmi(law,U,Y,J+transcript+msg)
                leakage=cmi(law,X,msg,U+transcript)
                if l%2:assert not leakage
                assert nonnegative(combine((1,before),(1,leakage),(-1,after)))
                total=combine((1,total),(1,leakage))
                transcript+=msg;steps+=1
            assert total==cmi(law,X,transcript,U)
            assert not cmi(law,X,Y,U+transcript)
            assert nonnegative(combine((1,start),(1,total),(-1,cmi(law,U,Y,J+transcript))))
            if variant%3==0:assert not total
            costly+=bool(total);cases+=1
    return cases,steps,costly

def verify_general_features():
    # Here a heavy cell can merge distinct heavy indices; the raw inputs need not
    # be conditionally independent. Compare exactly both expressions for the cost.
    rng=random.Random(681230)
    positive=cases=0
    for x in (F(1,2),F(1),F(3,2)):
        for light,heavy in product(((0,0),(0,1)),repeat=2):
            for _ in range(4):
                law=Counter()
                tables=[{(s,r,h):rng.randrange(2) for s,r,h in product(range(4),range(2),range(1<<k))}
                        for k in range(3)]
                for i,j,z,w in atoms(((0,1),(1,0)),x):
                    u=('L',light[i]) if i<2 else ('H',heavy[i-2])
                    for v,m in outcomes(i,j,z,2,x,heavy):
                        for ra,rb in product(range(2),repeat=2):
                            hist=0;msgs=[]
                            for k in range(3):
                                value=tables[k][(j,rb,hist) if k==1 else (i,ra,hist)]
                                msgs.append(value);hist=2*hist+value
                            law[u,i,(j,rb),v,*msgs,ra]+=w*m/4
                U=(0,);X=(1,);B=(2,);J=(3,);T=(4,5,6);RA=(7,)
                residual=cmi(law,X,B,U)
                assert residual==combine(((1/(1+x))/2,combine((1,{2:F(1)}),(-1,entropy(list(Counter(heavy).values()))))))
                positive+=bool(residual);cases+=1
                assert not cmi(law,RA,B,U+X+T)
                outside=combine((1,cmi(law,X,T,U)),(1,cmi(law,X,B,U+T)))
                inside=combine((1,residual),(1,cmi(law,X,T,U+B)))
                assert outside==inside
                final=combine((1,cmi(law,U,B,J+T)),(1,cmi(law,X+RA,B,U+T)))
                assert nonnegative(combine((1,cmi(law,U,B,J)),(1,inside),(-1,final)))
    return cases,positive

if __name__=='__main__':
    a,b=verify_coarsening();c,d,e=verify_protocols()
    h,k=verify_general_features()
    log=dict(partition_parameter_cases=a,zero_cases=b,adaptive_protocols=c,
             general_feature_protocols=h,positive_residual_protocols=k,
             round_information_inequalities=d,nonzero_light_information_protocols=e,
             exact_method='rational coefficients of logs of primes; inequalities by integer powers')
    (base/'coarse-checks.json').write_text(json.dumps(log,indent=2)+'\n')
    print(json.dumps(log),flush=True)
