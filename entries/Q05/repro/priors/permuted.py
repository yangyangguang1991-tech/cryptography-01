"""Exact priors degree-four certificate with private-slot permutation averaging.

Run: python -B permuted.py [fine4.json]
No numerical solver. Moment coefficients are accumulated as integers.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial
from pathlib import Path
import json
import sys

from mobius import entries, entry, objective, setup


# Ordered as in mobius.setup(4, 4, "all", 4). For K >= 64 and r = K - 6,
# rescale each PSD multiplier by 1 + TILT[k]/r, a nonnegative scalar.
TILT = (2, 2, 1, 1, 0, 0, 0, 0, -1, -1, -2, -1, -58, -15, -4, -20, -3, 0, -8, 2)


def orbit_sum(column, d, t):
    """Sum, without dividing, over the full (t-d)! relative permutations."""
    result = Counter()
    for perm in permutations(range(d + 1, t + 1)):
        image = (0, *range(1, d + 1), *perm)
        for word, coefficient in column:
            # Keep each marked label and preserve the sign (the family).
            target = tuple(image[x] if x > 0 else -image[-x] for x in word)
            result[target] += coefficient
    return tuple((word, v) for word, v in result.items() if v)


def upper(coefficients, denominator):
    return Fraction(coefficients[()] + sum(abs(v) for w, v in coefficients.items() if w),
                    denominator)


def verify(path, *, with_tilt=False):
    with open(path, encoding="utf-8-sig") as handle:
        config, scale, factors = json.load(handle)
    assert config == [4, 4, "all", 4]
    assert type(scale) is int and scale > 0
    t = config[0]
    blocks = setup(*config)
    assert len(factors) == len(blocks) == len(TILT)
    assert 64 - 6 + min(TILT) >= 0
    summed = []
    for (d, block), X in zip(blocks, factors):
        assert len(X) == len(block) and X and X[0]
        assert all(len(row) == len(X[0]) for row in X)
        assert all(type(x) is int for row in X for x in row)
        summed.append([orbit_sum(col, d, t) for col in block] if d < t else [])

    # The original Gram multipliers are untouched. A right-hand permutation
    # sum suffices: two independent permutations have uniform relative order.
    fixed = Counter({w: value * scale**2 for w, value in objective().items()})
    correction = Counter()
    first, second = Counter(), Counter()
    common = factorial(t)
    for k, i, j, disjoint in entries(blocks):
        d, block = blocks[k]
        X = factors[k]
        gram = sum(x*y for x, y in zip(X[i], X[j])) * (1 if i == j else 2)
        if not gram:
            continue
        for word, value in disjoint.items():
            fixed[word] += gram * value
            # Linear term from rescaling H, also needed for d=t.
            first[word] += common * TILT[k] * gram * value
        if d == t:
            continue
        count = factorial(t - d)
        matched_sum = entry(block[i], summed[k][j], d, True)
        weight = gram * (t - d) * (common // count)
        # Each increment is the original correction from this block.
        # The new multiplier adds its product with TILT[k] at order r^(-2).
        for word in matched_sum.keys() | disjoint.keys():
            diff = matched_sum.get(word, 0) - count * disjoint.get(word, 0)
            increment = weight * diff
            correction[word] += increment
            first[word] += increment
            second[word] += TILT[k] * increment

    base = upper(fixed, 4 * scale**2)
    denominator = 4 * scale**2 * common
    finite = upper(correction, denominator)
    if with_tilt:
        return base, finite, upper(first, denominator), upper(second, denominator)
    return base, finite


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run Python without -O so certificate checks are enabled.")
    filename = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("fine4.json")
    base, finite, first, second = verify(filename, with_tilt=True)
    print("U(L) =", base)
    print("U(J_permuted) =", finite)
    assert base == Fraction(10877169575227983043199, 2 * 10**22)
    assert finite == Fraction(921633699036682462144671, 2 * 10**22)
    assert base < Fraction(543858479, 10**9)
    assert finite < Fraction(46082, 1000)
    print("U(first order) =", first)
    print("U(second order) =", second)
    assert first == Fraction(1220853838866356047977383, 3 * 10**22)
    assert second == Fraction(1572922928134188611990731, 3 * 10**22)
    assert first < Fraction(40696, 1000)
    assert second < Fraction(52431, 1000)
    print("Both exact certificates passed.")
