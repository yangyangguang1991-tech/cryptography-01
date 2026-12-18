"""CRY-01-K09 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

The support bound is for extreme rays. An arbitrary feasible direction can have larger support.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# A uniform product on X,B,Z with two bits and four independent labels.
matrix=[[sum(F(1,16)*(b-F(1,2)) for b in (0,1)) for z in range(4)] for x in range(2)]
check(all(all(t==0 for t in row) for row in matrix))
u,v=(1,1,0,0),(0,0,1,1)
check(tuple(a+b for a,b in zip(u,v))==(1,1,1,1))
result={"matrix": [[int(v) for v in row] for row in matrix],"nonextreme_support":4,"m_plus_one":3}

print(json.dumps(result, indent=2, sort_keys=True))
