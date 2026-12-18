"""CRY-01-F01 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

Cancellation uses an isolated edge of the time-pair graph. A vertex appearing once does not suffice. The full view retains the role coin and physical port.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# Both ordered terms contain the same centered sign monomial.
words=[w for w in product((-1,1),repeat=6) if prod(w)==1]
x=[F(w[0]*w[1],6) for w in words]
check(sum(x)==0 and sum(z*z for z in x)/len(x)==F(1,36))
result={"words":len(words),"mixed_expectation":"1/36","pairs":[[1,2],[1,3]]}

print(json.dumps(result, indent=2, sort_keys=True))
