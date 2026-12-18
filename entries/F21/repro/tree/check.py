"""Exact checks of selectors, noisy search, transformation orbits and layer moments."""
from itertools import product, permutations, combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import comb,prod

def words(n):return product(range(2),repeat=n)
def msg(a,history):
    # The tested tree has speaker A,B,A. Both bits can affect later choices.
    if len(history)==0:return a[0]
    if len(history)==1:return a[history[0]]
    return a[history[1]]^history[0]
def visible(a,b,pad):
    sel={}
    actual={}
    for d in range(3):
        for path in words(d):
            h=tuple(path[t]^pad[path[:t]] for t in range(d))
            actual[path]=msg([a,b][d%2],h)
            sel[path]=actual[path]^pad[path]
    return sel
def follow(s):
    p=()
    for _ in range(3):p+=s[p],
    return p
def keys(s,pad,side):
    result={}
    for p in words(3):
        check=all(s[p[:j]]==p[j] for j in range(side,3,2))
        result[(p,0 if check else side+1)]=tuple(p[j]^pad[p[:j]] for j in range(3))
    return result
nodes=[q for k in range(3) for q in words(k)]
tests=0
for a in words(2):
    for b in words(2):
        h=()
        for j in range(3):h+=msg([a,b][j%2],h),
        dist=Counter()
        for mask in words(7):
            pad=dict(zip(nodes,mask))
            s=visible(a,b,pad)
            dist[tuple(s.values())]+=1
            A,B=keys(s,pad,0),keys(s,pad,1)
            key=follow(s),0
            assert set(A)&set(B)=={key} and A[key]==B[key]==h
            tests+=1
        assert len(dist)==128 and set(dist.values())=={1}
boxes=defaultdict(set)
for z in words(7):
    s=dict(zip(nodes,z))
    boxes[follow(s)].add(tuple(tuple(v for p,v in s.items() if len(p)%2==side) for side in (0,1)))
for rect in boxes.values():
    assert rect==set(product(*map(set,zip(*rect))))
print('masked trees',tests,'rectangles',len(boxes))

# A full search is a Markov chain conditional on the first differing bit.
# Prefix tests are deterministic on equality and have miss chance 1/32 otherwise.
def kernel(q,l,j):
    if q<j:return [(1,32)]
    if q>=l+1:return [(0,32)]
    return [(0,31),(1,1)]
def exact(l,j):
    h=l.bit_length()
    steps=4*(h+5)
    start=(1,2**h,0)
    v={start:1}
    for _ in range(steps):
        w=Counter()
        for (L,R,u),mass in v.items():
            m=(L+R)//2
            for (x,a),(y,b),(z,c) in product(*[kernel(q,l,j) for q in (L-1,R,m)]):
                if not x or y:
                    if u:dest=L,R,u-1
                    elif (L,R)==start[:2]:dest=start
                    else:
                        width=R-L+1
                        left=((L-1)//(2*width))*2*width+1
                        dest=left,left+2*width-1,0
                elif R==L:dest=L,R,u+1
                elif z:dest=m+1,R,0
                else:dest=L,m,0
                w[dest]+=mass*a*b*c
        v=w
    assert sum(v.values())==32**(3*steps)
    failure=F(sum(mass for (l0,r0,u),mass in v.items() if (l0,r0)!=(j,j)),sum(v.values()))
    assert failure<=2**h*F(3,4)**steps<=F(1,16)
    return failure
rates=[exact(l,j) for l in (1,2,3,7,8,16,31) for j in range(1,l+2)]
print('exact noisy searches',len(rates),'largest failure',float(max(rates)))

n=4
even=[t for t in words(n) if sum(t)%2==0]
for x,y in product(even,repeat=2):
    orbit=Counter()
    for mask in even:
        for perm in permutations(range(n)):
            vals=tuple(tuple(u[i]^mask[j] for j,i in enumerate(perm)) for u in (x,y))
            orbit[vals]+=1
    assert len(orbit)==len(even)*comb(n,sum(i!=j for i,j in zip(x,y)))
    assert len(set(orbit.values()))==1
print('uniform signed permutation orbits',len(even)**2)
fcount=0
for n in (4,8,12,16,20,24,28,32):
    for k in range(0,n+1,2):
        lams=[F(1),F(n-2*k,n)]
        for j in range(1,n//2):
            lams.append(((n-2*k)*lams[j]-j*lams[j-1])/(n-j))
        for j in range(n//2+1):
            z=sum((-1)**i*comb(k,i)*comb(n-k,j-i) for i in range(j+1))
            assert lams[j]==F(z,comb(n,j))
            fcount+=1
print('character comparisons with Krawtchouk sums',fcount)
print('PASS')
