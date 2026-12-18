"""CRY-01-F20 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

Each box retains its latent sign. The draws are fresh conditional on that sign. Resampling the sign changes the testing problem.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# One constant column, the other fair. Both hypotheses allow
# only the two constant choices on each column in their intersection.
words=list(product((0,1),repeat=3))
def likelihood(x):
    return F(1,2) if len(set(x))==1 else F(0)
overlap=sum(min(likelihood(x)/8,likelihood(y)/8) for x in words for y in words)
check(overlap==F(1,4))
result={"overlap":str(overlap),"risk":str(overlap/2),"risk_with_fresh_signs":"1/2"}

print(json.dumps(result, indent=2, sort_keys=True))
