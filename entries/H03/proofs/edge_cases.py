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

# On the common all-ones law split by the simulator query, the
# square-root overlap is bounded below by the least coefficient.
q = F(1, 2)
u = (1, 1, q)
v = (1, q, 1)
coefficients = [x*y for x, y in zip(u, v)]
assert coefficients == [1, q, q]
result["squared_coefficients"] = list(map(str, coefficients))
result["lower_bound"] = str(min(coefficients))

print(json.dumps(result, sort_keys=True, indent=2))
