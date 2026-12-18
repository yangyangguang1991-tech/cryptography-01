"""L04 / Exact finite example for Cryptography, Volume I.

Both players observe the same fair bit, independent of a fair target sign. Enumerate up to five copies and maximize unanimous success at each observed string of the disconnected example.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
from fractions import Fraction as F
from itertools import product
from collections import Counter

result = []
for n in range(1,6):
    # Each observation vector is one connected component. Local inputs
    # on distinct components are disjoint, so decisions separate.
    hist = Counter()
    for obs in product((0,1),repeat=n):
        for secrets in product((0,1),repeat=n):
            hist[obs,sum(secrets)%2] += 1
    value = F()
    for obs in product((0,1),repeat=n):
        assert hist[obs,0]==hist[obs,1]
        value += F(max(hist[obs,b] for b in (0,1)),4**n)
    assert value == F(1,2)
    result.append(dict(copies=n,components=2**n,success=str(value)))

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
print(json.dumps(dict(entry="L04", verified=True, example=result), sort_keys=True))
