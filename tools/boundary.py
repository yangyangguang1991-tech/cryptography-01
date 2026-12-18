"""Selected independent arithmetic checks for Cryptography, Volume I.
Run with Python 3.11 or later. MIT License. Copyright (c) 2026 Yang-Guang Yang.
The cases here test published boundaries. They do not replace the accompanying proofs.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,product,combinations_with_replacement
from math import comb
import json

report={}
def require(ok):
    if not ok:
        raise ArithmeticError("A boundary check failed.")

def walsh(n,subset):
    return tuple(sorted((abs(sum(1-2*((i&j).bit_count()&1) for j in subset)) for i in range(1,1<<n)),reverse=True))

def extraction():
    for n in (3,4,5):
        t=1<<(n-3)
        profiles=Counter(walsh(n,(0,)+s) for s in combinations(range(1,1<<n),3))
        require(len(profiles)==2)
        require(sorted((p.count(4),p.count(2)) for p in profiles)==[(t-1,4*t),(2*t-1,0)])
        def optimum(c,p):
            spare=F(1)
            score=F(0)
            for v in p:
                use=min(c,spare)
                score+=v*use/4
                spare-=use
            require(spare==0)
            return score
        pts=sorted({F(1,i)for i in range(1,8*t)})
        for c in pts+[(a+b)/2 for a,b in zip(pts,pts[1:])]:
            expected=((3*t-1)*c if c<=F(1,5*t-1) else (1+(t-1)*c)/2 if c<=F(1,3*t-1) else (2*t-1)*c if c<=F(1,2*t-1) else 1)
            require(max(optimum(c,p)for p in profiles)==expected)
        report.setdefault('A01',{})[n]=dict(translated_quadruples=sum(profiles.values()),pieces_checked=len(pts)*2-1)
    maxima=[max(sum(walsh(3,s)) for s in combinations(range(8),j))for j in range(9)]
    require(maxima==[0,7,6,9,8,9,6,7,0])
    report['A02']=maxima

def faces():
    w=[9,8,7,6,6,5,4,4]
    require(sum(w)==49)
    values={bits:1 if sum(x*y for x,y in zip(bits,w))>0 else -1 for bits in product((-1,1), repeat=8)}
    co=[]
    for k in range(9):
        total=0
        for fixed in combinations(range(8),k):
            groups=Counter()
            for bits,v in values.items():
                groups[tuple(bits[j] for j in fixed)]+=v
            total+=sum(map(abs,groups.values()))
        co.append(total)
    a=[0,560,2356,6160,8936,8176,4824,1488,256]
    require(co==[0,560,2352,6160,8960,8176,4816,1488,256])
    require([x-y for x,y in zip(a,co)]==[0,0,4,0,-24,0,8,0,0])
    require(sum((x-y)*502**(8-j) for j,(x,y) in enumerate(zip(a,co)))>0)
    report['A04']=dict(weights=w,row_B=co,coverage="Attainment and the A/B comparison only")
    report['A05']="The A/B difference is positive at p=1/503."

def testing():
    require([1,F(-1,2),1]==[sum(F(comb(k,j),comb(2,j))*v for j,v in enumerate([1,-3,3])if j<=k)for k in range(3)])
    report['F16']="Negative middle coefficient at degree two"
    cases=0
    for q in (F(1,4),F(1,2),F(2,3),F(4,5)):
        for m in range(1,5):
            for d in range(1,m+1):
                @lru_cache(None)
                def best(weights,t):
                    if not t:
                        return sum(sorted(weights,reverse=True)[:d])
                    vals=[]
                    for j in range(m):
                        yes=list(weights)
                        no=list(weights)
                        yes[j]/=q
                        no[j]=F(0)
                        vals.append(q*best(tuple(yes),t-1)+(1-q)*best(tuple(no),t-1))
                    return max(vals)
                for weights in combinations_with_replacement(range(4),m):
                    if not sum(weights):
                        continue
                    w=tuple(F(v,sum(weights)) for v in reversed(weights))
                    for t in range(4):
                        direct=sum(comb(t,j)*(1-q)**j*q**(t-j)*sum(w[:min(m,d+j)]) for j in range(t+1))
                        require(direct==best(w,t))
                        cases+=1
    report['H04']=dict(Bellman_comparisons=cases)

def endpoints():
    require((7*217+128)**2<217*12544)
    require((7*218+128)**2>218*12544)
    require(256*F(1,16)**2==1)
    report['Q01']=report['Q33']="Large-key branch changes between 217 and 218. Constant score ties at 256."
    require([k for k in range(2,71)if (k-2)**2<=4*k]==list(range(2,8)))
    report['Q02']=report['Q03']="The stated noiseless sign condition stops at seven."
    require(579982991141-579982990556==585 and 555608130894325-555608130893996==329)
    report['Q06']=[585,329]
    compare=lambda x:179*(2*x-10**15)**2-10**30
    lo,hi=map(compare,(537312762906904,537376682259633))
    require(lo<0<hi)
    report['Q07']=dict(lower_signed_residual=lo,upper_signed_residual=hi)
    require(55414587000-55414177593==409407)
    report['Q08']=409407
    require((F(2,5)-F(76,525))**3>27*F(13,525)**2)
    require((1+F(2,5)+F(4,300))**2<2)
    report['Q22']="Positive margin at 525"
    require(2*6548962500861>13085741926084)
    report['Q24']="The rational score exceeds one half."
    require(comb(64,2)*comb(62,3)==30499200+23856000+21889920==76245120)
    report['R05']=76245120
    require([comb(4**j,6) for j in (2,3)]==[8008,74974368])
    report['R06']=[8008,74974368]
    r=F(31,32)
    det=(1+2*r**5)*(1+r**5)-6*r**6
    cut=4*(1-r**10)-6*(1-r**6)
    require(det>0 and cut>0)
    report['R13']=dict(determinant=str(det),cut=str(cut))

if __name__=="__main__":
    extraction()
    faces()
    testing()
    endpoints()
    print(json.dumps(report,indent=2))
