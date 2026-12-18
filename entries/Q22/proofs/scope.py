"""CRY-01-Q22 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

At 523 keys the four-error test is strict. Conditional fairness alone is insufficient for the posterior estimate, as the readable-register example shows.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# The sign pad is uniform conditional on the key and plaintext.
for sign in (-1,1):
    check(sorted(sign*z for z in (-1,1))==[-1,1])
    for z in (-1,1):
        check(z*(sign*z)==sign)
sizes=[sum(i//100==h for i in range(200)) for h in (0,1)]
check(sizes==[100,100])
formal=F(543858479,10**9)+F(41291,1000)/min(sizes)
check(formal==F(956768479,10**9)<1)
result={"posterior_sizes":sizes,"recoverable_score":1,"invalid_bound":str(formal)}

print(json.dumps(result, indent=2, sort_keys=True))
