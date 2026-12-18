"""Construct and certify the infinite tail for each fixed rational hidden-chain prior."""
from argparse import ArgumentParser
from fractions import Fraction as F
from importlib import util
from math import comb,factorial
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
sp=util.spec_from_file_location('chain_program',HERE/'solve-chains.py')
game=util.module_from_spec(sp);sp.loader.exec_module(game)
def coeff(rep,root,j):
    poly=rep.get(root,())
    return poly[j] if j<len(poly) else F(0)
def add(*terms):
    roots={r for _,rep in terms for r in rep}
    out={}
    for r in roots:
        n=max(len(rep.get(r,())) for _,rep in terms)
        v=[sum(scale*coeff(rep,r,j) for scale,rep in terms) for j in range(n)]
        while v and not v[-1]:v.pop()
        if v:out[r]=v
    return out
def val(poly,t):
    return sum(x*comb(t,j) for j,x in enumerate(poly) if j<=t)
def at(rep,t):
    return sum(r**t*val(poly,t) for r,poly in rep.items())
def shift(rep):
    return {r:[r*(x+coeff(rep,r,j+1)) for j,x in enumerate(poly)] for r,poly in rep.items()}
def solution(q,source,t0,initial):
    rep={}
    for r,h in source.items():
        if r==q:rep[r]=[0]+[c/q for c in h]
        else:
            p=[F(0)]*(len(h)+1)
            for j in reversed(range(len(h))):p[j]=(h[j]-r*p[j+1])/(r-q)
            rep[r]=p[:-1]
    rep=add((1,rep),(1,{q:[(initial-at(rep,t0))/q**t0]}))
    assert add((1,shift(rep)),(-q,rep),(-1,source))=={} and at(rep,t0)==initial
    return rep
def nonnegative(rep,t0):
    if not rep:return True
    r=max(rep);top=rep[r]
    if top[-1]<0:return False
    n=max(t0,1,max(map(len,rep.values())))
    # Beyond n, the leading polynomial increases. Every subleading absolute
    # binomial term, divided by r^t, decreases; this comparison covers all t.
    while True:
        growth=all(val(top[j:],n)>=0 for j in range(1,len(top)))
        tail=F(0);decreasing=True
        for s,p in rep.items():
            if s==r:continue
            for k,c in enumerate(p):
                if c:
                    decreasing &= s*(n+1)<=r*(n+1-k)
                    tail+=abs(c)*(s/r)**n*comb(n,k)
        if growth and decreasing and val(top,n)>tail:break
        n*=2
    return all(at(rep,t)>=0 for t in range(t0,n))
def construct(g,weights):
    initial=[sum(weights[j] for j in ids) for ids in g.ids]
    table=[initial];tails={};steps={}
    def until(t):
        while len(table)<=t:
            prev=table[-1]
            table.append([min(g.q[i]*prev[p]+(1-g.q[i])*sum(prev[k] for k in ss)
                              for i,ss in acts.items()) for p,acts in enumerate(g.actions)])
    for p in sorted(range(len(g.prefix)),key=lambda p:-len(g.prefix[p])):
        acts=g.actions[p]
        sources={i:add(*[(1-g.q[i],tails[z]) for z in ss]) for i,ss in acts.items()}
        t=max((steps[z][0] for ss in acts.values() for z in ss),default=0)
        while True:
            until(t)
            for i,h in sources.items():
                trial=solution(g.q[i],h,t,table[t][p]);nxt=shift(trial)
                if all(nonnegative(add((g.q[j],trial),(1,hh),(-1,nxt)),t) for j,hh in sources.items()):
                    tails[p]=trial;steps[p]=(t,i);break
            if p in tails:break
            t=max(1,2*t)
    return tails[0],steps
def ratios(g,mu,rho,d):
    rep,steps=construct(g,mu)
    if not rep:return F(0)
    r=max(rep);assert r<rho or (r==rho and len(rep[r])<=d+1)
    coef=coeff(rep,rho,d)/factorial(d)
    return coef
def grid(g,N,rho,d):
    n=len(g.chains)
    # Use the grid with exactly N+n tokens and reserve one token for each coordinate.
    def compositions(total,count):
        if count==1:yield (total,);return
        for k in range(total+1):
            for tail in compositions(total-k,count-1):yield (k,)+tail
    den=N+n;best=F(-1);maxp=None;attempts=0
    for a in compositions(den,n):
        mu=[F(x,den) for x in a];c=ratios(g,mu,rho,d);attempts+=1
        if c>best:best=c;maxp=mu
    return best,best*F(den,N),maxp,attempts
def dump(rep):
    return {str(s):list(map(str,p)) for s,p in sorted(rep.items())}
def run():
    q=(F(1,3),F(1,2),F(3,4));fixed=0;checks=0;switch=0
    for code in range(1,128):
        f=[j+1 for j in range(7) if code>>j&1]
        for R in f:
            if any(R!=s and s&R==R for s in f):continue
            for qs in (q,(F(1,2),F(1,2),F(1,3))):
                g=game.ChainGame(f,R,qs);n=len(g.chains)
                for mu in ([F(1,n)]*n,[F(k==0) for k in range(n)]):
                    rep,steps=construct(g,mu);t=steps[0][0]
                    switch=max(switch,t);fixed+=1
                    for h in (t,t+1,t+3,t+23,t+61):
                        assert at(rep,h)==g.best(mu,h,False);checks+=1
    g=game.ChainGame((1,2,3,4,7),7,(F(1,2),F(1,3),F(1,2)))
    best,high,mu,attempts=grid(g,12,F(1,2),0)
    rep,steps=construct(g,mu)
    checks2=0
    for a,b in ((F(1,3),F(1,2)),(F(1,2),F(7,8)),(F(1,2),F(51,100)),(F(1,3),F(1,3))):
        game2=game.ChainGame((3,4,7),7,(a,(1+a)/2,b))
        for t in (0,1,2,3,7,21,63):
            if a==b:expected=a**t+F(t,2)*(1-a)*a**(t-1)
            else:
                k=(1-a)/(b-a)
                expected=a**t+k*k/(2*k-1)*(b**t-a**t)
            assert game2.solve(t)[0]==expected
            checks2+=1
    fixedexample=[F(1,2),F(0),F(1,2)]
    ex,exsteps=construct(g,fixedexample)
    assert ex=={F(1,2):[F(4)],F(1,3):[F(-81,16)]} and exsteps[0][0]==4
    return dict(verified=True,fixed_priors=fixed,exact_large_time_comparisons=checks,
                largest_constructed_onset=switch,grid_denominator=12+len(g.chains),
                grid_points=attempts,two_branch_closed_forms=checks2,hand_example_coefficient=4,example_masks=[1,2,3,4,7],example_q=['1/2','1/3','1/2'],
                example_rho='1/2',example_degree=0,leading_coefficient_interval=[str(best),str(high)],
                best_grid_prior=list(map(str,mu)),tail_in_binomial_basis=dump(rep),onset=steps[0][0])
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--write',type=Path);a=p.parse_args();o=run()
    if a.write:a.write.write_text(json.dumps(o,indent=2)+'\n',encoding='utf8')
    print(json.dumps(o))
