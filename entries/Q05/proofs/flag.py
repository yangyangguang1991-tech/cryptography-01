"""Check the five-key flag example on twenty conditional states and ten averages.
Cryptography, Volume I. MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
if not __debug__:
    raise SystemExit("Enable Python assertions.")

# Matrices are scaled by 8 for the flagged states. Entries are Gaussian integers.
from itertools import combinations, product
I = ((1,0),(0,1))
X = ((0,1),(1,0))
Y = ((0,-1j),(1j,0))
Z = ((1,0),(0,-1))
def tensor(a, b):
    return [[s*t for s in row for t in col] for row in a for col in b]
def mix(a,b,x=1,y=1):
    return [[x*s+y*t for s,t in zip(u,v)] for u,v in zip(a,b)]
def mult(a,b):
    return [[sum(s*t for s,t in zip(u,v)) for v in zip(*b)] for u in a]
def tr(a):
    return sum(row[i] for i,row in enumerate(a))
g = [tensor(a,b) for a,b in ((X,I),(Y,I),(Z,X),(Z,Y),(Z,Z))]
eye = tensor(I,I)
zero = mix(eye,eye,1,-1)
assert all(mult(a,a)==eye and tr(a)==0 for a in g)
assert all(mix(mult(a,b),mult(b,a))==zero for a,b in combinations(g,2))
for a,s in product(g,(-1,1)):
    base = mix(eye,a,1,s)
    tagged = [tensor(base,mix(I,Z,1,s*f)) for f in (-1,1)]
    for state,f in zip(tagged,(-1,1)):
        assert tr(state)==8 and mult(state,state)==mix(state,state,2,2)
        assert all(v == state[j][i].conjugate() for i,row in enumerate(state) for j,v in enumerate(row))
        assert mult(tensor(eye,Z),state)==mix(state,state,s*f,0)
    plain = tensor(base,I)
    assert mix(*tagged)==mix(plain,plain)
assert 543858479+1960000000//5 == 935858479 < 10**9
print(json.dumps(dict(verified=True, conditional=20, averaged=10, success=1)))
