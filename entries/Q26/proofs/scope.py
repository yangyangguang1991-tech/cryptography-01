"""CRY-01-Q26 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

The trace budget survives rounding. A new orthogonal decomposition realizes the rounded ranks. The original directions need not be orthogonal.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# For two unit directions of squared overlap 1/4 the determinant
# of their projector sum is 1-1/4. Evaluate its characteristic polynomial.
traces=[F(2,3)]*3
spectrum=[F(1,2),F(3,2)]
check(sum(traces)==sum([1,1,0])==2)
check(all(x*x-2*x+F(3,4)==0 for x in spectrum))
result={"old_rank_sum":3,"new_rank_sum":2,"trace_sum":2,"eigenvalues":list(map(str,spectrum))}

print(json.dumps(result, indent=2, sort_keys=True))
