"""Q10 / Exact finite example for Cryptography, Volume I.

With a fair bit and no stored information, enumerate the four deterministic decoders for two keys. A common constant answer attains one half. The analytic proof treats every key count.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
from itertools import product
from fractions import Fraction as F

# For each key, the small receiver can only choose a sign independently
# of the input. Every stochastic decoder is a mixture of such tables.
bits = (-1,1)
trials = list(product(range(2),bits))
scores = [F(sum(table[i] == b for i,b in trials),len(trials))
          for table in product(bits,repeat=2)]
joint = F(sum((1,1) == (b,b) for i,b in trials),len(trials))
assert scores == [F(1,2)]*4 and joint == max(scores)
result = dict(decoders=len(scores), joint=str(joint), bias=str(2*joint-1))

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
print(json.dumps(dict(entry="Q10", verified=True, example=result), sort_keys=True))
