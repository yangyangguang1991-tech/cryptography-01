"""Enumerate the reduced finite game and verify both optimal mixtures with exact rational arithmetic."""
from argparse import ArgumentParser
from fractions import Fraction as F
from functools import cache
from itertools import product
from pathlib import Path
import json

def saddle(a):
    """Pack row weights under one constraint per column, starting from the slack basis."""
    rows=len(a);cols=len(a[0])
    tab=[[F(1)+a[i][j] for i in range(rows)]+[F(j==k) for k in range(cols)]+[F(1)] for j in range(cols)]
    tab.append([-F(1)]*rows+[F(0)]*(cols+1))
    basic=list(range(rows,rows+cols))
    while any(x<0 for x in tab[-1][:-1]):
        col=next(j for j,x in enumerate(tab[-1][:-1]) if x<0)
        ind=min((j for j in range(cols) if tab[j][col]>0),key=lambda j:(tab[j][-1]/tab[j][col],basic[j]))
        pivot=tab[ind][col];tab[ind]=[x/pivot for x in tab[ind]]
        for j in range(cols+1):
            if j!=ind and tab[j][col]:
                c=tab[j][col]
                tab[j]=[x-c*y for x,y in zip(tab[j],tab[ind])]
        basic[ind]=col
    norm=tab[-1][-1]
    x=[F(0)]*rows
    for ind,var in enumerate(basic):
        if var<rows:x[var]=tab[ind][-1]/norm
    y=[x/norm for x in tab[-1][rows:rows+cols]]
    val=1/norm-1
    assert sum(x)==sum(y)==1 and min(x+y)>=0
    assert max(sum(x[i]*a[i][j] for i in range(rows)) for j in range(cols))==val
    assert min(sum(y[j]*a[i][j] for j in range(cols)) for i in range(rows))==val
    return val,x,y

def game(family,root,qs,t):
    m=len(qs)
    @cache
    def all_chains(R):
        sub=[s for s in family if s!=R and s&R==s]
        children=[s for s in sub if not any(s!=u and s&u==s for u in sub)]
        if not children:return [(R,)]
        return [(R,)+subchain for u in children for subchain in all_chains(u)]
    chains=all_chains(root)
    def prune(candidates):
        out=[]
        for vec in sorted(set(candidates),key=lambda p:(sum(p),p)):
            if not any(all(x<=y for x,y in zip(row,vec)) for row in out):out.append(vec)
        return out
    @cache
    def policies(prefix,t):
        ids=[j for j,c in enumerate(chains) if c[:len(prefix)]==prefix]
        if not t:return [(F(1),)*len(ids)]
        remaining=prefix[-1];all_rows=[]
        for i,q in enumerate(qs):
            classes={}
            for local,j in enumerate(ids):
                c=chains[j]
                if not remaining&1<<i:
                    observed=prefix
                else:
                    k=next((k for k in range(len(prefix),len(c)) if not c[k]&1<<i),None)
                    observed=c[:k+1] if k is not None else None
                if observed is not None:classes.setdefault(observed,[]).append(local)
            options=[policies(obs,t-1) for obs in classes]
            for contingent in product(*options):
                zero=[F(0)]*len(ids)
                for (obs,index),row in zip(classes.items(),contingent):
                    # If the observed prefix is new, some chains extending it may instead
                    # have matched an earlier prefix. For fixed i, a first-exclusion prefix
                    # does fix the entire preceding path, so all of its extensions remain.
                    assert len(row)==len(index)
                    for k,z in zip(index,row):zero[k]=z
                for one in policies(prefix,t-1):
                    all_rows.append(tuple(q*x+(1-q)*z for x,z in zip(one,zero)))
        return prune(all_rows)
    a=policies((root,),t);val,x,y=saddle(a)
    return val,dict(chains=[list(c) for c in chains],row_payoffs=[[str(z) for z in row] for row in a],
                    minimizing_row_weights=list(map(str,x)),maximizing_chain_weights=list(map(str,y)),value=str(val))

def one_trial(family,roots,q):
    vals=[]
    for R in roots:
        cols=[s for s in family if s&R==s]
        a=[[q if s&1<<i else F(1) for s in cols] for i in range(3)]
        vals.append(saddle(a)[0])
    return max(vals)

def solve_instance(request):
    rates=request['background_one_probabilities']
    t=request['verifier_queries']
    if not isinstance(rates,list) or not rates or type(t) is not int or t<0:
        raise ValueError('Supply a nonempty background probability list and a nonnegative integer query budget.')
    if not all(isinstance(x,(str,int)) and not isinstance(x,bool) for x in rates):
        raise ValueError('Use integers or strings (for example "2/3") for exact probabilities.')
    qs=tuple(F(x) for x in rates)
    if not all(0<x<1 for x in qs):raise ValueError('Every background probability must be strictly between zero and one.')
    fam=set()
    if not isinstance(request['positive_sets'],list):raise ValueError('positive_sets must be a list.')
    for labels in request['positive_sets']:
        if not isinstance(labels,list) or not labels or not all(type(i) is int and 1<=i<=len(qs) for i in labels):
            raise ValueError('Each positive set must list one or more labels from 1 to the number of background probabilities.')
        fam.add(sum(1<<(i-1) for i in set(labels)))
    if not fam:raise ValueError('At least one positive set is required.')
    family=tuple(sorted(fam))
    roots=[s for s in family if not any(s!=u and s&u==s for u in family)]
    reports=[];values=[]
    for R in roots:
        value,proof=game(tuple(s for s in family if s&R==s),R,qs,t)
        reports.append(dict(maximal_set=[i+1 for i in range(len(qs)) if R&1<<i],**proof))
        values.append(value)
    return dict(exact_value=str(max(values)),principal_games=reports,chain_encoding='bit mask, label 1 is the least significant bit')

def run():
    from importlib import util
    spec=util.spec_from_file_location('chains',Path(__file__).with_name('verify-chains.py'))
    c=util.module_from_spec(spec);spec.loader.exec_module(c)
    counts=dict(one_query=0,two_queries=0,nonuniform=0,explicit_formula=0)
    cache_vals={}
    for code in range(1,128):
        family=tuple(j+1 for j in range(7) if code&1<<j)
        roots=[s for s in family if not any(s!=u and s&u==s for u in family)]
        def worst(qs,t):
            vals=[]
            for R in roots:
                principal=tuple(s for s in family if s&R==s)
                key=(principal,R,qs,t)
                if key not in cache_vals:cache_vals[key]=game(principal,R,qs,t)[0]
                vals.append(cache_vals[key])
            return max(vals)
        q=F(1,2)
        s1=worst((q,)*3,1);s2=worst((q,)*3,2)
        assert s1==one_trial(family,roots,q) and s2<=s1
        counts['one_query']+=1;counts['two_queries']+=1
        if not any(s!=u and u!=t and s&u==s and u&t==u for s in family for u in family for t in family):
            p=(1-s1)/(1-q)
            assert s2==q*q+2*q*(1-q)*(1-p)
            counts['explicit_formula']+=1
        qs=(F(1,3),F(1,2),F(3,4))
        assert worst(qs,2)<=worst(qs,1)
        counts['nonuniform']+=1
    for levelmask in range(4):
        levels=[i+1 for i in range(2) if levelmask&1<<i]+[3]
        fam=tuple(s for s in range(1,8) if s.bit_count() in levels)
        for q in (F(1,3),F(1,2)):
            for t in (1,2,3):
                assert game(fam,7,(q,)*3,t)[0]==c.symmetric(3,levels,q,t)
                counts['explicit_formula']+=1
    family=(1,2,3,4,7)
    _,example=game(family,7,(F(1,2),)*3,2)
    _,intermediate=game((1,2,3,4,5,7),7,(F(1,2),)*3,2)
    _,unequal=game(family,7,(F(1,3),F(1,2),F(3,4)),2)
    assert intermediate['value']=='19/32' and unequal['value']=='54/79'
    public=solve_instance(dict(background_one_probabilities=['1/3','1/2','3/4'],
                          positive_sets=[[1],[2],[3],[1,2],[1,2,3]],verifier_queries=2))
    assert public['exact_value']=='54/79'
    return dict(verified=True,exact_saddle_checks=counts,asymmetric_example=example,
                intermediate_example=intermediate,unequal_background_example=unequal)
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--write',type=Path);p.add_argument('--instance',type=Path)
    a=p.parse_args();d=solve_instance(json.loads(a.instance.read_bytes())) if a.instance else run()
    if a.write:a.write.write_text(json.dumps(d,indent=2)+'\n',encoding='utf8')
    print(json.dumps(d))
