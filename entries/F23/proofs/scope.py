"""CRY-01-F23 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

At a given height, marginal collision probabilities can coincide and events can be dependent. The true path visits only one node per height.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# Two nodes have the same nonzero difference 10.
def collision(seed,v):
    return not any(sum(seed[i+j]*v[j] for j in range(2))%2 for i in range(5))
events=[{s for s in product((0,1),repeat=6) if collision(s,v)} for v in [(1,0),(1,0)]]
check(len(events[0])==len(events[1])==len(events[0]&events[1])==2)
result={"seeds":64,"joint_collisions":2,"marginal_probability":"1/32"}

print(json.dumps(result, indent=2, sort_keys=True))
