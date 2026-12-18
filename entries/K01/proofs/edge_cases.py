"""Exact checks of selected examples. Run with Python 3.11 or later.
The adjacent JSON file records the expected values. The calculations below
do not use that file as input. They test finite consequences only.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable assertions by omitting -O.")

result = {}

# Each pair denotes a + b sqrt(2). Use exact rational coefficients.
def plus(z, w):
    return (z[0]+w[0], z[1]+w[1])

def times(c, z):
    return (c*z[0], c*z[1])

def multiply(z, w):
    a,b = z
    c,d = w
    return (a*c+2*b*d, a*d+b*c)

def nonnegative(z):
    a,b = z
    if a >= 0:
        return b >= 0 or a*a >= 2*b*b
    return b > 0 and a*a <= 2*b*b

split = merged = 0
zero = (0, 0)
for b in product(range(5), repeat=4):
    # Values of b are numerators on the common grid of denominator four.
    lo, hi = sorted((0, 1), key=b.__getitem__)
    u, v = sorted((2, 3), key=b.__getitem__)
    light, heavy = b[hi]-b[lo], b[v]-b[u]
    separate = light*light <= 2*heavy*heavy
    scale = (heavy or 2) if separate else light
    cap = (0, scale)
    tables = [[[zero for _ in b] for _ in b] for _ in range(2 if separate else 1)]
    for j in (u, v):
        table = tables[int(j==v) if separate else 0]
        table[j][j] = (2*scale, 0)
        for row in (0, 1):
            table[row][row ^ (j-2)] = (scale, 0)
    if separate:
        split += 1
        tables[0][u][hi] = cap
        tables[1][v][lo] = cap
        for row in (0, 1):
            j = row ^ (u-2)
            right = (b[hi]-b[j], 0) if heavy else (0, 1)
            left = plus(cap, times(-1, right))
            tables[0][row][u], tables[0][row][v] = left, right
            tables[1][row][u], tables[1][row][v] = right, left
    else:
        merged += 1
        table = tables[0]
        for row in (0, 1):
            table[row][u] = table[row][v] = cap
        for row in (u, v):
            # The coefficient of sqrt(2) can be a half integer.
            table[row][hi] = (b[u]+b[v]-2*b[row], F(light, 2))
            table[row][lo] = plus(cap, times(-1, table[row][hi]))
    for row, col in product(range(4), repeat=2):
        consumed = zero
        for table in tables:
            assert nonnegative(table[row][col])
            consumed = plus(consumed, table[row][col])
        if (row < 2) != (col < 2):
            # A residual private cell has a single row and hence rank at most one.
            assert nonnegative(plus(cap, times(-1, consumed)))
        else:
            weight = 1 if row < 2 else 2*int(row == col)
            assert consumed == (scale*weight, 0)
    for table in tables:
        totals, zeros = [], []
        for row in table:
            total = joint = zero
            for mass, value in zip(row, b):
                total = plus(total, mass)
                joint = plus(joint, times(value, mass))
            totals.append(total)
            zeros.append(joint)
        for i, j in combinations(range(4), 2):
            assert multiply(totals[i], zeros[j]) == multiply(totals[j], zeros[i])
assert (split, merged) == (393, 232)
result["endpoint"] = "x = t = sqrt(2)"
result["split"] = split
result["merged"] = merged

print(json.dumps(result, sort_keys=True, indent=2))
