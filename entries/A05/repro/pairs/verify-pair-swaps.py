"""Two adjacent pairs on the middle layer. Compare exact subset sums with direct enumeration."""
from fractions import Fraction
from itertools import product, combinations
from math import comb
from pathlib import Path
import json

root=Path(__file__).resolve().parent


def numbers(n, coefficient):
    C=[0,0,0]
    for bits in product((0,1),repeat=4):
        d=(bits[0]!=bits[1])+(bits[2]!=bits[3])
        if d==1:continue
        k=n//2-sum(bits)
        doubled=n*(n+1)//2-sum(b*v for b,v in zip(bits,(3,3,7,7)))
        assert doubled%2==0
        weight=doubled//2-4*k
        C[d]+=coefficient(k,weight)
    C0,C2=C[0],C[2]
    gain=min(2*C2,4*C0-2*C2)
    return C0,C2,gain


def direct(n):
    a=[n-1-2*i for i in range(n)]
    records=[];C=[0,0,0]
    for pos in combinations(range(n),n//2):
        x=[-1]*n
        for i in pos:x[i]=1
        L=sum(v*y for v,y in zip(a,x))
        B=L-(x[0]-x[1])-(x[2]-x[3])
        D=(x[0]!=x[1])+(x[2]!=x[3])
        if B==0:C[D]+=1
        H=B+x[0]*x[1]+x[2]*x[3]
        records.append((L,H))
    vec=sorted(h for _,h in records);median=vec[len(vec)//2]
    gain=sum(abs(h-median)-abs(v) for v,h in records)
    assert gain==min(2*C[2],4*C[0]-2*C[2])
    return C[0],C[2],gain


def run():
    limit=160
    # Consecutive, exact coefficient packing. A bin has at most 2^limit elements.
    width=limit+1;mask=(1<<width)-1
    counts=[1]+[0]*limit
    rows=[]
    for m in range(limit-3):
        if m:
            for k in range(m,0,-1):counts[k]+=counts[k-1]<<(width*m)
        n=m+4
        if n%4:continue
        def coeff(k,total):
            return (counts[k]>>(width*total))&mask if 0<=k<=m and total>=0 else 0
        c0,c2,gain=numbers(n,coeff)
        if n<=16:assert direct(n)==(c0,c2,gain)
        rows.append(dict(n=n,C0=str(c0),C2=str(c2),gain=str(gain),
            scaled_second_coefficient=round(float(Fraction(gain*n*n,2*(1<<n))),8)))
    return dict(direct_dimensions=[4,8,12,16],positive_dimensions=[r['n'] for r in rows if int(r['gain'])>0],cases=rows)

if __name__=='__main__':
    result=run()
    (root/'pair-swaps.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(positive=result['positive_dimensions'],last=result['cases'][-1])),flush=True)
