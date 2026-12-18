"""Physical Born probabilities, sharp transfer constants, and occupation-basis compressions."""
import json
import os
from pathlib import Path
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np

ROOT=Path(__file__).resolve().parent
rng=np.random.default_rng(690229)
tol=2e-10

def clifford(k):
    # Build with monomial action, with qubit 0 the least significant bit.
    n=k//2;d=1<<n
    g=np.zeros((k,d,d),complex)
    for z in range(d):
        for j in range(n):
            phase=(-1)**((z% (1<<j)).bit_count())
            g[2*j,z^(1<<j),z]=phase
            g[2*j+1,z^(1<<j),z]=phase*1j*(1-2*((z>>j)&1))
        if k%2:g[-1,z,z]=(-1)**z.bit_count()
    return g

def frame(d,s):
    v=rng.normal(size=(d,s))+1j*rng.normal(size=(d,s))
    return np.linalg.qr(v)[0]

def obs(d,variant):
    v=frame(d,d)
    eig=rng.choice([-1,1],size=d) if variant%2 else rng.uniform(-1,1,size=d)
    return (v*eig)@v.conj().T

def tensor(a,b,c):return np.kron(a,np.kron(b,c))

def run():
    strategies=weighted=weight_shape=sharp=code_tests=mixtures=0
    for k in range(1,12):
        g=clifford(k); da=len(g[0]); n=k//2
        for i in range(k):
            for j in range(k):
                assert np.array_equal(g[i]@g[j]+g[j]@g[i],2*(i==j)*np.eye(da))
        neighbors=[1<<j for j in range(n)]+([0] if k%2 else [])
        for s in range(1,da+1):
            axes=(neighbors+ [z for z in range(da) if z not in neighbors])[:s]
            P=np.diag([int(z in axes) for z in range(da)])
            transfer=sum(h@P@h for h in g)
            assert np.linalg.eigvalsh(transfer)[-1]==min(k,2*s)
            sharp+=1
        if n<=3:
            codes=list(range(1,1<<da))
        else:
            codes=[sum((int(rng.integers(2))<<z) for z in range(da)) for _ in range(40)]
        for mask in codes:
            vals=[(mask>>z)&1 for z in range(da)]
            P=np.diag(vals)
            predicted=np.array([2*sum(vals[z^(1<<j)] for j in range(n))+(k%2)*vals[z] for z in range(da)])
            assert np.array_equal(sum(h@P@h for h in g),np.diag(predicted))
            code_tests+=1
        old=None
        for trial in range(26):
            db=2 if trial%3 else 3; dc=2
            p=rng.uniform(.015,1.,k) if trial%2 else np.ones(k)
            p/=p.sum(); r=np.linalg.norm(p)
            s=1+trial%min(da,db*dc)
            a=frame(da,s); bc=frame(db*dc,s)
            weights=rng.uniform(.1,1,s);weights/=np.linalg.norm(weights)
            v=((a*weights)@bc.T).ravel()
            ib,ic,ia=np.eye(db),np.eye(dc),np.eye(da)
            b=[obs(db,i+trial) for i in range(k)]
            c=[obs(dc,i-trial) for i in range(k)]
            if trial==0:
                a=np.linalg.eigh(sum(t*h for t,h in zip(p,g)))[1][:,-1:]
                v=np.kron(a[:,0],bc[:,0]);b=[ib]*k;c=[ic]*k
            P=a@a.conj().T
            cap=np.linalg.eigvalsh(sum(h@P@h for h in g))[-1]
            sv=np.zeros_like(v);tv=sv.copy();raw=0.;d=d2=0.
            for t,h,B,C in zip(p,g,b,c):
                bob=np.kron(B,ic);charlie=np.kron(ib,C)
                sv+=t*(np.kron(h,(bob+charlie)/2)@v)
                tv+=t*(np.kron(h,(bob-charlie)/2)@v)
                q=(1-np.vdot(v,tensor(ia,B,C)@v).real)/2
                d+=t*q;d2+=t*t*q
                for sign in (-1,1):
                    effect=tensor((ia+sign*h)/2,(ib+sign*B)/2,(ic+sign*C)/2)
                    raw+=t*np.vdot(v,effect@v).real
            score=2*raw-1
            assert abs(score-(np.vdot(v,sv).real-d))<tol
            assert abs(np.vdot(sv,sv).real-np.vdot(tv,tv).real-(r*r-2*d2))<tol
            assert np.vdot(tv,tv).real<=cap*d2+tol
            assert cap<=min(k,2*s)+tol
            assert score<=np.sqrt(max(0,r*r+(cap-2)*d2))-d+tol
            eta=p/(2*(r+p))
            shape=np.linalg.eigvalsh(sum(e*h@P@h for e,h in zip(eta,g)))[-1]
            order=sum(sorted(eta,reverse=True)[:min(k,2*s)])
            assert shape<=order+tol
            assert np.vdot(tv,tv).real<=shape*(2*r*d+2*d2)+tol
            if order<=1+tol:
                assert score<=r+tol
                weight_shape+=1
            if s<=3:assert order<=1+tol
            if (s-1)*p.max()<=r+tol:
                assert score<=r+tol
                weighted+=1
            if not trial:assert abs(score-r)<tol
            if trial%2==0:
                if old is not None:
                    s1,d21,d1,sc1=old
                    ss=max(s,s1);d2m=(d2+d21)/2;dm=(d+d1)/2
                    assert (score+sc1)/2<=np.sqrt(r*r+(2*ss-2)*d2m)-dm+tol
                    mixtures+=1
                old=(s,d2,d,score)
            strategies+=1
    out=dict(all_passed=True,physical_strategies=strategies,weighted_or_uniform_sufficient_cases=weighted,
             tilted_weight_sufficient_cases=weight_shape,exact_transfer_sharpness=sharp,
             exact_binary_support_tests=code_tests,mixed_state_checks=mixtures,
             arithmetic='exact Gaussian-integer Clifford products for basis checks; tolerance 2e-10 for random physical strategies',
             random_seed=690229)
    (ROOT/'schmidt-checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out),flush=True)
if __name__=='__main__':run()
