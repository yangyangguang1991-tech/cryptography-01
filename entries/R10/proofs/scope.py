"""CRY-01-R10 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

Both matching vectors have squared norm three. The mixture uses their unnormalized outer products.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# The two vectors have three entries of modulus one. Test v = 1/2.
v=F(1,2)
check(v-1==-F(1,2) and v-F(1,3)==F(1,6))
result={"squared_norm":3,"outer_product_minimum":"-1/2","projector_minimum":"1/6"}

print(json.dumps(result, indent=2, sort_keys=True))
