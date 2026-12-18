"""CRY-01-R01 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

For a bit-valued expansion the quadratic coefficient includes division by twice the natural logarithm of two. The numerator still controls the sign.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# ln(2) = 2 atanh(1/3). Geometric domination controls the tail.
x=F(1,3)
s=sum(2*x**(2*j+1)/(2*j+1) for j in range(14))
tail=2*x**29/(29*(1-x*x))
lo,hi=1/(2*(s+tail)),1/(2*s)
check(F(7213475,10**7)<lo<hi<F(7213476,10**7))
check([t for t in (F(0),F(1,4),F(1)) if (1-t)*(1-4*t)==0]==[F(1,4),F(1)])
result={"bits_at_zero":["0.7213475","0.7213476"],"zeroes":["1/4","1"]}

print(json.dumps(result, indent=2, sort_keys=True))
