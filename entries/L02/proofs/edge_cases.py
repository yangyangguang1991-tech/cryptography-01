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

costs = []
caps = (F(1, 2), 2, 2, F(1, 2))
for inner in product((0, 1), repeat=3):
    sides = (1,)+inner+(0,)
    cut = [i for i in range(4) if sides[i] > sides[i+1]]
    costs.append((sum(caps[i] for i in cut), bool(set(cut) & {1, 2})))
assert (2, True) in costs
assert min(c for c, internal in costs if internal) == 2
assert min(c for c, internal in costs) == F(1, 2)
result["cuts"] = len(costs)
result["minimum_cost"] = "1/2"
result["least_cost_crossing_internal_arcs"] = 2

print(json.dumps(result, sort_keys=True, indent=2))
