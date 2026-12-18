"""Exact event-tree, hidden-permutation, and private-audit checks for the unrestricted-query proofs."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path
import json

def members(mask, m):
    return [j for j in range(m) if mask & 1 << j]

def near(mask, fam):
    below = [s for s in fam if s != mask and s & mask == s]
    return [s for s in below if not any(s != u and s & u == s for u in below)]

def symmetric(m, levels, q, horizon):
    sizes = sorted(levels)
    top = (1 << m) - 1
    def below(k):
        return max([0] + [r for r in sizes if r < k])
    def thin(remainder):
        size=below(remainder.bit_count()+1)
        return [sum(1<<i for i in t) for t in combinations(members(remainder,m),size)]
    @cache
    def upper(mask,t):
        if not mask or not t:return F(bool(mask))
        @cache
        def deletion(rem):
            labels=members(rem,m)
            if len(labels)<=sizes[0]:return F(0)
            outcomes=[]
            for a in labels:
                rest=rem^(1<<a)
                correct=max(upper(ch,t-1) for ch in thin(rest))
                outcomes.append((correct+(len(labels)-1)*deletion(rest))/len(labels))
            return max(outcomes)
        return q*upper(mask,t-1)+(1-q)*deletion(mask)
    @cache
    def lower(mask,t):
        if not mask or not t:return F(bool(mask))
        labs=members(mask,m)
        worst=F(1)
        for i in range(m):
            if i not in labs:
                miss=lower(mask,t-1)
            else:
                subtotal=F()
                for pi in permutations(labs):
                    r=below(pi.index(i)+1)
                    new=sum(1<<j for j in pi[:r])
                    subtotal+=lower(new,t-1)
                miss=subtotal/factorial(len(labs))
            worst=min(worst,q*lower(mask,t-1)+(1-q)*miss)
        return worst
    vec={r:F(1) for r in levels}
    matrix={r:Counter(below(k) for k in range(1,r+1)) for r in levels}
    for t in range(horizon+1):
        power={r:F(1) for r in levels}
        score=F()
        for h in range(min(t,len(levels)-1)+1):
            score+=comb(t,h)*q**(t-h)*(1-q)**h*power[m]
            power={r:sum((F(n,r)*power.get(s,0) for s,n in matrix[r].items()),F()) for r in levels}
        assert upper(top,t)==lower(top,t)==vec[m]==score
        vec={r:q*vec[r]+(1-q)*sum((F(n,r)*vec.get(s,0) for s,n in matrix[r].items()),F()) for r in levels}
    return upper(top,horizon)

def arbitrary(fam, m):
    q=F(1,2)
    @cache
    def rank(R):
        return 1+min(max([-1]+[rank(s) for s in fam if s&R==s and not (s&1<<i)])
                     for i in members(R,m))
    @cache
    def landing(R,i):
        if not R & 1<<i:return {R:F(1)}
        children=near(R,fam)
        if not children:return {0:F(1)}
        v=Counter()
        for T in children:
            for s,x in landing(T,i).items():v[s]+=x/len(children)
        assert sum(v.values())==1
        return dict(v)
    gamma=F(1)
    for R in fam:
        assert all(rank(s)<=rank(R) for s in fam if s&R==s)
        for i in members(R,m):
            if rank(R):
                good=sum(x for s,x in landing(R,i).items() if s and rank(s)>=rank(R)-1)
                assert good>0
                gamma=min(gamma,good)
    @cache
    def game(R,t,mode):
        if not R or not t:return F(bool(R))
        terms=[]
        for i in members(R,m):
            if mode=='lower':
                z=sum(x*game(s,t-1,mode) for s,x in landing(R,i).items())
            else:
                below=[s for s in fam if s&R==s and not (s&1<<i)]
                if 1+max([-1]+[rank(s) for s in below])!=rank(R):continue
                z=max([F(0)]+[game(s,t-1,mode) for s in below])
            terms.append(q*game(R,t-1,mode)+(1-q)*z)
        return min(terms)
    for R in fam:
        for t in range(5):
            n=min(t,rank(R))
            coeff=[F(comb(t,k))*q**(t-k)*(1-q)**k for k in range(n+1)]
            assert sum(x*gamma**k for k,x in enumerate(coeff))<=game(R,t,'lower')<=game(R,t,'upper')<=sum(coeff)

def audit(fam, m):
    top=(1<<m)-1
    qs=[F(1,3),F(1,2),F(3,4)]
    def paths(s):
        result=Counter()
        for first in range(m):
            for x in (0,1):
                second=(first+1)%m if x==0 else first
                for y in (0,1):
                    weight=F(1,m)
                    for i,bit in ((first,x),(second,y)):
                        p=1 if s&(1<<i) else qs[i]
                        weight*=p if bit else 1-p
                    if weight:result[(first,x,second,y)]=weight
        assert sum(result.values())==1
        return result
    def zeros(rec):
        a,x,b,y=rec
        return (0 if x else 1<<a)|(0 if y else 1<<b)
    null=paths(0)
    target=max(sum(w for rec,w in null.items() if not zeros(rec)&s) for s in fam)
    def always_continue(R,path):
        children=[R^(1<<i) for i in members(R,m) if any(s & (R^(1<<i))==s for s in fam)]
        if not children:yield path
        for child in children:yield from always_continue(child,path+[child])
    best=F(0)
    for chain in always_continue(top,[top]):
        win=sum(w for rec,w in null.items() if any(not (zeros(rec)&R) for R in chain))
        best=max(best,win)
    assert best==target
    views={}
    for s in fam:
        laws=Counter()
        def honest(rec,w,R,msg):
            if not zeros(rec)&R:
                laws[rec,tuple(msg)]+=w
                return
            choices=members(R^s,m)
            assert choices and R&s==s
            for i in choices:honest(rec,w/len(choices),R^(1<<i),msg+[i])
        for rec,w in paths(s).items():honest(rec,w,top,[])
        assert sum(laws.values())==1
        views[s]=laws
    for s in fam:
        for u in fam:
            if s&u==u:
                assert all(p<=m**m*min(qs)**(-2)*views[u][rec] for rec,p in views[s].items())
    return best

def run():
    total=0
    for m in range(1,5):
        for mask in range(1<<(m-1)):
            levels=[k+1 for k in range(m-1) if mask&(1<<k)]+[m]
            for q in (F(1,2),F(2,3)):
                symmetric(m,levels,q,4)
                total+=5
    assert symmetric(3,[1,2,3],F(1,2),2)==F(5,8)
    assert symmetric(3,[1,3],F(1,2),2)==F(7,12)
    symmetric(5,[1,3,5],F(1,3),3)
    for mask in range(1,128):
        fam=[i+1 for i in range(7) if mask&(1<<i)]
        arbitrary(fam,3)
        audit(fam,3)
    from importlib import util
    spec=util.spec_from_file_location('designs',Path(__file__).with_name('check-designs.py'))
    designs=util.module_from_spec(spec);spec.loader.exec_module(designs)
    return dict(verified=True,rank_family_values_with_two_exact_game_trees=total+4,design_replay=designs.run(),
                arbitrary_three_label_posets=127,adaptive_audits_with_full_honest_laws=127,
                three_label_all_ranks='5/8',three_label_extreme_ranks='7/12')
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--write',type=Path);a=p.parse_args();d=run()
    if a.write:a.write.write_text(json.dumps(d,indent=2)+'\n',encoding='utf8')
    print(json.dumps(d))
