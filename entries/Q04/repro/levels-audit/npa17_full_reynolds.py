"""Exact full-matrix verification of the K17 rational NPA2 primal witness.

No floating point, eigenvalues, or unproved representation-completeness claim
is used.  Four exact PSD congruences are lifted and Reynolds-averaged; every
entry of the resulting 868-square matrix is checked against the full moment
matrix.  NumPy is used only for integer/object matrix multiplication.

Run from any directory:
    python npa17_full_reynolds.py [npa17-primal-witness.json]
Writes only npa17-full-reynolds-verification.json beside this script.
"""
from pathlib import Path
from itertools import product
from collections import defaultdict
from fractions import Fraction as F
from functools import reduce
from math import gcd,lcm
import hashlib,json,sys,time
import numpy as np
from npa_reduced_general import reduce_word,moment,symbolic_blocks,explicit_columns,evaluate_exact

ROOT=Path(__file__).resolve().parent

def signature(u,v):
    names={}
    def one(w):return tuple((kind,names.setdefault(j,len(names))) for kind,j in w)
    return one(u),one(v)

def strict_ldl(A):
    """Exact symmetric Gaussian elimination; positive pivots prove PD."""
    a=[[F(v) for v in row] for row in A];n=len(a);pivots=[]
    assert all(len(row)==n for row in a)
    assert all(a[i][j]==a[j][i] for i in range(n) for j in range(n))
    for k in range(n):
        p=a[k][k];assert p>0,(k,p)
        pivots.append(p)
        for i in range(k+1,n):
            for j in range(k+1,n):a[i][j]-=a[i][k]*a[k][j]/p
    return pivots

def inverse_integer(G):
    n=len(G)
    a=[[F(G[i,j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
    for k in range(n):
        p=next(i for i in range(k,n) if a[i][k]);a[k],a[p]=a[p],a[k]
        d=a[k][k];a[k]=[x/d for x in a[k]]
        for i in range(n):
            if i==k:continue
            c=a[i][k];a[i]=[x-c*y for x,y in zip(a[i],a[k])]
    inverse=[row[n:] for row in a]
    den=lcm(*(x.denominator for row in inverse for x in row))
    num=np.array([[x.numerator*(den//x.denominator) for x in row] for row in inverse],dtype=object)
    assert np.array_equal(G@num,den*np.eye(n,dtype=object))
    return num,den

def verify(path):
    started=time.time();data=json.loads(path.read_text());K=int(data['K'])
    assert K==17
    keys=tuple(tuple(tuple(pair) for pair in key) for key in data['keys'])
    expected,raw_blocks=evaluate_exact(K)
    assert keys==expected
    nums=[int(x) for x in data['numerators']];den=int(data['denominator'])
    assert len(nums)==19 and nums[0]==den and den>0
    y=dict(zip(keys,nums))
    generators=tuple((kind,i) for kind in ('b','c') for i in range(K))
    words={()}
    for degree in (1,2):
        words.update(reduce_word(w)[1] for w in product(generators,repeat=degree))
    basis=sorted(words,key=lambda w:(len(w),w));n=len(basis)
    assert n==3*K*K+1==868

    # All ordered entry orbits.  Each equality pattern is one true S_K orbit.
    # At most four indices occur, and K>=4, so every pattern is realizable.
    orbit_map=defaultdict(list)
    for i,u in enumerate(basis):
        for j,v in enumerate(basis):orbit_map[signature(u,v)].append(i*n+j)
    orbits=list(orbit_map.items());assert len(orbits)==148
    matrix=np.zeros((n,n),dtype=object);flat=matrix.reshape(-1)
    orbit_values=[]
    for (u,v),indices in orbits:
        sg,key=moment(u[::-1]+v);value=sg*y[key] if sg else 0
        orbit_values.append(value)
        for index in indices:flat[index]=value
    assert np.array_equal(matrix,matrix.T)
    assert all(matrix[i,i]==den for i in range(n))
    print('Constructed exact full moment matrix:',n,'ordered orbits',len(orbits),flush=True)

    weights=[1,K-1,K*(K-3)//2,(K-1)*(K-2)//2]
    reconstructed=[F(0) for _ in orbits]
    reconstructed_identity=[F(0) for _ in orbits];results=[]
    for sector,raw,weight in zip(symbolic_blocks()[1],raw_blocks,weights):
        V=explicit_columns(K,basis,sector).astype(object)
        G=V.T@V
        assert np.array_equal(G,raw[0])
        strict_ldl(G)
        N=V.T@matrix@V
        expected_N=sum((num*a for num,a in zip(nums,raw)),np.zeros_like(raw[0]))
        assert np.array_equal(N,expected_N)
        pivots=strict_ldl(N)
        J,jd=inverse_integer(G)
        VJ=V@J
        common=reduce(gcd,(abs(int(x)) for x in VJ.flat),jd)
        VJ//=common;jd//=common
        # This lifted matrix divided by jd^2*den is PSD by congruence.
        lifted=(VJ@N)@VJ.T;liftflat=lifted.reshape(-1)
        frame=(VJ@G)@VJ.T;frameflat=frame.reshape(-1)
        for k,(_,indices) in enumerate(orbits):
            reconstructed[k]+=F(weight*sum(int(liftflat[index]) for index in indices),jd*jd*den*len(indices))
            reconstructed_identity[k]+=F(weight*sum(int(frameflat[index]) for index in indices),jd*jd*len(indices))
        results.append(dict(sector=sector['name'],block_size=sector['size'],
                            positive_reconstruction_weight=weight,
                            compressed_matrix_denominator=str(den),
                            exact_positive_pivots=[str(p) for p in pivots],
                            gram_inverse_congruence_denominator=str(jd)))
        print('Exact PD block and Reynolds contribution:',sector['name'],sector['size'],flush=True)
    comparisons=0
    for reconstructed_value,identity_value,(_,indices),expected_value in zip(reconstructed,reconstructed_identity,orbits,orbit_values):
        assert reconstructed_value==F(expected_value,den)
        for index in indices:
            assert reconstructed_value==F(int(flat[index]),den)
            assert identity_value==int(index//n==index%n)
            comparisons+=1
    assert comparisons==n*n
    H=F(K*(2*nums[1]+nums[3]),den)
    assert H>K
    gap_square=(H-K)**2-4*K;assert gap_square>0
    result=dict(K=K,input_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                full_basis_size=n,ordered_entry_orbits=len(orbits),
                exact_full_reconstruction_entries_checked=comparisons,
                exact_full_reconstruction_nonzero_residuals=0,
                exact_identity_frame_reconstruction_entries_checked=comparisons,
                matrix_positive_definite=True,representation_completeness_assumed=False,
                floating_point_used=False,blocks=results,
                objective_H=str(H),objective_above_K_plus_2sqrtK=True,
                exact_squared_gap_witness=str(gap_square),
                scope='A feasible rational point of the real swap/permutation symmetric NPA2 relaxation; not a physical strategy.',
                elapsed_seconds=time.time()-started,
                status='Exact positive small-block lifts reconstruct all full moment-matrix entries; NPA2 strictly exceeds the conjectured target at K=17.')
    return result

if __name__=='__main__':
    source=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'npa17-primal-witness.json'
    result=verify(source)
    (ROOT/'npa17-full-reynolds-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:value for key,value in result.items() if key!='blocks'},indent=2))
