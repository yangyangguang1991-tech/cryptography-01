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

n = 257
head = F(1, 2)
tail = head/n
norm_square = head**2+n*tail**2
assert norm_square > head**2
prior_upper = head/(head+head)+n*tail/(head+tail)
assert prior_upper < 2
# For the uniform tail, n/(1+sqrt(n)) > 2 and the copied-sign
# benchmark is below 17/32 because sqrt(n) > 16.
assert n>2 and (n-2)**2>4*n and n>16**2
result["prior_criterion_upper"] = str(prior_upper)
result["uniform_tail_keys"] = n
result["uniform_tail_criterion_exceeds_two"] = True

print(json.dumps(result, sort_keys=True, indent=2))
