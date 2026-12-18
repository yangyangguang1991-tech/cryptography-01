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

# Compare cubes only after moving the two additive terms.
lo, hi = F(4142135, 10**7), F(4142136, 10**7)
assert (1+lo)**2 < 2 < (1+hi)**2
for k, w, direction in ((522, hi, -1), (523, lo, 1)):
    spare = w-F(76, k)-F(4, 300)
    gap = spare**3-27*F(13, k)**2
    assert spare > 0 and direction*gap > 0
    result["signed_cube_gap_at_"+str(k)] = str(gap)
bound = F(556793, 10**6)+F(443207, 523*10**6)
assert bound == F(145822973, 261500000) < 3*(1+lo)/4 - F(1, 2)
result["uniform_upper_at_523"] = str(bound)

print(json.dumps(result, sort_keys=True, indent=2))
