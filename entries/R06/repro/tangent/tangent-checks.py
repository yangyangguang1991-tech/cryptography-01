"""Independent exact covariance assembly, orbit counts and deterministic amplification."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations,permutations,product
from math import comb,lcm
from pathlib import Path
import json
import random
base=Path(__file__).resolve().parent

def record(x,y):
    out=[]
    for i,j in zip(x,y):
        if max(i,j)<2:out.append(('shared',i^j))
        elif min(i,j)>=2:
            if i!=j:return None
            out.append(('shared',i-2))
        else:out.append(('private',i,j))
    return tuple(out)

def psd_nullity(C):
    # Ordinary rational Schur complements; this implementation may pivot.
    mat=[[F(x) for x in row] for row in C];nullity=0
    while mat:
        if any(row[i]<0 for i,row in enumerate(mat)):return -1
        pivot=next((i for i,row in enumerate(mat) if row[i]>0),None)
        if pivot is None:return nullity+len(mat) if not any(any(row) for row in mat) else -1
        others=[i for i in range(len(mat)) if i!=pivot]
        mat=[[mat[i][j]-mat[i][pivot]*mat[pivot][j]/mat[pivot][pivot] for j in others] for i in others]
    return nullity

def direct(words):
    cells=defaultdict(list);rows=[0]*6
    for i,x in enumerate(words):
        for j,y in enumerate(words):
            z=record(x,y)
            if z is not None:cells[z].append((i,j));rows[i]+=1
    mass=sum(rows);common=mass*lcm(*(len(c) for c in cells.values()))
    res=[]
    for sign in (1,-1):
        # Negative D(f,sign*f) times the raw mass and a positive denominator.
        vals=[[-(1-sign)**2*rows[i]*rows[j]*(common//mass) for j in range(5)] for i in range(5)]
        for c in cells.values():
            v=Counter(i for i,j in c)
            for i,j in c:
                v[j]+=sign
                if max(i,j)<5:
                    vals[i][j]-=2*sign*common;vals[j][i]-=2*sign*common
            vs=[(i,t) for i,t in v.items() if i<5 and t]
            for i,fi in vs:
                for j,fj in vs:vals[i][j]+=fi*fj*(common//len(c))
        res.append(psd_nullity(vals))
    return tuple(res)

def burnside(n):
    domain=set(product(range(4),repeat=n));total=group=0
    for perm in permutations(range(n)):
        for flip in product((0,1),repeat=n):
            pts=set(domain);cycles=[]
            while pts:
                x=next(iter(pts));size=0
                while x in pts:
                    pts.remove(x);size+=1
                    x=tuple(x[i]^bit if x[i]<2 else x[i] for i,bit in zip(perm,flip))
                cycles.append(size)
            coeff=[1]+[0]*6
            for c in cycles:
                for d in range(6,c-1,-1):coeff[d]+=coeff[d-c]
            total+=coeff[6];group+=1
    assert total%group==0
    return total//group

def strength(k):
    # Matched outputs equiprobable. Under a mismatch Eve knows both signs.
    # k direct repetitions, conditional laws Bernoulli(.99)^k and Bernoulli(.01)^k.
    z=F(1,100);h=1-z;c=F(3,20)**k
    overlap=F()
    for j in range(k+1):
        p=z**j*h**(k-j);q=h**j*z**(k-j)
        overlap+=comb(k,j)*2*p*q/(p+q)
    return (overlap-c)/(1+c) # D/4

def arbitrary_law():
    rng=random.Random(159);
    for _ in range(250):
        a,b,nz=3,4,3
        w=[[[rng.randrange(5) for k in range(nz)] for j in range(b)] for i in range(a)]
        f=[rng.randrange(-5,6) for i in range(a)];g=[rng.randrange(-5,6) for j in range(b)]
        wtot=sum(v for row in w for x in row for v in x)
        p=[[[F(v,wtot) for v in x] for x in row] for row in w]
        mass=[sum(p[i][j][z] for i,j in product(range(a),range(b))) for z in range(nz)]
        def expect(fun):
            return sum(p[i][j][z]*fun(f[i],g[j]) for i,j,z in product(range(a),range(b),range(nz)))
        sf=expect(lambda x,y:x);sg=expect(lambda x,y:y)
        cond=[sum(p[i][j][z]*(f[i]+g[j]) for i,j in product(range(a),range(b))) for z in range(nz)]
        sec=sum(c*c/h for c,h in zip(cond,mass) if h)
        D=4*(expect(lambda x,y:x*y)-sf*sg)-sec+(sf+sg)**2
        Fsecond=expect(lambda x,y:(x+y)**2)-sec
        Gsecond=expect(lambda x,y:(x-y)**2)-(sf-sg)**2
        assert D==Fsecond-Gsecond
        marg=[[sum(y) for y in row] for row in p]
        px=[sum(row) for row in marg];py=[sum(col) for col in zip(*marg)]
        ax=[[sum(p[i][j][z] for j in range(b)) for i in range(a)] for z in range(nz)]
        by=[[sum(p[i][j][z] for i in range(a)) for j in range(b)] for z in range(nz)]
        vec=f+g;mean=px+py;tbl=[A+B for A,B in zip(ax,by)]
        mat=[[(mean[i]*mean[j] if (i<a)==(j<a) else
               2*(marg[i][j-a] if i<a else marg[j][i-a])-mean[i]*mean[j])-
               sum(row[i]*row[j]/h for row,h in zip(tbl,mass) if h)
               for j in range(a+b)] for i in range(a+b)]
        assert D==sum(v*vec[i]*vec[j] for i,row in enumerate(mat) for j,v in enumerate(row))
    return 250

def soft_budget_checks():
    rng=random.Random(19285)
    cases=boundaries=0
    for n in (2,3,4,5):
        def unit():
            a=[F(rng.randrange(8),8) for i in range(n-1)]
            v=sum(t*t for t in a)
            return [abs(1-v)/(1+v)]+[2*t/(1+v) for t in a]
        for k in range(120):
            a=unit();b=unit()
            X=[F(rng.randrange(8),8) for i in range(n)]
            Y=X.copy() if k%4==0 else [F(rng.randrange(8),8) for i in range(n)]
            bound=1-sum(l*r for l,r in zip(a,b))**2
            if max((l*l-r*r)**2 for l,r in zip(X,Y))>bound:continue
            w0=[t*t for t in a+X];w1=[t*t for t in b+Y]
            for j in range(2*n):
                matches=[i for i in range(2*n) if (i<n and j<n) or (i==j and j>=n)]
                private=[i for i in range(2*n) if (i<n)!=(j<n)]
                A=sum(w1[i] for i in matches+private)-sum(w0[i] for i in matches)
                B=sum(w0[i] for i in matches+private)-sum(w1[i] for i in matches)
                d=sum((a+X)[i]*(b+Y)[i] for i in private)
                assert min(A,B)>=0 and A*B>=d*d
                boundaries+=A*B==d*d
            cases+=1
    return cases,boundaries

def run():
    hist=Counter(direct(s) for s in combinations(product(range(4),repeat=2),6))
    assert sum(hist.values())==8008 and all(min(pair)>=0 for pair in hist)
    rng=random.Random(4203);words=list(product(range(4),repeat=3))
    for i in range(384):assert min(direct(rng.sample(words,6)))>=0
    values=[strength(k) for k in range(1,65)]
    first=next(k for k,v in enumerate(values,1) if v>0)
    paired=next(k for k,v in enumerate(values,1) if k%2==0 and v>0)
    assert values[0]<0 and (F(3,20)**2 < 4*F(1,100)*F(99,100))
    soft,bound=soft_budget_checks()
    return dict(soft_filter_cases=soft,soft_filter_tight_columns=bound,two_sample_nullity=[[hist[i,j] for j in range(6)] for i in range(6)],exact_two_sample=8008,
                three_sample_exact_draws=384,burnside_orbit_counts=[burnside(n) for n in (2,3)],
                second_derivative_identity_cases=arbitrary_law(),first_positive_direct_length=first,
                first_positive_paired_length=paired,one_sample_quarter_curvature=str(values[0]),
                first_positive_quarter_curvature=str(values[first-1]),all_exact=True)
if __name__=='__main__':
    report=run()
    (base/'tangent-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
    print(json.dumps(report))
