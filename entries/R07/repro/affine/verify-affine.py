"""Independent coverage and exact quadratic-field checks for the three-copy affine family."""
from fractions import Fraction as F
from functools import cache
from importlib import import_module
from itertools import permutations,product
from math import comb,prod
from pathlib import Path
import gzip
import json

core=import_module('field-books')
root=Path(__file__).resolve().parent
unit=232792560*14


def load(name):return json.loads((root/name).read_bytes())


@cache
def bits(mask):
    return tuple(i for i in range(64) if mask>>i&1)


def orbit_checks(reps):
    # An affine map preserves parallel cosets. Enumerate the orbit of each supplied pair
    # and separately count the cardinality of the entire family by Gaussian binomials.
    all_images=set()
    images=[]
    for perm in permutations(range(3)):
        for flips in product(range(4),repeat=3):
            mapping=[]
            for i in range(64):
                vals=[(i>>(2*j))&3 for j in range(3)]
                mapped=[v^((f>>(v//2))&1) for f,v in zip(flips,vals)]
                mapping.append(1<<sum(mapped[perm[j]]<<(2*j) for j in range(3)))
            images.append(mapping)
    assert len({tuple(v) for v in images})==384
    for a,b,size in reps:
        A,B=bits(a),bits(b)
        linear={x^A[0] for x in A}
        assert not a&b and linear=={y^B[0] for y in B}
        assert all(x^y in linear for x in linear for y in linear)
        orbit=set()
        for action in images:
            x=sum(action[i] for i in A);y=sum(action[i] for i in B)
            orbit.add((min(x,y),max(x,y)))
        assert len(orbit)==size and (a,b)==min(orbit)
        assert all_images.isdisjoint(orbit)
        all_images.update(orbit)
    counts=[prod(64-2**i for i in range(d))//prod(2**d-2**i for i in range(d)) for d in range(6)]
    total=sum(n*comb(2**(6-d),2) for d,n in enumerate(counts))
    assert len(all_images)==total==154413
    return counts


def maxratio(U,V,B,C):
    maximum=None
    for u,v,b,c in zip(U,V,B,C):
        if b==c==0:
            assert u==v==0
        elif maximum is None:maximum=(u,v,b,c)
        else:
            r,s,t,w=maximum
            if core.sign((u*t+2*v*w-r*b-2*s*c,v*t+u*w-s*b-r*c))>0:
                maximum=(u,v,b,c)
    return maximum


def verify(mode,reps,grid):
    weighted=mode=='weighted'
    success=json.loads(gzip.decompress((root/('affine-'+mode+'.json.gz')).read_bytes()))
    certificates={(int(a),int(b)):(n,ids) for a,b,n,ids in success}
    special={(a,b):ts for a,b,ts in load('affine-weighted-exceptions.json')} if weighted else {}
    assert len(certificates)==len(success) and set(certificates).isdisjoint(special)
    assert set(certificates)|set(special)=={(a,b) for a,b,n in reps}
    rows=core.cells(3,weighted)
    supports=[0]*1000
    for i,j,z,w in rows:supports[z]|=1<<i
    for a,b,orbit in reps:
        labels=[z for z,mask in enumerate(supports) if a&mask and b&mask]
        if (a,b) in special:
            theta={z:core.unpack(v) for z,v in zip(labels,special[a,b],strict=True)}
            assert core.check(a,b,theta,3)
            continue
        n,ids=certificates[a,b]
        assert n==orbit
        scales={z:grid[h] for z,h in zip(labels,ids,strict=True)}
        A,B,C,D,U,V,W,Y=([0]*64 for _ in range(8))
        for i,j,z,(u,v) in rows:
            if a>>i&1:
                A[j]+=u;B[j]+=v
                if z in scales:
                    p,q,_,_=scales[z];U[j]+=p*u+2*q*v;V[j]+=q*u+p*v
            if b>>i&1:
                C[j]+=u;D[j]+=v
                if z in scales:
                    _,_,p,q=scales[z];W[j]+=p*u+2*q*v;Y[j]+=q*u+p*v
        p,q,r,s=maxratio(U,V,C,D);u,v,w,y=maxratio(W,Y,A,B)
        assert core.sign(((r*w+2*s*y)*unit**2-p*u-2*q*v,(r*y+s*w)*unit**2-p*v-q*u))>=0
    return dict(certified_orbits=len(reps),exceptional_certificates=len(special),exact=True)


if __name__=='__main__':
    reps=[(int(a),int(b),n) for a,b,n in load('three-affine-orbits.json')]
    counts=orbit_checks(reps)
    grid=[]
    for n,d,a,b in load('quadratic-weights.json'):
        t=F(n*a,d),F(n*b,d)
        assert core.sign(t)>0
        coeff=[c*unit for c in (*t,*core.inv(t))]
        assert all(x.denominator==1 for x in coeff)
        grid.append(tuple(map(int,coeff)))
    summary={mode:verify(mode,reps,grid) for mode in ('uniform','weighted')}
    summary.update(unordered_pairs=sum(n for _,_,n in reps),distinct_proper_subspaces_by_dimension=counts,
                   automorphisms=384,source_edges=14**3)
    (root/'affine-checks.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf8')
    print(json.dumps(summary))
