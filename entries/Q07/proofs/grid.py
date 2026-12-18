"""Reconstruct the old-state Bernstein tensor by exact nodal interpolation.

Run from this entry with python -B proofs/grid.py. To use a fresh coefficient
stream directly, give the filename of the output of box.py as the argument.
"""
from fractions import Fraction
from math import comb, lcm
from pathlib import Path
import sys

def inverse(A):
    n = len(A)
    M = [[Fraction(s) for s in row] + [Fraction(i == j) for j in range(n)]
         for i, row in enumerate(A)]
    for i in range(n):
        j = next(j for j in range(i, n) if M[j][i])
        M[i], M[j] = M[j], M[i]
        t = M[i][i]
        M[i] = [z/t for z in M[i]]
        for j in range(n):
            if j != i:
                t = M[j][i]
                M[j] = [u-t*v for u, v in zip(M[j], M[i], strict=True)]
    return [row[n:] for row in M]

def verify(path):
    raw = path.read_bytes()
    text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")
    rows = [line.split() for line in text.splitlines() if line.strip()]
    W, = [int(r[1]) for r in rows if r[0] == "W"]
    terms = [(int(a), int(b), int(v)) for r in rows if len(r)==3
             for a, b, v in [r] if a.isdigit() and b.isdigit()]
    assert W > 0 and len(terms) == len({(a,b) for a,b,v in terms}) == 12
    assert all(0 <= a <= 4 and 0 <= b <= 4 for a,b,v in terms)
    I = range(5)
    # V is the degree-four Bernstein basis evaluated at i/4.
    V = [[Fraction(comb(4,j)*i**j*(4-i)**(4-j), 4**4) for j in I] for i in I]
    inv = inverse(V)
    scale = lcm(*(v.denominator for row in inv for v in row))
    B = [[int(v*scale) for v in row] for row in inv]
    assert all(sum(B[i][t]*V[t][j] for t in I) == scale*(i == j) for i in I for j in I)
    # For the cell with lower corner (x/4,y/4), evaluate at
    # ((4x+i)/16,(4y+j)/16). The factor 16**8 clears every power.
    coords = range(-80,81)
    terms = [(a,b,c*16**(8-a-b)) for a,b,c in terms]
    E = {(u,v):sum(c*u**a*v**b for a,b,c in terms) for u in coords for v in coords}
    den = 32*W*16**8*scale**2
    top = None
    count = 0
    for x in range(-20,20):
        for y in range(-20,20):
            # B E B transpose recovers the full tensor, up to the common denominator.
            left = [[sum(B[i][r]*E[4*x+r,4*y+t] for r in I) for t in I] for i in I]
            for i in I:
                for j in I:
                    value = sum(left[i][t]*B[j][t] for t in I)
                    candidate = (value,x,y,i,j)
                    top = candidate if top is None else max(candidate,top)
                    count += 1
    val,x,y,i,j = top
    ceiling = -((-10**15*val)//den)
    assert count == 40000 and (x,y,i,j) == (4,4,2,3)
    assert ceiling == 537312762906904
    assert 2*val > den and 179*(2*val-den)**2 < den**2
    print("Exact nodal reconstruction",len(E),"nodes",count,"coefficients")
    print("Maximum index", x,y,i,j)
    print("Ceiling in units of 10^-15",ceiling)
    print("PASS old-state exclusion at K=179")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    default = Path(__file__).resolve().parents[1]/"repro"/"spectator"/"box.log"
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else default)
