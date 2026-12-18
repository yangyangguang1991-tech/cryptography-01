"""CRY-01-Q20 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

The input vertices range over the full binary cube. Uniform counting
makes the bits independent. Optimized vertex weights may correlate them. At odd length the induced signs have product one. The exterior-square map intertwines the winning operator.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# Induced signs are products over the other coordinates.
sizes=[]
for k in range(1,9):
    induced={tuple(prod(bits[:i]+bits[i+1:]) for i in range(k)) for bits in product((-1,1),repeat=k)}
    check(len(induced)==2**(k-k%2))
    if k%2:check(all(prod(s)==1 for s in induced))
    sizes.append(len(induced))
result={"image_sizes":sizes}

print(json.dumps(result, indent=2, sort_keys=True))
