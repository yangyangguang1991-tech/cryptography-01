"""Independent exact verification of nine reduced NPA2 upper-bound certificates.

Run: python verify-moe8-16-duals-independent.py
All dependencies and the nine npaK-reduced-exact-dual.json files are read from
this script's directory. NumPy is used only by the integer coefficient builder.

This verifier does not import the certificate generator, its number-field class,
its primal-face projectors, its Schur positivity routine, or check_dual().
Field elements here are plain pairs of fractions. Positivity is established by
checking ALL principal minors, using fraction-free Bareiss determinants.
"""
from fractions import Fraction
from itertools import combinations
from math import isqrt
from pathlib import Path
import hashlib
import json
import time

from npa_reduced_general import evaluate_exact

ROOT=Path(__file__).resolve().parent
Z=(Fraction(0),Fraction(0))
ONE=(Fraction(1),Fraction(0))


class Arithmetic:
    """Pair arithmetic, with exact order at the positive square-root embedding."""
    def __init__(self,K):
        self.K=K
        r=isqrt(K)
        self.r=r if r*r==K else None

    def pair(self,a=0,b=0):
        a,b=Fraction(a),Fraction(b)
        return (a+self.r*b,Fraction(0)) if self.r is not None else (a,b)

    def plus(self,x,y):return (x[0]+y[0],x[1]+y[1])
    def minus(self,x,y):return (x[0]-y[0],x[1]-y[1])
    def times(self,x,y):
        return self.pair(x[0]*y[0]+self.K*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    def integer_times(self,n,x):return (n*x[0],n*x[1])
    def divide(self,x,y):
        assert y!=Z
        a,b=y
        norm=a*a-self.K*b*b
        assert norm!=0
        return self.pair((x[0]*a-self.K*x[1]*b)/norm,(x[1]*a-x[0]*b)/norm)
    def sign(self,x):
        a,b=x
        if a==0:return (b>0)-(b<0)
        if b==0:return (a>0)-(a<0)
        if a>0 and b>0:return 1
        if a<0 and b<0:return -1
        # Opposite signs: compare the positive magnitudes by squaring.
        difference=a*a-self.K*b*b
        assert difference!=0
        if a>0:return 1 if difference>0 else -1
        return -1 if difference>0 else 1

    def determinant(self,matrix):
        """Bareiss elimination with row pivots; it also handles singular minors."""
        n=len(matrix)
        if n==0:return ONE
        a=[list(row) for row in matrix]
        previous=ONE
        row_sign=1
        for k in range(n-1):
            pivot=next((i for i in range(k,n) if a[i][k]!=Z),None)
            if pivot is None:return Z
            if pivot!=k:
                a[k],a[pivot]=a[pivot],a[k]
                row_sign=-row_sign
            d=a[k][k]
            for i in range(k+1,n):
                for j in range(k+1,n):
                    numerator=self.minus(self.times(d,a[i][j]),self.times(a[i][k],a[k][j]))
                    a[i][j]=self.divide(numerator,previous)
                a[i][k]=Z
            previous=d
        return self.integer_times(row_sign,a[-1][-1])


def encode(x):return [str(x[0]),str(x[1])]


def verify(K):
    start=time.perf_counter()
    source=ROOT/f'npa{K}-reduced-exact-dual.json'
    raw=source.read_bytes()
    data=json.loads(raw)
    assert data['K']==K
    assert data['field']['radicand']==K
    assert data['field']['positive_embedding'] is True
    field=Arithmetic(K)
    keys,coefficients=evaluate_exact(K,split_swap=True)
    stored_keys=tuple(tuple((kind,int(i)) for kind,i in word) for word in data['keys'])
    assert stored_keys==keys
    assert len(keys)==19 and keys[0]==()
    blocks=[[[field.pair(*x) for x in row] for row in a] for a in data['dual_blocks']]
    sizes=[4,3,5,4,1,2,2,1]
    assert data['block_sizes']==sizes
    assert len(blocks)==len(coefficients)==8
    positivity=[]
    for s,(Y,A,n) in enumerate(zip(blocks,coefficients,sizes)):
        assert len(Y)==n and all(len(row)==n for row in Y)
        assert A.shape==(19,n,n)
        assert all(Y[i][j]==Y[j][i] for i in range(n) for j in range(n))
        positive=zero=rank=0
        minors=[]
        for order in range(1,n+1):
            for indices in combinations(range(n),order):
                d=field.determinant([[Y[i][j] for j in indices] for i in indices])
                sign=field.sign(d)
                assert sign>=0,('negative principal minor',K,s,indices,encode(d))
                positive+=sign>0
                zero+=sign==0
                if sign>0:rank=max(rank,order)
                minors.append(dict(indices=list(indices),determinant=encode(d),nonnegative=True))
        assert positive+zero==2**n-1
        positivity.append(dict(block=s,size=n,principal_minors_checked=positive+zero,
                               positive_minors=positive,zero_minors=zero,rank=rank,
                               passed=True))
    target=[field.pair(K,2)]+[Z]*18
    target[keys.index((('b',0),))]=field.pair(-2*K)
    target[keys.index((('b',0),('c',0)))]=field.pair(-K)
    actual=[]
    for j in range(19):
        value=Z
        for A,Y in zip(coefficients,blocks):
            n=len(Y)
            for r in range(n):
                for c in range(n):
                    integer=int(A[j,r,c])
                    if integer:value=field.plus(value,field.integer_times(integer,Y[c][r]))
        assert value==target[j],('trace constraint',K,j,encode(value),encode(target[j]))
        actual.append(encode(value))
    assert field.pair(*data['objective_upper_bound'])==field.pair(K,2)
    return dict(K=K,certificate_sha256=hashlib.sha256(raw).hexdigest(),
                objective_upper_bound=encode(field.pair(K,2)),
                exact_trace_constraints_checked=19,trace_constraints=actual,
                principal_minors_checked=sum(p['principal_minors_checked'] for p in positivity),
                dual_block_ranks=[p['rank'] for p in positivity],positivity=positivity,
                imported_generator_or_original_field=False,floating_point_used=False,
                status='All principal minors nonnegative and all trace identities exact.',
                elapsed_seconds=round(time.perf_counter()-start,3))


def main():
    reports=[]
    for K in range(8,17):
        r=verify(K)
        reports.append(r)
        print('K=',K,' exact upper bound K+2sqrt(K); ranks=',r['dual_block_ranks'],
              '; principal minors=',r['principal_minors_checked'],flush=True)
    result=dict(verifier='Independent pair-Fraction arithmetic and all-principal-minors PSD test',
                coefficients='npa_reduced_general.evaluate_exact(K, split_swap=True)',
                coefficient_module_sha256=hashlib.sha256((ROOT/'npa_reduced_general.py').read_bytes()).hexdigest(),
                number_certificates=9,number_trace_constraints=9*19,
                number_principal_minors=sum(r['principal_minors_checked'] for r in reports),
                scope='Exact upper bounds for K=8,...,16. Small-block congruences need only be necessary conditions; no complete representation decomposition is needed for the upper-bound implication.',
                reports=reports,all_passed=True)
    destination=ROOT/'moe8-16-duals-independent-verification.json'
    destination.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('Wrote',destination,flush=True)


if __name__=='__main__':main()
