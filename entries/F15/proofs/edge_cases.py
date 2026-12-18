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

near = (F(1, 2), F(1, 2))
far = (F(1, 4), F(3, 4))
ratio = max(b/a for a,b in zip(near,far))
assert ratio*F(1, 8) == F(3, 16)
assert near[1]/4 == F(1, 8) and far[1]/4 == F(3, 16)
result["maximal_power"] = "3/16"

print(json.dumps(result, sort_keys=True, indent=2))
