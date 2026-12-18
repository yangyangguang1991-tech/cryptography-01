"""CRY-01-Q14 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

A central replacement improves four times the winning projection minus the identity. The prior tests must be applied separately after conditioning.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# On a simultaneous scalar eigenspace compare P and 4P-I.
for g,s,c in product((-1,1),repeat=3):
    old=(1+g*s)*(1+g*c)//4
    new=(1+g*s)*(1+g*s)//4
    delta=(1+g*s)*(1-s*c)
    check(4*(new-old)==delta and delta>=0)
result={"sectors":8,"largest_gain_in_projection":1,"largest_gain_in_scaled_operator":4}

print(json.dumps(result, indent=2, sort_keys=True))
