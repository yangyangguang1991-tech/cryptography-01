"""F24 / Exact finite example for Cryptography, Volume I.

For singleton sets, distinct normalized columns are necessary and sufficient. Check every ordered five-column assignment in dimension two over the four-element field and exhibit five distinct columns in dimension three.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
from itertools import product

# A nonzero normalizing functional is the first coordinate in a suitable
# basis. Field elements are used only for equality, so no arithmetic modulo
# four is involved.
q, n = 4, 5
plane = [(1,i) for i in range(q)]
count = 0
for cols in product(plane, repeat=n):
    assert len(set(cols)) < n
    count += 1
witness = [(1,0,i) for i in range(q)] + [(1,1,0)]
assert count == 1024 and len(set(witness)) == n
assert all(len(c)==3 and c[0]==1 for c in witness)
result = dict(tested=count, witness=witness, minimum_dimension=3)

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
print(json.dumps(dict(entry="F24", verified=True, example=result), sort_keys=True))
