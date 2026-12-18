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

# The two players observe complementary bits. The target agrees
# with the first bit independently with probability 3/4.
rows = [(j, 1-j, s, F(3 if s == j else 1, 8)) for j,s in product(range(2), repeat=2)]
def value(tag):
    signed = Counter()
    for j, k, s, p in rows:
        signed[tag(j,k)] += (-1)**s*p
    return (1+sum(map(abs, signed.values()))**6)/2

correct = value(lambda j,k: ((0,j),(1,k)))
merged = value(lambda j,k: tuple(sorted((j,k))))
assert correct == F(65, 128) and merged == F(1, 2)
result["labelled"] = str(correct)
result["merged"] = str(merged)

print(json.dumps(result, sort_keys=True, indent=2))
