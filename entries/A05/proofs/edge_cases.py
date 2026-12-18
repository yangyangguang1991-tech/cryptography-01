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

def difference(p):
    x = p/(1-p)
    return (1-p)**8*4*x*x*(1-6*x*x+2*x**4)/256
assert difference(F(1, 503)) > 0
assert difference(F(1, 2)) == -F(3, 16384)
result["bias_difference_at_one_half"] = str(difference(F(1, 2)))
result["success_difference_at_one_half"] = str(difference(F(1, 2))/2)

print(json.dumps(result, sort_keys=True, indent=2))
