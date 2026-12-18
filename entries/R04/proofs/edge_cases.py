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

def law(x):
    return tuple(F(j, 2*(1+x)) for j in (1, x, x, 1))
assert law(0) == (F(1, 2), 0, 0, F(1, 2))
assert law(1) == (F(1, 4),)*4
result["matched_probability_at_zero"] = 1
result["independent_at_one"] = True

print(json.dumps(result, sort_keys=True, indent=2))
