"""Upper certificate for the infinite level-three optimization.

Pure Python. Run with python -B upper.py. Uses the orbit and pattern
conventions of check.py. No positivity or rank assumption on a solver's
output enters this test.
"""
from collections import Counter
from itertools import permutations
import json
from check import HERE, SCALE, canonical, patterns, rename, seeds, check_block


def ordered(d):
    for w in patterns(3):
        names = sorted(set(map(abs, w)))
        for order in permutations(names, d):
            labels = list(order) + sorted(set(names)-set(order))
            z = tuple((1 if x > 0 else -1)*(labels.index(abs(x))+1) for x in w)
            yield rename(z, d)


def image(w, d, bit):
    # Exchange marks 1 and 2, or exchange families (then normalize again).
    if bit & 2:
        assert d >= 2
        w = tuple(x if abs(x) > 2 else (1 if x > 0 else -1)*(3-abs(x))
                  for x in w)
    if not bit & 1:
        return w, 1
    sign = (-1)**sum(i != -j for i in w if i > 0 for j in w if j < 0)
    swapped = tuple(-i for i in w if i < 0)+tuple(-i for i in w if i > 0)
    return rename(swapped, d), sign


def blocks(d):
    # These are simply choices of linear combinations of tested rows.
    # The upper bound requires no assertion that they span.
    group = range(4 if d >= 2 else 2)
    seen = set()
    lists = [[] for _ in group]
    for w in ordered(d):
        if w in seen:
            continue
        transforms = [image(w, d, i) for i in group]
        seen.update(v for v, _ in transforms)
        for chi in group:
            c = Counter()
            for bit, (v, s) in enumerate(transforms):
                c[v] += s*(-1)**((bit & chi).bit_count())
            terms = sorted((v, s) for v, s in c.items() if s)
            if terms:
                t = abs(terms[0][1])
                assert all(abs(a) == t for _, a in terms)
                lists[chi].append([(v, a//t) for v, a in terms])
    assert seen == set(seeds(d))
    return lists


def add(coeff, w, g):
    key, sign = canonical(w)
    if sign:
        coeff[key] += sign*g


def verify_tail(prim):
    names = sorted({key for w in patterns(6) for key, sign in [canonical(w)] if sign})
    assert len(names) == 176 and len(prim) == 175 and names[0] == ()
    assert all(type(x) is int and abs(x) <= SCALE for x in prim)
    values = dict(zip(names, [SCALE]+prim))
    for d in range(4):
        check_block(d, True, [(0, values)])
    score = 0
    for w in ((), (1,), (-1,), (1, -1)):
        key, sign = canonical(w)
        score += sign*values[key]
    assert score == 2222432523575984
    print('lower bound:', score, '/', 4*SCALE)


def certify(data):
    coeff = Counter()
    for raw in ((), (1,), (-1,), (1, -1)):
        add(coeff, raw, SCALE**2)
    cursor = 0
    for d in range(4):
        for rows in blocks(d):
            n = len(rows)
            packed = data[cursor]
            cursor += 1
            assert len(packed) == n*(n+1)//2 and all(type(v) is int for v in packed)
            R = [packed[i*(i+1)//2:(i+1)*(i+2)//2] for i in range(n)]
            for i, row in enumerate(rows):
                for j, col in enumerate(rows[:i+1]):
                    g = (1+(i != j))*sum(a*b for a, b in zip(R[i], R[j]))
                    for u, a in row:
                        for v, b in col:
                            for mask in range(1 << d):
                                # A set bit keeps the same mark. Fresh names
                                # are used for every other right slot.
                                right = tuple(x if abs(x) <= d and mask >> (abs(x)-1) & 1
                                              else x+(3 if x > 0 else -3) for x in v)
                                add(coeff, u[::-1]+right, a*b*g*(-1)**(d-mask.bit_count()))
    assert cursor == len(data) == 12
    numerator = coeff[()] + sum(abs(z) for w, z in coeff.items() if w)
    denominator = 4*SCALE**2
    assert numerator == 2222432523577299275113031307609
    assert numerator*10**13 < 5556081308944*denominator
    print('upper bound:', numerator, '/', denominator)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    prim, data = json.loads((HERE/'dual.json').read_text())
    verify_tail(prim)
    certify(data)
