"""An independent support search for the ordinary three-out-of-four problem.

This script reads no SAT clauses or proof tree. It also checks the four-symbol
polynomial construction and the distinct scheme of Bogdanov and Chen.
Python 3.10 or later. MIT license.
"""
from collections import Counter
from itertools import combinations, product

PAIRS = tuple(combinations(range(4), 2))
TRIPLES = tuple(combinations(range(4), 3))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def mask(indices):
    return sum(1 << i for i in indices)


def bits(m):
    while m:
        low = m & -m
        yield low.bit_length() - 1
        m ^= low


def projection(word, keep):
    return tuple(word[j] for j in keep)


def exclude():
    # Partial supports A and B grow one word at a time. Each unmet view
    # requires at least one compatible completion on the opposite side.
    words = list(product(range(3), repeat=4))
    fibers = {}
    for j, word in enumerate(words):
        for pair in PAIRS:
            key = (pair, projection(word, pair))
            fibers[key] = fibers.get(key, 0) | (1 << j)
    conflict = [mask(i for i, w in enumerate(words)
                     if any(projection(w, t) == projection(v, t) for t in TRIPLES))
                for v in words]
    count = [0, 0, 0]

    def extend(a, b, ban_a, ban_b, depth):
        count[0] += 1
        count[2] = max(count[2], depth)
        choice = None
        for fiber in fibers.values():
            if bool(fiber & a) == bool(fiber & b):
                continue
            need_a = not (fiber & a)
            options = fiber & ~(ban_a if need_a else ban_b)
            if options == 0:
                count[1] += 1
                return
            if choice is None or options.bit_count() < choice[0].bit_count():
                choice = (options, need_a)
        if choice is None:
            raise ValueError(("feasible supports", list(bits(a)), list(bits(b))))
        options, need_a = choice
        for w in bits(options):
            if need_a:
                extend(a | (1 << w), b, ban_a, ban_b | conflict[w], depth + 1)
            else:
                extend(a, b | (1 << w), ban_a | conflict[w], ban_b, depth + 1)

    # Ordinary shares permit a separate renaming of each alphabet.
    # No word of B is fixed here.
    extend(1, 0, 0, conflict[0], 1)
    print("Ternary supports excluded. Calls, closed branches, maximum depth:", *count)


def multiply(a, b):
    # Bit coordinates of 1 and u, where u squared equals 1 + u.
    v = (a if b & 1 else 0) ^ (a << 1 if b & 2 else 0)
    return v ^ (7 if v & 4 else 0)


def construction(s):
    return [tuple(a ^ multiply(b, x) ^ multiply(s, multiply(x, x))
                  for x in range(4)) for a, b in product(range(4), repeat=2)]


def bc4(s):
    # Theorem 1 of Bogdanov and Chen, IACR ePrint 2026/2008, pp. 2-4.
    even = [x for x in product(range(2), repeat=4) if sum(x) % 2 == 0]
    return [tuple(2 * a + b for a, b in zip(x, y))
            for x, y in product(even, repeat=2)
            if sum(x[i] * y[j] for i, j in PAIRS) % 2 == s]


def check(generator, perfect):
    a, b = generator(0), generator(1)
    require(a and b, "empty support")
    for keep in TRIPLES:
        require(set(projection(v, keep) for v in a).isdisjoint(
                projection(w, keep) for w in b), "reconstruction")
    for keep in PAIRS:
        p, q = (Counter(projection(w, keep) for w in side) for side in (a, b))
        require(p.keys() == q.keys(), "support mismatch")
        if perfect:
            require(all(p[v] * len(b) == q[v] * len(a) for v in p), "probability mismatch")
    print(generator.__name__, "support sizes", len(a), len(b), "all pairs and triples verified")


if __name__ == "__main__":
    exclude()
    check(construction, True)
    check(bc4, False)
    print("PASS")
