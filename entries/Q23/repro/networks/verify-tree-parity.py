"""Four-outcome parity composition, independent physical experiments and product extremizers."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import json,math
import numpy as np
spec=spec_from_file_location('moments',Path(__file__).with_name('verify-moments.py'))
pr=module_from_spec(spec);spec.loader.exec_module(pr)
directions=(pr.X,pr.Y,pr.Z);I=pr.I
def physical_source(rng):
    a=rng.normal(size=(8,3))+1j*rng.normal(size=(8,3))
    state=a@a.conj().T
    return state/np.trace(state)
def reflection(rng):
    u=pr.units(rng,2)
    return u@pr.Z@u.conj().T
def error_dist(state,a,b,c):
    u,v,t=[np.trace(state@pr.kronall(l)).real for l in [(a,b,I),(a,I,c),(I,b,c)]]
    return [(1+(-1)**(key&1)*u+(-1)**(key>>1)*v+(-1)**((key&1)^(key>>1))*t)/4 for key in range(4)]
def main():
    p=ArgumentParser();p.add_argument('--write',required=True,type=Path);args=p.parse_args()
    rng=np.random.default_rng(4634)
    n=10
    dist=[(a,b,c,n-a-b-c) for a in range(n+1) for b in range(n-a+1) for c in range(n-a-b+1)]
    count=0
    for i,pv in enumerate(dist):
        for q in dist[i:]:
            cv=[sum(pv[j]*q[j^h] for j in range(4)) for h in range(4)]
            assert max(0,2*max(cv)-n*n)<=max(0,2*max(pv)-n)*max(0,2*max(q)-n)
            count+=1
    paths=(((0,0),),((0,1),),((0,2),(1,0)),((0,2),(1,1)),((0,2),(1,2)))
    physical=saturation=0
    for _ in range(28):
        states=[physical_source(rng),physical_source(rng)]
        total=np.kron(*states)
        deltas=[]
        for leaf in paths:
            amap=dict(leaf)
            a=[directions[amap[i]] if i in amap else I for i in range(2)]
            b=[reflection(rng) for i in range(2)];c=[reflection(rng) for i in range(2)]
            local=[error_dist(states[i],a[i],b[i],c[i]) for i in range(2)]
            cv=[sum(local[0][j]*local[1][j^h] for j in range(4)) for h in range(4)]
            ab=pr.kronall([a[0],b[0],I,a[1],b[1],I]); ac=pr.kronall([a[0],I,c[0],a[1],I,c[1]])
            bc=pr.kronall([I,b[0],c[0],I,b[1],c[1]])
            abc=(1+np.trace(total@(ab+ac+bc)).real)/4
            assert abs(abc-cv[0])<1e-10
            deltas.append(max(0,2*abc-1));physical+=1
        assert np.linalg.norm(deltas)<=1+1e-10
        pvec=rng.uniform(.01,1,size=5);pvec/=sum(pvec)
        norm=np.linalg.norm(pvec);tail=np.linalg.norm(pvec[2:])
        v0=np.r_[pvec[:2],tail]/norm;v1=pvec[2:]/tail
        def optimal(v):
            a=sum(x*g for x,g in zip(v,directions))
            return np.linalg.eigh(a)[1][:,-1]
        psi=np.kron(optimal(v0),optimal(v1))
        biases=[]
        for leaf in paths:
            amap=dict(leaf)
            mat=pr.kronall([directions[amap[i]] if i in amap else I for i in range(2)])
            biases.append(float(np.vdot(psi,mat@psi).real))
        assert np.allclose(biases,pvec/norm) and abs(pvec@biases-norm)<1e-10
        saturation+=1
    data=dict(verified=True,exact_four_outcome_probability_pairs=count,denominator=n,
              original_tripartite_product_win_probability_checks=physical,full_weighted_tree_saturations=saturation)
    args.write.write_text(json.dumps(data,indent=2)+'\n',encoding='utf8');print(json.dumps(data))
if __name__=='__main__':main()
