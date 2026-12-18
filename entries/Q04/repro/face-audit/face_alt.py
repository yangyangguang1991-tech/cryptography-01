"""Independent checks for the E<K>.json starting points. Python 3.10+.

Uses only the row list and second.canonical. Both sides of each marked
difference are expanded. Private assignments use just the occupied slots
and a sequential enumeration of fresh names. Up to K=37 all paired
labels are excluded. For K>=38, each word excludes only its chosen
marks and uses the corresponding one-pivot basis. All decisions use
integers.
Tests the Clifford image, null directions, strict positivity, and size of
the linear residual before correction. A separate proof is needed for the
existence of an exact correction. Run python -B face_alt.py [K ...].
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import isqrt, perm
from pathlib import Path
import json
import sys

from mobius import setup
from second import canonical

DIR = Path(__file__).resolve().parent
SCALE = 10**12
# Nonzero image data in the order of setup(3). Indices start at zero.
AB = {
    0: ({0: 1, 2: 1}, {1: 2, 3: 2, 5: -2, 6: 2}),
    2: ({0: 2, 3: 2, 7: -2, 8: 2}, {4: 2, 5: -2, 16: 2}),
    6: ({1: 4, 10: 2}, {4: 4, 5: -4, 6: 4, 7: 4, 8: -4, 9: 4}),
    10: ({0: 4, 1: -4, 2: 4, 3: 4, 4: -4, 5: 4}, {}),
}


def substitutions(old, fresh, todo):
    """The set old contains the left private labels not yet matched.

    A right slot either matches one still available or introduces the
    next fresh label. An outcome using h fresh labels has multiplicity
    perm(K-2*d-old,h), including when no right private slots are used.
    """
    if not todo:
        yield ()
        return
    for x in (*old, fresh):
        for rest in substitutions(old - {x}, fresh + (x == fresh), todo-1):
            yield (x, *rest)


def marked(w, d, private):
    for bits in product((0, 1), repeat=d):
        names = [None] + [2*i+1+b for i, b in enumerate(bits)] + list(private)
        yield (-1)**sum(bits), tuple(names[x] if x > 0 else -names[-x] for x in w)


@lru_cache(None)
def pair(u, v, d):
    for w in (u, v):
        assert len(w) <= 3
        assert set(map(abs, w)) == set(range(1, max(map(abs, w), default=0)+1))
    p = max(map(abs, u), default=0) - d
    q = max(map(abs, v), default=0) - d
    assert min(p, q) >= 0
    old = set(range(2*d+1, 2*d+p+1))
    left = list(marked(u[::-1], d, sorted(old)))
    result = Counter()
    counts = Counter()
    for private in substitutions(old, 2*d+p+1, q):
        h = len(set(private) - old)
        counts[h] += 1
        for (a, x), (b, y) in product(left, marked(v, d, private)):
            key, s = canonical(x+y)
            if s:
                result[h, key] += a*b*s
    # Check all coefficients of the counting polynomial in K.
    for n in range(p+q, p+2*q+1):
        assert sum(num*perm(n-p, h) for h, num in counts.items()) == perm(n, q)
    return tuple((p, q, h, w, z) for (h, w), z in result.items() if z)


@lru_cache(None)
def full_pair(u, v, d):
    """Both words choose private slots after choosing their own marks.

    Unlike pair(), unused alternatives are legal private labels. The
    ordinary labels 2*d+1,... are named by first use across both words.
    """
    for w in (u, v):
        assert len(w) <= 3
        assert set(map(abs, w)) == set(range(1, max(map(abs, w), default=0)+1))
    p = max(map(abs, u), default=0) - d
    q = max(map(abs, v), default=0) - d
    assert min(p, q) >= 0

    def inject(w, size, start):
        for bits in product((0, 1), repeat=d):
            marks = [2*i+1+b for i, b in enumerate(bits)]
            available = set(range(1, start)) - set(marks)
            for private in substitutions(available, start, size):
                names = [None] + marks + list(private)
                end = max(start, max(private, default=0)+1)
                image = tuple(names[x] if x > 0 else -names[-x] for x in w)
                yield (-1)**sum(bits), image, end

    result = Counter()
    counts = Counter()
    for a, x, start in inject(u[::-1], p, 2*d+1):
        for b, y, end in inject(v, q, start):
            h = end - 2*d-1
            counts[h] += 1
            key, s = canonical(x+y)
            if s:
                result[h, key] += a*b*s
    for n in range(p+q, 2*(p+q)+1):
        assert sum(num*perm(n, h) for h, num in counts.items()) == (
            4**d * perm(n+d, p)*perm(n+d, q))
    return tuple((p, q, h, w, z) for (h, w), z in result.items() if z)


def cells(blocks, full=False):
    get = full_pair if full else pair
    for k, (d, rows) in enumerate(blocks):
        for i, row in enumerate(rows):
            for j, col in enumerate(rows[:i+1]):
                c = Counter()
                for (u, a), (v, b) in product(row, col):
                    for p, q, h, w, z in get(u, v, d):
                        c[p, q, h, w] += z*a*b
                yield k, i, j, tuple((p, q, h, w, z)
                                     for (p, q, h, w), z in c.items() if z)


@lru_cache(None)
def cliff(w):
    """Expectations are returned as coefficients of 1 and 1/sqrt(K)."""
    mask = 0
    sign = 1
    for x in w:
        i = abs(x)
        sign *= (-1)**(mask >> i).bit_count()
        mask ^= 1 << (i-1)
    return (sign if not mask else 0, sign if mask.bit_count() == 1 else 0)


def exact_div(a, b):
    q, r = divmod(a, b)
    assert r == 0
    return q


def positive(A, bound):
    """Strict positive definiteness after shifting, by integer elimination."""
    A = [r.copy() for r in A]
    for i, r in enumerate(A):
        r[i] -= bound
    previous = 1
    while A:
        head = A[0]
        if head[0] <= 0:
            return False
        A = [[exact_div(head[0]*x-r[0]*y, previous) for x, y in zip(r[1:], head[1:])]
             for r in A[1:]]
        previous = head[0]
    return True


def kernel(k, n):
    """Return the rows of twice the chosen kernel basis, as sparse pairs."""
    a, b = AB.get(k, ({}, {}))
    piv = {0: (0,), 2: (0, 4), 6: (1, 4), 10: (0,)}.get(k, ())
    free = [j for j in range(n) if j not in piv]
    U = [[] for _ in range(n)]
    for l, j in enumerate(free):
        U[j].append((l, 2, 0))
        if piv:
            p = piv[0]
            x = -2*a.get(j, 0)//a[p]
            y = -2*b.get(j, 0)//a[p] if k == 0 else 0
            assert x*a[p] == -2*a.get(j, 0)
            if k == 0:
                assert y*a[p] == -2*b.get(j, 0) and not b.get(p)
            U[p].append((l, x, y))
        if len(piv) == 2:
            q = piv[1]
            assert not b.get(p) and not a.get(q)
            x = -2*b.get(j, 0)//b[q]
            assert x*b[q] == -2*b.get(j, 0)
            U[q].append((l, x, 0))
    return U, len(free)


# With all unused alternatives allowed, a word reducing to one
# private generator and no mark contributes the negative selected
# generator after summation. This only occurs at d=1 in block 2.
MISS = {2: {2: 2, 6: -2, 9: 2}}


def full_kernel(k, n, d, K):
    """Rows of the full marked kernel basis times 2*(K-d)."""
    a, b = AB.get(k, ({}, {}))
    e = MISS.get(k, {})
    r = K-d
    pivot = {0: 0, 2: 0, 6: 1, 10: 0}.get(k)
    U = [[] for _ in range(n)]
    free = [j for j in range(n) if j != pivot]
    for l, j in enumerate(free):
        U[j].append((l, 2*r, 0))
        if pivot is not None:
            assert not e.get(pivot) and not b.get(pivot)
            x = exact_div(-2*(r*a.get(j, 0)-e.get(j, 0)), a[pivot])
            y = exact_div(-2*K*b.get(j, 0), a[pivot])
            U[pivot].append((l, x, y))
    return U, len(free)


def verify(K, blocks, table, full=False):
    assert K >= 6
    data = json.loads((DIR / f'E{K}.json').read_text(encoding='utf8'))
    assert len(data) == len(blocks) == 12
    bases = []
    lower = SCALE
    for k, (Z, (d, rows)) in enumerate(zip(data, blocks)):
        U, n = full_kernel(k, len(rows), d, K) if full else kernel(k, len(rows))
        bases.append(U)
        assert len(Z) == n and all(len(r) == n for r in Z)
        assert all(type(x) is int for r in Z for x in r)
        assert Z == [list(col) for col in zip(*Z)]
        while lower and not positive(Z, lower):
            lower //= 2
        assert lower
    D = 8*(perm(K, 3)**2 if full else perm(K, 5))
    common = perm(K, 4)**2 if full else 1
    den = 4*K*SCALE*D*common
    R, S = Counter({(): -2*den}), Counter({(): -2*den})
    for raw in ((), (1,), (-1,), (1, -1)):
        key, s = canonical(raw)
        R[key] += s*den

    for k, i, j, entries in table:
        d = blocks[k][0]
        n = K-2*d
        u, v = AB.get(k, ({}, {}))
        a, b = u.get(i, 0), v.get(i, 0)
        c, f = u.get(j, 0), v.get(j, 0)
        X = Y = 0
        for (l, x, y), (m, t, z) in product(bases[k][i], bases[k][j]):
            g = data[k][l][m] * (1+(i != j))
            X += g*(K*x*t+y*z)
            Y += g*K*(x*z+y*t)
        if full:
            multiple = exact_div(common, (K-d)**2)
            X *= multiple
            Y *= multiple
        gram0 = gram1 = 0
        for p, q, h, w, coeff in entries:
            number = perm(K-d, p)*perm(K-d, q) if full else perm(n, q)
            factor, rem = divmod(D, (1 << d)*number)
            assert rem == 0
            g = coeff*factor*perm(n if full else n-p, h)
            l, m = cliff(w)
            gram0 += g*l
            gram1 += g*m
            R[w] += X*g
            S[w] += Y*g
        if full:
            e = MISS.get(k, {})
            r = K-d
            x, y = r*a-e.get(i, 0), r*c-e.get(j, 0)
            assert r*r*gram0 == D*(x*y + K*b*f)
            assert r*r*gram1 == D*K*(x*f + b*y)
        else:
            assert gram1 == D*(a*f+b*c)
            assert gram0 == D*a*c + (D*b*f//n if n else 0)
            assert (not n and b*f == 0) or (n and (D*b*f) % n == 0)
    # Every multiplier annihilates the Clifford functional exactly.
    c0 = c1 = 0
    precision = 10**32
    lo = isqrt(precision**2//K)
    err = largest = 0
    for w in R.keys() | S.keys():
        a, b = cliff(w)
        c0 += K*a*R[w]+b*S[w]
        c1 += a*S[w]+b*R[w]
        bound = max(abs(precision*R[w]+t*S[w]) for t in (lo, lo+1))
        err += bound
        largest = max(largest, bound)
    assert c0 == c1 == 0
    unit = den*precision
    assert err*10**7 < unit
    if 8 <= K <= 40:
        assert lower >= 400000
        assert err*10**9 < 2*unit and largest*10**10 < unit
    print(f'K={K} shift={lower}/{SCALE}  residual upper bounds in 1e-15 units: '
          f'L1={(err*10**15+unit-1)//unit} Linf={(largest*10**15+unit-1)//unit}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    keys = list(map(int, sys.argv[1:])) or sorted(
        int(p.stem[1:]) for p in DIR.glob('E*.json') if p.stem[1:].isdigit())
    assert keys
    blocks = setup(3)
    for full in (False, True):
        group = [K for K in keys if (K >= 38) == full]
        if group:
            table = list(cells(blocks, full))
            assert len(table) == 696
            for K in group:
                verify(K, blocks, table, full)
