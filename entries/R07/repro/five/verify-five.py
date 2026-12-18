"""Directly count all three-copy 2-versus-3 filters, then check every field certificate."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from importlib import import_module
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import gzip
import json
import sys
import numpy as np

root = Path(__file__).resolve().parent
inherited = root
sys.path.insert(0, str(inherited))
field = import_module('field-books')
read = lambda name: json.loads((root/name).read_bytes())
N = 64
unit = 232792560*14

@cache
def selected(mask):
    out = []
    while mask:
        bit = mask & -mask
        out.append(bit.bit_length()-1)
        mask ^= bit
    return tuple(out)

def classify():
    raw = field.cells(3,False)
    present = np.zeros((N,1001),dtype=bool)
    records = np.full((N,N),1000,dtype=np.int16)
    for i,j,z,_ in raw:
        present[i,z] = True
        records[i,j] = z
    bad = np.empty((N,N,N),dtype=bool)
    for i in range(N):
        neighborhood = present[i,records].astype(np.uint16)
        bad[i] = (neighborhood@neighborhood.T)>0
    letter = np.array([[1 << ((i>>t)&3) for i in range(N)] for t in (0,2,4)],dtype=np.uint8)
    triples = np.array(list(combinations(range(N),3)),dtype=np.uint8).T
    triple_letters = letter[:,triples[0]] | letter[:,triples[1]] | letter[:,triples[2]]
    total = dict(missing=0,packing=0,dual=0)
    for a,b in combinations(range(N),2):
        q = ((triples!=a)&(triples!=b)).all(axis=0)
        x,y,z = triples[:,q]
        full = np.any((triple_letters[:,q] | (letter[:,a]|letter[:,b])[:,None])==15,axis=0)
        clash = (bad[a,x,y]|bad[a,x,z]|bad[a,y,z]|bad[b,x,y]|bad[b,x,z]|bad[b,y,z]
                 |bad[x,a,b]|bad[y,a,b]|bad[z,a,b])
        total['missing'] += int((~full).sum())
        total['packing'] += int((full & ~clash).sum())
        total['dual'] += int((full & clash).sum())
    assert sum(total.values())==comb(64,2)*comb(62,3)
    return total,bad,letter

def orbit_checks(reps,bad,letter):
    actions = []
    for perm in permutations(range(3)):
        for flip in product(range(4),repeat=3):
            bits = []
            for i in range(N):
                row = [(i>>(2*j))&3 for j in range(3)]
                moved = [x^((f>>(x>>1))&1) for x,f in zip(row,flip)]
                bits.append(1 << sum(moved[perm[j]]<<(2*j) for j in range(3)))
            actions.append(bits)
    actions = np.array(actions,dtype=np.uint64)
    assert len({r.tobytes() for r in actions})==384
    assert len({(a,b) for a,b,_ in reps})==len(reps)
    for a,b,n in reps:
        A,B=selected(a),selected(b)
        assert len(A)==2 and len(B)==3 and not a&b
        assert np.any(np.bitwise_or.reduce(letter[:,A+B],axis=1)==15)
        assert any(bad[i,j,k] for p,q in [(A,B),(B,A)] for i in p for j,k in combinations(q,2))
        x=actions[:,A[0]]|actions[:,A[1]]
        union=x|actions[:,B[0]]|actions[:,B[1]]|actions[:,B[2]]
        assert int(union.min())==a|b
        fixed=union==(a|b)
        assert int(x[fixed].min())==a and int((fixed&(x==a)).sum())*n==384

def maximum(u,v,r,s):
    best=(0,0,1,0)
    for a,b,c,d in zip(u,v,r,s):
        if c==d==0:
            assert a==b==0
            continue
        e,f,g,h=best
        if field.sign((a*g+2*b*h-e*c-2*f*d,b*g+a*h-f*c-e*d))>0:
            best=(a,b,c,d)
    return best

def verify(mode,expected,grid):
    weighted=mode=='weighted'
    special={(a,b):v for a,b,v in read('five-weighted-exceptions.json')} if weighted else {}
    ordinary=json.loads(gzip.decompress((root/f'five-{mode}.json.gz').read_bytes()))
    recorded=set()
    blocks=defaultdict(list)
    support=[0]*N
    for i,j,z,(u,v) in field.cells(3,weighted):
        blocks[i].append((j,z,u,v))
        support[i]|=1<<z
    for left,right,n,indices in ordinary:
        a,b=int(left),int(right)
        assert n==expected[a,b] and (a,b) not in recorded
        recorded.add((a,b))
        a0,a1=selected(a)
        b0,b1,b2=selected(b)
        active=(support[a0]|support[a1])&(support[b0]|support[b1]|support[b2])
        labels=selected(active)
        theta={z:grid[k] for z,k in zip(labels,indices,strict=True)}
        A,B,C,D,U,V,W,Y=([0]*N for _ in range(8))
        for row in (a0,a1):
            for j,z,u,v in blocks[row]:
                A[j]+=u; B[j]+=v
                if z in theta:
                    p,q,_,_=theta[z]
                    U[j]+=p*u+2*q*v; V[j]+=p*v+q*u
        for row in (b0,b1,b2):
            for j,z,u,v in blocks[row]:
                C[j]+=u; D[j]+=v
                if z in theta:
                    _,_,p,q=theta[z]
                    W[j]+=p*u+2*q*v; Y[j]+=p*v+q*u
        l,m,n1,o=maximum(U,V,C,D)
        h,k,s,t=maximum(W,Y,A,B)
        assert field.sign(((n1*s+2*o*t)*unit**2-l*h-2*m*k,
                           (n1*t+o*s)*unit**2-l*k-m*h))>=0
    for (a,b),weights in special.items():
        a0,a1=selected(a)
        b0,b1,b2=selected(b)
        labels=selected((support[a0]|support[a1])&(support[b0]|support[b1]|support[b2]))
        assert (a,b) not in recorded and field.check(a,b,dict(zip(labels,map(field.unpack,weights),strict=True)),3)
    assert recorded|special.keys()==expected.keys()
    return dict(grid_certificates=len(recorded),exceptional_certificates=len(special),total=len(expected))

def main():
    counts,bad,letters=classify()
    reps=[(int(a),int(b),w) for a,b,w in read('five-hard.json')]
    orbit_checks(reps,bad,letters)
    assert sum(n for _,_,n in reps)==counts['dual']
    expected={(a,b):n for a,b,n in reps}
    grid=[]
    for n,d,a,b in json.loads((inherited/'quadratic-weights.json').read_bytes()):
        t=(Fraction(n*a,d),Fraction(n*b,d))
        assert field.sign(t)>0
        values=[v*unit for v in (*t,*field.inv(t))]
        assert all(v.denominator==1 for v in values)
        grid.append(tuple(map(int,values)))
    reports={mode:verify(mode,expected,grid) for mode in ('uniform','weighted')}
    assert counts==read('five-coverage.json')['filter_counts']
    report=dict(raw_source_cells=14**3,total_filters=sum(counts.values()),direct_classification=counts,
                hard_orbits=len(reps),group_order=384,certificates=reports,exact=True)
    (root/'five-checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)

if __name__=='__main__':
    main()
