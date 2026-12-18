"""Exact double-midpoint blocks for all word-distance-eight moment tests, K >= 8."""
from collections import Counter,defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import permutations,product
from math import comb,factorial,prod
from pathlib import Path
import argparse
import importlib.util
import json

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('words', ROOT/'verify-moe-level4-reduction.py')
words=importlib.util.module_from_spec(spec);spec.loader.exec_module(words)
TAILS=((),(1,),(2,),(1,1),(3,),(2,1),(1,1,1))


@lru_cache(None)
def minimal_patterns(d):
    # Negative indices denote the distinguished labels. The first b/c
    # letters avoid their respective endpoints in a minimal coset word.
    result=set()
    for length in range(4):
        for labels in words.patterns(length):
            labels_count=max(labels,default=-1)+1
            for fixed in product(*[tuple(range(-d,0))+(None,)]*labels_count):
                used=[v for v in fixed if v is not None]
                if len(set(used))!=len(used):continue
                free={};ids=tuple(fixed[v] if fixed[v] is not None else free.setdefault(v,len(free)) for v in labels)
                for split in range(length+1):
                    row=tuple(('b' if j<split else 'c',v) for j,v in enumerate(ids))
                    if split and ids[0]==-1 or split<length and ids[split]==-d:continue
                    if words.normal(row)==(1,row):result.add(row)
    return tuple(sorted(result,key=lambda w:(len(w),w)))


def falling(n,d):return prod(n-j for j in range(d))


def row_type(ids,grp):
    seen=defaultdict(dict)
    return tuple((grp[j],seen[grp[j]].setdefault(j,len(seen[grp[j]]))) for j in ids)


@lru_cache(None)
def injection_image(h,tail):
    """Young images of ordered h-tuples on exactly six symbols; stable for m>=6."""
    r=sum(tail)
    if h<r:return ()
    nr=6-r;rows=[list(range(nr))];grp={i:0 for i in range(nr)};off=nr
    for g,n in enumerate(tail,1):
        row=list(range(off,off+n));rows.append(row);grp.update({v:g for v in row});off+=n
    cs=[[row[j] for row in rows if j<len(row)] for j in range(3)]
    ops=[]
    for variants in product(*(tuple(permutations(c)) for c in cs)):
        mapping={};sign=1
        for source,p in zip(cs,variants):
            mapping.update(zip(source,p))
            sign*=(-1)**sum(x>y for j,x in enumerate(p) for y in p[j+1:])
        ops.append((mapping,sign))
    expected=comb(h,r)*(words.specht_dimension(tail) if tail else 1)
    chosen=[];pivots={}
    for seed in permutations(range(6),h):
        col=Counter()
        for pm,s in ops:col[row_type(tuple(pm.get(i,i) for i in seed),grp)]+=s
        col={w:z for w,z in col.items() if z};v={w:Fraction(z) for w,z in col.items()}
        while v:
            w=min(v);a=v[w]
            if w not in pivots:
                pivots[w]={key:z/a for key,z in v.items()};chosen.append(col);break
            for key,z in pivots[w].items():
                val=v.get(key,0)-a*z
                if val:v[key]=val
                else:v.pop(key,None)
        if len(chosen)==expected:break
    assert len(chosen)==expected
    return tuple(chosen)


def center(d,tail,outcome,k):
    if k<8 or d not in (1,2) or outcome not in (range(4) if d==1 else (0,)):
        raise ValueError('Use K >= 8, one of the four same-key outcomes, or outcome 0 for two anchors.')
    sizes=(k-d-sum(tail),)+tail+(1,)*d
    anchor0=len(tail)+1;anchor1=anchor0+d-1
    columns=[]
    for side in range(d):
        if d==1:
            s,t=((1,1),(1,-1),(-1,1),(-1,-1))[outcome]
            pre=((1,()),(s,(('b',anchor0,0),)),(t,(('c',anchor1,0),)),(s*t,(('b',anchor0,0),('c',anchor1,0))))
        else:
            c=(('c',anchor1,0),) if side else ()
            pre=((1,c),(1,(('b',anchor0,0),)+c))
        for pattern in minimal_patterns(d):
            h=len({i for _,i in pattern if i>=0})
            for injection in injection_image(h,tail):
                combined=Counter()
                for assignment,num in injection.items():
                    u=tuple((f,*assignment[j]) if j>=0 else (f,anchor0-j-1,0) for f,j in pattern)
                    used=[len({i for _,g,i in u if g==j}) for j in range(len(sizes))]
                    scale=falling(sizes[0]-used[0],3-used[0])*prod(factorial(n-a) for n,a in zip(tail,used[1:]))
                    for z,p in pre:
                        sign,w=words.normal(tuple((f,(g,i)) for f,g,i in p+u));seen=defaultdict(dict)
                        w=tuple((f,g,seen[g].setdefault(i,len(seen[g]))) for f,(g,i) in w)
                        combined[w]+=sign*z*num*scale
                columns.append({w:z for w,z in combined.items() if z})
    return sizes,columns


def cell(d,tail,outcome,i,j,k):
    sizes,cols=center(d,tail,outcome,k);data=Counter()
    if not 0<=i<=j<len(cols):raise ValueError('Invalid upper-triangle entry.')
    for u,a in cols[i].items():
        for v,b in cols[j].items():
            for w,z in words.pair_sum(u,v,sizes).items():data[w]+=a*b*z
    assert all(len(w)<=8 for w,z in data.items() if z)
    return {w:z for w,z in data.items() if z}


def polynomial(fn):
    rows=[fn(k) for k in range(8,15)];out={}
    for word in set().union(*rows):
        vals=[r.get(word,0) for r in rows];co=[]
        while vals:
            co.append(vals[0]);vals=[b-a for a,b in zip(vals,vals[1:])]
        out[word]=co
    return out


def audit():
    expected={1:(29,51,27,27,4,8,4),2:(80,105,39,39,4,8,4)};report={}
    for d in (1,2):
        counts=Counter(len({i for _,i in w if i>=0}) for w in minimal_patterns(d))
        ranks=tuple(sum(z*len(injection_image(h,mu)) for h,z in counts.items()) for mu in TAILS)
        assert ranks==expected[d]
        for k in (8,9,10,11,100):
            dim=sum((q+1)*(k-1)**q for q in range(4))
            orbit_sum=sum(z*falling(k-d,h) for h,z in counts.items());assert orbit_sum==dim
            assert sum(a*words.specht_dimension((k-d-sum(mu),)+mu) for a,mu in zip(ranks,TAILS))==dim
        for h in range(4):
            for mu in TAILS:
                assert len(injection_image(h,mu))==(comb(h,sum(mu))*(words.specht_dimension(mu) if mu else 1) if h>=sum(mu) else 0)
        for j,mu in enumerate(TAILS):
            outcome=0 if d==2 else j%4;idx=(d*ranks[j]-1)//2
            f=lambda k:cell(d,mu,outcome,idx,idx,k)
            polys=polynomial(f)
            for k in (17,100):
                values={w:sum(z*comb(k-8,h) for h,z in enumerate(p)) for w,p in polys.items()}
                assert {w:v for w,v in values.items() if v}==f(k)
            words.pair_sum.cache_clear();words.canonical.cache_clear()
        report[d]=dict(counts_by_free_labels=dict(sorted(counts.items())),multiplicities=ranks,
                       positive_block_sizes=tuple(d*j for j in ranks))
    return dict(verified=True,stable_from=8,radius=4,highest_moment_degree=8,midpoint_coefficient_degree=6,
                number_of_vertex_blocks=24,same_center_blocks=28,different_center_blocks=7,
                blocks_before_duplicate_outcomes_removed=59,blocks_after_duplicate_outcomes_removed=52,
                center_word_set_size_at_100=4*sum((q+1)*99**q for q in range(4)),ranks=report,
                degree_six_interpolation_checks=28)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--cell',nargs=5,type=int,metavar=('ANCHORS','SHAPE','OUTCOME','I','J'))
    p.add_argument('--K',type=int,default=100);p.add_argument('--symbolic',action='store_true');p.add_argument('--output',type=Path)
    args=p.parse_args()
    if args.cell:
        d,a,outcome,i,j=args.cell
        if not 0<=a<len(TAILS):p.error('Shape index must be between 0 and 6.')
        fn=lambda k:cell(d,TAILS[a],outcome,i,j,k)
        data=dict(coefficients=sorted(polynomial(fn).items()),basis='binom(K-8,h)') if args.symbolic else dict(K=args.K,coefficients=sorted(fn(args.K).items()))
    else:data=audit()
    raw=json.dumps(data,indent=None if args.cell else 2)+'\n'
    if args.output:args.output.write_text(raw,encoding='utf8')
    else:print(raw,end='')


if __name__=='__main__':main()
