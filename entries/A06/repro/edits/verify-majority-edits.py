"""Exact original-model checks for a majority with one arbitrary antipodal pair changed."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json


def choose(n,k):return comb(n,k) if 0<=k<=n else 0


def level_prefixes(n,w):
    h=n//2;change=Q(4,1<<n);total=Q(0);gauss=Q(0);margins=[]
    for j in range(h+1):
        k=2*j+1
        coefficient=(-1)**j*Q(comb(2*h,h)*comb(h,j),4**h*comb(2*h,2*j))
        sums=sum((-1)**u*choose(n-w,u)*choose(w,k-u) for u in range(k+1))
        total+=comb(n,k)*(coefficient**2+change**2)-2*change*coefficient*sums
        gauss+=Q(212,333)*Q(comb(2*j,j),4**j*k)
        margins.append(total-gauss)
    assert total==1
    return margins


def face_counts(n,w):
    size=1<<n;positive=(1<<w)-1
    f=[(1 if x.bit_count()>n//2 else -1)*(-1 if x in (positive,positive^(size-1)) else 1) for x in range(size)]
    table=[0]*(n+1)
    for public in range(size):
        sums={}
        for x,value in enumerate(f):
            label=x&public;sums[label]=sums.get(label,0)+value
        table[public.bit_count()]+=sum(abs(value) for value in sums.values())
    return table


def majority_faces(n):
    out=[]
    for k in range(n+1):
        total=0
        for ones in range(k+1):
            signed=sum(comb(n-k,z)*(1 if z+ones>n//2 else -1) for z in range(n-k+1))
            total+=comb(k,ones)*abs(signed)
        out.append(comb(n,k)*total)
    return out


def swap_check(n):
    size=1<<n;last=size-1
    pos=[x for x in range(size) if x.bit_count()>n//2];neg=[last^x for x in pos]
    # Work directly with the two changed face entries, for every pair and mask.
    target=face_counts(n,n//2+1);unchanged=majority_faces(n)
    delta=[[ [0]*len(neg) for _ in pos] for k in range(n+1)]
    for mask in range(1,size):
        sums={}
        for x in range(size):
            key=x&mask;sums[key]=sums.get(key,0)+(1 if x.bit_count()>n//2 else -1)
        k=mask.bit_count();ls=[x&mask for x in pos];rs=[x&mask for x in neg]
        loss=[abs(sums[key]-2)-abs(sums[key]) for key in ls]
        gain=[abs(sums[key]+2)-abs(sums[key]) for key in rs]
        for i,l in enumerate(ls):
            row=delta[k][i]
            for j,r in enumerate(rs):
                if l!=r:row[j]+=loss[i]+gain[j]
    for k in range(n+1):
        assert max(map(max,delta[k]))==target[k]-unchanged[k]
    return len(pos)*len(neg)


def certify(coeff,depth=0):
    if min(coeff)>=0:return depth
    if depth>=16 or coeff[0]<0 or coeff[-1]<0:raise ArithmeticError('negative or insufficient subdivision')
    lo=[coeff[0]];hi=[coeff[-1]]
    while len(coeff)>1:
        coeff=[(x+y)/2 for x,y in zip(coeff,coeff[1:])];lo.append(coeff[0]);hi.append(coeff[-1])
    return max(certify(lo,depth+1),certify(hi[::-1],depth+1))


def run():
    rows=[];m=31;benchmark=majority_faces(m)
    for n in range(1,16,2):
        for w in range(n//2+1,n+1):
            margins=level_prefixes(n,w);record=dict(n=n,positive_bits=w,smallest_spectral_margin=str(min(margins)))
            if n>=11 or w==n//2+1:assert min(margins)>0
            if n<=9:
                a=face_counts(n,w)
                power=[benchmark[k]-(1<<(m-n))*sum(a[j]*choose(m-n,k-j) for j in range(n+1)) for k in range(m+1)]
                bern=[sum(Q(comb(k,j)*power[j],comb(m,j)) for j in range(k+1)) for k in range(m+1)]
                record['bernstein_depth_vs_31']=certify(bern)
            rows.append(record)
    assert 196*17**2<=2**16
    return rows


if __name__=='__main__':
    rows=run();counts={str(n):swap_check(n) for n in (1,3,5,7)}
    out=dict(spectra_and_intervals=rows,all_swaps_by_dimension=counts)
    Path(__file__).with_name('majority-edit-checks.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print(len(rows),'exact spectra;',sum('bernstein_depth_vs_31' in x for x in rows),'continuous erasure bounds;',sum(counts.values()),'swaps')
