"""K=17 level two. Direct 868 by 868 integer verification. Python 3.10+.

The only reduction for positivity is averaging over permutations fixing
labels 1 and 2. The proof is in the companion note. All checks use integers.
"""
from itertools import product
from functools import lru_cache

K = 17
D = 10**12
VALUES = [
    D, 252393653478, 12961141768, 6348732893, 1150127783, 3671936865,
    21783283435, -225410934289, -952507624157, 691139681, 12460668052,
    -244961711850, -1580988526, -954310488892, 980366250412, -423335487,
    -8668039029, 959431847263, -965675220326,
]


def relabel(word, fixed=0):
    ids = {x: x for x in range(1, fixed+1)}
    return tuple(ids.setdefault(abs(x), 1+len(ids))*(1 if x > 0 else -1)
                 for x in word)


def rewrite(w):
    """Local adjacent rewriting using only involutions and signed swaps."""
    sign = 1
    while True:
        for i, (a, b) in enumerate(zip(w, w[1:])):
            if a == b:
                w = w[:i]+w[i+2:]
                break
            if a < 0 < b:
                if a != -b:
                    sign = -sign
                w = w[:i]+(b, a)+w[i+2:]
                break
        else:
            return relabel(w), sign


@lru_cache(None)
def identify(pattern):
    forms = [rewrite(tuple(s*x for x in w))
             for w in (pattern, pattern[::-1]) for s in (-1, 1)]
    name, sign = min(forms)
    return name, 0 if (name, -sign) in forms else sign


def check_identities():
    # Four abstract labels suffice for all raw word identities to degree four.
    alphabet = (-4, -3, -2, -1, 1, 2, 3, 4)
    words = {relabel(w) for n in range(5) for w in product(alphabet, repeat=n)}
    labels = sorted({name for w in words for name, s in [identify(w)] if s})
    assert labels[0] == () and len(labels) == len(VALUES) == 19
    table = dict(zip(labels, VALUES))
    assert all(type(x) is int and abs(x) <= D for x in table.values())

    def L(w):
        key, s = identify(relabel(w))
        return s*table[key] if s else 0

    for w in words:
        assert L(w) == L(w[::-1]) == L(tuple(-x for x in w))
        for i, (x, y) in enumerate(zip(w, w[1:])):
            if x == y:
                assert L(w) == L(w[:i]+w[i+2:])
            if x*y < 0:
                assert L(w) == (1 if x == -y else -1)*L(w[:i]+(y, x)+w[i+2:])
    return L


def pd(M):
    """Exact fraction-free leading minor signs."""
    A = [row[:] for row in M]
    last = 1
    for t in range(len(A)):
        pivot = A[t][t]
        if pivot <= 0:
            return False
        for i in range(t+1, len(A)):
            for j in range(t+1, i+1):
                u = pivot*A[i][j] - A[i][t]*A[j][t]
                q, r = divmod(u, last)
                assert not r
                A[i][j] = q
        last = pivot
    return True


def verify():
    L = check_identities()
    letters = [i for i in range(-K, K+1) if i]
    rows = [()] + [(i,) for i in letters] + [
        (i, j) for i in letters for j in letters if i != j and not i < 0 < j]
    assert len(rows) == len(set(rows)) == 868
    M = [[L(u[::-1]+v) for v in rows] for u in rows]
    assert all(M[i][i] == D and M[i] == list(col) for i, col in enumerate(zip(*M)))
    ids = {}
    groups = [ids.setdefault(relabel(w, 2), len(ids)) for w in rows]
    assert len(ids) == 31
    A = [[0]*len(ids) for _ in ids]
    for i, row in zip(groups, M):
        for j, x in zip(groups, row):
            A[i][j] += x
    # The fixed-space indicator basis is orthogonal but not normalized.
    assert pd(A)
    shifted = [r.copy() for r in A]
    for i in groups:
        shifted[i][i] -= 489
    assert pd(shifted)
    N = D+L((1,))+L((-1,))+L((1, -1))
    assert N == 2485153557368
    assert N > 2*D and K*(N-2*D)**2 > 4*D*D
    print('Full matrix and fixed-space dimensions:', len(M), len(A))
    print('Numerator and denominator:', N, 4*D)
    print('Integer separation:', K*(N-2*D)**2 - 4*D**2)
    return A, groups


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    verify()
