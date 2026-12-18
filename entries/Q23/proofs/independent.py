"""Exact local check for CRY-01-Q23.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
from fractions import Fraction as F
import json


def require(ok):
    if not ok:
        raise ArithmeticError("Exact check failed")


# Rational enclosing endpoints suffice. The 68- and 76-key
# bounds are inputs from Theorem 4.1 of Botteron, arXiv:2612.27196v1.
s=F(56064,100000)
require(s>F(1,2) and (2*s-1)**2*68>1)
require((4*s+2)**2<18)
root=F(8717,1000)
require(root>0 and root**2<76)
c=F(1,2)+1/(2*(root+1))
upper=c+(1-c)/110
require(0<c<1 and upper<F(5,9))
result=dict(upper_at_68=str(s),upper_at_110=str(upper),target="5/9")
print(json.dumps(result,indent=2,sort_keys=True))
