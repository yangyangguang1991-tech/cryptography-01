"""Independent feedback-tree comparisons, large rational saddles and rank coefficients."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from functools import lru_cache
from pathlib import Path
from importlib import util
from argparse import ArgumentParser
import json
HERE=Path(__file__).resolve().parent
def load(name,stem):
    s=util.spec_from_file_location(name,HERE/stem);m=util.module_from_spec(s);s.loader.exec_module(m);return m
new=load('posterior','solve-chains.py');old=load('policies','port-matrix.py')
def tops(f):
    return [s for s in f if not any(s!=u and (s&u)==s for u in f)]
def rank(f):
    d={}
    for r in sorted(f,key=int.bit_count):
        d[r]=1+min(max((d[s] for s in f if s&r==s and not (s>>i)&1),default=-1)
                   for i in range(r.bit_length()) if (r>>i)&1)
    return d
def slope(g,d,mu):
    degree=[d[p[-1]] for p in g.prefix]
    h=[F(0)]*len(degree);strategy=[0]*len(degree)
    for p in sorted(range(len(degree)),key=lambda j:-len(g.prefix[j])):
        z=degree[p];rows=[]
        for i,ss in g.actions[p].items():
            if max((degree[k] for k in ss),default=-1)==z-1:
                rows.append((sum(h[k] for k in ss if degree[k]==z-1),i))
        val,i=min(rows);strategy[p]=i
        h[p]=val if z else sum(mu[j] for j in g.ids[p])
    # Compute the probability of surviving d successive zero bits in every column separately.
    column=[]
    for c in range(len(mu)):
        p=0
        for _ in range(degree[0]):
            p=g.column_next[p][strategy[p]][c]
            if p<0:break
        column.append(F(p>=0))
    assert sum(y*v for y,v in zip(mu,column))==h[0]
    return h[0],tuple(column)
def slope_saddle(g,d):
    n=len(g.chains);v,row=slope(g,d,[F(1,n)]*n);rows=[row]
    while True:
        high,_,mu=new.saddle(rows);lo,row=slope(g,d,mu)
        if lo==high:return high,mu,len(rows)
        assert lo<high and row not in rows;rows.append(row)
def replay():
    q=F(1,2);uniform=(q,)*3;unequal=(F(1,3),F(1,2),F(3,4))
    @lru_cache(None)
    def both(f,r,qs,t):
        g=new.ChainGame(f,r,qs);v,certificate=g.solve(t)
        w,_=old.game(f,r,qs,t);assert v==w
        return v
    families=0;coeffs=0;policy_checks=0;coef_values=set()
    for code in range(1,128):
        f=tuple(j+1 for j in range(7) if code>>j&1)
        deg=rank(f)
        for r in tops(f):
            sub=tuple(s for s in f if s&r==s)
            for qs in (uniform,unequal):
                for t in (1,2):both(sub,r,qs,t);policy_checks+=1
            g=new.ChainGame(sub,r,uniform)
            theta,mu,_=slope_saddle(g,deg);assert 0<theta<=1
            t=12;v,_=g.solve(t);d=deg[r]
            upper=q**t*(theta*comb(t,d)+sum(comb(t,k) for k in range(d)))
            assert v<=upper
            positive=[F(k+1,sum(range(1,len(g.chains)+1))) for k in range(len(g.chains))]
            coeff,_=slope(g,deg,positive)
            values=[g.best(positive,k,False)/q**k for k in range(18,21+d)]
            for _ in range(d):values=[y-x for x,y in zip(values,values[1:])]
            assert all(x==coeff for x in values)
            coeffs+=1;coef_values.add(str(theta))
        families+=1
    f=(1,2,4,3,5,7);d=rank(f);gs=new.ChainGame(f,7,uniform);theta,weights,n=slope_saddle(gs,d)
    examples=[]
    for qs in (uniform,unequal):
        g=new.ChainGame(f,7,qs)
        for t in (5,25,50,100):
            v,res=g.solve(t)
            examples.append(dict(q=list(map(str,qs)),budget=t,value=str(v),rows=res['generated_rows'],
                                 optimal_prior=res['maximizing_weights']))
    return dict(verified=True,families=families,tree_value_comparisons=policy_checks,
                distinct_cached_comparisons=both.cache_info().currsize,principal_rank_checks=coeffs,
                all_small_leading_constants=sorted(coef_values),asymmetric_masks=f,asymmetric_rank=d[7],
                asymmetric_leading_constant=str(theta),leading_optimal_prior=list(map(str,weights)),
                leading_rows=n,large_budget_saddles=examples)
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--write',type=Path);args=p.parse_args();o=replay()
    if args.write:args.write.write_text(json.dumps(o,indent=2)+'\n',encoding='utf8')
    print(json.dumps(o))
