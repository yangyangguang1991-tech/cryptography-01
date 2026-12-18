"""Exact diagnostics for the all-binary-qubit extension.

Standard library only. Noncommutative words are normalized independently:
Alice Clifford relations, cross-party commutation, and receiver squares.
There are no relations within either receiver's reflection family.
Finite checks diagnose the general analytic argument, not replace it.
"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import hashlib, json

ONE = ((), (), ())

def word_product(a, b):
    g = list(a[0]); sign = 1
    for x in b[0]:
        sign *= (-1) ** sum(y > x for y in g)
        if x in g:
            g.remove(x)
        else:
            g.append(x); g.sort()
    rest = []
    for u, v in zip(a[1:], b[1:]):
        w = list(u)
        for x in v:
            if w and w[-1] == x: w.pop()
            else: w.append(x)
        rest.append(tuple(w))
    return sign, (tuple(g), *rest)

def clean(p): return {w: c for w, c in p.items() if c}
def scale(p, a): return clean({w: c*a for w,c in p.items()})
def add(*ps):
    out=defaultdict(F)
    for p in ps:
        for w,c in p.items(): out[w]+=c
    return clean(out)
def mul(p,q):
    out=defaultdict(F)
    for u,a in p.items():
        for v,b in q.items():
            s,w=word_product(u,v);out[w]+=s*a*b
    return clean(out)
def sq(p):return mul(p,p)
def gen(party,i):
    w=[(),(),()];w[party]=(i,);return {tuple(w):F(1)}

I={ONE:F(1)}
G=gen(0,0)

def operators(n):
    ti=[];xi=[];zi=[]
    for i in range(1,n+1):
        a,b,c=(gen(p,i) for p in range(3))
        ti.append(mul(a,add(b,scale(c,-1))))
        xi.append(mul(a,add(b,c)))
        zi.append(mul(b,c))
    X=add(*xi);Y=add(*ti);d=add(scale(I,n),scale(add(*zi),-1))
    return X,Y,d,ti

def main():
    identities=[];coefficients=0
    for n in range(1,11):
        X,Y,d,ti=operators(n)
        tests={
            'square_difference':add(sq(X),scale(sq(Y),-1),scale(I,-4*n),scale(d,4)),
            'individual_squares':add(add(*(sq(t) for t in ti)),scale(d,-2)),
            'field_anticommutator':add(mul(G,X),mul(X,G)),
            'disagreement_commutator':add(mul(G,d),scale(mul(d,G),-1)),
        }
        cauchy=add(*(sq(add(ti[i],scale(ti[j],-1)))
                     for i in range(n) for j in range(i+1,n)))
        tests['Cauchy_SOS']=add(cauchy,scale(add(*(sq(t) for t in ti)),-n),sq(Y))
        R=add(scale(G,6),X) # m=9; a diagnostic for the generic field identity.
        tests['field_square']=add(sq(R),scale(I,-36),scale(sq(X),-1))
        for name,residual in tests.items():
            assert not residual,(n,name,residual)
            identities.append([n,name])
        coefficients+=len(sq(X))+len(sq(Y))+len(cauchy)
    weighted_identity_count=0
    for n in range(1,9):
        weights=[F(i%5+1,i%3+1) for i in range(n)]
        total=sum(weights);energy=sum(w*w for w in weights)
        ti=[];xi=[];di=[]
        for i in range(1,n+1):
            a,b,c=(gen(p,i) for p in range(3))
            ti.append(mul(a,add(b,scale(c,-1))))
            xi.append(mul(a,add(b,c)))
            di.append(add(I,scale(mul(b,c),-1)))
        X=add(*(scale(x,w) for x,w in zip(xi,weights)))
        Y=add(*(scale(t,w) for t,w in zip(ti,weights)))
        D2=add(*(scale(d,w*w) for d,w in zip(di,weights)))
        assert not add(sq(X),scale(sq(Y),-1),scale(I,-4*energy),scale(D2,4))
        weighted_sos=add(*(scale(sq(add(ti[i],scale(ti[j],-1))),weights[i]*weights[j])
                           for i in range(n) for j in range(i+1,n)))
        rhs=add(scale(add(*(scale(sq(t),w) for t,w in zip(ti,weights))),total),scale(sq(Y),-1))
        assert weighted_sos==rhs
        weighted_identity_count+=2
    # Congruence with rational hyperbolic half-angle:
    # n=64,m=225,K=289, S=5/4 I-3/4 G, sqrt(n)=8.
    X,Y,d,_=operators(64)
    S=add(scale(I,F(5,4)),scale(G,F(-3,4)))
    P=add(scale(I,16),scale(d,F(1,8)),scale(X,-1))
    predicted=add(scale(I,34),scale(G,-30),
                  scale(mul(d,add(scale(I,17),scale(G,-15))),F(1,64)),scale(X,-1))
    assert mul(mul(S,P),S)==predicted
    assert mul(S,add(scale(I,F(5,4)),scale(G,F(3,4))))==I
    # Keywise domination for both deterministic signs, arbitrary B_i.
    a,b=gen(0,1),gen(1,1)
    for s in [-1,1]:
        old=add(mul(a,b),scale(a,s),scale(b,s))
        new=add(I,scale(a,2*s))
        assert add(new,scale(old,-1))==mul(add(I,scale(a,s)),add(I,scale(b,-s)))
    # Exact integer comparisons in the two-region coverage, no roots.
    region_counts=[0,0]
    for n in range(1,1001):
        for m in range(1,1001):
            if 4*m <= (n-1)**2:
                # Squaring n-sqrt(m)>=sqrt(m+n) is legitimate here.
                assert n>=1 and (n-1)**2>=4*m
                region_counts[0]+=1
            else:
                assert 4*(m+n)>(n+1)**2
                assert n<=2 or (n-2)**2<4*(m+n)
                region_counts[1]+=1
    src=Path(__file__)
    result={
        'status':'PASS',
        'scope':'Exact algebraic diagnostics; all-K theorem is the accompanying analytic proof. Receiver dimension remains <=2.',
        'polynomial_identities':len(identities)+weighted_identity_count,
        'weighted_identities':weighted_identity_count,
        'nonzero_intermediate_coefficients_examined':coefficients,
        'rational_congruence_example':{'n':64,'m':225,'K':289},
        'deterministic_sign_cases':2,
        'integer_parameter_pairs':sum(region_counts),
        'region_counts':region_counts,
        'checker_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
        'not_claimed':['Unrestricted receiver dimensions','External peer review','Originality'],
    }
    (src.parent/'moe-qubit-padding-verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result))

if __name__=='__main__':main()
