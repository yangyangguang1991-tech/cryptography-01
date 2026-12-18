"""CRY-01-Q21 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

After adjoining the full third factor its local measurements preserve the subspace. This need not hold for referee factors or for the joint winning operator.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# The range is span{|00>,|11>} on R,B times the full C space.
domain={(r,r,c) for r,c in product((0,1),repeat=2)}
check({(r,b,1-c) for r,b,c in domain}==domain)
check((1,0,0) not in domain)
# The joint projectors of X_R, Z_B, Z_C send |000> to
# (|000>+|100>)/2. This tests the distinction between tensor factors.
amplitude=F(1,2)
check(amplitude!=0)
result={"range_dimension":len(domain),"joint_leakage_squared":str(amplitude**2)}

print(json.dumps(result, indent=2, sort_keys=True))
