"""Exact sanity checks for the proposed two-round flat-distribution HV-SZK
protocol. These finite checks supplement, and do not replace, the general
analytic proof. Standard-library only; no randomness or floating point.
"""
from fractions import Fraction as F
from itertools import combinations,product
from collections import defaultdict
from pathlib import Path
import json,hashlib,time
ROOT=Path(__file__).parent

def prod(values):
    out=F(1)
    for x in values:out*=x
    return out
def tv(P,Q):return sum(abs(P.get(x,0)-Q.get(x,0)) for x in P.keys()|Q.keys())/2
def flat(s):return {(x,):F(1,len(s)) for x in s}
def tensor(P,r):
    out={}
    for xs in product(P.items(),repeat=r):
        out[sum((x for x,p in xs),())]=prod(p for x,p in xs)
    return out
def xor_pair(P,Q,r):
    space=sorted(P.keys()|Q.keys());E={};O={}
    for xs in product(space,repeat=r):
        plus=prod(P.get(x,0)+Q.get(x,0) for x in xs)
        minus=prod(P.get(x,0)-Q.get(x,0) for x in xs)
        key=sum(xs,());ep=(plus+minus)/(2**r);op=(plus-minus)/(2**r)
        if ep:E[key]=ep
        if op:O[key]=op
    assert sum(E.values())==sum(O.values())==1
    return E,O

def parameters(e1,e2,delta):
    assert 0<=e1<e2<=1 and 0<delta<F(1,3)
    r0=1
    while True:
        alpha=1-(1-e2)**r0;beta=1-(1-e1)**r0
        if beta<alpha*alpha:break
        r0+=1
    T=1
    while F(2,3)**T>delta:T+=1
    eta=delta/T;R=1
    while F(1,2)**R>eta:R+=1
    A=1
    while F(1,2)**A>eta/R:A+=1
    ell=1;ratio=beta/(alpha*alpha)
    while 6*A*ratio**ell>1:ell+=1
    nr=2*A/(alpha**(2*ell));n=(nr.numerator+nr.denominator-1)//nr.denominator
    assert n*beta**ell<=F(1,2)
    assert n*alpha**(2*ell)>=2*A
    assert F(1,2)**A<=eta/R and F(1,2)**R<=eta
    assert F(2,3)**T<=delta
    return dict(r0=r0,T=T,eta=eta,R=R,A=A,ell=ell,n=n,alpha=alpha,beta=beta,
                original_samples=T*r0*ell*n*R)

def evaluate_locally(m,n,pm,qm,ell,tensors,outer,r0=1):
    """Recipient uses encrypted sender's size/masks and its own size/masks."""
    i=0;blocks=[]
    for _ in range(outer):
        pe=[];qo=[]
        for _ in range(tensors):
            pairs=[]
            for _ in range(ell):
                pairs.append((F(pm[i],m**r0),F(qm[i],n**r0)));i+=1
            a=prod(p+q for p,q in pairs);b=prod(p-q for p,q in pairs)
            pe.append((a+b)/(2**ell));qo.append((a-b)/(2**ell))
        blocks.append((prod(pe),prod(qo)))
    assert i==len(pm)==len(qm)
    a=prod(p+q for p,q in blocks);b=prod(p-q for p,q in blocks)
    return (a+b)/(2**outer),(a-b)/(2**outer)

def main():
    start=time.time();counts=defaultdict(int)
    supports=[set(c) for r in range(1,4) for c in combinations(range(3),r)]
    for S,U in product(supports,repeat=2):
        P,Q=flat(S),flat(U);d=tv(P,Q)
        for r in range(1,5):
            Pr,Qr=tensor(P,r),tensor(Q,r)
            assert tv(Pr,Qr)==1-(1-d)**r;counts['flat_tensor_identity']+=1
        for r in (1,2):
            Pr,Qr=tensor(P,r),tensor(Q,r);space=sorted(Pr.keys()|Qr.keys());dr=tv(Pr,Qr)
            real=defaultdict(F);sim=defaultdict(F);best=F(0);T=2
            for xs in product(space,repeat=T):
                guess=tuple(int(Pr.get(x,0)<Qr.get(x,0)) for x in xs)
                probs=[]
                for bs in product((0,1),repeat=T):
                    mass=prod((Pr if b==0 else Qr).get(x,0) for b,x in zip(bs,xs))/(2**T)
                    real[bs,xs,guess]+=mass;sim[bs,xs,bs]+=mass;probs.append(mass)
                best+=max(probs)
            assert best==((1+dr)/2)**T
            assert tv(real,sim)==1-((1+dr)/2)**T
            counts['full_transcript_TV_and_joint_cheating_optimum']+=1
    # Exhaust all plaintexts and all pads: conditional ciphertext law is uniform.
    for L in range(1,9):
        for plaintext in range(2**L):
            image=[plaintext^pad for pad in range(2**L)]
            assert sorted(image)==list(range(2**L));counts['one_time_pad_plaintexts']+=1
    # General XOR identity, including non-flat distributions.
    distributions=[{(0,):F(1,3),(1,):F(2,3)}, {(0,):F(4,5),(1,):F(1,5)},flat({0}),flat({0,1})]
    for P,Q in product(distributions,repeat=2):
        for r in (1,2,3):
            E,O=xor_pair(P,Q,r);assert tv(E,O)==tv(P,Q)**r;counts['xor_distance_identity']+=1
    # Full small polarization circuit and private pointwise evaluation agree.
    for S,U in [({0},{1}),({0},{0,1}),({0,1},{0,1,2}),({0,1},{1,2})]:
        P,Q=flat(S),flat(U);E,O=xor_pair(P,Q,2);E,O=tensor(E,2),tensor(O,2);E,O=xor_pair(E,O,2)
        for x in E.keys()|O.keys():
            pe,qo=evaluate_locally(len(S),len(U),[int(j in S) for j in x],[int(j in U) for j in x],2,2,2)
            assert pe==E.get(x,0) and qo==O.get(x,0);counts['polarized_pointwise_likelihoods']+=1
    sizes=[]
    for e1,e2 in [(F(0),F(1,5)),(F(1,10),F(1,2)),(F(2,5),F(1,2)),(F(4,5),F(9,10)),(F(9,10),F(99,100)),(F(1,2),F(1))]:
        for security in (1,2,4,8,16):
            pp=parameters(e1,e2,F(1,2**(security+2)));counts['exact_parameter_inequalities']+=1
            sizes.append(dict(near=str(e1),far=str(e2),security=security,base_tensor=pp['r0'],total_samples=pp['original_samples']))
    result=dict(status='All exact finite sanity checks passed; the general theorem rests on the analytic proof.',
      coverage=dict(counts),sample_parameter_examples=sizes,arithmetic='Python Fraction, exact integer enumeration; no floating point',
      script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),seconds=round(time.time()-start,3))
    (ROOT/'flat-szk-check-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='sample_parameter_examples'},indent=2),flush=True)

if __name__=='__main__':main()
