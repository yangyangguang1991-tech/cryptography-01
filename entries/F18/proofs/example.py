"""F18 / Exact finite example for Cryptography, Volume I.

Enumerate ternary faces on the constrained coordinates for one to three disjoint equality pairs. Unconstrained coordinates contribute a factor of one to success.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
from itertools import product
from fractions import Fraction as F

result = []
for r in range(1,4):
    m = 6*r
    words = [x for x in product((0,1),repeat=2*r) if x[::2]==x[1::2]]
    size = len(words)*2**(m-2*r)
    assert size == 2**(m-r)
    # -1 denotes a free coordinate. The three letters are equiprobable.
    hits = 0
    for face in product((-1,0,1),repeat=2*r):
        hits += any(all(a==-1 or a==b for a,b in zip(face,x)) for x in words)
    value = F(hits,3**(2*r))
    assert value == F(7,9)**r
    result.append(dict(dimension=m, cardinality=size, success=str(value)))

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
print(json.dumps(dict(entry="F18", verified=True, example=result), sort_keys=True))
