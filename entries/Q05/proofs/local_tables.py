"""Local comparison with Pierre Botteron, arXiv:2612.27196v1, Appendix A.
The entries are exact triples for (u + v sqrt(6) + w i)/4.
Use Python 3.10 or later. Code under the MIT license.
"""
from itertools import product
from pathlib import Path
import json
import re


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def scale(a, x):
    return tuple(a*b for b in x)


def conj(x):
    return x[0], x[1], -x[2]


def external(sign):
    # A Hermitian dilation of the three real or imaginary blocks.
    zero = (0, 0, 0)
    m = [[zero]*12 for _ in range(12)]
    def place(a, b, x=0, y=0, z=0):
        m[a][6+b] = x, y, z
        m[6+b][a] = conj((x, y, z))
    place(0, 0, z=4)
    place(1, 1, 2*sign)
    place(1, 2, y=1)
    place(1, 3, y=-sign)
    place(2, 1, y=-sign)
    place(2, 2, 3)
    place(2, 3, sign)
    place(3, 1, y=-1)
    place(3, 2, -sign)
    place(3, 3, -3)
    place(4, 5, 4*sign)
    place(5, 4, 4)
    return m


def manuscript():
    source = Path(__file__).resolve().parents[1]/"papers/complementary-labels/main.tex"
    text = source.read_text(encoding="utf-8")
    rows = text.split(r"Positions in $Q$", 1)[1].split(r"\bottomrule", 1)[0]
    values = {r"-\mathrm i": (0, 0, -4), "1": (4, 0, 0), "-1": (-4, 0, 0),
              "1/2": (2, 0, 0), "a": (0, 1, 0), "-a": (0, -1, 0),
              "3/4": (3, 0, 0), "-3/4": (-3, 0, 0), "1/4": (1, 0, 0),
              "-1/4": (-1, 0, 0)}
    tables = [{}, {}]
    for line in rows.splitlines():
        if "&" not in line:
            continue
        key, left, right = line.split("&")
        value = values[key.strip(" $")]
        for side, field in enumerate((left, right)):
            for i, j in re.findall(r"\((\d+),(\d+)\)", field):
                i, j = int(i), int(j)
                require(0 <= i < j < 12 and (i, j) not in tables[side], "Invalid upper triangle")
                tables[side][i, j] = value
                tables[side][j, i] = conj(value)
    return tables


def compare():
    tables = manuscript()
    perms = [[0,6,1,7,2,8,4,10,3,9,5,11], [0,2,3,6,8,9,1,4,5,7,10,11]]
    negative = [{8,9}, {9}]
    bits = (0, 1)
    def sign(side, index):
        return -1 if index in negative[side] else 1
    def index(d, b, v):
        return 6*b + [(0,0), (0,1), (1,0), (2,0), (1,1), (2,1)].index((d,v))
    for j, k, u, v in product(bits, repeat=4):
        p = 4*u*(1+j)+k+2*v
        q = 3*(j+2*u)+v*(1+k)
        require(perms[0][p] == index(u*(j+1), k, v), "First register")
        require(perms[1][q] == index(v*(k+1), j, u), "Second register")
        require(sign(0,p)*sign(1,q) == 1, "Source phase")
    for side in bits:
        m = external(1-2*side)
        perm = perms[side]
        require(sorted(perm) == list(range(12)) and len(tables[side]) == 24, "Table size")
        for i, j in product(range(12), repeat=2):
            x = scale(sign(side,i)*sign(side,j), conj(m[perm[i]][perm[j]]))
            require(x == tables[side].get((i,j), (0,0,0)), (side,i,j))
    return {"matrix_entries": 288, "source_terms": 16, "common_conjugation": True}


if __name__ == "__main__":
    print(json.dumps(compare(), indent=2, sort_keys=True))
