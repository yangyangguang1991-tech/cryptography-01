"""CRY-01-R12 / Finite scope check.
MIT License. Copyright (c) 2026 Yang-Guang Yang.

Rank-one separability follows from the cited twirl results. Classical intrinsic information and the short-cycle key implication are separate statements.
The calculation is illustrative. See the local papers for the proof.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def check(condition):
    if not condition:
        raise ArithmeticError("Finite check failed")


# Directed edges have masses in {0, 1/2, 1, 2} and diagonal mass one.
# A second test searches for multiplicative vertex potentials on a finite grid.
edges=[(i,j) for i in range(3) for j in range(3) if i!=j]
profile=[0,0,0]
potentials=[(1,F(2)**j,F(2)**k) for j,k in product(range(-1,2),repeat=2)]
for data in product([0,F(1,2),1,2],repeat=6):
    p=dict(zip(edges,data))
    pairs=all(p[i,j]*p[j,i]>=1 for i,j in edges if i<j)
    triples=all(p[0,i]*p[i,j]*p[j,0]>=1 for i,j in [(1,2),(2,1)])
    grid=any(all(w[i]<=p[i,j]*w[j] for i,j in edges) for w in potentials)
    check(grid==(pairs and triples))
    profile[0 if not pairs else 1 if not triples else 2]+=1
check(profile==[3880,56,160])
result={"two_cycle_failure":profile[0],"triangle_only_failure":profile[1],"passed":profile[2]}

print(json.dumps(result, indent=2, sort_keys=True))
