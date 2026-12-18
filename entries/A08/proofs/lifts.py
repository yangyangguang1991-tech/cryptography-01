"""Check the lift coefficients for twenty threshold functions and sixty exact erasure comparisons.
Cryptography, Volume I. MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
if not __debug__:
    raise SystemExit("Enable Python assertions.")

from fractions import Fraction as Q
from itertools import product
from collections import Counter

def cube(n):
    return list(product([-1, 1], repeat=n))

def linear(a, x):
    return sum(s*t for s, t in zip(a, x))

def coefficients(f):
    n = len(next(iter(f)))
    return [Q(sum(x[i]*v for x, v in f.items()), len(f)) for i in range(n)]

def comparison(g, p):
    # Reveal a set M. Optimize the decision independently on each fibre.
    n = len(next(iter(g)))
    erase = 0
    for m in range(1 << n):
        counts = Counter()
        for x, sign in g.items():
            counts[tuple(x[j] for j in range(n) if (m >> j) & 1)] += sign
        k = m.bit_count()
        erase += sum(abs(z) for z in counts.values()) * p**k * (1-p)**(n-k)
    # Independently sum probability of opposite signs after bit flips.
    hist = Counter(sum(s != t for s, t in zip(x, y))
                   for x, a in g.items() for y, b in g.items() if a != b)
    disagree = sum(k * p**j * (1-p)**(n-j) for j, k in hist.items())
    assert erase == disagree
    return str(erase / len(g))

tests = []
for a in ((1, 2), (1, -2, 3), (3, 0, 1, -1), (1, 2, 3, 4, -5)):
    n = len(a)
    cuts = sorted({linear(a, x) for x in cube(n)})
    cuts = (cuts + [cuts[-1] + 1]) if n == 2 else cuts[len(cuts)//2-2:len(cuts)//2+3]
    assert len(cuts) == 5
    for t in cuts:
        f = {x: 1 if linear(a, x) >= t else -1 for x in cube(n)}
        b = (*[2*w for w in a], 1-2*t) + (0,)*(n % 2)
        assert len(b) % 2 == 1
        g = {}
        for x in cube(len(b)):
            score = linear(b, x)
            assert score % 2 == 1
            g[x] = 1 if score > 0 else -1
            assert g[x] == x[n]*f[tuple(x[n]*z for z in x[:n])]
        assert sum(g.values()) == 0
        assert coefficients(g) == coefficients(f)+[Q(sum(f.values()), len(f))]+[0]*(n%2)
        tests.append([a, t, [comparison(g, p) for p in (Q(1,11), Q(1,4), Q(4,9))]])
assert len(tests) == 20 and sum(len(z[2]) for z in tests) == 60
print(json.dumps(dict(verified=True, lifts=20, comparisons=60, tests=tests)))
