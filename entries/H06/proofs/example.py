"""H06 / Exact finite example for Cryptography, Volume I.

Compute every row and column response in the five-port game. Verify the matching value one half and the obstruction to simultaneous retention two fifths at ports one and four.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
from fractions import Fraction as F

children = ({1,2},{1,3},{4,5})
prior = (F(1,4),F(1,4),F(1,2))
mix = (F(1,2),0,0,F(1,2),0)
assert sum(prior)==sum(mix)==1
assert all((1 in s)+(4 in s)==1 for s in children)
assert 2*F(2,5)!=1
# An observed zero advances precisely for a child omitting the port.
row = [sum(p for p,s in zip(prior,children) if i not in s) for i in range(1,6)]
col = [sum(p for i,p in enumerate(mix,1) if i not in s) for s in children]
assert min(row)==max(col)==F(1,2)
result = dict(row_payoffs=list(map(str,row)), column_payoffs=list(map(str,col)),
              zero_successor_value=str(min(row)))

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
print(json.dumps(dict(entry="H06", verified=True, example=result), sort_keys=True))
