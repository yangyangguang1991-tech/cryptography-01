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

root = Path(__file__).resolve().parents[1]
tail = json.loads((root/'repro/tail/raw100.json').read_bytes())
path = root/'repro/spectral/dec01b-strong-point.json'
if not path.exists():
    path = root/'proofs/spectral100.json'
spectral = json.loads(path.read_bytes())
assert tail['K'] == spectral['K'] == 100

def coordinates(keys, numerators, denominator):
    values = {tuple(map(tuple, word)): F(int(num), int(denominator))
              for word, num in zip(keys, numerators, strict=True)}
    assert len(values) == len(keys) == 3099 and values[()] == 1
    return values

def score(values):
    # Signed permutation symmetry includes interchange of the two sides.
    b = ('b', 0)
    c = ('c', 0)
    return (1+2*values[b,]+values[b,c])/4

a = coordinates(tail['keys'], tail['nums'], tail['D'])
b = coordinates(spectral['moment_keys'], spectral['numerators'], spectral['denominator'])
assert a.keys() == b.keys()
assert {key for key in a if a[key] == b[key]} == {()}
assert score(a) == F(55414, 100000)
assert score(b) == F(55414587, 100000000) == F(spectral['formal_probability'])
result["coordinates"] = len(a)
result["different"] = sum(a[k] != b[k] for k in a)
result["tail_score"] = str(score(a))
result["spectral_score"] = str(score(b))

print(json.dumps(result, sort_keys=True, indent=2))
