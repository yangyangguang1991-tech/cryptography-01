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

def bias(mask):
    faces = Counter()
    for word in product((-1, 1), repeat=3):
        faces[tuple(word[j] for j in mask)] += 1 if sum(word)>0 else -1
    return F(sum(map(abs, faces.values())), 8)

fixed = sum(bias(m) for m in combinations(range(3), 1))/3
independent = sum(F(2**(3-j), 27)*bias(m)
                  for j in range(4) for m in combinations(range(3), j))
assert fixed == F(1, 2) and independent == F(10, 27)
result["single_coordinate"] = str(fixed)
result["independent_at_one_third"] = str(independent)

print(json.dumps(result, sort_keys=True, indent=2))
