"""Direct degree-1 Pauli readouts, relative entropies, and commuting-product exponential spectra."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
import json, math
from importlib.util import spec_from_file_location,module_from_spec
import numpy as np
spec=spec_from_file_location('moments',Path(__file__).with_name('verify-moments.py'))
pr=module_from_spec(spec);spec.loader.exec_module(pr)
def main():
    p=ArgumentParser();p.add_argument('--write',required=True,type=Path);args=p.parse_args()
    mixed=0
    for m in range(1,4):
        d=2**m;g=pr.cliff(2*m+1)
        for biases in product((-.5,0.,.75,1.),repeat=m):
            # Build the full matrix directly on the correlated computational subspace.
            block=np.zeros((d,d))
            for u,v in product(range(d),repeat=2):
                mask=u^v
                block[u,v]=math.prod(b for j,b in enumerate(biases) if mask&(1<<(m-1-j)))/d
            state=np.zeros((d*d,d*d))
            coords=np.arange(d)*(d+1)
            state[np.ix_(coords,coords)]=block
            vals=np.linalg.eigvalsh(block)
            assert min(vals)>=-1e-12 and abs(sum(vals)-1)<1e-12
            measured=[float(np.sum(state.T*np.kron(a,a.T)).real) for a in g]
            expected=[b for z in biases for b in [z,z]]+[1.]
            assert np.allclose(measured,expected)
            relative=math.log(d)+sum(v*math.log(v) for v in vals if v>1e-14)
            assert abs(relative-sum(map(pr.ent,biases)))<2e-11
            assert abs(2*relative+math.log(2)-sum(map(pr.ent,expected)))<3e-11
            mixed+=1
    direct=0
    for k in (2,4,6):
        gs=pr.cliff(k);d=len(gs[0]);bell=np.eye(d).reshape(-1)/math.sqrt(d)
        for s in (.065,.62,1.3):
            t=s/math.sqrt(k);a=math.atan(math.tanh(t))
            for nplus in range(k+1):
                signs=[1]*nplus+[-1]*(k-nplus)
                H=sum(t*e*np.kron(x,x) for x,e in zip(gs,signs))
                actual=pr.pt(pr.series_exp(H),d,d)@bell
                angle=(2*nplus-k)*a
                expected=math.cosh(2*t)**(k/2)*(math.cos(angle)+math.sin(angle))
                assert np.linalg.norm(actual-expected*bell)<3e-10
                direct+=1
    for s in (.001,.05,.3,.9,2.,3.):
        k=2*10**12
        t=s/math.sqrt(k);a=math.atan(math.tanh(t))
        nplus=round((k+math.pi/(4*a))/2)
        angle=(2*nplus-k)*a
        # log cosh(x) = log1p(2 sinh(x/2)^2), stable at tiny coefficients.
        norm=math.exp(k/2*math.log1p(2*math.sinh(t)**2))*(math.cos(angle)+math.sin(angle))
        assert abs(norm/(math.sqrt(2)*math.exp(s*s))-1)<5e-10
    # Lift two genuine bipartite experiments into one six-generator experiment.
    bell=np.array([1,0,0,1])/math.sqrt(2)
    minus=np.array([1,0,0,-1])/math.sqrt(2)
    def mixture(x):
        return ((1+x)*np.outer(bell,bell)+(1-x)*np.outer(minus,minus))/2
    n_lifts=0;rotation_tests=0
    for x,u in product((0.,.2,.8,1.),(-.6,0.,.55,1.)):
        rho=pr.kronall([mixture(u),mixture(u),mixture(x)])
        g=pr.cliff(3);axes=[]
        for j,i in product(range(2),range(3)):
            factors=[pr.I]*6
            factors[2*j]=g[i];factors[4]=g[j]
            A=pr.kronall(factors);axes.append(A)
            factors=[pr.I]*6
            factors[2*j+1]=g[i].T;factors[5]=g[j].T
            B=pr.kronall(factors)
            expected=x*(u if i<2 else 1)
            assert abs(np.trace(rho@A@B)-expected)<3e-12
        assert all(np.array_equal(a@b,-b@a) for i,a in enumerate(axes) for b in axes[:i])
        assert 2*pr.ent(x*u)+pr.ent(x)<=2*pr.ent(u)+pr.ent(x)+3e-12
        n_lifts+=1
    # A real orthogonal matrix with flat last column makes every row weighted norm the same.
    for k in (3,5,7):
        basis=pr.cliff(k);m=k//2;d=2**m
        vec=np.ones(k)/math.sqrt(k);vec[-1]-=1;vec/=np.linalg.norm(vec)
        O=np.eye(k)-2*np.outer(vec,vec)
        for u in (.0,.25,.8,1.):
            cov=np.zeros((k,k))
            block=np.array([[u**((i^j).bit_count())/d for j in range(d)] for i in range(d)])
            pos=np.arange(d)*(d+1)
            for i,a in enumerate(basis):
                for j,b in enumerate(basis):
                    cov[i,j]=np.sum(block.T*np.kron(a,b.T)[np.ix_(pos,pos)]).real
            diag=np.r_[np.full(k-1,u),1.];target=math.sqrt(np.dot(diag,diag)/k)
            assert np.allclose(cov,np.diag(diag))
            B=(O*diag)/target
            assert np.allclose(np.linalg.norm(B,axis=1),1.)
            assert np.allclose(np.diag(O@cov@B.T),target)
            rotation_tests+=1
    for eps in (1e-3,3e-4,1e-4):
        lo,hi=0.,.5
        for _ in range(70):
            x=(lo+hi)/2
            if math.atanh(x)<(1+eps)*x:lo=x
            else:hi=x
        x=(lo+hi)/2
        bound=((1+eps)*x*x/2-pr.ent(x))/2
        assert abs(bound/eps**2-3/8)<eps

    data=dict(exact_auxiliary_readout_cases=n_lifts,flattened_correlation_tests=rotation_tests,small_resource_expansion_checks=3,verified=True,full_mixed_bell_density_matrices=mixed,partial_transpose_eigenvector_checks=direct,
              fixed_variance_asymptotic_checks=6,rate='J(b)/2 natural-log units per key',
              fixed_norm_envelope='sqrt(2)*exp(s^2) for s>0, 1 at s=0')
    args.write.write_text(json.dumps(data,indent=2)+'\n',encoding='utf8');print(json.dumps(data))
if __name__=='__main__':main()
