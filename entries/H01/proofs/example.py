"""H01 / Exact finite example for Cryptography, Volume I.

For two maximal sets sharing one forced port and fair background calls, enumerate every deterministic depth-three query tree. Accept exactly the leaves compatible with a positive instance.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
from fractions import Fraction as F
from itertools import product

sets = ({1,2},{1,3})
paths = list(product((0,1),repeat=3))
def surviving(tree):
    count = 0
    for path in paths:
        node, zeros = 0,set()
        for bit in path:
            if not bit:
                zeros.add(tree[node])
            node=2*node+1+bit
        count += any(not zeros.intersection(s) for s in sets)
    return count

values = [surviving(t) for t in product((1,2,3),repeat=7)]
assert len(values)==2187 and min(values)==surviving((1,)*7)==1
# On either positive instance the shared-port view is the all-ones path.
result = dict(trees=len(values), minimum=str(F(min(values),len(paths))),
              shared_port_simulator_calls=0)

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
print(json.dumps(dict(entry="H01", verified=True, example=result), sort_keys=True))
