"""Exact reserve in the two agreement sectors for the seventy-key certificates.

This supplementary check augments the full polynomial identity checks.
It uses their data files but an independent comparison of quadratic surds.
"""
from fractions import Fraction
from math import lcm
from pathlib import Path
from zipfile import ZipFile
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent.parent / "repro" / "seventy"


def sign(a, b, k):
    """Sign of a + b sqrt(k), including square k."""
    if not b or (a >= 0 and b > 0) or (a <= 0 and b < 0):
        return (a > 0 or b > 0) - (a < 0 or b < 0)
    d = a*a - k*b*b
    return ((d > 0) - (d < 0)) * (1 if a > 0 else -1)


def congruence(r, z):
    def product(a, b):
        cols = list(zip(*b))
        return [[sum(x*y for x,y in zip(row,col) if x and y) for col in cols] for row in a]
    return product(product(r, z), list(zip(*r)))


def check(k):
    first = 41 + 10*((k-41)//10)
    with ZipFile(HERE / f"proofs-{first}-{first+9}.zip") as z:
        p = z.read(f"npa{k}-degree4-exact-dual.json")
        q = z.read(f"moe{k}-level4-reduction.json")
    cert, basis = json.loads(p), json.loads(q)
    assert cert["K"] == k == basis["K"]
    if k < 70:
        rec = json.loads((HERE / "history.json").read_bytes())[k-41]
        assert rec["K"] == k
        assert [hashlib.sha256(s).hexdigest() for s in (p,q)] == [rec["factors"],rec["basis"]]
    dimensions = []
    for sector in (1,3):
        assert basis["meta"][sector]["sizes"] == ([k] if sector==1 else [k-1,1])
        first_column = basis["orbit_columns"][sector][0]
        expected = [[[["b",0,0]],1],[[["c",0,0]],-1]]
        if sector==3:
            expected = [expected[0],[[["b",1,0]],1-k],expected[1],[[["c",1,0]],k-1]]
        assert first_column == expected and cert["N"][sector][0] == [[0,[1,0]]]
        z = [[(Fraction(x), Fraction(y)) for x,y in row] for row in cert["Z"][sector]]
        x,y = z[0][0]
        z[0][0] = (x - Fraction(1,10**(10 if k == 70 else 16)), y)
        scale = lcm(*(t.denominator for row in z for pair in row for t in pair))
        r = [list(map(int,row)) for row in cert["R_integer"][sector]]
        n = len(z)
        assert n == len(r) and n and all(len(row)==n for row in z+r)
        assert z == list(map(list,zip(*z)))
        a,b = (congruence(r,[[int(pair[t]*scale) for pair in row]for row in z])for t in range(2))
        # A strictly diagonally dominant symmetric congruence with positive
        # diagonal is positive definite. Its rank also certifies invertibility of R.
        for i in range(n):
            u,v = a[i][i], b[i][i]
            for j in range(n):
                if i==j:
                    continue
                h = sign(a[i][j],b[i][j],k)
                u -= h*a[i][j]
                v -= h*b[i][j]
            assert sign(u,v,k)>0, (k,sector,i)
        dimensions.append(n)
    return dimensions


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    sys.set_int_max_str_digits(100000)
    report = {k:check(k) for k in range(41,71)}
    assert report[70] == [23,61]
    print(json.dumps({"reserve":{"41..69":"1e-16","70":"1e-10"},"sectors":[1,3],"rows":report,
                      "verified_counts":len(report),"verified":True},sort_keys=True))


if __name__=="__main__":
    main()