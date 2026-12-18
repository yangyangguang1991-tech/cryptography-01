"""Sturm isolation for the published envelope rows and a direct face sum for B."""
import json
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

HERE=Path(__file__).resolve().parent.parent

def trim(p):
    while p and p[-1]==0: p.pop()
    return p

def val(p,t):
    s=0
    for a in reversed(p): s=s*t+a
    return s

def sequence(row):
    p=trim(list(map(F,row)))
    assert p
    while p[0]==0: p.pop(0)
    while val(p,1)==0:
        q=[-p[0]]
        for a in p[1:-1]: q.append(q[-1]-a)
        assert q[-1]==p[-1]
        p=q
    chain=[p]
    q=[k*p[k] for k in range(1,len(p))]
    while q:
        chain.append(q)
        r=p[:]
        while len(r)>=len(q):
            f=r[-1]/q[-1]
            for k in range(1,len(q)+1): r[-k]-=f*q[-k]
            trim(r)
        p,q=q,[-x for x in r]
    return chain

def isolate(row):
    chain=sequence(row)
    def v(t):
        vals=[val(p,t) for p in chain]
        signs=[x>0 for x in vals if x]
        return sum(x!=y for x,y in zip(signs,signs[1:]))
    def bisect(a,b):
        n=v(a)-v(b)
        if n==0: return []
        if n==1 and b-a<F(1,10**10): return [(a,b)]
        t=(a+b)/2
        while val(chain[0],t)==0: t=(a+t)/2
        return bisect(a,t)+bisect(t,b)
    return bisect(F(0),F(1))

def faces():
    weights=(9,8,7,6,6,5,4,4)
    f=[1 if 2*sum(w for i,w in enumerate(weights) if (x>>i)&1)>sum(weights) else -1 for x in range(256)]
    assert sum(f)==0
    coeff=[0]*9
    for mask in range(256):
        sums=[0]*256
        for x,y in enumerate(f): sums[x&mask]+=y
        coeff[mask.bit_count()]+=sum(map(abs,sums))
    return coeff

def verify(rows):
    print("Dimension",len(rows[0])-1)
    roots=[]
    for i,j in combinations(range(len(rows)),2):
        for a,b in isolate([x-y for x,y in zip(rows[i],rows[j])]):
            roots.append((a,b,i,j))
    roots.sort()
    seen=set()
    for u,v in zip([(None,F(0))]+roots,roots+[(F(1),None)]):
        assert u[1]<v[0]
        t=(u[1]+v[0])/2
        scores=[val(row,t) for row in rows]
        assert scores.count(max(scores))==1
        w=scores.index(max(scores))
        seen.add(w)
        print("Open cell witnessed at x =",t,"winner (1-based)",w+1)
        if v[0]<1: print("Root",v[2]+1,v[3]+1,"x in",v[0],v[1],"p in",v[0]/(1+v[0]),v[1]/(1+v[1]))
    assert seen==set(range(len(rows)))

if __name__=="__main__":
    if not __debug__: raise SystemExit("Enable assertions")
    seven=json.loads((HERE/"seven/erasure-envelope.json").read_text("utf8"))[-1]
    eight=json.loads((HERE/"eight/erasure-eight.json").read_text("utf8"))
    rows=[r["a"] for r in eight["degree_eight_envelope"]]
    assert faces()==rows[1]
    print("B by direct summation",rows[1])
    verify(seven["coefficients"])
    verify(rows)
    print("PASS")
