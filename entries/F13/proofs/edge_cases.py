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

# The polynomial x^3+x+1 gives the basis (1,x,x^2) over the binary field.
def mul(a, b):
    value = 0
    while b:
        if b & 1:
            value ^= a
        a <<= 1
        if a & 8:
            a ^= 11
        b >>= 1
    return value

def evaluate(c, a, b, t):
    return c ^ mul(t, a ^ mul(t, b))

pairs = 0
for c in range(8):
    for x, y in combinations(range(1, 8), 2):
        table = Counter((evaluate(c, a, b, x), evaluate(c, a, b, y))
                        for a, b in product(range(8), repeat=2))
        assert len(table) == 64 and set(table.values()) == {1}
        pairs += 1
assert pairs == 168
result["secret_and_point_pairs"] = pairs
result["masks_per_pair"] = 64

print(json.dumps(result, sort_keys=True, indent=2))
