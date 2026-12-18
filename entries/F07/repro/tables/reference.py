"""Exact finite checks for the reference-table protocol (standard library only)."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from random import Random
import json


def count_vectors(total, size):
    if size == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in count_vectors(total - first, size - 1):
            yield (first,) + rest


def systematic_rows():
    laws = 0
    rows = 0
    for k in range(2, 5):
        for denom in range(1, 7):
            for counts in count_vectors(denom, k):
                p = tuple(F(x, denom) for x in counts)
                cdf = [sum(p[:i], F()) for i in range(k + 1)]
                for width in range(1, 8):
                    cuts = sorted({F(0), F(1), *((width * v) % 1 for v in cdf)})
                    mean = [F() for _ in p]
                    lo = [width] * k
                    hi = [0] * k
                    for left, right in zip(cuts, cuts[1:]):
                        offset = (left + right) / 2
                        actual = [0] * k
                        for slot in range(width):
                            u = (slot + offset) / width
                            x = next(i for i in range(k) if cdf[i] <= u < cdf[i + 1])
                            actual[x] += 1
                        for i, n in enumerate(actual):
                            assert abs(n - width * p[i]) < 1
                            lo[i] = min(lo[i], n)
                            hi[i] = max(hi[i], n)
                            mean[i] += (right - left) * n / width
                        rows += 1
                    assert tuple(mean) == p and all(b - a <= 1 for a, b in zip(lo, hi))
                    laws += 1
    return laws, rows


def domination():
    cases = 0
    for k, width in ((2, 3), (3, 3), (3, 4)):
        histograms = list(count_vectors(width, k))
        for first in histograms:
            upper = tuple(F(x + 1, width + k) for x in first)
            factor = F(width + k, width)
            allowed = [row for row in histograms if all(abs(a - b) <= 1 for a, b in zip(row, first))]
            for second in allowed:
                for third in allowed:
                    for i, j in product(range(k), repeat=2):
                        assert F(second[i] * third[j], width ** 2) <= factor ** 2 * upper[i] * upper[j]
                        cases += 1
    return cases


def privacy_view(secret, from_simulator):
    """Two adaptive, different questions. The first reads two of three locations."""
    result = Counter()
    for c, a, b1, first_response, unused in product(range(8), repeat=5):
        # A and B commitments are uniform given the logical data. Decode offsets chosen by the receiver.
        u = (5 * c + 1) % 8
        d = (a ^ (c >> 1) ^ 4) % 8
        i_mask = (3, 5, 6)[(b1 + c) % 3]
        s_i = first_response & i_mask
        j_mask = (3, 5, 6)[(a + s_i + 2 * b1) % 3]
        if from_simulator:
            # Only the first question's marginal of the logical record is needed.
            z_i = secret & i_mask
            y_i = (s_i ^ b1) & i_mask
            x_overlap = (z_i ^ c ^ u ^ d ^ y_i) & (i_mask & j_mask)
            r_j = ((a ^ x_overlap) & i_mask & j_mask) | (unused & (j_mask & ~i_mask))
        else:
            # Generate an entire uniformly split record, then the two opening masks.
            y = first_response ^ b1
            x = secret ^ c ^ u ^ d ^ y
            r_j = (a ^ x) & j_mask
        result[c, a, b1, i_mask, s_i, j_mask, r_j] += 1
    return result


def verify_openings():
    summary = [Counter(), Counter()]
    for z in range(8):
        real = privacy_view(z, False)
        assert real == privacy_view(z, True), z
        summary[z.bit_count() % 2].update(real)
    assert summary[0] == summary[1]  # Parity lives outside every allowed first question.
    conflicts = 0
    for first, mask1, mask2 in product(range(8), repeat=3):
        different = []
        for a in range(4, 8):
            u, v = first ^ mask1, first ^ mask2
            if u in (0, a) and v in (0, a) and u != v:
                different.append(a)
        assert all(a == mask1 ^ mask2 for a in different) and len(different) <= 1
        conflicts += len(different)
    return len(summary[0]), conflicts


def mul(a, b):
    """Polynomial multiplication modulo x^3+x+1, in GF(8)."""
    c = 0
    while b:
        if b & 1:
            c ^= a
        a <<= 1
        if a & 8:
            a ^= 11
        b >>= 1
    return c


def evaluate(coeff, x):
    y = 0
    for a in reversed(coeff):
        y = mul(y, x) ^ a
    return y


def lagrange(nodes, at):
    result = []
    for i, u in enumerate(nodes):
        numerator = denominator = 1
        for j, v in enumerate(nodes):
            if i != j:
                numerator = mul(numerator, at ^ v)
                denominator = mul(denominator, u ^ v)
        inverse = next(z for z in range(1, 8) if mul(z, denominator) == 1)
        result.append(mul(numerator, inverse))
    return result


def combine(weights, values):
    total = 0
    for w, v in zip(weights, values):
        total ^= mul(w, v)
    return total


POINTS = (1, 2, 3, 4, 5)
WEIGHTS = lagrange(POINTS, 0)


def make_records(inputs, rng):
    """Run a five-party private Boolean circuit, keeping the private poly coins and incoming messages."""
    views = []
    for party in range(5):
        views.append({"bits": tuple(inputs[party]), "coins": [], "in": [], "out": [], "value": None})
    wires = []
    for bit in range(3):
        shares = [0] * 5
        for j, view in enumerate(views):
            coins = (rng.randrange(8), rng.randrange(8))
            row = tuple(evaluate((inputs[j][bit], *coins), x) for x in POINTS)
            view["coins"].append(coins)
            view["out"].append(row)
        for i, view in enumerate(views):
            row = tuple(v["out"][-1][i] for v in views)
            view["in"].append(row)
            for x in row:
                shares[i] ^= x
        wires.append(shares)
    # output b0*b1 + b2 over bits
    for j, view in enumerate(views):
        coins = (rng.randrange(8), rng.randrange(8))
        val = mul(wires[0][j], wires[1][j])
        view["coins"].append(coins)
        view["out"].append(tuple(evaluate((val, *coins), x) for x in POINTS))
    output_shares = []
    for i, view in enumerate(views):
        incoming = tuple(v["out"][-1][i] for v in views)
        view["in"].append(incoming)
        output_shares.append(combine(WEIGHTS, incoming) ^ wires[2][i])
    for j, view in enumerate(views):
        view["out"].append((output_shares[j],) * 5)
        view["in"].append(tuple(output_shares))
        view["value"] = combine(WEIGHTS, output_shares)
    return views


def local(view, idx):
    if view["value"] != 1 or any(b not in (0, 1) for b in view["bits"]):
        return False
    wires = []
    for j in range(3):
        expected = tuple(evaluate((view["bits"][j], *view["coins"][j]), x) for x in POINTS)
        if view["out"][j] != expected:
            return False
        s = 0
        for item in view["in"][j]:
            s ^= item
        wires.append(s)
    product_row = tuple(evaluate((mul(wires[0], wires[1]), *view["coins"][3]), x) for x in POINTS)
    final = combine(WEIGHTS, view["in"][3]) ^ wires[2]
    return (view["out"][3] == product_row and view["out"][4] == (final,) * 5
            and combine(WEIGHTS, view["in"][4]) == 1
            and all(view["out"][j][idx] == view["in"][j][idx] for j in range(5)))


def pair_ok(views, i, j):
    return (local(views[i], i) and local(views[j], j)
            and all(views[i]["out"][r][j] == views[j]["in"][r][i]
                    and views[j]["out"][r][i] == views[i]["in"][r][j] for r in range(5)))


def virtual_checks():
    import copy
    pairs = list(combinations(range(5), 2))
    for i, j in pairs:
        for secret in range(8):
            values = {(evaluate((secret, a, b), POINTS[i]), evaluate((secret, a, b), POINTS[j]))
                      for a, b in product(range(8), repeat=2)}
            assert len(values) == 64
    for coeff in product(range(8), repeat=5):
        assert combine(WEIGHTS, [evaluate(coeff, x) for x in POINTS]) == coeff[0]
    rng = Random(2031)
    changed = 0
    for hidden in product(range(2), repeat=3):
        inputs = [[rng.randrange(2) for _ in hidden] for _ in range(4)]
        last = list(hidden)
        for row in inputs:
            last = [u ^ v for u, v in zip(last, row)]
        inputs.append(last)
        views = make_records(inputs, rng)
        val = (hidden[0] & hidden[1]) ^ hidden[2]
        assert all(v["value"] == val for v in views)
        assert all(pair_ok(views, i, j) == bool(val) for i, j in pairs)
        if val:
            for i, j in pairs:
                damaged = copy.deepcopy(views)
                r = (i + j) % 5
                row = list(damaged[i]["in"][r])
                row[j] ^= 1
                damaged[i]["in"][r] = tuple(row)
                assert not pair_ok(damaged, i, j)
                changed += 1
    return len(pairs) * 8 * 64, 8 ** 5, changed


def unitriangular_psm():
    # U_3(F_2) parametrized by the entries (1,2),(2,3),(1,3).
    def prod(g, h):
        return (g[0] ^ h[0], g[1] ^ h[1], g[2] ^ h[2] ^ (g[0] & h[1]))
    def inv(g):
        return (g[0], g[1], g[2] ^ (g[0] & g[1]))
    group = list(product(range(2), repeat=3))
    fibres = {}
    for x, y in product(range(2), repeat=2):
        a, b = (x, 0, 0), (0, y, 0)
        stream = (a, b, inv(a), inv(b))
        distribution = Counter()
        for pads in product(group, repeat=3):
            masks = (group[0], *pads, group[0])
            tape = tuple(prod(prod(inv(masks[j]), g), masks[j+1]) for j, g in enumerate(stream))
            accum = group[0]
            for g in tape:
                accum = prod(accum, g)
            assert accum == (0, 0, x & y)
            distribution[tape] += 1
        assert len(distribution) == 512 and max(distribution.values()) == 1
        if (x & y) in fibres:
            assert fibres[x & y] == distribution
        fibres[x & y] = distribution
    return len(fibres[0]) + len(fibres[1])


def delayed_opening_law(secret, reverse, simulated):
    """Open one peer mask before its commitment and choose the next challenge from that mask."""
    def word(w, j):
        return (w >> (2*j)) & 3

    def encode(challenge, bits):
        return (challenge * (bits & 1)) | ((challenge * ((bits >> 1) & 1)) << 2)

    def launch(c, first):
        u = (c * 3 + reverse) & 3
        a = 2 + ((c + reverse) & 1)
        i = ((first // 4) ^ c ^ reverse) & 1
        return u, a, i

    def later(c, first, mask):
        d = (first + 3 * mask + c + reverse) & 3
        b = 2 + ((mask ^ first ^ reverse) & 1)
        return d, b

    counts = Counter()
    if not simulated:
        for c, x, r, s in product(range(4), range(4), range(16), range(16)):
            u, a, _ = launch(c, 0)
            first = r ^ encode(a, x ^ u)
            _, _, i = launch(c, first)
            mask = word(s, i)
            d, b = later(c, first, mask)
            second = s ^ encode(b, x ^ c ^ secret ^ d)
            j = (second ^ (second // 4) ^ mask ^ reverse) & 1
            counts[c, first, i, mask, d, b, second, j, word(r, j)] += 1
        return counts
    for c, first, mask, yi, other_commit, new_x in product(range(4), range(16), range(4),
                                                            range(2), range(4), range(2)):
        u, a, i = launch(c, first)
        d, b = later(c, first, mask)
        second_i = mask ^ (b * (yi ^ ((d >> i) & 1)))
        second = (second_i << (2*i)) | (other_commit << (2*(1-i)))
        j = (second ^ (second // 4) ^ mask ^ reverse) & 1
        xj = yi ^ (((secret ^ c) >> i) & 1) if j == i else new_x
        rj = word(first, j) ^ (a * (xj ^ ((u >> j) & 1)))
        counts[c, first, i, mask, d, b, second, j, rj] += 1
    return counts


def schedules():
    total = 0
    for reverse in (0, 1):
        parity = [Counter(), Counter()]
        for z in range(4):
            real = delayed_opening_law(z, reverse, False)
            assert real == delayed_opening_law(z, reverse, True)
            parity[z.bit_count() % 2].update(real)
            total += sum(real.values())
        assert parity[0] == parity[1]
    return total


if __name__ == "__main__":
    laws, rows = systematic_rows()
    transcripts, conflicts = verify_openings()
    sharing, interpolation, damage = virtual_checks()
    result = {"verified": True, "systematic_laws": laws, "systematic_histograms": rows,
              "pointwise_row_products": domination(), "adaptive_transcript_support": transcripts, "delayed_opening_executions": schedules(),
              "distinct_opening_cases": conflicts, "pair_sharing_fibres": sharing,
              "degree_four_polynomials": interpolation, "detected_transcript_corruptions": damage,
              "private_group_transcripts": unitriangular_psm()}
    Path(__file__).with_suffix(".json").write_bytes((json.dumps(result, indent=2) + "\n").encode())
    print("PASS", result)

