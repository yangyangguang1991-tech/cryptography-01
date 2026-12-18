"""operator checks. Run Python 3 without -O. All probabilities use exact arithmetic."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Assertions are required.")

r, m, d = 5, 3, 2
words = list(product(product(range(r), range(2)), repeat=m))
signs = list(product(range(2), repeat=r))
den = len(words)*len(signs)
records = defaultdict(list)


def play(x, s):
    # First question is I1. Ask I2 only after a positive first reply.
    (i,b), (j,c), (k,h) = x
    a = s[i]
    q = j if a else -1
    z = s[(i+1) % r] ^ (s[j] if a else 0)
    return (i,a,q,z), (0,a,z^b), (a^z^b^c^h)


for x, s in product(words, signs):
    t, oracles, acc = play(x,s)
    hits = [int(o ^ b ^ s[i] == 0) for (i,b),o in zip(x,oracles)]
    records[t].append((x,s,hits,acc))


def mass(p,h,n):
    return p**h * (1-p)**(n-h)


def bernstein(b,p):
    n = len(b)-1
    return sum(v*comb(n,i)*mass(p,i,n) for i,v in enumerate(b))


def elevate(b,h,l):
    # Add the reference likelihood 2^l p^h (1-p)^(l-h), raised to degree n.
    n = len(b)-1
    for i in range(n-l+1):
        b[h+i] += F((1 << l)*comb(n-l,i), den*comb(n,h+i))


full = [[F(0)]*(m+1) for _ in range(2)]
reduced = [[F(0)]*(d+1) for _ in range(2)]
good = 0
for t, rows in records.items():
    xs, ss = [{row[j] for row in rows} for j in (0,1)]
    assert len(rows) == len(xs)*len(ss)
    assert len(signs)//len(ss) in (2,4)
    # eta=1 gives 0.4 < theta < 0.6 for both possible posterior sizes.
    freq = Counter(i for x in xs for i in {a[0] for a in x})
    assert all(n == len(xs) or 5*n <= 2*len(xs) for n in freq.values())
    H = {i for i,n in freq.items() if n == len(xs)}
    assert H == {i for i in (t[0],t[2]) if i != -1}
    for x,s,hits,z in rows:
        elevate(full[z], sum(hits), m)
        if len(set(i for i,b in x)) < m:
            continue
        good += 1
        selected = [h for h,(i,_) in zip(hits,x) if i in H]
        assert len(selected) <= d
        elevate(reduced[z],sum(selected),len(selected))

assert all(x+y == 1 for x,y in zip(*full))
assert good == r*(r-1)*(r-2)*8*len(signs)
for p in (F(0),F(1,5),F(1,2),F(3,4),F(1)):
    # Direct sampling probabilities of each adaptive path.
    numerator = 0
    for rows in records.values():
        for x,s,_,z in rows:
            if not z:
                continue
            path = 1
            for (i,b),o in zip(x,play(x,s)[1]):
                path *= p if (b ^ o) == s[i] else 1-p
            numerator += path
    actual = F(numerator,len(signs)*r**m)
    assert actual == bernstein(full[1],p)
    assert all(0 <= bernstein(v,p) <= 1 for v in reduced)
print("paths",den,"transcripts",len(records),"good",good)
print("full",full)
print("reduced",reduced)
print("Exact checks passed.")


# Exact independent check of the two local projections and the weighted law.
L = 4
e = F(1,3)
ratio = (1+e)/(1-e)
normalizer = sum(ratio**(-i) for i in range(L))
prior = []
for i,sign in product(range(L),(-1,1)):
    prob = ratio**(-i)/(2*normalizer)
    weight = ratio**i * normalizer / L
    prior.append((prob,weight,sign,weight*(1+e*sign),weight*(1-e*sign)))
assert sum(row[0]*row[1] for row in prior) == 1
for column in (3,4):
    atoms = sorted(set(row[column] for row in prior))
    assert len(atoms) == L+1
    edge = 0
    for offset,atom in enumerate(atoms):
        rows = [row for row in prior if row[column] == atom]
        if offset in (0,L):
            edge += sum(row[0]*row[1] for row in rows)
        else:
            assert sum(row[0]*row[1]*row[2] for row in rows) == 0
    assert edge == F(1,L)

count = 0
for world in product(prior,repeat=3):
    W = [row[1] for row in world]
    S = [row[2] for row in world]
    D = abs(sum(W)/3-1)+abs(sum(w*h for w,h in zip(W,S))/3)
    for z in (F(-1), F(0), e, F(2,3), F(1)):
        laws, Z = [], []
        for side in (0,1):
            v = [w*(1+(-1)**side*z*h) for w,h in zip(W,S)]
            Z.append(sum(v)/3)
            law = [x/sum(v) for x in v] if sum(v) else [F(1,3)]*3
            assert all(3*z0*Z[-1] == x0 for z0,x0 in zip(law,v))
            if z == e:
                raw = [row[3+side] for row in world]
                assert law == [t/sum(raw) for t in raw]
            laws.append(law)
        tv = sum(abs(a-b) for a,b in zip(*laws))/2
        assert abs(tv-abs(z)) <= 2*D
        assert abs(Z[0]**2*Z[1]-1) <= (1+D)**3-1
        count += 1
print("Weighted cancellation and",count,"normalization cases passed.")
