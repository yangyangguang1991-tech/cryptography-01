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

x, y = F(2), F(1, 2)
assert (x+y)/2 == F(5, 4) and x*y == 1
r = F(31, 32)
det = (1+2*r**5)*(1+r**5)-6*r**6
gap = 4*(1-r**10)-6*(1-r**6)
assert det > 0 and gap > 0
for bits in product((0, 1), repeat=5):
    t = sum(bits[:3])-sum(bits[3:])
    assert t*(1-t) <= 0
result["cut_gap"] = str(gap)
result["mean_block_determinant"] = str(det)

print(json.dumps(result, sort_keys=True, indent=2))
