"""Standalone exact diagnostics for spectral stability and a qutrit barrier.

Uses only Gaussian integers and Fraction; no numerical-search imports.
Finite checks supplement, and do not replace, the analytic proof.
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import hashlib,json,random

def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conj(x):return (x[0],-x[1])
def scale(x,c):return (x[0]*c,x[1]*c)
def total(xs):
    z=(0,0)
    for x in xs:z=add(z,x)
    return z
def dot(u,v):return total(mul(conj(x),y) for x,y in zip(u,v))
def matmul(A,B):
    return [[total(mul(x,y) for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def trace(A):return total(A[i][i] for i in range(len(A)))
def eye(d):return [[(int(i==j),0) for j in range(d)] for i in range(d)]

def gammas(K):
    n=max(1,K//2);d=2**n;out=[]
    for j in range(n):
        bit=1<<(n-j-1);prefix=((1<<n)-1)^((1<<(n-j))-1)
        for imaginary in [False,True]:
            phase=[]
            for b in range(d):
                sign=(-1)**((b&prefix).bit_count())
                phase.append((0,sign*(-1)**bool(b&bit)) if imaginary else (sign,0))
            out.append((bit,phase))
    if K==2*n+1:out.append((0,[((-1)**b.bit_count(),0) for b in range(d)]))
    return out[:K],d

def act(g,u):
    bit,phase=g;return [mul(phase[a^bit],u[a^bit]) for a in range(len(u))]

def check_relations(gam,d):
    entries=0
    for i,(bit,p) in enumerate(gam):
        for b in range(d):assert mul(p[b],p[b^bit])==(1,0);entries+=1
        for j in range(i):
            other,q=gam[j]
            for b in range(d):
                assert mul(q[b],p[b^other])==neg(mul(p[b],q[b^bit]));entries+=1
    return entries

def basis(d,rng=None):
    rows=[[(int((-1)**((i&j).bit_count())),0) for j in range(d)] for i in range(d)]
    if rng is not None:
        for rep in range(2):
            i,j=rng.sample(range(d),2);u,v=rows[i],rows[j]
            # Unit norm rotations (99,20,101), retaining an integer scale.
            rows=[[scale(x,101) for x in row] for row in rows]
            c=(20,0) if rep==0 else (0,20)
            rows[i]=[add(scale(a,99),mul(c,b)) for a,b in zip(u,v)]
            rows[j]=[add(mul(neg(conj(c)),a),scale(b,99)) for a,b in zip(u,v)]
    return list(map(list,zip(*rows)))

def evaluate(gam,cols,weights):
    W=sum(weights);N=dot(cols[0],cols[0])[0];d=len(cols)
    for a in range(d):
        for b in range(d):assert dot(cols[a],cols[b])==(N*int(a==b),0)
    active=[b for b,w in enumerate(weights) if w]
    S=mean2=D=0
    for g in gam:
        M={}
        for b in active:
            v=act(g,cols[b])
            for a in active:M[a,b]=dot(cols[a],v)
        S+=sum(weights[a]*weights[b]*(M[a,b][0]**2+M[a,b][1]**2)
               for a in active for b in active)
        assert all(M[a,a][1]==0 for a in active)
        mean2+=sum(weights[a]*M[a,a][0] for a in active)**2
        D+=sum(weights[a]**2*M[a,a][0]**2 for a in active)
    den=N*N*W*W
    return F(S,den),F(mean2,den),F(D,den),F(sum(w*w for w in weights),W*W)

def check(K,weights,cols):
    gam,_=gammas(K);S,a2,D,P=evaluate(gam,cols,weights)
    lam=sorted([F(w,sum(weights)) for w in weights],reverse=True)
    delta=P-D;eps=F(3,2)-S;lead=max(F(0),2*lam[0]-1)
    assert delta>=0 and a2+delta<=2*eps
    assert a2+delta>=lead*lead
    assert S<=1+2*lam[0]*(1-lam[0]) or lam[0]<F(1,2)
    stability=False
    if eps<F(1,2):
        stability=True;tail=sum(lam[2:]);q=1-lam[0]
        assert lam[0]>=F(1,2)-eps
        assert (lam[0]-F(1,2))**2<=eps/2
        assert tail*q<=2*eps
        # Rational enclosing bound r >= sqrt(2 eps); no floating arithmetic.
        grid=10**8
        upper_integer=(2*eps.numerator*grid*grid+eps.denominator-1)//eps.denominator
        ceilroot=isqrt(upper_integer)
        if ceilroot*ceilroot<upper_integer:ceilroot+=1
        r=F(ceilroot,grid)
        assert r*r>=2*eps
        if r<1:
            assert tail<=4*eps/(1-r)
            distance=abs(lam[0]-F(1,2))+abs(lam[1]-F(1,2))+tail
            assert distance<=r+8*eps/(1-r)
        assert sum(abs(lam[i]-(lam[i]/(1-tail) if i<2 else 0)) for i in range(len(lam)))==2*tail
    return stability,S,lam[0]

def qutrit_counterexample():
    gam,d=gammas(5);u=[(2,0),(1,1),(1,1),(0,0)];assert dot(u,u)==(8,0)
    Q=[[add((8*int(a==b),0),neg(mul(u[a],conj(u[b])))) for b in range(d)] for a in range(d)]
    assert matmul(Q,Q)==[[scale(x,8) for x in row] for row in Q]
    assert trace(Q)==(24,0)
    biases=[];polynomials=[]
    for idx,g in enumerate(gam):
        A=list(map(list,zip(*(act(g,e) for e in eye(d)))))
        a=F(dot(u,act(g,u))[0],8)
        assert a==(F(1,2) if idx<4 else F(0))
        M=matmul(matmul(Q,A),Q);den=192
        # Newton identities for the exact characteristic polynomial.
        powers=[];B=eye(d)
        for k in range(1,d+1):
            B=matmul(B,M);tr=trace(B);assert tr[1]==0;powers.append(F(tr[0],den**k))
        coeff=[F(1)]
        for k in range(1,d+1):coeff.append(-sum(coeff[k-j]*powers[j-1] for j in range(1,k+1))/k)
        roots=[F(0),F(1,3),F(-1,3),-a/3];expected=[F(1)]
        for r in roots:
            out=[F(0)]*(len(expected)+1)
            for k,c in enumerate(expected):out[k]+=c;out[k+1]-=r*c
            expected=out
        assert coeff==expected
        biases.append(sum(abs(r) for r in roots));polynomials.append(list(map(str,coeff)))
    assert sum(b*b for b in biases)==F(29,9)>3
    assert F(1,2)+sum(biases)/10==F(9,10)
    return {'rank':3,'K':5,'biases':list(map(str,biases)),
            'squared_bias_sum':'29/9','uniform_single_receiver_success':'9/10',
            'characteristic_polynomials':polynomials,
            'not_a_tripartite_MoE_counterexample':True}

def main():
    rng=random.Random(70913);states=stable=relations=0;equality=[]
    for K in range(3,11):
        gam,d=gammas(K);relations+=check_relations(gam,d);second=d//2
        for repeat in range(8):
            weights=[rng.randint(0,2) for _ in range(d)]
            weights[0]=rng.randint(95,115);weights[second]=rng.randint(85,105)
            ok,_,_=check(K,weights,basis(d,rng));states+=1;stable+=ok
        for first,last in [(1,1),(4,1),(7,3)]:
            weights=[0]*d;weights[0]=first;weights[second]=last
            _,S,L=check(K,weights,basis(d));assert S==1+2*L*(1-L)
            equality.append({'K':K,'lambda_max':str(L),'S':str(S)})
    counter=qutrit_counterexample();p=Path(__file__)
    result={'status':'PASS','arithmetic':'Gaussian integers and Fraction only',
            'Clifford_relation_entries':relations,
            'spectral_states':states,'near_maximum_stability_cases':stable,
            'sharp_equality_examples':equality,'qutrit_barrier':counter,
            'scope':'Finite diagnostics; universal inequalities are established by the accompanying analytic proof',
            'checker_sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
    p.with_name('clifford-stability-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))

if __name__=='__main__':main()
