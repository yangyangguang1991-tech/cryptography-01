"""Exact evaluation of the continuous extension of a hidden-chain leading coefficient."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
from importlib import util
from itertools import product, combinations
from math import factorial
from pathlib import Path
import json


def load_tail(folder):
    spec = util.spec_from_file_location('fixed_prior_tail', folder / 'tail-chains.py')
    module = util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Coefficients:
    def __init__(self, family, root, rates, tail):
        self.family = tuple(sorted(set(family)))
        self.q = tuple(map(F, rates))
        self.tail = tail
        self.game = tail.game.ChainGame(self.family, root, self.q)

    @lru_cache(None)
    def local_type(self, R):
        family = [s for s in self.family if s & R == s]
        minimum = {s:min(q for i,q in enumerate(self.q) if s & (1 << i)) for s in family}
        rate = max(minimum.values())
        degree = {}
        for s in sorted(family, key=int.bit_count):
            if minimum[s] != rate:
                continue
            costs = []
            for i, q in enumerate(self.q):
                if s & (1 << i) and q == rate:
                    costs.append(1 + max([-1] + [h for u,h in degree.items()
                                                if u & s == u and not (u & (1 << i))]))
            degree[s] = min(costs)
        return rate, max(degree.values())

    def values(self, weights):
        game = self.game
        weights = tuple(map(F, weights))
        @lru_cache(None)
        def actual(p):
            path = game.prefix[p]
            restricted = self.tail.game.ChainGame(self.family, path[-1], self.q)
            suffix = {game.chains[c][len(path)-1:]:weights[c] for c in game.ids[p]}
            assert set(suffix) == set(restricted.chains)
            rep, _ = self.tail.construct(restricted, [suffix[c] for c in restricted.chains])
            r, d = self.local_type(path[-1])
            assert not rep or max(rep) <= r
            assert len(rep.get(r, ())) <= d+1
            return self.tail.coeff(rep, r, d) / factorial(d)
        @lru_cache(None)
        def extended(p):
            r, d = self.local_type(game.prefix[p][-1])
            children = {i:[(t,*self.local_type(game.prefix[t][-1])) for t in child]
                        for i, child in game.actions[p].items()}
            if d == 0 and any(self.q[i]==r and all(s<r for _,s,_ in child)
                              for i,child in children.items()):
                return actual(p)
            candidates = []
            for i, child in children.items():
                q = self.q[i]
                if q < r:
                    candidates.append((1-q)/(r-q)*sum(extended(t) for t,s,h in child if (s,h)==(r,d)))
                if q==r and d and all((s,h)<(r,d) for _,s,h in child):
                    candidates.append((1-r)/(r*d)*sum(extended(t) for t,s,h in child if (s,h)==(r,d-1)))
            return min(candidates)
        return actual, extended


def sample_tests(tail):
    checks = full_count = jumps = branch_tests = interchange = 0
    all_rates = [(F(1,3),F(1,2),F(3,4)), (F(1,2),F(1,3),F(1,2)), (F(2,3),)*3]
    for mask in range(1,128):
        family = [s for s in range(1,8) if mask>>(s-1)&1]
        for root in family:
            if any(s!=root and s&root==root for s in family):
                continue
            for qs in all_rates:
                model=Coefficients(family,root,qs,tail)
                n=len(model.game.chains)
                for mu in ([F(2*j+1,n*n) for j in range(n)], [F(j==0) for j in range(n)]):
                    actual, ext = model.values(mu)
                    for p in range(len(model.game.prefix)):
                        c,e=actual(p),ext(p)
                        assert e>=c>=0
                        if all(mu[j]>0 for j in model.game.ids[p]):
                            assert e==c and c>0
                            full_count+=1
                        jumps+=int(e>c)
                        checks+=1
    def sorted_schedule(qs, mu, order):
        n=len(order); total=F(1); before=F(1)
        for idx in order:total*=qs[idx]
        for k, idx in enumerate(order):
            total+=before*(1-qs[idx])*sum(m*qs[j]**(n-k-1) for j,m in enumerate(mu) if j!=idx)
            before*=qs[idx]
        return total
    for qs in (all_rates[0],all_rates[1],all_rates[2],
               (F(1,3),F(2,5),F(3,5),F(2,3)),(F(1,4),F(3,4),F(1,4),F(3,4))):
        m=len(qs); root=(1<<m)-1; arms=tuple(1<<i for i in range(m))
        model=Coefficients(arms+(root,),root,qs,tail)
        assert all(chain==(root,arms[j]) for j,chain in enumerate(model.game.chains))
        r=max(qs); a=min(qs)
        for mu in ([F(1,m)]*m, [F(2*j+1,m*m) for j in range(m)], [F(j==0) for j in range(m)]):
            if a<r and qs.count(r)==1:
                x=mu[qs.index(r)]; k=lambda s:(1-s)/(r-s)
                expected=min(k(a)*x, x+sum(k(q)*mass for q,mass in zip(qs,mu) if q<r))
                act,ext=model.values(mu)
                assert act(0)==ext(0)==expected
                branch_tests+=1
            for length in (2,3,4):
                values=[]
                for seq in product(range(m), repeat=length):
                    score=sorted_schedule(qs,mu,seq)
                    sortscore=sorted_schedule(qs,mu,sorted(seq,key=lambda j:qs[j]))
                    assert sortscore<=score
                    values.append(sortscore);interchange+=1
                assert min(values)==model.game.best(mu,length,False)
        if a<r and qs.count(r)==1:
            b=sorted(qs)[-2]; k=lambda s:(1-s)/(r-s)
            x=k(b)/(k(a)+k(b)-1)
            prior=[F(0)]*m;prior[qs.index(r)]=x;prior[qs.index(b)]=1-x
            _,ext=model.values(prior);assert ext(0)==k(a)*k(b)/(k(a)+k(b)-1)
            branch_tests+=1
        if a<r and qs.count(r)>1:
            prior=[F(q==r,qs.count(r)) for q in qs]
            actual,ext=model.values(prior)
            assert actual(0)==ext(0)==(1-a)/(r-a)
            prior=[F(j==qs.index(r)) for j in range(m)]
            actual,ext=model.values(prior)
            assert actual(0)==1 and ext(0)==(1-a)/(r-a)
            branch_tests+=2
    assert jumps>0
    return dict(verified=True,three_label_families=127,local_comparisons=checks,
                full_support_equalities=full_count,strict_boundary_jumps=jumps,
                explicit_branch_coefficients=branch_tests,exact_schedule_comparisons=interchange)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,default=Path(__file__).resolve().parent)
    p.add_argument('--instance',type=Path)
    p.add_argument('--write',type=Path)
    args=p.parse_args()
    tail=load_tail(args.source)
    if args.instance:
        data=json.loads(args.instance.read_bytes())
        model=Coefficients(data['members_as_masks'],data['root_as_mask'],data['probabilities'],tail)
        mu=list(map(F,data['weights_in_chain_order']))
        assert len(mu)==len(model.game.chains) and min(mu)>=0 and sum(mu)==1
        a,e=model.values(mu);r,d=model.local_type(model.game.prefix[0][-1])
        result=dict(chains=model.game.chains,rate=str(r),degree=d,fixed_prior=str(a(0)),continuous_extension=str(e(0)))
    else:
        result=sample_tests(tail)
    if args.write:
        args.write.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))
