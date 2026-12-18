"""Compile leading-coefficient linear forms and verify an exact saddle when every base is supported."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
from importlib import util
from itertools import product
from pathlib import Path
import json


def load_module(name,p):
    sp=util.spec_from_file_location(name,p)
    module=util.module_from_spec(sp);sp.loader.exec_module(module)
    return module


class UnresolvedBase(Exception):
    pass


def leading_game(model):
    g=model.game; n=len(g.chains)
    zero=(F(0),)*n
    def pay(p,f):
        ids=set(g.ids[p])
        return tuple(f(g.chains[j]) if j in ids else F(0) for j in range(n))
    def minimal(rows):
        rows=sorted(set(rows))
        return [a for a in rows if not any(a!=b and all(v<=u for u,v in zip(a,b)) for b in rows)]
    @lru_cache(None)
    def visit(p):
        R=g.prefix[p][-1];r,d=model.local_type(R)
        actions=g.actions[p]
        if d==0 and min(model.q[i] for i in actions)==r:
            return [pay(p,lambda chain:F(1))]
        if d==0 and any(model.q[i]==r and all(model.local_type(g.prefix[t][-1])[0]<r for t in child)
                        for i,child in actions.items()):
            arms=[s for s in model.family if s!=R and s&R==s]
            if len(arms)<2 or sum(arms)!=R or any(s&t for j,s in enumerate(arms) for t in arms[j+1:]):
                raise UnresolvedBase(g.prefix[p])
            rates={s:min(q for i,q in enumerate(model.q) if s&(1<<i)) for s in arms}
            if list(rates.values()).count(r)!=1:raise AssertionError('A neutral star has one slow branch')
            a=min(rates.values());kap=lambda x:(1-x)/(r-x)
            return minimal([pay(p,lambda c:kap(a) if rates[c[-1]]==r else F(0)),
                            pay(p,lambda c:F(1) if rates[c[-1]]==r else kap(rates[c[-1]]))])
        candidates=[]
        for i,child in actions.items():
            q=model.q[i];types={t:model.local_type(g.prefix[t][-1]) for t in child}
            if q<r:target=(r,d);scale=(1-q)/(r-q)
            elif q==r and d>0 and all(h<(r,d) for h in types.values()):
                target=(r,d-1);scale=(1-r)/(r*d)
            else:continue
            rows=[zero]
            for t,h in types.items():
                if h==target:
                    rows=minimal([tuple(x+scale*y for x,y in zip(u,v)) for u in rows for v in visit(t)])
            candidates.extend(rows)
        assert candidates
        return minimal(candidates)
    rows=visit(0)
    v,mix,mu=model.tail.game.saddle(rows)
    assert max(sum(w*row[j] for w,row in zip(mix,rows)) for j in range(n))==v
    assert min(sum(x*y for x,y in zip(mu,row)) for row in rows)==v
    _,ext=model.values(mu);assert ext(0)==v
    return dict(value=str(v),prior=list(map(str,mu)),chain_order=g.chains,
                minimizing_weights=list(map(str,mix)),coefficient_rows=[list(map(str,row)) for row in rows])


def run(source,example=None):
    helper=load_module('coefficient_extension',Path(__file__).with_name('regularized.py'))
    tail=helper.load_tail(source)
    if example:
        d=json.loads(example.read_bytes())
        model=helper.Coefficients(d['members_as_masks'],d['root_as_mask'],d['probabilities'],tail)
        return leading_game(model)
    solved=gaps=0;ma=0
    for mask in range(1,128):
        family=[s for s in range(1,8) if mask>>(s-1)&1]
        for M in family:
            if any(s!=M and s&M==M for s in family):continue
            for q in ((F(1,3),F(1,2),F(3,4)),(F(1,2),F(1,3),F(1,2))):
                model=helper.Coefficients(family,M,q,tail)
                try:r=leading_game(model)
                except UnresolvedBase:gaps+=1;continue
                ma=max(ma,len(r['coefficient_rows']));solved+=1
    # Three overlapping critical endpoints below a slower root decision, then a disjoint fast coordinate.
    family=(1,2,4,3,5,6,7,8,15)
    mod=helper.Coefficients(family,15,(F(1,2),F(1,2),F(1,2),F(1,3)),tail)
    example=leading_game(mod)
    assert solved and gaps
    return dict(verified=True,certified_principal_games=solved,unresolved_principal_games=gaps,
                largest_three_label_row_count=ma,overlapping_instance=dict(family=family,root=15,
                     rates=['1/2','1/2','1/2','1/3'],degree=mod.local_type(15)[1],**example))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,default=Path(__file__).resolve().parent)
    p.add_argument('--instance',type=Path);p.add_argument('--write',type=Path);a=p.parse_args();r=run(a.source,a.instance)
    if a.write:a.write.write_text(json.dumps(r,indent=2)+'\n',encoding='utf8')
    print(json.dumps(r))
