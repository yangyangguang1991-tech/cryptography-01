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

half = F(1, 2)
def loss(t):
    weight = half if t == half else 1
    return -weight*t*(1-t)
assert loss(half) == -F(1, 8)
for j in range(3, 257):
    x = F(1, j)
    assert loss(half+x) == loss(half-x) == -F(1, 4)+x*x
result["midpoint_value"] = str(loss(half))
result["limiting_value"] = "-1/4"

print(json.dumps(result, sort_keys=True, indent=2))
