"""CRY-01-F12 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

Some pair witnesses a bad record. Random sampling has a detection probability, and independent repetitions are required to bound missed detections.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# A four-bit coin reduced modulo ten puts at least one atom on each pair.
counts=[sum(b%10==i for b in range(16))for i in range(10)]
check(counts==[2]*6+[1]*4)
for n in range(1,11):
    check(max(F(16-x,16)**n for x in counts)==F(15,16)**n)
result={"preimages":counts,"largest_miss_probability":"15/16"}

print(json.dumps(result, indent=2, sort_keys=True))
