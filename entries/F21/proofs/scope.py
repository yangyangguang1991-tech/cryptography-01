"""CRY-01-F21 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

Approximate the law on each original layer with dyadic probabilities. The support size itself need not be a power of two.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# Keep the original weight-one layer. The dyadic law assigns nearly
# equal counts. Total variation never exceeds q times 2 to the minus h.
layer=[w for w in product((0,1),repeat=3) if sum(w)==1]
q=len(layer)
check(q==3)
for h in range(2,20):
    a,b=divmod(2**h,q)
    mass=[F(a+(i<b),2**h) for i in range(q)]
    check(sum(mass)==1 and all(x>0 for x in mass))
    check(sum(abs(x-F(1,q)) for x in mass)/2<=F(q,2**h))
result={"original_layer":q,"precision_checks":18}

print(json.dumps(result, indent=2, sort_keys=True))
