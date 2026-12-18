"""Gaussian-integer Pauli algebra: transpose identities, full witnesses and ranks."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from random import Random
import json


def add(*terms):
    result = {}
    for term in terms:
        for key, value in term.items():
            result[key] = result.get(key, 0) + value
    return {key: n for key, n in result.items() if n}


def scale(n, term):
    return {key: value * n for key, value in term.items() if value * n}


def prod(left, right):
    """A key represents i^h X^u Z^v, with h in {0,1}. Coefficients are signed integers."""
    result = {}
    for (u, v, h), a in left.items():
        for (x, y, j), b in right.items():
            sign = -1 if ((v & x).bit_count() + ((h + j) // 2)) % 2 else 1
            key = (u ^ x, v ^ y, (h + j) % 2)
            result[key] = result.get(key, 0) + sign * a * b
    return {key: n for key, n in result.items() if n}


def ptranspose(term, mask):
    return {key: n * (-1) ** ((key[0] & key[1] & mask).bit_count())
            for key, n in term.items()}


ID = {(0, 0, 0): 1}


def clifford(k):
    n = k // 2
    gamma = []
    for j in range(n):
        zprefix = (1 << j) - 1
        gamma.extend([{(1 << j, zprefix, 0): 1}, {(1 << j, zprefix | (1 << j), 1): 1}])
    if k % 2:
        gamma.append({(0, (1 << n) - 1, 0): 1})
    return gamma


def receiver_obs(shift, scale_factor, rng):
    choices = [(0, 0, 0), (1 << shift, 0, 0), (0, 1 << shift, 0),
               (1 << shift, 1 << shift, 1)]
    return add(*({rng.choice(choices): rng.choice((-1, 1))} for _ in range(scale_factor)))


def witness_trials(weights, rng):
    k = len(weights)
    gamma = clifford(k)
    n = k // 2
    scale_factor = 4
    total = sum(weights)
    radius = isqrt(sum(w * w for w in weights))
    assert radius * radius == sum(w * w for w in weights)
    grad = add(*(scale(w, a) for w, a in zip(weights, gamma)))
    assert prod(grad, grad) == scale(radius ** 2, ID)
    for i, a in enumerate(gamma):
        assert prod(a, a) == ID
        for b in gamma[:i]:
            assert not add(prod(a, b), prod(b, a))
    count = 0
    for _ in range(17):
        obs_b = [receiver_obs(n, scale_factor, rng) for _ in gamma]
        obs_c = [receiver_obs(n + 1, scale_factor, rng) for _ in gamma]
        x_b, x_c = [add(*(scale(w, prod(a, v)) for w, a, v in zip(weights, gamma, obs)))
                    for obs in (obs_b, obs_c)]
        mixed = add(*(scale(w, prod(b, c)) for w, b, c in zip(weights, obs_b, obs_c)))
        base = scale(total * scale_factor ** 2, ID)
        win = add(base, scale(scale_factor, add(x_b, x_c)), mixed)
        gap = add(scale(2 * (total + radius) * scale_factor ** 2, ID), scale(-1, win))
        r = radius * scale_factor
        for obs, x, mask in ((obs_b, x_b, (1 << n) - 1), (obs_b, x_b, 1 << n),
                              (obs_c, x_c, 1 << (n + 1))):
            xp = ptranspose(x, mask)
            e = add(*(scale(w*w, prod(v, v)) for w, v in zip(weights, obs)))
            assert add(prod(x, x), ptranspose(prod(xp, xp), mask)) == scale(2, e)
            q1 = add(scale(r, ID), scale(-1, x))
            q2 = add(scale(r, ID), scale(-1, xp))
            decomposition = add(prod(q1, q1), ptranspose(prod(q2, q2), mask),
                                scale(2, add(scale(r*r, ID), scale(-1, e))))
            assert decomposition == scale(4*r, q1)
            correct_minus_joint = add(scale(2, base), scale(2 * scale_factor, x), scale(-1, win))
            assert scale(4*r, gap) == add(scale(4*r, correct_minus_joint), scale(2*scale_factor, decomposition))
            count += 1
    return count


def rank_trials():
    tested = 0
    for k in range(2, 15):
        operators = clifford(k)
        for basis in range(1 << (k // 2)):
            positions = {basis}
            for term in operators:
                (u, v, h), = term
                positions.add(basis ^ u)
            assert len(positions) == k // 2 + 1
            tested += 1
    return tested


if __name__ == "__main__":
    rng = Random(172)
    tests = sum(witness_trials(w, rng) for w in ((3, 4), (2, 3, 6), (1, 1, 1, 1), (1, 1, 1, 2, 3)))
    negativity = 0
    for r in (F(5, 7), F(7, 11)):
        for j in range(130):
            t = F(j, 129)
            if t > r:
                assert max(0, (3*t - 1)/4) >= 2*(t*t - r*r)/(1+t)**2
                negativity += 1
    result = {"verified": True, "tripartite_integer_witness_checks": tests,
              "exact_occupation_basis_spans": rank_trials(), "isotropic_marginal_checks": negativity,
              "max_clifford_keys_in_span_check": 14}
    Path(__file__).with_suffix(".json").write_bytes((json.dumps(result, indent=2) + "\n").encode())
    print("PASS", result)

