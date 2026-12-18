"""Exact overlap and distance-count identities in the repetition proof."""
from itertools import product
from math import comb
def times(a,b):
    return [[sum(u*v for u,v in zip(r,c)) for c in zip(*b)] for r in a]
def twice(i,s):
    a=[[int(u==v) for v in range(4)] for u in range(4)]
    for x in range(4):
        y,b=[(x,(-1)**(x>>1)),(x^2,(-1)**(x&1)),(x^3,1)][i]
        a[y][x]+=s*b
    return a
for i,j in product(range(3),repeat=2):
    if i==j:continue
    for s,t in product((-1,1),repeat=2):
        a,b=twice(i,s),twice(j,t)
        assert times(times(a,b),a)==[[2*u for u in row]for row in a]
for n in range(1,10):
    counts=[0]*(n+1)
    for w in product(range(3),repeat=n):
        counts[sum(t!=0 for t in w)]+=1
    assert counts==[comb(n,h)*2**h for h in range(n+1)]
print("All distinct-question signed overlaps and ternary distance profiles through length nine passed.")
