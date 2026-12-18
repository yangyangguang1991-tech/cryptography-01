"""Independent integer examples, all-p erasure certificates, and the three-symmetric-block trade test."""
from fractions import Fraction as Q
from math import comb,pi
from pathlib import Path
import json


def choose(n,k):return comb(n,k) if 0<=k<=n else 0


def prefixes(t,upto):
    mass=1;total=0
    for j in range(upto+1):
        total+=mass
        mass=mass*(t-j)//(j+1)
    return total


def unanimity(n,k):
    t=n-k;h=n//2;N=1<<n
    mu=Q(2*prefixes(t,h-k),N)
    b=Q(comb(n-1,h),1<<(n-1))
    head=b+2*mu;tail=b-Q(4*choose(t-1,h-k),N)
    w=k*head**2+t*tail**2
    return mu,w


def positive(k,a,t,b):
    if a==k:return 1
    if a==0:return -1
    return 1 if 2*(a+b)>k+t else -1


def faces(n,k):
    t=n-k;c=[0]*(n+1)
    for r in range(k+1):
        for s in range(t+1):
            for a in range(r+1):
                for b in range(s+1):
                    signed=sum(choose(k-r,i)*choose(t-s,j)*positive(k,a+i,t,b+j)
                               for i in range(k-r+1) for j in range(t-s+1))
                    c[r+s]+=choose(k,r)*choose(t,s)*choose(r,a)*choose(s,b)*abs(signed)
    return c


def maj(n):
    return [choose(n,k)*sum(choose(k,a)*abs(sum(choose(n-k,b)*(1 if 2*(a+b)>n else -1)
                                                    for b in range(n-k+1))) for a in range(k+1)) for k in range(n+1)]


def certify(c,depth=0):
    if min(c)>=0:return depth
    assert depth<14 and min(c[0],c[-1])>=0
    l=[c[0]];r=[c[-1]]
    while len(c)>1:
        c=[(a+b)/2 for a,b in zip(c,c[1:])];l.append(c[0]);r.append(c[-1])
    return max(certify(l,depth+1),certify(r[::-1],depth+1))


def run():
    ex=[]
    for k in (3,7,10,13,16):
        n=13 if k==3 else 2*round(.24*(1<<k)/2)+1
        mu,w=unanimity(n,k)
        ex.append(dict(n=n,head=k,scaled_dist=round(float(n*mu),9),scaled_W1_gap=round(n*(float(w)-2/pi),9),
                       exact_below_gaussian=w<Q(226,355)))
    assert ex[0]['exact_below_gaussian'] and ex[-1]['exact_below_gaussian']
    n=13;k=3;mu,w=unanimity(n,k)
    assert w==Q(662493,1048576) and mu==Q(11,256)
    # Two positive and two negative rows, same vector sum bit for bit.
    yes=['111'+'0'*10,'100'+'1111110000'];no=['110'+'1110000000','101'+'0001110000']
    for group,want in ((yes,1),(no,-1)):
        for row in group:assert positive(3,row[:3].count('1'),10,row[3:].count('1'))==want
    assert [int(a)+int(b) for a,b in zip(*yes)]==[int(a)+int(b) for a,b in zip(*no)]
    c=faces(n,k);comparisons=[]
    for m in (13,31):
        b=maj(m);powc=[b[i]-(1<<(m-n))*sum(c[j]*choose(m-n,i-j) for j in range(n+1)) for i in range(m+1)]
        bern=[sum(Q(choose(i,j)*powc[j],choose(m,j)) for j in range(i+1)) for i in range(m+1)]
        comparisons.append(dict(majority=m,bernstein_depth=certify(bern)))
    return dict(finite_monotone_example=dict(dimension=13,originally_positive_trade=yes,originally_negative_trade=no,
                W1=str(w),distance=str(mu),erasure_comparisons=comparisons),asymptotic_constructions=ex)


if __name__=='__main__':
    result=run();Path(__file__).with_name('example-evidence.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result),flush=True)
