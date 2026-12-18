"""Check the observation-space spectral gap, raw optimal cutoffs, and noncommuting quantum reverse preparations."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json,math,random
import numpy as np
from pathlib import Path
from game_values import game_value,xor_product

def source_geometry(source):
    atoms=sorted({a for s,a in source});m=len(atoms[0]);total=sum(source.values())
    weights=np.array([sum(source.get((s,a),0) for s in (0,1))/total for a in atoms])
    v=np.sqrt(weights);P=np.zeros((len(atoms),len(atoms)));radius=F()
    for j in range(m):
        for x in {a[j] for a in atoms}:
            sel=np.array([a[j]==x for a in atoms]);u=v*sel
            P+=np.outer(u,u)/(u@u*m)
            zs=[sum(w for (t,a),w in source.items() if t==s and a[j]==x) for s in (0,1)]
            radius=max(radius,F(abs(zs[0]-zs[1]),sum(zs)))
    gap=1-np.linalg.eigvalsh(P-np.outer(v,v))[-1]
    return gap,radius

def reverse_test(states):
    mean=(states[0]+states[1])/2;diff=(states[0]-states[1])/2
    e,U=np.linalg.eigh(mean)
    root=(U*np.sqrt(e))@U.conjugate().T;inv=(U*(1/np.sqrt(e)))@U.conjugate().T
    h,V=np.linalg.eigh(inv@diff@inv)
    assert max(abs(h))<1
    preps=[];weights=[]
    for k in range(len(h)):
        v=root@V[:,k];w=(v.conjugate()@v).real
        preps.append(np.outer(v,v.conjugate())/w);weights.append([(1+h[k])*w,(1-h[k])*w])
    Q=np.array(weights).T
    assert np.allclose(Q.sum(1),1) and min(Q.ravel())>0
    for s in (0,1):assert np.allclose(sum(q*r for q,r in zip(Q[s],preps)),states[s])
    return Q,preps

def main():
    rng=random.Random(112584);gram=raw=orientation=0
    for m in (2,3):
        base=(2,)*m
        for i in range(12):
            source={}
            for a in product(*[range(d) for d in base]):
                even=rng.randrange(6,13);diff=rng.randrange(-5,6)
                source[0,a]=even+diff;source[1,a]=even-diff
            gap,r=source_geometry(source);assert gap>0 and r<1
            twice=xor_product(source,source,base)
            g2,r2=source_geometry(twice)
            assert abs(gap-g2)<1e-10 and r2==r*r;gram+=1
            nz=sum(v for (s,a),v in source.items() if s==1);mu=abs(1-F(2*nz,sum(source.values())))
            g=source
            for n in range(1,4):
                if float(r**n)<=2*gap/m-1e-10:
                    assert game_value(g)==(1+mu**n)/2;raw+=1
                if n<3:g=xor_product(g,source,base)
    # Each pair of observers shares one perfect bit, all three have trivial common data.
    tri={}
    for u,v,w in product(range(2),repeat=3):
        a=(2*u+v,2*v+w,2*w+u);d=(-1)**(u^v^w)
        tri[0,a]=7+2*d+(2*u-1);tri[1,a]=7-2*d-(2*u-1)
    gap,r=source_geometry(tri);assert np.isclose(gap,1/3) and r<1
    assert game_value(xor_product(tri,tri,(4,4,4)))==F(1,2)
    np_rng=np.random.default_rng(15843);quant=0
    for d in (2,3,4,5):
        for i in range(9):
            states=[]
            for s in (0,1):
                u=np_rng.normal(size=(d,d))+1j*np_rng.normal(size=(d,d))
                a=u@u.conjugate().T+d*np.eye(d)
                states.append(a/np.trace(a))
            assert np.linalg.norm(states[0]@states[1]-states[1]@states[0])>1e-8
            reverse_test(states);quant+=1
    u=np.array([1.,0.]);v=np.array([7.,24.])/25
    U,V=np.outer(u,u),np.outer(v,v)
    signals=[(9*U+V)/10,(U+9*V)/10]
    Q,_=reverse_test(signals)
    assert np.allclose(sorted(Q[0]),[.1,.9]) and np.allclose(sorted(Q[1]),[.1,.9])
    d=np.linalg.eigvalsh(signals[0]-signals[1]);assert np.allclose(d,[-96/125,96/125])
    observable=(U-V)/(24/25)
    assert np.allclose(observable@observable,np.eye(2))
    for s in (0,1):
        assert np.isclose(np.trace(observable@signals[s]),(-1)**s*96/125);orientation+=1
    lower=[max(F(1,2),((1+F(96,125)**n)/2)**2) for n in range(1,8)]
    upper=[max(F(1,2),((1+F(4,5)**n)/2)**2) for n in range(1,8)]
    assert all(l<=h for l,h in zip(lower,upper)) and all(x>F(1,2) for x in lower[:3]) and all(x==F(1,2) for x in upper[3:])
    # Unequal supports can give a strictly positive advantage at every finite n.
    # Explicit branches for unambiguous discrimination of |0> and |v>.
    F0=.5*np.outer(np.array([24.,-7.])/25,np.array([24.,-7.])/25)
    F1=.5*np.diag([0.,1.]);fail=np.eye(2)-F0-F1
    assert np.linalg.eigvalsh(fail).min()>=-1e-12
    assert abs(np.trace(F0@V))+abs(np.trace(F1@U))<1e-12
    rates=[np.trace(F0@U),np.trace(F1@V)];assert min(rates)>0
    out=dict(verified=True,connected_spectral_tensor_checks=gram,unreduced_optimal_value_checks=raw,
             cyclic_observation_gap='1/3',noncommuting_reverse_preparations=quant,conditional_measurement_bias_checks=orientation,
             quantum_noncommuting_example=dict(signal_overlap='7/25',attained_local_bias='96/125',first_exact_half=4,
                                               strictly_better_through_n=3),pure_unambiguous_counterexample=True)
    p=ArgumentParser();p.add_argument('--write',type=Path);args=p.parse_args()
    if args.write:args.write.write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print(json.dumps(out))
if __name__=='__main__':main()
