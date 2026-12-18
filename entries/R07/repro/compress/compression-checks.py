"""Check the local reductions, slice contractions and coordinate-type counts with exact arithmetic."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import json
import random

root=Path(__file__).resolve().parent

def label(i,j,latin):
    q=len(latin)
    if max(i,j)<q:
        return latin[i][j]
    if min(i,j)>=q:
        return i-q if i==j else None
    return q+(2*q)*i+j

def cellweight(i,j,q,v):
    return v if (i>=q)!=(j>=q) else F(1)

def outer(mat):
    keys=list(mat)
    if not keys:
        return {},{}
    x,y=keys[0]
    a={i:mat.get((i,y),0) for i,j in keys}
    b={j:F(mat.get((x,j),0))/mat[x,y] for i,j in keys}
    assert len(a)*len(b)==len(mat)
    assert all(a[i]*b[j]==mat.get((i,j),0) for i,j in product(a,b))
    return a,b

def repeated(latin,r,v):
    # Enumerate the actual raw letters and each Eve record before constructing the garbling.
    q=len(latin)
    records=defaultdict(dict)
    for i in range(2*q):
        js=[j for j in range(2*q) if label(i,j,latin) is not None]
        for word in product(js,repeat=r):
            z=tuple(label(i,j,latin) for j in word)
            mass=v**sum((i>=q)!=(j>=q) for j in word)
            records[z][i,word]=mass
    reduced=defaultdict(dict)
    pieces=defaultdict(dict)
    for z,raw in records.items():
        flags={len(set(y))==1 for i,y in raw}
        assert len(flags)==1
        shared=max(z)<q
        if not shared:
            assert len(raw)==1
        for (i,y),mass in raw.items():
            if True in flags:
                h=label(i,y[0],latin)
                assert z==(h,)*r
                kept=cellweight(i,y[0],q,v)
                reduced[h][i,y[0]]=kept
                if mass!=kept:
                    assert not shared and mass>kept
                    pieces['extra',z][i,y]=mass-kept
            elif shared:
                assert i<q and max(y)<q
                pieces['light',()][i,y]=mass
            else:
                pieces['private',z][i,y]=mass
    assert {(i,j):(h,m) for h,mat in reduced.items() for (i,j),m in mat.items()}=={
        (i,j):(h,cellweight(i,j,q,v)) for i,j in product(range(2*q),repeat=2)
        if (h:=label(i,j,latin)) is not None}
    light=pieces['light',()]
    assert set(light)=={(i,y) for i in range(q) for y in product(range(q),repeat=r) if len(set(y))>1}
    for M in pieces.values(): outer(M)
    assert sum(sum(m.values()) for m in records.values())==(
        sum(sum(m.values()) for m in reduced.values())+sum(sum(m.values()) for m in pieces.values()))
    return reduced,pieces,sum(map(len,records.values()))

def changed_types(perms,latin,v):
    q=len(latin)
    shared=set(range(q))
    assert sum(all(f[i]<q for f in perms) for i in range(2*q))<=1
    raw=defaultdict(dict)
    for i in range(2*q):
        choices=[[j for j in range(2*q) if label(f[i],j,latin) is not None] for f in perms]
        for y in product(*choices):
            z=tuple(label(f[i],j,latin) for f,j in zip(perms,y))
            raw[z][i,y]=v**sum((f[i]>=q)!=(j>=q) for f,j in zip(perms,y))
    allshared={z:mat for z,mat in raw.items() if set(z)<=shared}
    private={edge:(z,w) for z,mat in raw.items() if z not in allshared for edge,w in mat.items()}
    assert all(len(mat)==1 for z,mat in raw.items() if z not in allshared)
    used_cols=set(); consumed={};branches=[]
    for z,matching in allshared.items():
        rows={i for i,y in matching};cols={y for i,y in matching}
        assert len(rows)==len(cols)==len(matching) and cols.isdisjoint(used_cols)
        used_cols.update(cols)
        rect={}
        for edge in product(rows,cols):
            if edge in matching:assert matching[edge]==1
            else:assert edge in private and private[edge][1]>=1
            assert edge not in consumed
            consumed[edge]=F(1);rect[edge]=F(1)
        branches.append(rect)
    for edge,(z,w) in private.items():
        if w>consumed.get(edge,0):branches.append({edge:w-consumed.get(edge,0)})
    total=Counter()
    for mat in branches:
        outer(mat)
        assert len(set(mat.values()))==1
        total.update(mat)
    assert total=={edge:w for mat in raw.values() for edge,w in mat.items()}
    return len(branches),len(total)

def missing(letters,v):
    latin=((0,1),(1,0))
    absent=next(a for a in range(4) if a not in letters)
    out=defaultdict(dict)
    if absent>=2:
        kept=5-absent
        rectangles=[(set(letters)&{0,1,kept},{0,1,kept})]
    else:
        l=1-absent
        rectangles=[(set(letters)&{l,2+h},{l^h,2+h}) for h in range(2)]
    routes=defaultdict(set)
    for i,j in product(letters,range(4)):
        z=label(i,j,latin)
        if z is None:continue
        mass=cellweight(i,j,2,v)
        route=[]
        for k,(rows,cols) in enumerate(rectangles):
            if i in rows and j in cols:
                out['r',k][i,j]=1
                route.append((('r',k),1/mass))
                break
        if not route or mass>1:
            residual=mass-sum(F(p)*mass for _,p in route)
            if residual:
                assert z>=2
                out['e',z][i,j]=residual
                route.append((('e',z),residual/mass))
        assert sum(p for _,p in route)==1
        routes[z].add(tuple(route))
    assert all(len(a)==1 for a in routes.values())
    for mat in out.values():outer(mat)
    return len(out)

def slice_trials(pieces,latin):
    rng=random.Random(225199)
    examples=0
    for mat in pieces.values():
        if not mat or examples>=300:continue
        p,q=outer(mat)
        for _ in range(2):
            a=[{(i,u):rng.randrange(5) for i in p for u in range(4)} for k in range(2)]
            b=[{(j,w):rng.randrange(4) for j in q for w in range(4)} for k in range(2)]
            compressed_a=[{u:sum(w*f[i,u] for i,w in p.items()) for u in range(4)} for f in a]
            compressed_b=[{t:sum(w*f[j,t] for j,w in q.items()) for t in range(4)} for f in b]
            for k,l in product(range(2),repeat=2):
                old=Counter();new=Counter()
                for u,t in product(range(4),repeat=2):
                    z=label(u,t,latin)
                    if z is None:continue
                    old[z]+=sum(w*a[k][i,u]*b[l][j,t] for (i,j),w in mat.items())
                    new[z]+=compressed_a[k][u]*compressed_b[l][t]
                assert old==new
            examples+=1
    return examples

def main():
    examples=raw_cells=rank_one=trials=0
    swap=((0,1),(1,0))
    latin_cases=[(swap,r) for r in (2,3,4,5)]
    for q in (3,4,5):
        latin=tuple(tuple((2*q-1-i+j)%q for j in range(q)) for i in range(q))
        latin_cases.extend((latin,r) for r in (2,3))
    # The noncommutative multiplication table of S3 tests a Latin square outside cyclic groups.
    group=list(permutations(range(3)))
    latin=tuple(tuple(group.index(tuple(g[h[t]] for t in range(3))) for h in group) for g in group)
    latin_cases.append((latin,2))
    for table,r in latin_cases:
        for v in (F(1),F(7,5),F(3)):
            main_branch,pieces,size=repeated(table,r,v)
            raw_cells+=size;rank_one+=len(pieces);examples+=1
            if len(table)==2 and r==2:
                trials+=slice_trials(pieces,swap)
    missing_count=sum(missing(s,v) for n in (1,2,3) for s in combinations(range(4),n)
                      for v in (F(1),F(7,5),F(3)))
    # Count surjections independently by standardizing the internal light and heavy labels.
    changed_cases=changed_cells=changed_branches=0
    for q,perms_list in [(2,[(tuple(range(4)),p) for p in permutations(range(4))]),
                         (3,[(tuple(range(6)),(3,4,2,0,1,5))]),
                         (4,[(tuple(range(8)),(4,5,2,3,0,1,6,7),(0,1,6,7,4,5,2,3))])]:
        table=tuple(tuple((i+j)%q for j in range(q)) for i in range(q))
        for perms in perms_list:
            if sum(all(f[i]<q for f in perms) for i in range(2*q))>1:continue
            for v in (F(1),F(7,5),F(3)):
                n,k=changed_types(perms,table,v)
                changed_cases+=1;changed_branches+=n;changed_cells+=k
    types={}; obstructions={}
    for m in range(2,9):
        orbits=set()
        for col in product(range(4),repeat=m):
            if len(set(col))<4:continue
            first_light=next(i for i in col if i<2)
            first_heavy=next(i for i in col if i>=2)-2
            orbits.add(tuple(i^(first_light if i<2 else first_heavy) for i in col))
        value=len(orbits)
        assert 4*value==sum((-1)**j*comb(4,j)*(4-j)**m for j in range(5))
        types[m]=value//6
        assert value%6==0
        if m>=3:
            partitions=set()
            for col in product(range(4),repeat=m):
                if len(set(col))==4:
                    d={t:i for i,t in enumerate(dict.fromkeys(col))}
                    partitions.add(tuple(d[t] for t in col))
            assert len(partitions)==types[m]
            count=sum(len(set(col[:3]))<3 for col in partitions)
            assert count==3*types.get(m-1,0)-2*types.get(m-2,0)
            obstructions[m]=count
    four={}
    for total in (4,5):
        for chosen in combinations(range(total+7),7):
            ticks=(-1,)+chosen+(total+7,)
            entries=[ticks[i+1]-ticks[i]-1 for i in range(8)]
            a,b=entries[:4],entries[4:]
            if not (any(a) and any(b)) or any(s+t==0 for s,t in zip(a,b)):continue
            kind='disjoint' if all(s*t==0 for s,t in zip(a,b)) else 'indicator'
            if kind=='indicator':assert max(entries)==1
            four[kind]=four.get(kind,0)+1
    report=dict(repetition_configurations=examples,labeled_cells=raw_cells,
                rank_one_slice_matrices=rank_one,missing_letter_output_matrices=missing_count,
                slice_contraction_tests=trials,unlabeled_surjective_partitions=types,
                partitions_missing_a_fixed_triple=obstructions,four_word_integer_boundary=four,
                distinct_type_configurations=changed_cases,distinct_type_cells=changed_cells,
                distinct_type_rank_one_matrices=changed_branches,
                least_tested_normalized_cross_weight='1',exact=True)
    (root/'compression-checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)

if __name__=='__main__':main()
