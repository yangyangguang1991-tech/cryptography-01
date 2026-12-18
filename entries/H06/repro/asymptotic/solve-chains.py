"""Exact hidden-chain game by a posterior dynamic program and generation of minimizing policies."""
from argparse import ArgumentParser
from fractions import Fraction as F
from functools import lru_cache
from math import lcm
from pathlib import Path
import json

def saddle(rows):
    """Solve the current finite game, with exact simplex certificates for both players."""
    n=len(rows);m=len(rows[0])
    table=[[1+F(rows[a][c]) for a in range(n)]+[F(j==c) for j in range(m)]+[F(1)] for c in range(m)]
    table.append([-F(1)]*n+[F(0)]*(m+1))
    basis=list(range(n,n+m))
    while True:
        k=next((k for k,x in enumerate(table[-1][:-1]) if x<0),None)
        if k is None:break
        i=min((i for i in range(m) if table[i][k]>0),key=lambda j:(table[j][-1]/table[j][k],basis[j]))
        t=table[i][k];table[i]=[x/t for x in table[i]]
        for j in range(m+1):
            f=table[j][k]
            if j!=i and f:table[j]=[x-f*y for x,y in zip(table[j],table[i])]
        basis[i]=k
    scale=table[-1][-1];x=[F(0)]*n
    for i,k in enumerate(basis):
        if k<n:x[k]=table[i][-1]/scale
    y=[a/scale for a in table[-1][n:n+m]]
    value=1/scale-1
    assert min(x+y)>=0 and sum(x)==sum(y)==1
    assert max(sum(h*rows[a][c] for a,h in enumerate(x)) for c in range(m))==value
    assert min(sum(h*row[c] for c,h in enumerate(y)) for row in rows)==value
    return value,x,y

class ChainGame:
    def __init__(self, family, root, probabilities):
        self.q=tuple(map(F,probabilities));self.m=len(self.q)
        self.den=lcm(*(x.denominator for x in self.q))
        self.one=[int(x*self.den) for x in self.q]
        members=tuple(s for s in family if s&root==s)
        def descend(path):
            proper=[s for s in members if s!=path[-1] and s&path[-1]==s]
            child=[s for s in proper if not any(s!=u and s&u==s for u in proper)]
            if not child:yield path
            for s in child:yield from descend(path+(s,))
        self.chains=list(descend((root,)))
        self.prefix=sorted({c[:j] for c in self.chains for j in range(1,len(c)+1)})
        pid={p:k for k,p in enumerate(self.prefix)}
        self.ids=[];self.actions=[];self.column_next=[]
        for p,path in enumerate(self.prefix):
            ids=[j for j,c in enumerate(self.chains) if c[:len(path)]==path]
            self.ids.append(ids);actions={};column_next={}
            for i in range(self.m):
                if not path[-1]&1<<i:continue
                dest={}
                for c in ids:
                    chain=self.chains[c]
                    k=next((k for k in range(len(path),len(chain)) if not chain[k]&1<<i),None)
                    dest[c]=pid[chain[:k+1]] if k is not None else -1
                actions[i]=tuple(sorted(set(dest.values())-{-1}))
                column_next[i]=dest
            self.actions.append(actions);self.column_next.append(column_next)
    def best(self, mu, v, want_payoffs=True):
        massden=lcm(*(F(x).denominator for x in mu))
        init=[int(F(x)*massden) for x in mu]
        current=[sum(init[c] for c in ids) for ids in self.ids]
        strategy=[]
        for _ in range(v):
            policy=[];scores=[]
            for p,actions in enumerate(self.actions):
                score,i=min((self.one[i]*current[p]+(self.den-self.one[i])*sum(current[z] for z in children),i)
                            for i,children in actions.items())
                policy.append(i);scores.append(score)
            strategy.append(policy);current=scores
        value=F(current[0],massden*self.den**v)
        if not want_payoffs:return value
        result=self.policy_payoffs(strategy)
        assert sum(F(h)*z for h,z in zip(mu,result))==value
        return value,result,strategy
    def policy_payoffs(self, strategy):
        result=[]
        for c,chain in enumerate(self.chains):
            visited=[p for p,ids in enumerate(self.ids) if c in ids]
            prev={p:1 for p in visited}
            for policy in strategy:
                new={}
                for p in visited:
                    i=policy[p];z=self.column_next[p][i][c]
                    new[p]=self.one[i]*prev[p]+(self.den-self.one[i])*prev.get(z,0)
                prev=new
            result.append(F(prev[0],self.den**len(strategy)))
        return tuple(result)
    def solve(self, v):
        n=len(self.chains);_,first,policy=self.best([F(1,n)]*n,v)
        rows=[first];policies=[policy]
        while True:
            upper,x,mu=saddle(rows)
            lower,response,policy=self.best(mu,v)
            if lower==upper:break
            assert lower<upper and response not in rows
            rows.append(response);policies.append(policy)
        mix=[(a,policies[j]) for j,a in enumerate(x) if a]
        assert max(sum(a*self.policy_payoffs(p)[j] for a,p in mix) for j in range(n))==upper
        return upper,dict(value=str(upper),chain_count=n,prefix_count=len(self.prefix),generated_rows=len(rows),
                          chains=[list(c) for c in self.chains],prefixes=[list(p) for p in self.prefix],
                          maximizing_weights=list(map(str,mu)),
                          minimizing_policies=[dict(weight=str(a),query_by_remaining_time_and_prefix=p) for a,p in mix])

def solve_instance(req):
    rates=req['background_one_probabilities'];v=req['verifier_queries']
    if not isinstance(rates,list) or not rates or type(v) is not int or v<0:raise ValueError('Empty probabilities or invalid budget.')
    if not all(type(x) in (str,int) for x in rates):raise ValueError('Specify exact rational probabilities as strings.')
    qs=tuple(map(F,rates))
    if not all(0<q<1 for q in qs):raise ValueError('Each probability belongs to (0,1).')
    fam=set()
    if not isinstance(req['positive_sets'],list):raise ValueError('Use a list of nonempty positive sets.')
    for row in req['positive_sets']:
        if not isinstance(row,list) or not row or not all(type(x) is int and 1<=x<=len(qs) for x in row):raise ValueError('Invalid label.')
        fam.add(sum(1<<(i-1) for i in set(row)))
    if not fam:raise ValueError('Empty positive family.')
    top=[s for s in sorted(fam) if not any(s!=u and s&u==s for u in fam)]
    res=[ChainGame(sorted(fam),s,qs).solve(v) for s in top]
    return dict(exact_value=str(max(z[0] for z in res)),principal_games=[dict(root=s,**z[1]) for s,z in zip(top,res)],
                encoding='Set labels start at 1 and are encoded as bit masks. Policy entries are zero-based label indices. Time rows start with one remaining query.')
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--instance',type=Path,required=True);p.add_argument('--write',type=Path)
    a=p.parse_args();result=solve_instance(json.loads(a.instance.read_bytes()))
    if a.write:a.write.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(exact_value=result['exact_value'],generated_rows=[s['generated_rows'] for s in result['principal_games']])))
