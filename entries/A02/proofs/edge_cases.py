"""Exact checks of selected examples. Run with Python 3.11 or later.
The adjacent JSON file records the expected values. The calculations below
do not use that file as input. They test finite consequences only.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable assertions by omitting -O.")

result = {}

def chi(s, x):
    return (-1)**((s & x).bit_count())

law = {}
for x in range(8):
    mean = F(sum(chi(s, x) for s in range(1, 8)), 7)
    for s in range(1, 8):
        bias = F(7, 8)*(chi(s, x)-mean)
        assert abs(bias) <= 1
        for e in (-1, 1):
            law[x, s, e] = (1 + e*bias)/112
assert sum(law.values()) == 1
for x, s, e in law:
    assert sum(law[x, s, i] for i in (-1, 1)) == F(1, 56)
    assert sum(law[i, s, e] for i in range(8)) == F(1, 14)
    assert sum(law[x, i, e] for i in range(1, 8)) == F(1, 16)
distance = sum(abs(sum(chi(s, x)*law[x, s, e] for x in range(8)))
               for s, e in product(range(1, 8), (-1, 1)))/2
assert distance == F(3, 8)
result["pairwise_independent"] = True
result["guessing_probability_before_seed"] = "1/8"
result["distance_after_seed"] = str(distance)

print(json.dumps(result, sort_keys=True, indent=2))
