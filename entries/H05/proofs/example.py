"""H05 / Exact finite example for Cryptography, Volume I.

For two point masses, enumerate the ordered support inclusions. Check one-sample copying and the failure of mutual absolute continuity on the off-diagonal pairs.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
from itertools import product

laws = ((1,0),(0,1))
copy = ((1,0),(0,1))
support = [{j for j,w in enumerate(row) if w} for row in laws]
for law in laws:
    output = tuple(sum(law[i]*copy[i][j] for i in range(2)) for j in range(2))
    assert output==law
ordered = [(i,j) for i,j in product(range(2),repeat=2) if support[i]<=support[j]]
assert ordered==[(0,0),(1,1)] and support[0].isdisjoint(support[1])
result = dict(ordered_inclusions=ordered, samples=1, disjoint=True)

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
print(json.dumps(dict(entry="H05", verified=True, example=result), sort_keys=True))
