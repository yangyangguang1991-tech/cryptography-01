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

# Physical letters in the four-letter XOR table at x = 1.
table = {(i, j): (1, i ^ j) for i, j in product(range(2), repeat=2)}
table.update({(2+i, 2+i): (2, i) for i in range(2)})
table.update({(i, j): (1, (i, j)) for i, j in product(range(4), repeat=2)
              if (i < 2) != (j < 2)})
letters = (0, 2)
partitions = sum(len(set(f)) == 4 for f in product(range(4), repeat=len(letters)))
left, right = letters
cells = [table[i, j] for i, j in product(letters, repeat=2)]
assert cells[0][1] == cells[3][1] == 0
assert len({label for _, label in cells}) == 3
matched = cells[0][0], cells[3][0]
crossed = cells[1][0], cells[2][0]
assert partitions == 0 and matched[0]*matched[1] > crossed[0]*crossed[1]
result["surjections"] = partitions
result["squared_overlap_gap"] = matched[0]*matched[1] - crossed[0]*crossed[1]

print(json.dumps(result, sort_keys=True, indent=2))
