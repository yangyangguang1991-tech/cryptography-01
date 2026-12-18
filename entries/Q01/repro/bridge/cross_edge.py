"""Independent K=182 audit. Python >=3.10, standard library only.

Use python -B cross_edge.py alongside edge.dat. No other certificate files
are read. This calculation uses computational-basis physical operators,
the two branches separately, and multiplicities on the other 181 sites.
"""
from collections import Counter, defaultdict
from itertools import product
from math import factorial, isqrt, prod
from pathlib import Path

# The bit mask indexes i, sqrt(2), sqrt(3) in increasing bit order.
SQUARE = (1, -1, 2, -2, 3, -3, 6, -6)
ZERO = (0,)*8


def scalar(a=0, b=0, radical=0):
    c = [0]*8
    c[radical:radical+2] = a, b
    return tuple(c)


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def adjoint(x):
    return tuple(v if i%2 == 0 else -v for i, v in enumerate(x))


def times(x, y):
    out = [0]*8
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                if b:
                    out[i ^ j] += SQUARE[i & j]*a*b
    return tuple(out)


def quarter_turn(x, n):
    return times(x, [scalar(1), scalar(0,1), scalar(-1), scalar(0,-1)][n%4])


def denominator(n):
    return 3*n*n+1


def observable(side, negative):
    """Direct 4*(3*n^2+1) scaling of the Hermitian observable."""
    n = (180,220)[side]
    d = denominator(n)
    blocks = [
        # Isolated upper entries, already including the two rotations.
        [(0,1,-1), (6,11,-1), (7,10,-1)],
        [(0,3,-1), (7,11,-1), (8,10,1)],
    ][side]
    # Lists of signed upper entries of original moduli 2,sqrt(6),3,1.
    support = [
        [[(2,3,1)], [(2,5,1),(2,9,1),(3,8,1),(3,4,-1)],
         [(4,5,1),(8,9,-1)], [(5,8,1),(4,9,-1)]],
        [[(6,9,1)], [(2,9,1),(4,6,1),(5,6,1),(1,9,-1)],
         [(1,4,1),(2,5,-1)], [(2,4,1),(1,5,-1)]],
    ][side]
    diag_p, diag_q = [0,0,2], [0,-1,1]
    gauge = [
        [diag_p[b]+diag_q[t*(k+1)] for b,t,k in product(range(3),range(2),range(2))],
        [-diag_p[s*(j+1)]-diag_q[h] for s,j,h in product(range(2),range(2),range(3))],
    ][side]
    upper = {(i,j):scalar(0,4*d*sign*(-1)**negative) for i,j,sign in blocks}
    vals = [2*(3*n*n-1-6*n), 3*n*n-1+2*n, 9*n*n+1-6*n, 3*(n+1)**2]
    for r, group in enumerate(support):
        for i,j,sign in group:
            upper[i,j] = scalar(sign*vals[r], radical=6 if r == 1 else 0)
    cols = [dict() for _ in range(12)]
    for (i,j),value in upper.items():
        value = quarter_turn(value,negative*(gauge[i]-gauge[j]))
        cols[j][i] = value
        cols[i][j] = adjoint(value)
    for i,j in product(range(12),repeat=2):
        norm = ZERO
        for k, v in cols[j].items():
            norm = add(norm,times(cols[k].get(i,ZERO),v))
        assert norm == scalar((i==j)*16*d*d)
    return cols


CENTRES = list(product(range(2),range(3),range(2)))
MODES = [[((0,t,t),1),((1,t,2*t),sign)] for sign in [1,-1] for t in [0,1]]
for raw in product(range(2),range(2),range(3)):
    if not any(r == raw for mode in MODES for r, _ in mode):
        MODES.append([(raw,1)])
assert len(MODES) == 12


def computational_basis():
    """Physical wires R,F,B,B',C,C' with 2 times the basis amplitudes."""
    for centre, (j,b,s) in enumerate(CENTRES):
        for mode, triples in enumerate(MODES):
            column = {}
            for (k,t,h),sign in triples:
                for f in (0,1):
                    key = j, f, b, 2*t+k, 2*s+j, h
                    column[key] = scalar(sign*(-1)**(k*f),
                                         radical=2 if len(triples)==1 else 0)
            yield (centre,mode),column


def apply_factor(vector, side, table):
    """Apply 4*(3*n^2+1) times I+ZZP or I+XXQ."""
    d = denominator((180,220)[side])
    out = {k:times(scalar(4*d),v) for k,v in vector.items()}
    for (r,f,b,t,c,h),value in vector.items():
        if side == 0:
            for k,v in table[4*b+t].items():
                key = r,f,*divmod(k,4),c,h
                val = times(value,quarter_turn(v,2*(r+f)))
                out[key] = add(out.get(key,ZERO),val)
        else:
            for k,v in table[3*c+h].items():
                key = 1-r,1-f,b,t,*divmod(k,3)
                out[key] = add(out.get(key,ZERO),times(value,v))
    return {k:v for k,v in out.items() if v!=ZERO}


def projectors():
    basis = dict(computational_basis())
    rows = defaultdict(list)
    for h, vec in basis.items():
        for ket, value in vec.items():
            rows[ket].append((h,adjoint(value)))
    out = {}
    for a,b in product(range(2),repeat=2):
        P,Q = observable(0,a),observable(1,b)
        H = {}
        for src, vec in basis.items():
            dst = apply_factor(apply_factor(vec,0,P),1,Q)
            assert dst == apply_factor(apply_factor(vec,1,Q),0,P)
            for ket, value in dst.items():
                for target, coef in rows[ket]:
                    key = target,src
                    H[key] = add(H.get(key,ZERO),times(coef,value))
        assert all(v == adjoint(H[j,i]) for (i,j),v in H.items())
        out[a,b] = {k:v for k,v in H.items() if v!=ZERO}
    return out


def strings():
    data = Path(__file__).with_name("edge.dat").read_text(encoding="ascii")
    seen,groups = set(),defaultdict(list)
    norm = 0
    for row in data.splitlines():
        word, re, im = row.split()
        j = ord(word[0])-ord("A")
        assert 0 <= j < 12
        _,b,s = CENTRES[j]
        ex = [ord(t)-ord("a") for t in word[1:]]
        assert all(2 <= t < 24 for t in ex) and len(ex)<=5
        assert ex == sorted(ex)
        assert (j,tuple(ex)) not in seen
        seen.add((j,tuple(ex)))
        terms = Counter(ex)
        assert all(terms[t] <= 1 for t in range(12,24))
        labels = [MODES[t%12][0][0] for t in ex]
        terms[1] = 92-int(b>0)-sum(t for _,t,_ in labels)
        assert terms[1]+s+sum(h>0 for _,_,h in labels)==92
        terms[0] = 182-terms.total()
        assert min(terms.values())>0
        u,v = int(re), int(im)
        size = factorial(182)//prod(factorial(t) for t in terms.values())
        norm += size*(u*u+v*v)
        # Fix the first site, group by all other physical modes and marks.
        for active in terms:
            rest = terms.copy()
            rest[active] -= 1
            key = tuple(sorted((k,f) for k,f in rest.items() if f))
            sign = (-1)**len([l for l in rest if 12<=l<active])
            groups[key].append((j,active,sign*u,sign*v))
    print("Classes and spectator multisets",len(seen),len(groups))
    return groups,norm


def audit():
    matrices = projectors()
    groups,norm = strings()
    score = ZERO
    for counts,terms in groups.items():
        mult = factorial(181)//prod(factorial(t) for _,t in counts)
        odd = sum(t for k,t in counts if k>=12)%2
        for a in range(2):
            H=matrices[a,a^odd]
            phi={}
            for j,site,u,v in terms:
                key=j,site%12
                phase=(-1)**(a*(site>=12))
                phi[key]=add(phi.get(key,ZERO),scalar(phase*u,phase*v))
            subtotal=ZERO
            for i,left in phi.items():
                for j,right in phi.items():
                    if (i,j) in H:
                        subtotal=add(subtotal,times(times(adjoint(left),H[i,j]),right))
            assert not any(subtotal[1::2])
            score=add(score,times(scalar(mult),subtotal))
    scale = 512*denominator(180)*denominator(220)
    gap = [182*10000*t for t in score[::2]]
    gap[0] -= scale*norm*(182*170000//32+10579)
    accuracy=10**40
    lower=0
    for t, rad in zip(gap,(1,2,3,6)):
        root=isqrt(rad*accuracy**2)
        lower+=t*(root+int(t<0 and root**2<rad*accuracy**2))
    assert lower>0 and (182*10000+32*10579)**2>182*160000**2
    # Translate raw string counts to the scale of the companion certificate.
    num=factorial(92)*factorial(91)
    den=factorial(182)
    assert norm*num%den==0 and all(t*182*num%den==0 for t in score[::2])
    print("Scaled N",norm*num//den)
    print("Scaled T",tuple(t*182*num//den for t in score[::2]))
    print("Joint success",sum((t/norm/scale)*r**.5 for t,r in zip(score[::2],(1,2,3,6))))
    print("Strict advantage at 182 verified by fixed-site physical contractions.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    audit()
