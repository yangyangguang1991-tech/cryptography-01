"""CRY-01-H04 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

Equality of total variations after projection requires domination of the correct submeasure. Conditional distributions may differ.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# Query a uniform port and switch after a zero.
for true in (0,1):
    p=sum((i if i==true or b else 1-i)==true for i,b in product((0,1),repeat=2))
    check(p==3)
correct=[F(3,4)*x for x in [F(2,3),F(1,3)]]
check(correct==[F(1,2),F(1,4)])
tv=(sum(abs(x-F(1,2)) for x in correct)+F(1,4))/2
check(tv==1-sum(correct)==F(1,4) and correct[0]/sum(correct)-F(1,2)==F(1,6))
result={"full_distance":str(tv),"projected_distance":"1/4","conditional_distance":"1/6"}

print(json.dumps(result, indent=2, sort_keys=True))
