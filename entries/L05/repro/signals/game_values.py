"""Integer cut formulation for binary simultaneous guessing on explicitly listed source tables."""
from collections import defaultdict,deque
from fractions import Fraction
from itertools import product

def game_value(weights):
    data=[(s,a,w) for (s,a),w in weights.items() if w]
    tot=sum(w for s,a,w in data)
    observations={(j,x) for s,a,w in data for j,x in enumerate(a)}
    labels={x:k+2+len(data) for k,x in enumerate(sorted(observations))}
    graph=[[] for _ in range(2+len(data)+len(labels))]
    def add(u,v,z):
        graph[u].append([v,len(graph[v]),z])
        graph[v].append([u,len(graph[u])-1,0])
    for i,(s,a,w) in enumerate(data,2):
        if s:add(0,i,w)
        else:add(i,1,w)
        for j,x in enumerate(a):
            v=labels[j,x]
            if s:add(i,v,tot+1)
            else:add(v,i,tot+1)
    flow=0
    while True:
        level=[-1]*len(graph);level[0]=0;todo=deque([0])
        while todo:
            u=todo.popleft()
            for v,rev,z in graph[u]:
                if z and level[v]<0:level[v]=level[u]+1;todo.append(v)
        if level[1]<0:break
        pos=[0]*len(graph)
        def push(u,bound):
            if u==1:return bound
            while pos[u]<len(graph[u]):
                e=graph[u][pos[u]];v,rev,z=e
                if z and level[v]==level[u]+1:
                    amt=push(v,min(z,bound))
                    if amt:e[2]-=amt;graph[v][rev][2]+=amt;return amt
                pos[u]+=1
            return 0
        while True:
            f=push(0,tot)
            if not f:break
            flow+=f
    # Read a deterministic strategy from the final cut and directly evaluate it.
    won=sum(w for s,a,w in data if all((level[labels[j,x]]>=0)==bool(s) for j,x in enumerate(a)))
    assert won==tot-flow
    return Fraction(won,tot)

def xor_product(a,b,base):
    result=defaultdict(int)
    for (s,x),w in a.items():
        for (t,y),v in b.items():
            result[s^t,tuple(k*base[j]+l for j,(k,l) in enumerate(zip(x,y)))]+=w*v
    return result

def exhaustive_two(weights):
    first=max(x[0] for s,x in weights)+1
    second=max(x[1] for s,x in weights)+1
    best=0
    for f in range(1<<first):
        z=[[0,0] for _ in range(second)]
        for (s,(x,y)),w in weights.items():
            if (f>>x)&1==s:z[y][s]+=w
        best=max(best,sum(max(row) for row in z))
    return Fraction(best,sum(weights.values()))
