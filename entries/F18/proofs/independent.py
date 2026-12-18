"""Exact local check for CRY-01-F18.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
from fractions import Fraction as F
import json


def require(ok):
    if not ok:
        raise ArithmeticError("Exact check failed")


from hashlib import sha256
from collections import Counter

# Toggle the changed bit of consecutive Gray words.
rows=[]
for i in range(20):
    tag=("classical-independent-tests-H49-row-"+str(i)).encode("ascii")
    rows.append(int.from_bytes(sha256(tag).digest(),"big") % (1<<160))
spectrum=Counter({0:1})
word=0
for i in range(1,1<<20):
    word ^= rows[(i&-i).bit_length()-1]
    spectrum[word.bit_count()]+=1
require(spectrum[0]==1 and sum(spectrum.values())==1<<20)
minimum=min(w for w in spectrum if w)
require(minimum==51)
separate=sum(n*F(1,3)**w for w,n in spectrum.items())/(1<<20)
failure=sum(n*F(2,3)**w for w,n in spectrum.items() if w)/2
require(separate<F(1,10**6) and failure<F(1098403,10**13))
result=dict(minimum_weight=minimum,span_size=sum(spectrum.values()),
            separate_success=str(separate),failure_upper_bound=str(failure),
            spectrum=sorted(spectrum.items()))
print(json.dumps(result,indent=2,sort_keys=True))
