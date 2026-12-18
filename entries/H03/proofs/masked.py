"""Check full-view simulation and optimal cheating for three isolated holders."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json


def words(n):
    return list(product((0, 1), repeat=n))


def complete(prefix, bit):
    return prefix + ((bit+sum(prefix)) % 2,)


def views(secret, simulated):
    result = Counter()
    for a, j, coin, pads in product(range(2), range(3), range(2), words(2)):
        x = int(j == secret or coin)
        r = complete(pads, 0)
        if simulated:
            y = complete(pads, a)
            reply = None if x else y[j]
        else:
            prefix = tuple(r[i] ^ (a * (i == secret)) for i in range(2))
            y = complete(prefix, a)
            reply = None if x else r[j]
        assert x or (j != secret and reply == y[j])
        result[a, j, x, y, reply] += 1
    return result


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    for secret in range(3):
        assert views(secret, True) == views(secret, False)
    best = Fraction()
    count = 0
    for p, q, z in product(words(2), words(2), words(3)):
        y = [complete(p,0), complete(q,1)]
        rejected = sum((not x) and y[a][j] != z[j] for a,j,x in
                       product(range(2), range(3), range(2)))
        assert rejected > 0
        best = max(best, 1-Fraction(rejected,12))
        count += 1
    assert count == 128 and best == Fraction(11,12)
    print(json.dumps(dict(verified=True, secrets=3, tables=count, acceptance=str(best)),
                     sort_keys=True))


if __name__ == "__main__":
    main()
