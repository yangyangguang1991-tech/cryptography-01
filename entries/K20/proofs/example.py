"""K20 / Exact finite example for Cryptography, Volume I.

Reconstruct the four-letter source at parameter one half, condition on each Eve label, and compute the one-site harmonic expectation outside the theorem's range.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
from fractions import Fraction as F
from collections import defaultdict
from itertools import product

x = F(1,2)
values = (1,1,2,2)
groups = defaultdict(list)
for i,j in product(range(4),repeat=2):
    if i<2 and j<2:
        label, weight = i^j, 1
    elif (i<2)!=(j<2):
        label, weight = (i,j), x
    elif i==j:
        label, weight = i-2, 2
    else:
        continue
    groups[label].append((F(weight)/(8*(1+x)), values[i], values[j]))
law = defaultdict(F)
for cells in groups.values():
    p = sum(w for w,f,g in cells)
    a = sum(w*(f+g) for w,f,g in cells)/p
    b = sum(w*f*g for w,f,g in cells)/p
    law[a*a/(4*b)] += p
assert law == {F(9,10):F(2,3), F(9,8):F(1,3)}
mean = sum(h*p for h,p in law.items())
assert mean == F(39,40) < 1
result = dict(label_count=len(groups), mean=str(mean))

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
print(json.dumps(dict(entry="K20", verified=True, example=result), sort_keys=True))
