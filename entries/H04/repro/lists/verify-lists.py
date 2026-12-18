"""Independent Bayes decision-tree search and finite replay of the conditional-label simulator."""
from argparse import ArgumentParser
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
import json

def sets(m,k):
    return [sum(1<<i for i in t) for t in combinations(range(m),k)]

def minimax(m,l,d,T,a,b):
    fam=sets(m,l);lists=sets(m,d)
    @lru_cache(None)
    def dp(prior,t):
        if t==0:return min(sum(w for w,s in zip(prior,fam) if s&L==0) for L in lists)
        costs=[]
        for i in range(m):
            hits=[s&(1<<i) for s in fam]
            high=tuple(w*(b if hit else a) for hit,w in zip(hits,prior))
            low=tuple(w*(0 if hit else b-a) for hit,w in zip(hits,prior))
            costs.append(dp(high,t-1)+dp(low,t-1))
        return min(costs)
    return F(dp((1,)*len(fam),T),len(fam)*b**T)

def formula(m,l,d,T,a,b):
    return F(sum(comb(T,z)*(b-a)**z*a**(T-z)*comb(max(0,m-d-z),l) for z in range(T+1)),comb(m,l)*b**T)

def pointer(weights,S,q,T):
    p=sum(w for i,w in enumerate(weights) if (1<<i)&S);current=list(weights)
    for _ in range(T):
        outside=sum(w for i,w in enumerate(current) if not ((1<<i)&S))
        current=[c*(1 if (1<<i)&S else q)+(1-q)*outside*w for i,(c,w) in enumerate(zip(current,weights))]
    ideal=[w/p if (1<<i)&S else 0 for i,w in enumerate(weights)]
    assert sum(abs(x-y) for x,y in zip(current,ideal))/2==(1-p)*(1-(1-q)*p)**T

def run():
    total=0
    for m in range(1,5):
        for l in range(1,m+1):
            for d in range(1,m+1):
                for T in range(4):
                    for a,b in ((1,3),(1,2),(3,4)):
                        assert minimax(m,l,d,T,a,b)==formula(m,l,d,T,a,b)
                        total+=1
    count=0
    for w in ((F(1,4),F(1,4),F(1,2)),(F(1,7),F(2,7),F(4,7))):
        for S in range(1,8):
            for q in (F(1,4),F(2,3)):
                for T in range(7):pointer(w,S,q,T);count+=1
    families=0;core_pass=0;hard_pass=0
    for code in range(1,128):
        fam=[s for s in range(1,8) if code & (1<<(s-1))]
        allowed={}
        for s in fam:
            z=s
            for u in fam:
                if u&s==u:z&=u
            allowed[s]=z
        cp=all(allowed.values());hp=any(all((1<<i)&s for s in fam) for i in range(3))
        # Enumerate the admissible nonempty label supports directly.
        def assign(k,chosen):
            if k==len(fam):return True
            s=fam[k]
            for B in range(1,8):
                if B&s!=B:continue
                if all(not (u&s==u and C&B!=B or u&s==s and C&B!=C) for u,C in chosen):
                    if assign(k+1,chosen+[(s,B)]):return True
            return False
        assert assign(0,[])==cp
        families+=1;core_pass+=cp;hard_pass+=hp
    return dict(verified=True,exhaustive_Bayes_comparisons=total,pointer_total_variations=count,
                enumerated_hypergraphs=families,almost_sure_attainers=core_pass,hard_cap_attainers=hard_pass)
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--write',type=Path);a=p.parse_args();r=run()
    if a.write:a.write.write_text(json.dumps(r,indent=2)+'\n',encoding='utf8')
    print(json.dumps(r))
