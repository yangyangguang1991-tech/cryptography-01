"""Check random face projections, the dual erasure law, and a reproducible 160-test example."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json


def row_words(rows):
    value=0
    yield value
    for t in range(1,1<<len(rows)):
        value^=rows[(t & -t).bit_length()-1]
        yield value


def exact_short(m,rows):
    r=len(rows)
    dual=list(row_words(rows))
    assert len(set(dual))==1<<r
    code={x for x in range(1<<m) if all((x&h).bit_count()%2==0 for h in rows)}
    maxwin=sep=0
    for marks in product((0,1,2),repeat=m):
        fixedmask=sum(1<<i for i,t in enumerate(marks) if t!=2)
        one=sum(1<<i for i,t in enumerate(marks) if t==1)
        maxwin+=any(x&fixedmask==one for x in code)
    for choice in range(1<<m):
        sep=max(sep,sum(1<<(m-(x^choice).bit_count()) for x in code))
    rank_formula=Q()
    for mask in range(1<<m):
        deficiency_factor=sum(v&mask==0 for v in dual)
        rank_formula+=Q(1,deficiency_factor)*Q(1,3)**mask.bit_count()*Q(2,3)**(m-mask.bit_count())
    walsh=sum(Q(1,3)**v.bit_count() for v in dual)/(1<<r)
    assert rank_formula==Q(maxwin,3**m) and walsh==Q(sep,3**m)
    return dict(m=m,r=r,coordinated=str(rank_formula),separate=str(walsh))


def concrete(m=160,r=20):
    rows=[int.from_bytes(sha256(('classical-independent-tests-H49-row-'+str(i)).encode()).digest(),'big')% (1<<m)
          for i in range(r)]
    dist=[0]*(m+1)
    for w in row_words(rows):
        dist[w.bit_count()]+=1
    assert dist[0]==1 and sum(dist)==1<<r
    def subsets(part):
        words=[0]
        for row in part:
            words+=[v^row for v in words]
        return words
    left=subsets(rows[:r//2])
    right=subsets(rows[r//2:])
    independent=[0]*(m+1)
    for a in left:
        for b in right:
            independent[(a^b).bit_count()]+=1
    assert independent==dist
    seq=sum(Q(n,3**k) for k,n in enumerate(dist))/(1<<r)
    fail=sum(n*Q(2,3)**k for k,n in enumerate(dist) if k)/2
    assert seq<Q(1,1000000) and fail<Q(110,10**9)
    return dict(m=m,r=r,alpha='1/3',rows_hex=[format(v,'040x') for v in rows],
                dual_weight_counts={str(w):n for w,n in enumerate(dist) if n},separate=str(seq),
                coordinated_failure_upper=str(fail),separate_lt='1/1000000',coordinated_failure_lt='110/1000000000',
                independent_weight_enumerator='split rows into two halves and enumerate their pairwise XORs')


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--write',type=Path,required=True)
    examples=[exact_short(3,[5]),exact_short(4,[7,10]),exact_short(6,[37,26,48]),
              exact_short(7,[85,102,120]),exact_short(8,[49,141,167,202])]
    result=dict(verified=True,small_exact=examples,finite_example=concrete())
    p.parse_args().write.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'verified':True,'exact_comparisons':len(examples),'dual_words':1<<20}))
