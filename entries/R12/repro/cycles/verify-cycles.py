"""Exact cycle tests, product subdistributions, ternary rotations, and parity-code witnesses."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations,product
from math import ceil,prod
from pathlib import Path
import json
import random

base=Path(__file__).resolve().parent


def cycles(n):
    for k in range(2,n+1):
        for p in permutations(range(n),k):
            if p[0]==min(p): yield p


def ratio(P,p):
    return prod(P[i][j]/P[i][i] for i,j in zip(p,p[1:]+p[:1]))


def potentials(P):
    # Shortest multiplicative paths from a universal source. Q[i,j]=d_i t_j/t_i.
    n=len(P)
    if any(not v for row in P for v in row):return None
    t=[F(1)]*n
    for _ in range(n-1):
        t=[min(t[j],*(t[i]*P[i][j]/P[i][i] for i in range(n))) for j in range(n)]
    Q=[[P[i][i]*t[j]/t[i] for j in range(n)] for i in range(n)]
    if any(a>b for l,r in zip(Q,P) for a,b in zip(l,r)):return None
    assert all(Q[i][j]*Q[0][0]==Q[i][0]*Q[0][j] for i in range(n) for j in range(n))
    return Q


def sums(weights,m):
    # Three-state convolution, exponentiated by squaring. Ratios are homogeneous.
    def conv(x,y):
        return [sum(x[i]*y[(j-i)%3] for i in range(3)) for j in range(3)]
    out=[1,0,0];x=weights
    while m:
        if m%2:out=conv(out,x)
        m//=2
        if m:x=conv(x,x)
    return out


def denominators(weights):
    from math import gcd,lcm
    from functools import reduce
    den=lcm(*(F(x).denominator for x in weights))
    vals=[int(x*den) for x in weights]
    g=reduce(gcd,vals)
    return [v//g for v in vals]


def witness(A,B,C,m,r):
    a,b,c=denominators([A,B,C])
    W=[a**r,b**r,c**r]
    S=sums(W,m);T=sums([0,W[1],W[2]],m)
    k=(m-1)%3
    assert k and m%3 in (0,2)
    return (S[k]-T[k])**2-S[(k-1)%3]*S[(k+1)%3]


@lru_cache(maxsize=None)
def certified_ternary(b,c):
    # Arguments are B/A and C/A. The closed certificate controls large blocklengths
    # without materializing integers with an exponential number of digits.
    assert b>1>c>=0
    if b*c==1:
        r=1
        while b**(3*r)<=6:r+=1
        assert witness(F(1),b,c,2,r)>0
        return 'two',2,r,True
    r=1
    while max(1/b,c)**r>F(1,64):r+=1
    x=b**(-r);t=c**r;m=3*ceil(1/(48*x))
    u=m*x
    assert m%3==0 and F(1,16)<=u<=F(1,8) and t<=F(1,64)
    # The geometric series bounds exp(u(1+t)). All inequalities are rational.
    upper=1/(1-u*(1+t))
    assert upper<F(7,6)
    bound_cross=u*t+u*u/2+upper*(u*(1+t))**3/6
    assert bound_cross*upper<F(175,192)*u*u
    direct=m*r<=1200
    if direct:assert witness(F(1),b,c,m,r)>0
    return 'many',m,r,direct


def rotate(P,ix):
    n=len(ix)
    codes=[tuple(ix[(i+j)%n] for j in range(n)) for i in range(n)]
    rows=[[prod(P[a][b] for a,b in zip(x,y)) for y in codes] for x in codes]
    w=rows[0]
    assert all(rows[i][j]==w[(j-i)%n] for i in range(n) for j in range(n))
    return w


def exhaustive():
    n=3
    edges=[(i,j) for i in range(n) for j in range(n) if i!=j]
    allcycles=list(cycles(n))
    count=Counter();direct=0
    for exps in product(range(-2,3),repeat=6):
        P=[[F(1) for j in range(n)] for i in range(n)]
        for (i,j),v in zip(edges,exps):P[i][j]=F(2)**v
        violating=[p for p in allcycles if ratio(P,p)<1]
        assert (potentials(P) is None)==bool(violating)
        if not violating:
            count['separable']+=1;continue
        if len(violating[0])==2:
            count['two_symbol']+=1;continue
        A,C,B=rotate(P,violating[0])
        assert C<A<B
        tag,m,r,exact=certified_ternary(B/A,C/A)
        count['three_symbol_'+tag]+=1;direct+=exact
    return dict(cases=dict(count),direct_parity_verifications=direct,
                distinct_ratio_pairs=certified_ternary.cache_info().currsize)


def boundary():
    rng=random.Random(541014)
    out=Counter()
    for n in range(2,9):
        for trial in range(24):
            potential=[F(rng.randint(1,6),rng.randint(1,6)) for _ in range(n)]
            mass=[F(rng.randint(1,7)) for _ in range(n)]
            P=[[mass[i]*potential[j]/potential[i] for j in range(n)] for i in range(n)]
            if trial%2 and n>=3:
                a,b=rng.sample(range(n),2)
                P[a][b]*=F(5,4);P[b][a]*=F(4,5)
            assert all(P[i][j]*P[j][i]==P[i][i]*P[j][j] for i in range(n) for j in range(n))
            neg=next((p for p in permutations(range(n),3) if ratio(P,p)<1),None)
            assert bool(neg)==(potentials(P) is None)
            if neg:
                A,C,B=rotate(P,neg);assert B*C==A*A
                tag,m,r,direct=certified_ternary(B/A,C/A)
                assert tag=='two' and direct
                out['positive_by_ternary']+=1
            else:out['rank_one']+=1
    return dict(out)


def examples():
    # Each short cycle passes. The four-cycle is the only kind of negative cycle.
    P=[[F(1,2) if j==(i+1)%4 else (F(1) if i==j else F(4)) for j in range(4)] for i in range(4)]
    short=min(ratio(P,p) for p in cycles(4) if len(p)<4)
    all_min=min(ratio(P,p) for p in cycles(4))
    assert short>=1 and all_min==F(1,16) and potentials(P) is None
    cases=[]
    for a,b,c in [(2,4,1),(4,7,3),(5,8,4),(9,12,8),(8,16,3)]:
        hit=next(( (m,r) for length in range(1,141) for r in range(1,length+1)
             if length%r==0 and (m:=length//r)>=2 and m%3 in (0,2) and witness(F(a),F(b),F(c),m,r)>0),None)
        cases.append(dict(weights=[a,b,c],small_witness=hit))
    return dict(four_only=dict(smallest_short_cycle=str(short),four_cycle=str(all_min)),small=cases)


if __name__=='__main__':
    report=dict(ternary_exhaustive=exhaustive(),saturated_random_laws=boundary(),examples=examples())
    (base/'cycle-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
    print(json.dumps(report),flush=True)
