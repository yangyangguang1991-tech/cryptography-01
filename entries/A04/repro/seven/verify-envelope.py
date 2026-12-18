"""Independent topological enumeration; certify the explicit n<=7 winners for every retention probability."""
from collections import Counter
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import json

W={
    1:['2'],
    3:['e8'],
    5:['fee8e880','eee8e888'],
    7:['fffefee8fee8e880fee8e880e8808000','fefefee8fee8e880fee8e880e8808080',
       'feeefee8fee8e880fee8e880e8808880','feeaeee8fee8e880fee8e880e888a880']
}
def profile(bits,n):
    d=1<<n
    full=d-1
    table={full:tuple(2*((bits>>x)&1)-1 for x in range(d))}
    counts=[0]*(n+1)
    for mask in range(full,-1,-1):
        if mask!=full:
            absent=full^mask
            b=absent&-absent
            stride=1<<(mask&(b-1)).bit_count()
            before=table[mask|b]
            merged=tuple(before[i]+before[i+stride] for i in range(len(before)) if not i&stride)
            table[mask]=merged
        counts[mask.bit_count()]+=sum(abs(v) for v in table[mask])
    return tuple(counts)

def enumerate_regular(n):
    d=1<<n
    parent=[]
    for x in range(d):
        nexts=[]
        if not x&(1<<(n-1)):nexts.append(x|(1<<(n-1)))
        for j in range(1,n):
            if x&(1<<j) and not x&(1<<(j-1)):
                nexts.append(x^(1<<j)^(1<<(j-1)))
        parent.append(sum(1<<y for y in nexts))
    order=sorted(range(d),key=lambda x:sum(n-j for j in range(n) if x>>j&1),reverse=True)
    def walk(k,chosen,total):
        if total==d//2:
            yield chosen;return
        if k==d or total+d-k<d//2:return
        x=order[k]
        yield from walk(k+1,chosen,total)
        if chosen&parent[x]==parent[x]:
            yield from walk(k+1,chosen|(1<<x),total+1)
    yield from walk(0,0,0)

def bern_power(coeff):
    n=len(coeff)-1
    return tuple(sum(Q(comb(j,k)*coeff[k],comb(n,k)) for k in range(j+1)) for j in range(n+1))

def split(poly):
    left=[poly[0]];right=[poly[-1]]
    while len(poly)>1:
        poly=tuple((a+b)/2 for a,b in zip(poly,poly[1:]))
        left.append(poly[0]);right.append(poly[-1])
    return tuple(left),tuple(reversed(right))

def cover(polys,depth=0):
    if any(min(poly)>=0 for poly in polys):return depth
    if depth>=20:raise ArithmeticError('Could not certify a cover')
    halves=list(map(split,polys))
    return max(cover(side,depth+1) for side in zip(*halves))

def maj_profile(m):
    ans=[]
    for kept in range(m+1):
        free=m-kept
        s=0
        for ones in range(kept+1):
            good=sum(comb(free,z) for z in range(max(0,(m+1)//2-ones),free+1))
            s+=comb(kept,ones)*abs(2*good-2**free)
        ans.append(comb(m,kept)*s)
    return ans

def scaled_comparison(a,n,b,m):
    # (1+x)^(m-n) puts scores over the common denominator 2^m(1+x)^m.
    return [b[k]-(1<<(m-n))*sum(a[j]*comb(m-n,k-j) for j in range(max(0,k-(m-n)),min(n,k)+1))
            for k in range(m+1)]

def at(w,x):
    y=Q(0)
    for v in reversed(w):y=y*x+v
    return y

def run():
    results=[]
    for n,items in W.items():
        tables=list(enumerate_regular(n))
        assert len(set(tables))==len(tables)
        assert all(int(i,16) in tables for i in items)
        freq=Counter(profile(f,n) for f in tables)
        winners=[profile(int(i,16),n) for i in items]
        depth=0
        for v in freq:
            depth=max(depth,cover([bern_power([a-b for a,b in zip(u,v)]) for u in winners]))
        # Each listed winner is unique at some rational interior point.
        examples={}
        for i in range(1,201):
            x=Q(i,201)
            values=[at(v,x) for v in winners]
            if values.count(max(values))==1:
                j=values.index(max(values))
                examples.setdefault(j,str(x/(1+x)))
        assert len(examples)==len(winners)
        comparisons=[]
        for m in range(n,32,2):
            maj=maj_profile(m)
            diffs=[scaled_comparison(v,n,maj,m) for v in winners]
            witnesses=[(i,t) for i,v in enumerate(diffs)
                       for t in [Q(a,40) for a in range(1,40)]+[Q(999,1000)] if at(v,t)<0]
            if witnesses:
                ix,x=witnesses[0]
                comparisons.append(dict(m=m,winner=ix,strict_failure_at_p=str(x/(1+x))))
                continue
            levels=[cover([bern_power(v)]) for v in diffs]
            comparisons.append(dict(m=m,verified=True,max_depth=max(levels)))
            break
        assert comparisons[-1].get('verified')
        results.append(dict(n=n,shifted_balanced=len(tables),profiles=len(freq),envelope_certificate_depth=depth,
                       winning_tables=items,coefficients=winners,interior_witnesses=examples,
                       majority_comparisons=comparisons))
        print(n,len(tables),len(freq),depth,comparisons,flush=True)
    return results

if __name__=='__main__':
    data=run()
    (Path(__file__).parent/'erasure-envelope.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
