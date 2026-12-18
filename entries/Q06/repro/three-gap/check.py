"""Independent integer certificate for the two level-three thresholds.

Use Python 3.10+ without -O. No SDP package or other project file is used.
Anchor 0 denotes the leading matrices at infinity. Positive anchors 38..40
use the reserve-both rule. The larger anchors use the complete rule.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, perm
from pathlib import Path
import json

SCALE = 10**15
HERE = Path(__file__).resolve().parent


def rename(w, d=0):
    names = list(range(1, d+1))
    out = []
    for x in w:
        if abs(x) not in names:
            names.append(abs(x))
        j = names.index(abs(x))+1
        out.append(j if x > 0 else -j)
    return tuple(out)


def normal(w):
    inversions = sum(i < 0 < j and i != -j
                     for k, j in enumerate(w) for i in w[:k])
    out = []
    for side in (1, -1):
        stack = []
        for x in w:
            if side*x > 0:
                if stack and stack[-1] == x:
                    stack.pop()
                else:
                    stack.append(x)
        out.extend(stack)
    return rename(out), (-1)**inversions


@lru_cache(None)
def canonical(w):
    forms = {normal(tuple(s*x for x in v)) for v in (w, w[::-1]) for s in (-1, 1)}
    key, sign = min(forms)
    return key, (0 if (key, -sign) in forms else sign)


def patterns(limit, w=()):
    yield w
    if len(w) < limit:
        for a in range(1, 2+max(map(abs, w), default=0)):
            for x in (a, -a):
                if w and (w[-1] == x or w[-1] < 0 < x):
                    continue
                yield from patterns(limit, w+(x,))


def seeds(d):
    rows = set()
    for w in patterns(3):
        names = set(map(abs, w))
        for order in permutations(sorted(names), d):
            labels = list(order)+sorted(names-set(order))
            z = tuple((1 if x > 0 else -1)*(labels.index(abs(x))+1) for x in w)
            rows.add(rename(z, d))
    return sorted(rows)


def matchings(d, full):
    # Fix the three left slots. Each right slot can match an unused left
    # slot or use a fresh name. Decide the right slots in order.
    def rec(images, unused):
        j = len(images)+1
        if j == 4:
            s = sum(i == x for i, x in enumerate(images[:d], 1))
            n = len(set(images) | {1, 2, 3}) - (2*d-s)
            yield tuple([0]+images), s, n
            return
        for i in sorted(unused):
            if i <= d and j <= d and i != j:
                continue
            if not full and ((i <= d) != (j <= d)):
                continue
            yield from rec(images+[i], unused-{i})
        yield from rec(images+[3+j], unused)
    yield from rec([], {1, 2, 3})


def exact_div(a, b):
    q, r = divmod(a, b)
    assert r == 0
    return q


def bareiss(A):
    # Positive leading pivots are equivalent to strict positivity here.
    prev = 1
    while A:
        top = A[0]
        p = top[0]
        assert p > 0
        A = [[exact_div(p*x - r[0]*y, prev) for x, y in zip(r[1:], top[1:])]
             for r in A[1:]]
        prev = p


def check_block(d, full, samples):
    rows = seeds(d)
    assert len(rows) == [17, 33, 42, 24][d]
    coeff = list(matchings(d, full))
    entries = []
    for i, u in enumerate(rows):
        for j, v in enumerate(rows[:i+1]):
            terms = Counter()
            for image, s, n in coeff:
                z = tuple(image[x] if x > 0 else -image[-x] for x in v)
                key, sign = canonical(u[::-1]+z)
                if sign:
                    terms[s, n, key] += sign*(-1)**(d-s)
            entries.append((i, j, terms))
    for K, values in samples:
        A = [[0]*len(rows) for _ in rows]
        weights = {}
        for _, s, n in coeff:
            weights[s, n] = (perm(K-2*d+(s if full else 0), n)
                             if K else int(n == 2*(3-d)))
        for s in range(d+1):
            # Count completions at fixed pairs of marks, including their
            # binomial multiplicity. Check the leading coefficient too.
            total = sum(weights[t, n] for _, t, n in coeff if s == t)
            expected = perm(K-(d if full else 2*d), 3-d)**2 if K else 1
            assert total == comb(d, s)*expected
        for i, j, terms in entries:
            A[i][j] = A[j][i] = sum(a*weights[s, n]*values[w]
                                      for (s, n, w), a in terms.items())
        bareiss(A)


def check(table):
    names = sorted({key for w in patterns(6) for key, sign in [canonical(w)] if sign})
    assert names[0] == () and len(names) == 176
    assert [k for k, _ in table] == [0,80,58,51,47,45,44,43,42,41,40,39,38]
    data = {False: [], True: []}
    for idx, (K, coeffs) in enumerate(table):
        assert len(coeffs) == 175 and all(type(x) is int and abs(x) <= SCALE for x in coeffs)
        if K:
            coeffs = [x*1000 for x in coeffs]
            assert all(abs(x) <= SCALE for x in coeffs)
        values = dict(zip(names, [SCALE]+coeffs))
        full = K == 0 or K >= 41
        data[full].append((K, values))
        def L(w):
            key, sign = canonical(w)
            return sign*values[key]
        score = SCALE + L((1,)) + L((-1,)) + L((1,-1))
        gap = score - 2*SCALE
        assert gap > 0
        if K == 0:
            assert score*10**8 > 55560813*4*SCALE
            left = 81
        elif full:
            left = table[idx+1][0]+1
        else:
            left = K
        if K:
            assert K >= left
        assert left*gap**2 > 4*SCALE**2
        if K == 41:
            assert 10**6*(left*gap**2-4*SCALE**2) > 4*SCALE**2
        print(K, left, score, flush=True)
    for full, samples in data.items():
        for d in range(4):
            check_block(d, full, samples)
    print('All 52 integer matrices are strictly positive definite.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    check(json.loads((HERE/'points.json').read_text()))
