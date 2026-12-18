"""Exact LSSD witnesses from a compact network, an independent exhaustive solver and explicit NS boxes."""
from argparse import ArgumentParser
from collections import defaultdict, deque
from fractions import Fraction
from itertools import product
import json, random
from pathlib import Path

def network(atoms):
    # Input masses are integers. A path crosses exactly one shared observation.
    graph=defaultdict(dict)
    def arc(a,b,c):
        assert b not in graph[a]
        graph[a][b]=c
        graph[b][a]=0
    src,snk=('src',),('snk',)
    tot=sum(w for s,a,w in atoms)
    for i,(s,a,w) in enumerate(atoms):
        v=('a',i)
        arc(src,v,w) if s else arc(v,snk,w)
        for j,x in enumerate(a):
            h=('h',j,x)
            arc(v,h,tot+1) if s else arc(h,v,tot+1)
    flow=0
    while True:
        parent={src:None}; queue=deque([src])
        while queue and snk not in parent:
            v=queue.popleft()
            for u,c in graph[v].items():
                if c>0 and u not in parent:
                    parent[u]=v;queue.append(u)
        if snk not in parent:break
        path=[];v=snk
        while v!=src:
            u=parent[v];path.append((u,v));v=u
        delta=min(graph[u][v] for u,v in path)
        for u,v in path:graph[u][v]-=delta;graph[v][u]+=delta
        flow+=delta
    won=[i for i,(s,a,w) in enumerate(atoms) if (('a',i) in parent)==bool(s)]
    local={}
    for i in won:
        s,a,_=atoms[i]
        for j,x in enumerate(a):
            assert local.setdefault((j,x),s)==s
    attained=sum(w for s,a,w in atoms if all(local.get((j,x),0)==s for j,x in enumerate(a)))
    assert attained==tot-flow==sum(atoms[i][2] for i in won)
    dual=[];used=[0]*len(atoms)
    for h,adj in graph.items():
        if h[0]!='h':continue
        _,j,x=h
        left=[[v[1],c] for v,c in adj.items() if atoms[v[1]][0] and c>0]
        right=[[v[1],graph[v][h]] for v in adj if not atoms[v[1]][0] and graph[v][h]>0]
        while left and right:
            i,l=left[-1];k,r=right[-1];weight=min(l,r)
            dual.append((i,k,j,weight));left[-1][1]-=weight;right[-1][1]-=weight
            if not left[-1][1]:left.pop()
            if not right[-1][1]:right.pop()
        assert not left and not right
    # Independently validate from input atoms alone: each weighted inequality
    # success[i]+success[k]<=1 follows from the same observer's marginal.
    for i,k,j,weight in dual:
        s,a,w=atoms[i];t,b,v=atoms[k]
        assert s!=t and a[j]==b[j] and weight>0
        used[i]+=weight;used[k]+=weight
    assert all(u<=atom[2] for u,atom in zip(used,atoms))
    upper=sum(atom[2]-u for atom,u in zip(atoms,used))+sum(row[3] for row in dual)
    assert upper==attained and sum(row[3] for row in dual)==flow
    return attained,dual,sorted(won)

def exhaustive(atoms,dims):
    # Build the truth set for each individual decoder, independently of the network.
    by_player=[]
    for j,d in enumerate(dims):
        by_player.append([sum(1<<i for i,(s,a,w) in enumerate(atoms) if (f>>a[j])&1==s)
                          for f in range(1<<d)])
    weights=[e[2] for e in atoms];cache={0:0}
    def mass(mask):
        if mask not in cache:
            low=mask&-mask;cache[mask]=weights[low.bit_length()-1]+mass(mask-low)
        return cache[mask]
    def walk(j,mask):
        if j==len(dims):return mass(mask)
        return max(walk(j+1,mask&other) for other in by_player[j])
    return walk(0,(1<<len(atoms))-1)
def random_game(dims,rng):
    a=[(s,x,rng.choice((0,0,1,2,3,5,8,13))) for s in (0,1)
       for x in product(*(range(d) for d in dims))]
    return [e for e in a if e[2]] or [(0,tuple(0 for _ in dims),1)]
def direct_box(m,dims,rng):
    observations=list(product(*(range(d) for d in dims)));outputs=list(product((0,1),repeat=m))
    strategy=[{(j,x):rng.randrange(2) for j,d in enumerate(dims) for x in range(d)} for _ in range(2)]
    masses=[rng.randrange(1,7),rng.randrange(1,7),rng.randrange(3,10)]
    table={}
    for a in observations:
        parity=rng.randrange(2)
        table[a]={b:sum(masses[t]*(1<<(m-1)) for t in (0,1) if all(b[j]==strategy[t][j,a[j]] for j in range(m)))+
                  masses[2]*(sum(b)%2==parity) for b in outputs}
    den=sum(masses)*(1<<(m-1))
    # Check full marginal constraints explicitly, then both diagonal events pointwise.
    reference={};checks=0
    for mask in range(1<<m):
        indices=[j for j in range(m) if mask>>j&1]
        for a,row in table.items():
            assert sum(row.values())==den
            marginal=defaultdict(int)
            for b,z in row.items():marginal[tuple(b[j] for j in indices)]+=z
            ident=(mask,tuple(a[j] for j in indices))
            assert reference.setdefault(ident,dict(marginal))==dict(marginal)
    for a,row in table.items():
        levels=[reference[1<<j,(a[j],)][(1,)] for j in range(m)]
        seen=[sum(all(int(u<t)==s for t in levels) for u in range(den)) for s in (0,1)]
        assert seen==[den-max(levels),min(levels)]
        for s in (0,1):
            assert seen[s]>=row[(s,)*m];checks+=1
    return checks

def xor_game(first,second,dims):
    masses=defaultdict(int)
    for s,a,w in first:
        for t,b,v in second:
            masses[s^t,tuple(x*d+y for x,d,y in zip(a,dims,b))]+=w*v
    return [(s,a,w) for (s,a),w in masses.items()]

def main():
    rng=random.Random(614729)
    dimslist=[(1,),(3,),(2,2),(2,3),(3,3),(2,1,3),(2,2,2),(2,2,2,2),(2,)*5,(2,)*6,(2,)*7]
    num=pairs=det=0;example=None
    for dims in dimslist:
        for _ in range(6 if len(dims)<=5 else 2):
            atoms=random_game(dims,rng)
            val,cert,won=network(atoms)
            assert val==exhaustive(atoms,dims)
            if dims==(2,1,3) and example is None:
                example=dict(atoms=atoms,deterministic_won=won,objective=val,conflict_pair_witnesses=cert)
            num+=1;pairs+=len(cert);det+=1<<sum(dims)
    pointwise=sum(direct_box(len(dims),dims,rng) for dims in [(2,2),(3,2,1),(2,2,2),(2,2,2,2)] for _ in range(15))
    xor=0;strict=0
    for m in (1,2,3):
        dims=(2,)*m
        for _ in range(12):
            # Use independently generated blocks, with arbitrary within-block correlations.
            a,b=random_game(dims,rng),random_game(dims,rng)
            ab=xor_game(a,b,dims)
            va,vb,vab=map(lambda g:network(g)[0],(a,b,ab))
            assert vab==exhaustive(ab,(4,)*m)
            na,nb=sum(e[2] for e in a),sum(e[2] for e in b)
            lhs=2*vab-na*nb;rhs=(2*va-na)*(2*vb-nb)
            assert lhs<=rhs;strict+=lhs<rhs;xor+=1
    equality=0
    for m in (2,3,4):
        for a,b in product(range(1,6),repeat=2):
            games=[[(s,(s^e,)*m,w) for s in (0,1) for e,w in ((0,5+c),(1,5-c)) if w] for c in (a,b)]
            g=xor_game(*games,(2,)*m)
            assert Fraction(2*network(g)[0],sum(w for s,x,w in g))-1==Fraction(a*b,25)
            equality+=1
    obj=dict(verified=True,weighted_instances=num,enumerated_deterministic_profiles=det,
             independently_certified_dual_pairs=pairs,pointwise_box_inequalities=pointwise,
             largest_player_count=7,random_xor_products=xor,strict_xor_products=strict,
             sharp_common_observation_examples=equality,example=example)
    p=ArgumentParser();p.add_argument('--write',type=Path);args=p.parse_args()
    data=json.dumps(obj,indent=2)+'\n'
    if args.write:args.write.write_text(data,encoding='utf8')
    print(json.dumps({k:v for k,v in obj.items() if k!='example'}))
if __name__=='__main__':main()
