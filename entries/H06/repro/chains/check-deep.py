"""Check the sufficient condition and full honest terminal measures on finite set families."""
from collections import Counter
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import prod
from operator import and_

def check(family, m, optimize, q=F(1, 2), v=2):
    largest = (1 << m) - 1
    assert largest in family
    matrix = [[int(bool(s & (1 << j))) for j in range(m)] for s in family]
    p, weight = optimize(matrix)
    def mass(s):
        return sum((a for j, a in enumerate(weight) if s & (1 << j)), F(0))
    active = [s for s in family if mass(s) < 1]
    core = {s: reduce(and_, (u for u in family if u & s == u)) for s in active}
    if any(mass(c) < p for c in core.values()):
        return None
    labels = list(product(range(m), repeat=v))
    laws = {s: Counter() for s in family}
    all_one = Counter()
    for seq in labels:
        w = prod(weight[j] for j in seq)
        all_one[(seq, v, 0)] += w
        for s in family:
            path = w
            for h, j in enumerate(seq):
                if not (s & (1 << j)) and path:
                    candidates = [t for t in active if s & t == s]
                    assert candidates and all(core[t] & s == core[t] for t in candidates)
                    for t in candidates:
                        laws[s][seq, h, core[t]] += path * (1 - q) / len(candidates)
                    path *= q
            laws[s][seq, v, 0] += path
    for s in family:
        assert sum(laws[s].values()) == 1
        assert all(laws[s][record] >= q**v * a for record, a in all_one.items())
        for u in family:
            if u & s == u:
                assert all(a <= len(family) * q**(-v) * laws[u][rec] for rec, a in laws[s].items())
    if active:
        response = Counter()
        for seq in labels:
            prob = prod(weight[j] for j in seq)
            for bits in product((0, 1), repeat=v):
                if 0 not in bits:
                    continue
                h = bits.index(0)
                if not all(bits[h+1:]):
                    continue
                for R in set(core.values()):
                    if not R & (1 << seq[h]):
                        response[h, R] += prob * q**sum(bits) * (1-q)**(v-sum(bits))
        null = q**v + sum(max(response[h, R] for R in core.values()) for h in range(v))
    else:
        null = q**v
    assert null == q**v + v*(1-q)*q**(v-1)*(1-p)
    return p, null

def run(optimize):
    successes = deep = 0
    for k in range(64):
        family = [i+1 for i in range(6) if k & (1 << i)] + [7]
        if check(family, 3, optimize) is None:
            continue
        successes += 1
        deep += any(s != u and u != t and s & u == s and u & t == u
                    for s in family for u in family for t in family)
    example = check([1,2,3,5,7], 3, optimize)
    assert example == (F(1,2), F(1,2))
    four = check([1,5,13,2,10,15], 4, optimize, q=F(1,3), v=3)
    assert four == (F(1,2), F(4,27))
    assert check(list(range(1,8)), 3, optimize) is None
    return dict(three_label_principal_families_examined=64,certified_by_selected_optimizer=successes,
                with_at_least_three_inclusion_levels=deep,four_level_example=str(four[1]),
                nested_example_with_inactive_empty_core=str(example[1]))
