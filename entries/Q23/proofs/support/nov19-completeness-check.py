"""Exact Young-image, swap, rank, and dimension audit (standard library only).

Does not import npa3_young or use floating point. Reads explicit columns and
seeds. Reconstructs them from normalized row averaging and signed column
permutations. The zero-word coefficient matrices are checked independently
using disjoint row-orbit supports. General moment coefficients are a separate
direct polynomial check; see the accompanying proof.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, gcd, prod
from functools import reduce
from pathlib import Path
import argparse, hashlib, json

ROOT=Path(__file__).resolve().parent
SPECS=(
 ('trivial',(),()),
 ('standard',(1,),((0,3),)),
 ('symmetric2',(2,),((0,3),(1,4))),
 ('alternating2',(1,1),((0,3,4),)),
 ('symmetric3',(3,),((0,3),(1,4),(2,5))),
 ('mixed3',(2,1),((0,3,5),(1,4))),
 ('alternating3',(1,1,1),((0,3,4,5),)),
)

def falling(n,r):
    assert 0<=r<=n
    return prod(range(n-r+1,n+1))

def normal(word):
    """Unique b-word/c-word normal form in the signed group algebra."""
    bs=[];cs=[];sign=1
    for kind,i in word:
        if kind=='b':
            if sum(j!=i for j in cs)%2:sign=-sign
            if bs and bs[-1]==i:bs.pop()
            else:bs.append(i)
        else:
            assert kind=='c'
            if cs and cs[-1]==i:cs.pop()
            else:cs.append(i)
    return sign,tuple([('b',i) for i in bs]+[('c',i) for i in cs])

def canon_row(word):
    """Input letters (kind,group,index); rename indices within each row."""
    names=defaultdict(dict);out=[]
    for kind,g,i in word:
        if i not in names[g]:names[g][i]=len(names[g])
        out.append((kind,g,names[g][i]))
    return tuple(out)

def swap_word(word):
    sign,nw=normal([('c' if k=='b' else 'b',(g,i)) for k,g,i in word])
    return sign,canon_row([(k,g,i) for k,(g,i) in nw])

def orbit_size(word,sizes):
    return prod(falling(n,len({i for _,gg,i in word if gg==g}))
                for g,n in enumerate(sizes))

def primitive(poly):
    poly={w:a for w,a in poly.items() if a}
    assert poly
    d=reduce(gcd,(abs(a) for a in poly.values()))
    if poly[min(poly)]<0:d=-d
    return {w:a//d for w,a in poly.items()},d

def signed_column_permutations(columns):
    choices=[]
    for col in columns:
        arr=[]
        for perm in permutations(col):
            inv=sum(perm[i]>perm[j] for i in range(len(perm)) for j in range(i+1,len(perm)))
            arr.append((dict(zip(col,perm)),(-1)**inv))
        choices.append(arr)
    for choices_here in product(*choices):
        mapping={i:i for i in range(6)};sign=1
        for change,s in choices_here:mapping.update(change);sign*=s
        yield mapping,sign

def reconstruct(K,tail,columns,seed,parity):
    sizes=(K-sum(tail),)+tail
    group={i:0 for i in range(6)};start=3
    for g,n in enumerate(tail,1):
        for i in range(start,start+n):group[i]=g
        start+=n
    common=falling(sizes[0],3)*prod(factorial(n) for n in tail)
    counts=defaultdict(int)
    for mapping,sign in signed_column_permutations(columns):
        nw=tuple((k,mapping[i]) for k,i in seed)
        sg,red=normal(nw)
        counts[canon_row([(k,group[i],i) for k,i in red])]+=sign*sg
    row_avg={}
    for w,a in counts.items():
        if a:
            x=F(common*a,orbit_size(w,sizes))
            assert x.denominator==1
            row_avg[w]=x.numerator
    projected=defaultdict(int,row_avg)
    for w,a in row_avg.items():
        sign,sw=swap_word(w)
        projected[sw]+=parity*sign*a
    poly,divisor=primitive(projected)
    return poly,common,divisor

def parse_column(terms,sizes):
    out=defaultdict(int)
    for raw,a in terms:
        assert type(a) is int
        word=tuple(tuple(z) for z in raw)
        assert all(k in ('b','c') and 0<=g<len(sizes) and i>=0 for k,g,i in word)
        sg,red=normal([(k,(g,i)) for k,g,i in word])
        cw=canon_row([(k,g,i) for k,(g,i) in red])
        assert len(cw)==len(word)<=3 and sg==1
        assert cw==word
        assert orbit_size(cw,sizes)>0
        out[cw]+=int(a)
    return {w:a for w,a in out.items() if a}

def restricted_growth(n):
    def rec(prefix,largest):
        if len(prefix)==n:
            yield prefix;return
        for i in range(largest+2):yield from rec(prefix+(i,),max(largest,i))
    yield from rec((),-1)

def canonical_real_moment(word):
    candidates={}
    for do_swap,do_reverse in product((False,True),repeat=2):
        w=tuple(reversed(word)) if do_reverse else word
        if do_swap:w=tuple(('c' if k=='b' else 'b',i) for k,i in w)
        sign,nw=normal(w);labels={};cw=[]
        for k,i in nw:
            if i not in labels:labels[i]=len(labels)
            cw.append((k,labels[i]))
        cw=tuple(cw)
        if cw in candidates and candidates[cw]!=sign:return None
        candidates[cw]=sign
    return min(candidates)

def all_real_moment_keys():
    keys=set()
    for length in range(7):
        for labels in restricted_growth(length):
            for nb in range(length+1):
                w=tuple(('b' if j<nb else 'c',i) for j,i in enumerate(labels))
                if normal(w)!=(1,w):continue
                key=canonical_real_moment(w)
                if key is not None:keys.add(key)
    return tuple(sorted(keys,key=lambda w:(len(w),w)))

def gram(columns,sizes):
    n=len(columns)
    return [[sum(a*columns[j].get(w,0)*orbit_size(w,sizes)
                 for w,a in columns[i].items()) for j in range(n)] for i in range(n)]

def positive_ldl(G):
    n=len(G);L=[[F(0) for _ in range(n)] for _ in range(n)];D=[]
    for j in range(n):
        d=F(G[j][j])-sum(L[j][k]*L[j][k]*D[k] for k in range(j))
        assert d>0,('nonpositive Gram pivot',j,d)
        D.append(d);L[j][j]=F(1)
        for i in range(j+1,n):
            L[i][j]=(F(G[i][j])-sum(L[i][k]*L[j][k]*D[k] for k in range(j)))/d
    assert all(sum(L[i][k]*D[k]*L[j][k] for k in range(n))==G[i][j]
               for i in range(n) for j in range(n))
    return D

def hook_data(shape):
    K=sum(shape);h=1
    for r,n in enumerate(shape):
        for c in range(n):
            h*=n-c+sum(shape[s]>c for s in range(r+1,len(shape)))
    fac=factorial(K)
    assert fac%h==0
    dim=fac//h
    # A=(row average)*(column antisymmetrizer); A^2=scale*A.
    scale=F(h,prod(factorial(n) for n in shape))
    return dim,scale

def check(K):
    path=ROOT/f'npa-young-l3-K{K}.json'
    data=json.loads(path.read_text(encoding='utf-8'))
    assert K>=6 and data['K']==K and data['level']==3
    assert len(data['meta'])==len(data['columns'])==len(data['blocks'])==14
    assert data['keys'][0]==[] and len(data['keys'])==176
    exact_keys=all_real_moment_keys()
    assert exact_keys==tuple(tuple(tuple(z) for z in w) for w in data['keys'])
    results=[];dimension_sum=0;swap_trace=0;reconstructed=0
    for si,(name,tail,column_groups) in enumerate(SPECS):
        shape=(K-sum(tail),)+tail
        dim,young_scale=hook_data(shape)
        for pi,parity in enumerate((1,-1)):
            b=2*si+pi;meta=data['meta'][b]
            assert meta['name']==name and meta['parity']==parity
            assert tuple(meta['sizes'])==shape
            cols=[parse_column(c,shape) for c in data['columns'][b]]
            assert len(cols)==meta['dimension']==len(meta['seeds'])
            scalars=[]
            for col,rawseed in zip(cols,meta['seeds']):
                seed=tuple(tuple(z) for z in rawseed)
                assert all(k in ('b','c') and i in range(6) for k,i in seed)
                assert len(seed)<=3 and normal(seed)==(1,seed)
                rebuilt,common,divisor=reconstruct(K,tail,column_groups,seed,parity)
                assert rebuilt==col,('seed reconstruction mismatch',b,seed)
                sw=defaultdict(int)
                for w,a in col.items():
                    sign,v=swap_word(w);sw[v]+=sign*a
                assert {w:a for w,a in sw.items() if a}=={w:parity*a for w,a in col.items()}
                scalars.append(str(F(common,divisor)));reconstructed+=1
            G=gram(cols,shape)
            assert all(type(x) is int for row in data['blocks'][b][0] for x in row)
            assert G==data['blocks'][b][0],('constant Gram mismatch',b)
            pivots=positive_ldl(G)
            contribution=dim*len(cols)
            dimension_sum+=contribution;swap_trace+=parity*contribution
            results.append(dict(block=b,name=name,shape=shape,parity=parity,
                 column_count=len(cols),seed_reconstruction_passed=True,
                 swap_eigenvector_check_passed=True,full_rank=True,
                 delta_e_gram_matches_raw_constant_block=True,
                 exact_positive_ldl_pivots=[str(d) for d in pivots],
                 seed_scale_multipliers=scalars,young_quasi_idempotent_scale=str(young_scale),
                 specht_dimension=dim,dimension_contribution=contribution))
    counts=[1,K,K*(K-1),K*(K-1)**2]
    word_count=sum(counts[p]*counts[q] for p in range(4) for q in range(4-p))
    assert word_count==4*K**3-3*K**2+2*K+1==dimension_sum
    assert swap_trace==K+1
    result=dict(passed=True,K=K,level=3,source_file=path.name,
         source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
         scalar_arithmetic='Integers and Fraction only; no original model import',
         reconstructed_columns=reconstructed,blocks=results,
         all_real_degree_six_signed_moment_orbits_verified=len(exact_keys),
         full_word_dimension=word_count,specht_weighted_dimension_sum=dimension_sum,
         signed_family_swap_trace=swap_trace,expected_family_swap_trace=K+1,
         completeness_conclusion='All multiplicity images are exhausted, by Young primitive idempotents, exact ranks and dimension saturation.',
         dependency='Standard Young symmetrizer theorem and hook-length formula, explicitly stated in proof note.',
         coefficient_scope='Independently verifies every constant Gram entry; nonconstant raw entries require separate direct polynomial expansion.')
    target=ROOT/f'nov19-completeness-K{K}.json'
    target.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(passed=True,K=K,reconstructed_columns=reconstructed,
          block_sizes=[r['column_count'] for r in results],word_count=word_count,
          dimension_sum=dimension_sum,swap_trace=swap_trace,result_file=target.name),indent=2))
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('K',type=int,nargs='?',default=4096)
    check(p.parse_args().K)
