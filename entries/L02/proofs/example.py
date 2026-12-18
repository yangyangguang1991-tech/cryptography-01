"""L02 / Exact finite example for Cryptography, Volume I.

For two opposite atoms sharing one local observation, enumerate every cut of the five-vertex flow graph. The finite cut through an internal arc has cost two and the minimum has cost one half.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
from fractions import Fraction as F
from itertools import product

# Vertices 0 and 4 are the source and sink. Vertices 1, 2 and 3 stand
# for the one-atom, the shared observation and the zero-atom.
arcs = ((0,1,F(1,2)),(1,2,2),(2,3,2),(3,4,F(1,2)))
cuts = []
for side in product((0,1),repeat=3):
    membership = (1,)+side+(0,)
    crossing = [w for i,j,w in arcs if membership[i] and not membership[j]]
    cuts.append((sum(crossing),2 in crossing))
best = min(c for c,internal in cuts)
assert best == F(1,2)
assert (2,True) in cuts and all(not inside for c,inside in cuts if c==best)
result = dict(cut_count=len(cuts), minimum=str(best), success=str(1-best),
              finite_internal_cut=2)

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
print(json.dumps(dict(entry="L02", verified=True, example=result), sort_keys=True))
