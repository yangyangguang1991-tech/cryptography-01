"""Standalone exact verifier; no imports from discovery or reconstruction.
Orbit columns are certificate data defining degree-four polynomials.
"""
from fractions import Fraction as F
from itertools import product,permutations
from functools import lru_cache
from collections import defaultdict
from pathlib import Path
from math import isqrt
import json,time,hashlib,sys
ROOT=Path(__file__).resolve().parent
ZERO=(F(0),F(0));ONE=(F(1),F(0))

def falling(n,r):
    answer=1
    for j in range(r):answer*=n-j
    return answer

def normal(word):
    sign=(-1)**sum(1 for p,(a,i) in enumerate(word) if a=='c'
                   for b,j in word[p+1:] if b=='b' and i!=j)
    chains=[]
    for a in ('b','c'):
        chain=[]
        for b,j in word:
            if b==a:
                if chain and chain[-1]==j:chain.pop()
                else:chain.append(j)
        chains.extend((a,j) for j in chain)
    return sign,tuple(chains)

def rename(word):
    names={};out=[]
    for a,j in word:
        if j not in names:names[j]=len(names)
        out.append((a,names[j]))
    return tuple(out)

@lru_cache(None)
def canonical(word):
    forms=defaultdict(set)
    for rev,sw in product((0,1),repeat=2):
        w=word[::-1] if rev else word
        if sw:w=tuple(('c' if a=='b' else 'b',j) for a,j in w)
        sign,w=normal(w);forms[rename(w)].add(sign)
    key=min(forms)
    return (0,()) if len(forms[key])!=1 else (next(iter(forms[key])),key)

def orb(word,groups):
    labels=defaultdict(dict);result=[]
    for a,j in word:
        g=groups[j];d=labels[g]
        if j not in d:d[j]=len(d)
        result.append((a,g,d[j]))
    return tuple(result)

@lru_cache(None)
def matchings(ru,rv,size):
    """Disjoint V labels can match U labels or introduce ordered fresh labels."""
    out=[]
    for assign in permutations(range(ru+rv),rv):
        fresh=tuple(j for j in assign if j>=ru)
        if fresh!=tuple(range(ru,ru+len(fresh))):continue
        count=falling(size,ru+len(fresh))
        if count:out.append((assign,count))
    return out

@lru_cache(None)
def pair_sum(u,v,sizes):
    ru=[len({j for _,gg,j in u if gg==g}) for g in range(len(sizes))]
    rv=[len({j for _,gg,j in v if gg==g}) for g in range(len(sizes))]
    result=defaultdict(int)
    for choices in product(*(matchings(a,b,n) for a,b,n in zip(ru,rv,sizes))):
        count=1;mapping={};labels={}
        for g,(assign,c) in enumerate(choices):
            count*=c
            for j,target in enumerate(assign):mapping[g,j]=(g,target)
        def lab(x):
            if x not in labels:labels[x]=len(labels)
            return labels[x]
        uw=tuple((a,lab((g,j))) for a,g,j in u)
        vw=tuple((a,lab(mapping[g,j])) for a,g,j in v)
        sign,key=canonical(uw[::-1]+vw)
        if sign:result[key]+=count*sign
    return {w:a for w,a in result.items() if a}

def columns_block(columns,sizes):
    n=len(columns);out=[[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(i,n):
            cell=defaultdict(int)
            for u,a in columns[i].items():
                for v,b in columns[j].items():
                    for w,c in pair_sum(u,v,sizes).items():cell[w]+=a*b*c
            cell={w:c for w,c in cell.items() if c};out[i][j]=out[j][i]=cell
    return out

def positive_integer_matrix(A):
    """Fraction-free elimination; each pivot is a leading principal minor."""
    assert A==[list(row) for row in zip(*A)]
    A=[row[:] for row in A];previous=1;minors=[]
    for k in range(len(A)):
        pivot=A[k][k];assert pivot>0,('not positive definite',k,pivot)
        minors.append(pivot)
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                numerator=pivot*A[i][j]-A[i][k]*A[k][j]
                assert numerator%previous==0
                A[i][j]=numerator//previous
            A[i][k]=0
        previous=pivot
    return minors

def orbit_again(word,groups):
    seen=defaultdict(dict);out=[]
    for a,i in word:
        group=groups[i]
        out.append((a,group,seen[group].setdefault(i,len(seen[group]))))
    return tuple(out)

def exchange_pattern(w):
    raw=tuple(('c' if a=='b' else 'b',(g,j)) for a,g,j in w)
    sign,nw=normal(raw)
    groups={label:label[0] for a,label in nw}
    return sign,orbit_again(nw,groups)

def projected_seed(seed,sizes,column_sets,parity):
    # Row-averaging AFTER column antisymmetrization: R C / |R|.
    groups={i:0 for i in range(8)};offset=4
    for g,size in enumerate(sizes[1:],1):
        for i in range(offset,offset+size):groups[i]=g
        offset+=size
    variants=[]
    for col in column_sets:
        choices=[]
        for p in permutations(col):
            inv=sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
            choices.append((dict(zip(col,p)),(-1)**inv))
        variants.append(choices)
    counts=defaultdict(F)
    for choices in product(*variants):
        mapping={i:i for i in range(8)};sign=1
        for m,s in choices:mapping.update(m);sign*=s
        w=tuple((a,mapping[i]) for a,i in seed)
        pattern=orbit_again(w,groups)
        size=1
        for g,n in enumerate(sizes):size*=falling(n,len({j for a,gg,j in pattern if gg==g}))
        counts[pattern]+=F(sign,size)
    out=defaultdict(F,counts)
    for w,c in counts.items():
        sign,sw=exchange_pattern(w);out[sw]+=parity*sign*c
    return {w:c for w,c in out.items() if c}

@lru_cache(None)
def paths_to_row(shape,row):
    """Branching multiplicity of Ind(S_row -> S_K) 1, removing <=3 boxes."""
    if sum(shape)==row:return int(shape==(row,))
    result=0
    for i,n in enumerate(shape):
        if i+1<len(shape) and shape[i+1]==n:continue
        smaller=list(shape);smaller[i]-=1
        if smaller[-1]==0:smaller.pop()
        result+=paths_to_row(tuple(smaller),row)
    return result

def specht_dimension(shape):
    from math import factorial
    hooks=1
    for i,n in enumerate(shape):
        for j in range(n):hooks*=n-j+sum(row>j for row in shape[i+1:])
    return factorial(sum(shape))//hooks


def patterns(length,prefix=()):
    if len(prefix)==length:yield prefix;return
    for v in range(max(prefix,default=-1)+2):yield from patterns(length,prefix+(v,))

def verify(K=41):
    start=time.time();path=ROOT/f'moe{K}-level4-reduction.json';blob=path.read_bytes();data=json.loads(blob)
    assert data['K']==K and data['level']==4 and data['format']=='young-degree4-reduction-v1'
    assert K>=8
    tails=[(),(1,),(2,),(1,1),(3,),(2,1),(1,1,1),(4,),(3,1),(2,2),(2,1,1),(1,1,1,1)]
    expected_dims=[25,23,62,61,57,56,57,56,20,22,42,42,22,20,3,2,7,8,6,4,7,8,3,2]
    allkeys=set();seen_dims=[];ranks=0;coefficient_terms=0;dimensions=[]
    assert len(data['meta'])==len(data['orbit_columns'])==len(data['block_coefficient_sha256'])==24
    for sector,(meta,rawcols) in enumerate(zip(data['meta'],data['orbit_columns'])):
        tail=tails[sector//2];sizes=(K-sum(tail),)+tail;parity=1-2*(sector%2)
        rows=[list(range(4))];offset=4
        for size in tail:rows.append(list(range(offset,offset+size)));offset+=size
        colsets=[tuple(row[j] for row in rows if len(row)>j) for j in range(4)]
        colsets=[col for col in colsets if len(col)>1]
        assert tuple(meta['sizes'])==sizes and meta['parity']==parity
        assert [tuple(c) for c in meta['columns']]==colsets
        assert len(rawcols)==meta['dimension']==len(meta['seeds'])==expected_dims[sector]
        cols=[]
        for raw,seed in zip(rawcols,meta['seeds']):
            col={tuple(tuple(x) for x in w):v for w,v in raw}
            assert len(col)==len(raw) and all(isinstance(v,int) for v in col.values())
            assert all(len(w)<=4 and all(a in ('b','c') for a,g,j in w) for w in col)
            seed=tuple(tuple(x) for x in seed)
            assert len(seed)<=4 and normal(seed)==(1,seed)
            expected=projected_seed(seed,sizes,colsets,parity)
            assert set(expected)==set(col) and expected
            key=min(expected);ratio=F(col[key])/expected[key]
            assert ratio and all(F(col[w])==ratio*v for w,v in expected.items())
            cols.append(col)
        block=columns_block(cols,sizes);n=len(block);seen_dims.append(n)
        metric=[[cell.get((),0) for cell in row] for row in block]
        ranks+=len(positive_integer_matrix(metric))
        entries=[]
        for i in range(n):
            for j in range(i,n):
                cell=block[i][j];allkeys.update(cell);coefficient_terms+=len(cell)
                entries.append([i,j,sorted(cell.items())])
        digest=hashlib.sha256(json.dumps(entries,separators=(',',':')).encode()).hexdigest()
        assert digest==data['block_coefficient_sha256'][sector],('Coefficient mismatch',sector)
        dimensions.append(specht_dimension(sizes))
        print('verified degree-four block',sector,n,round(time.time()-start,3),flush=True)
        if sector%2:pair_sum.cache_clear();canonical.cache_clear()
    # Every reduced word has a b prefix and c suffix, so these patterns
    # exhaust all degree-eight words after the algebra's normal reduction.
    exhaustive=set()
    for length in range(9):
        for ids in patterns(length):
            for nb in range(length+1):
                word=tuple(('b' if i<nb else 'c',j) for i,j in enumerate(ids))
                sign,key=canonical(word)
                if sign:exhaustive.add(key)
    assert exhaustive==allkeys and len(exhaustive)==3099
    counts=[1]+[K*(K-1)**(r-1) for r in range(1,5)]
    full=sum(counts[p]*counts[q] for p in range(5) for q in range(5-p))
    represented=sum(n*d for n,d in zip(seen_dims,dimensions))
    assert full==represented==13587524
    result=dict(K=K,level=4,all_passed=True,full_moment_dimension=full,
        block_dimensions=seen_dims,specht_dimensions=dimensions[::2],
        projected_columns=ranks,exact_positive_rank_minors=ranks,
        exhaustive_moment_orbits=len(allkeys),regenerated_upper_triangle_coefficient_terms=coefficient_terms,
        certificate_sha256=hashlib.sha256(blob).hexdigest(),
        checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        seconds=round(time.time()-start,3),
        scope='Exact complete degree-four real invariant moment reduction. No upper objective certificate or physical game value is asserted.')
    (ROOT/f'moe{K}-level4-reduction-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)

if __name__=='__main__':verify()
