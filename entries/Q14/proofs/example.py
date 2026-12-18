"""Q14 / Exact finite example for Cryptography, Volume I.

A two-key example uses real Pauli matrices and prior weights three and four. The calculation evaluates the Born probabilities of both signs and compares the copied measurement output with constant guesses.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
from fractions import Fraction as F

def product(x,y):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*y)] for row in x]

def combine(a,x,b,y):
    return [[a*x[i][j]+b*y[i][j] for j in range(2)] for i in range(2)]

one = [[1,0],[0,1]]
gamma = ([[1,0],[0,-1]],[[0,1],[1,0]])
obs = combine(F(3,5),gamma[0],F(4,5),gamma[1])
assert product(obs,obs) == one
prior = [F(3,7),F(4,7)]
success = constant = F()
for prob,g in zip(prior,gamma):
    for sign in (-1,1):
        state = combine(F(1,2),one,F(sign,2),g)
        accept = combine(F(1,2),one,F(sign,2),obs)
        a = product(accept,state)
        success += prob*(a[0][0]+a[1][1])/2
        constant += prob*(sign==1)/2
assert success == F(6,7) and constant == F(1,2)
result = dict(copied_sign=str(success), constant=str(constant))

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
print(json.dumps(dict(entry="Q14", verified=True, example=result), sort_keys=True))
