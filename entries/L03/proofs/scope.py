"""CRY-01-L03 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

A single noise atom describes success only after the parity reduction, the common threshold and the nonconstant-rule check at each party.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# Under fully independent fair noise, raw inputs and the target are independent.
words=list(product((0,1),repeat=2))
n=sum((a[0]&a[1])==(b[0]&b[1])==t for a,b in product(words,repeat=2) for t in range(2))
m=[sum((a[0]^a[1],b[0]^b[1])==u for a,b in product(words,repeat=2)) for u in words]
check(F(n,32)==F(5,16) and m==[4]*4)
result={"success_before_reduction":"5/16","parity_atom":"1/4"}

print(json.dumps(result, indent=2, sort_keys=True))
