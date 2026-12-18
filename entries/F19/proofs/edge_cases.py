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

# Multiplication by a bit is zero or the identity. Addition is XOR.
for x, bit in product(range(8), (0,1)):
    joint = [(c, c ^ (x*bit)) for c in range(8)]
    assert all(c ^ p == bit*x for c, p in joint)
    for party in range(2):
        assert sorted(pair[party] for pair in joint) == list(range(8))
result["question_pairs"] = 16
result["win_probability"] = 1

print(json.dumps(result, sort_keys=True, indent=2))
