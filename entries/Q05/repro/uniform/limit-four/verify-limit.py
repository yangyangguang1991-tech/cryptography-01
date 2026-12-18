"""Reconstruct every infinite exchangeable kernel by subset summation, and check finite anchor counts."""
import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from math import prod
from pathlib import Path
import random


def canonical(raw):
    seen=[]
    result=[]
    for a,i in raw:
        if i not in seen: seen.append(i)
        result.append((a,seen.index(i)))
    return tuple(result)


@lru_cache(None)
def rewrite(raw):
    w=list(raw)
    sign=1
    i=0
    while i+1<len(w):
        if w[i]==w[i+1]:
            del w[i:i+2]
            i=max(i-1,0)
        elif w[i][0]>w[i+1][0]:
            if w[i][1]!=w[i+1][1]: sign=-sign
            w[i],w[i+1]=w[i+1],w[i]
            i=max(i-1,0)
        else:
            i+=1
    return sign,canonical(w)


@lru_cache(None)
def moment(raw):
    swapped=tuple((1-a,i) for a,i in raw)
    alternatives=[rewrite(word) for word in (raw,swapped,raw[::-1],swapped[::-1])]
    name=min(w for sign,w in alternatives)
    signs={s for s,w in alternatives if w==name}
    return (signs.pop() if len(signs)==1 else 0),name


def terms_count(a):
    return len({i for _,i in a})


def partial_matches(r,s):
    for j in range(min(r,s)+1):
        for left in combinations(range(r),j):
            for right in permutations(range(s),j):
                yield tuple(zip(left,right))


def anchored_entry(t,left,right):
    """Exact finite block coefficient: (degree,moment) -> coefficient times (K-t)_degree.
    Unmarked labels on each input word are t,t+1,... in order of first occurrence.
    """
    r=len({i for _,i in left if i>=t})
    s=len({i for _,i in right if i>=t})
    result=Counter()
    for pi in partial_matches(r,s):
        assigned={t+b:t+a for a,b in pi}
        next_free=t+r
        for i in range(t,t+s):
            if i not in assigned:
                assigned[i]=next_free
                next_free+=1
        v=tuple((side,i if i<t else assigned[i]) for side,i in right)
        sign,name=moment(canonical(left[::-1]+v))
        if sign: result[r+s-len(pi),name]+=sign
    return {x:n for x,n in result.items() if n}


def row_words(t,anchors):
    # Generate from ordinary words, fixing the distinguished labels and canonizing the rest.
    rows=set()
    for n in range(t+1):
        for split in range(n+1):
            for ids in product(range(anchors+t),repeat=n):
                w=tuple((int(i>=split),v) for i,v in enumerate(ids))
                if any(x==y for x,y in zip(w,w[1:])):
                    continue
                seen=[]
                normal=[]
                for side,i in w:
                    if i>=anchors:
                        if i not in seen: seen.append(i)
                        i=anchors+seen.index(i)
                    normal.append((side,i))
                rows.add(tuple(normal))
    return sorted(rows)


def instantiated(w,t,k):
    fresh=len({i for _,i in w if i>=t})
    for chosen in permutations(range(t,k),fresh):
        yield tuple((s,i if i<t else chosen[i-t]) for s,i in w)


def run(path):
    blob=path.read_bytes()
    c=json.loads(blob)
    t=c["level"]
    types=[tuple(map(tuple,w)) for w in c["word_types"]]
    assert len(types)==len(set(types)) and sorted(types)==row_words(t,0)
    names=[tuple(map(tuple,w)) for w in c["variables"]]
    ids={v:i for i,v in enumerate(names)}
    assert names[0]==() and len(ids)==len(names)
    entries=[]
    sizes=[]
    for j,b in enumerate(c["blocks"]):
        rows=[(a,tuple(loc)) for a,loc in b["rows"]]
        expected={(i,L) for i,w in enumerate(types) for L in permutations(range(terms_count(w)),j)}
        assert b["overlap"]==j and len(rows)==len(expected) and set(rows)==expected
        n=len(rows)
        sizes.append(n)
        table=b["upper_row_major"]
        assert len(table)==n*(n+1)//2
        entries.append(({w:i for i,w in enumerate(rows)},table,n))
    assert sum(len(e) for _,table,_ in entries for e in table)==c["nonzero_integer_terms"]
    lookups=0
    for i,a in enumerate(types):
        for k,b in enumerate(types):
            for pi in partial_matches(terms_count(a),terms_count(b)):
                assigned={j:i0 for i0,j in pi}
                v=tuple((side,assigned.get(n,100+n)) for side,n in b)
                sign,name=moment(canonical(a[::-1]+v))
                recovered=Counter()
                for j in range(len(pi)+1):
                    index,table,n=entries[j]
                    for sub in combinations(pi,j):
                        iz=index[i,tuple(x for x,y in sub)]
                        kz=index[k,tuple(y for x,y in sub)]
                        x,y=sorted((iz,kz))
                        for var,co in table[x*n-x*(x-1)//2+y-x]:
                            recovered[var]+=co
                assert {x:n for x,n in recovered.items() if n}==({ids[name]:sign} if sign else {})
                lookups+=1
    anchored=row_words(t,t)
    rng=random.Random(120438)
    finite=0
    for k in range(t,2*t+1):
        for _ in range(120):
            a,b=rng.choices(anchored,k=2)
            literal=Counter()
            for u,v in product(instantiated(a,t,k),instantiated(b,t,k)):
                sign,name=moment(canonical(u[::-1]+v))
                if sign: literal[name]+=sign
            symbolic=Counter()
            for (deg,name),coeff in anchored_entry(t,a,b).items():
                symbolic[name]+=coeff*prod(k-t-i for i in range(deg))
            assert {v:n for v,n in literal.items() if n}=={v:n for v,n in symbolic.items() if n}
            finite+=1
    return dict(verified=True,level=t,sha256=sha256(blob).hexdigest(),word_shapes=len(types),
                normalized_moment_variables=len(names),block_sizes=sizes,
                integer_terms=c["nonzero_integer_terms"],all_recovered_overlap_kernels=lookups,
                finite_anchor_dimension=len(anchored),finite_specialization_tests=finite)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,default=Path(__file__).with_name("level4-integer-sdp.json"))
    p.add_argument("--write",type=Path)
    args=p.parse_args()
    result=run(args.input)
    if args.write:
        args.write.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result))
