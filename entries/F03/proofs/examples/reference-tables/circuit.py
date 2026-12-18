"""Replay the actual binary reference-table predicate, and exhaust a finite adaptive compiler example."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from random import Random
import json


class Circuit:
    def __init__(self, width, threshold):
        self.ops = [("c", 0, 0), ("c", 1, 0)]
        self.cache = {}
        self.width = width
        counts = []
        digits = (2 * width + 2).bit_length()
        for row in range(4):
            total = [0] * digits
            for j in range(width):
                bit = len(self.ops)
                self.ops.append(("i", row * width + j, 0))
                total = self.add(total, [bit] + [0] * (digits - 1))
            counts.append(total)
        one = [1] + [0] * (digits - 1)
        gap = [(threshold >> j) & 1 for j in range(digits)]
        tests = []
        for a, b in ((counts[0], counts[1]), (counts[2], counts[3])):
            tests.extend([self.ge(self.add(a, one), b), self.ge(self.add(b, one), a)])
        left = self.ge(counts[0], self.add(counts[2], gap))
        right = self.ge(counts[2], self.add(counts[0], gap))
        tests.append(self.xor(self.xor(left, right), self.both(left, right)))
        self.result = 1
        for condition in tests:
            self.result = self.both(self.result, condition)

    def gate(self, op, a, b):
        key = (op, min(a, b), max(a, b))
        if key not in self.cache:
            self.cache[key] = len(self.ops)
            self.ops.append(key)
        return self.cache[key]

    def xor(self, a, b):
        if a == b or not a or not b:
            return 0 if a == b else a | b
        return self.gate("x", a, b)

    def both(self, a, b):
        if not a or not b:
            return 0
        if a == b or a == 1 or b == 1:
            return a if a == b else max(a, b)
        return self.gate("m", a, b)

    def add(self, a, b):
        carry, result = 0, []
        for x, y in zip(a, b):
            bit = self.xor(x, y)
            result.append(self.xor(bit, carry))
            carry = self.xor(self.both(x, y), self.both(bit, carry))
        return result

    def ge(self, a, b):
        value = 1
        for x, y in zip(a, b):
            value = self.xor(value, self.both(self.xor(x, y), self.xor(value, x)))
        return value


def direct(counts, threshold):
    p, p1, q, q1 = counts
    return max(abs(p-p1), abs(q-q1)) <= 1 and abs(p-q) >= threshold


def bitset_certificates():
    total = 0
    for width in (2, 3, 4, 5):
        rows = list(product(range(width+1), repeat=4))
        mask = (1 << len(rows)) - 1
        inputs = [sum(1 << t for t, row in enumerate(rows) if row[j//width] > j % width)
                  for j in range(4*width)]
        for threshold in range(1, width+1):
            circuit = Circuit(width, threshold)
            wire = []
            for op, a, b in circuit.ops:
                if op == "c":
                    v = mask if a else 0
                elif op == "i":
                    v = inputs[a]
                elif op == "x":
                    v = wire[a] ^ wire[b]
                else:
                    v = wire[a] & wire[b]
                wire.append(v)
            expected = sum(1 << j for j, counts in enumerate(rows) if direct(counts, threshold))
            assert wire[circuit.result] == expected
            total += len(rows)
    return total


# This implementation uses logarithms in GF(8), independently of the polynomial multiplier in the other checker.
EXP = (1, 2, 4, 3, 6, 7, 5)
LOG = {x: i for i, x in enumerate(EXP)}
FIELD = [[EXP[(LOG[x]+LOG[y]) % 7] if x and y else 0 for y in range(8)] for x in range(8)]
M = lambda x, y: FIELD[x][y]
POINTS = (1, 2, 3, 4, 5)


def dot(a, b):
    out = 0
    for x, y in zip(a, b):
        out ^= M(x, y)
    return out


def reduction_weights():
    # Solve the five monomial constraints by Gaussian elimination.
    matrix = [[1 if degree == 0 else EXP[(LOG[x]*degree) % 7] for x in POINTS] + [int(degree == 0)]
              for degree in range(5)]
    for j in range(5):
        pivot = next(i for i in range(j, 5) if matrix[i][j])
        matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
        inverse = EXP[(-LOG[matrix[j][j]]) % 7]
        matrix[j] = [M(x, inverse) for x in matrix[j]]
        for i in range(5):
            if i != j:
                factor = matrix[i][j]
                matrix[i] = [u ^ M(factor, v) for u, v in zip(matrix[i], matrix[j])]
    return [row[-1] for row in matrix]


WEIGHTS = reduction_weights()


def deal(value, a, b):
    return bytes(value ^ M(a ^ M(b, x), x) for x in POINTS)


def make(circuit, bits, rng):
    inputs = [rng.randbytes(len(bits)) for _ in range(4)]
    inputs = [bytes(x & 1 for x in row) for row in inputs]
    inputs.append(bytes(c ^ inputs[0][j] ^ inputs[1][j] ^ inputs[2][j] ^ inputs[3][j]
                        for j,c in enumerate(bits)))
    records = [{"input": row, "round": [], "final": None} for row in inputs]
    wires = []
    for op, a, b in circuit.ops:
        if op == "c":
            wires.append([a]*5)
        elif op == "x":
            wires.append([u ^ v for u, v in zip(wires[a], wires[b])])
        else:
            data = [v["input"][a] for v in records] if op == "i" else [M(u,v) for u,v in zip(wires[a],wires[b])]
            coins = [(rng.randrange(8), rng.randrange(8)) for _ in POINTS]
            sent = [deal(u, *c) for u,c in zip(data,coins)]
            incoming = [bytes(row[j] for row in sent) for j in range(5)]
            for j, record in enumerate(records):
                record["round"].append((bytes(coins[j]), sent[j], incoming[j]))
            weights = [1]*5 if op == "i" else WEIGHTS
            wires.append([dot(weights, row) for row in incoming])
    for record in records:
        record["final"] = bytes(wires[circuit.result])
    return records


def local(record, party, circuit):
    seq = iter(record["round"])
    wires = []
    for op, a, b in circuit.ops:
        if op == "c":
            wires.append(a)
        elif op == "x":
            wires.append(wires[a] ^ wires[b])
        else:
            data = record["input"][a] if op == "i" else M(wires[a],wires[b])
            coins, sent, rec = next(seq)
            if sent != deal(data, *coins) or sent[party] != rec[party]:
                return False, None
            wires.append(dot([1]*5 if op == "i" else WEIGHTS, rec))
    assert next(seq, None) is None
    return (record["final"][party] == wires[circuit.result]
            and dot(WEIGHTS,record["final"]) == 1), wires[circuit.result]


def pair(records, i, j, circuit):
    ai, s = local(records[i], i, circuit)
    bj, t = local(records[j], j, circuit)
    return (ai and bj and records[i]["final"][j] == t and records[j]["final"][i] == s
            and all(r[1][j] == v[2][i] and v[1][i] == r[2][j]
                    for r,v in zip(records[i]["round"],records[j]["round"])))


def trials():
    rng = Random(8291)
    width, threshold = 24, 17
    circuit = Circuit(width, threshold)
    tables = []
    for numerator in (1,1,15,15):
        offset = rng.randrange(16)
        row = [int(16*x + offset < width*numerator) for x in range(width)]
        rng.shuffle(row)
        tables.append(row)
    bits = bytes(sum(tables,[]))
    assert direct(list(map(sum,tables)), threshold)
    copies = [make(circuit,bits,rng) for _ in range(2)]
    for records in copies:
        assert all(pair(records,i,j,circuit) for i,j in combinations(range(5),2))
    positions = [width*j + p for j,p in enumerate((7,4,13,2))]
    for records in copies:
        for j in positions:
            assert dot([1]*5, [record["input"][j] for record in records]) == bits[j]
    # Two rounds may share the same table, while every private input sharing is freshly sampled.
    assert copies[0][0]["input"] != copies[1][0]["input"]
    old = copies[0][0]["input"]
    copies[0][0]["input"] = bytes([old[0]^1]) + old[1:]
    bad = sum(not pair(copies[0],i,j,circuit) for i,j in combinations(range(5),2))
    assert bad == 4
    copies[0][0]["input"] = old
    denied = make(circuit, bytes(4*width), rng)
    assert not any(pair(denied,i,j,circuit) for i,j in combinations(range(5),2))
    return len(circuit.ops), len(copies[0][0]["round"]), bad


STRATEGIES = tuple(product(range(2), repeat=4))


def value(i,j,n):
    # Verifier obtains x from p, then y from p or q according to prover A's answer.
    # It checks the two answer bits and enforces an extra private-coin check at (0,0).
    best = 0
    for a0,a1,b0,b1 in STRATEGIES:
        total = 0
        for x,a in enumerate((a0,a1)):
            mx = i if x else n-i
            next_law = j if a else i
            for y,b in enumerate((b0,b1)):
                if (a ^ b) == x*y:
                    my = next_law if y else n-next_law
                    total += mx * my * (4 if x or y else 1)
        best = max(best, total)
    return F(best,4*n*n)


def adaptive_compiler():
    n = 9
    grid = [(i,j,value(i,j,n)) for i,j in product(range(n+1),repeat=2)]
    pairs = 0
    for i,j,v in grid:
        for u,w,z in grid:
            assert abs(v-z) <= 2 * F(max(abs(i-u), abs(j-w)),n)
            if v >= F(2,3) and z <= F(1,3):
                assert F(max(abs(i-u),abs(j-w)),n) >= F(1,6)
            pairs += 1
    n = 96
    yes = 0
    for i,j in product(range(n+1),repeat=2):
        if value(i,j,n) >= F(1,2):
            # Add one count to each of two symbols in each distribution.
            assert value(i+1,j+1,n+2) >= F(11,24)
            yes += 1
    return pairs, yes


if __name__ == "__main__":
    gates, rounds, corrupt_pairs = trials()
    count, yes = adaptive_compiler()
    result = {"verified": True, "binary_table_cases": bitset_certificates(), "real_predicate_wires": gates,
              "sharing_or_multiplication_rounds": rounds, "tampered_view_detected_by_pairs": corrupt_pairs,
              "finite_compiler_lipschitz_pairs": count, "public_rounded_accepted_types": yes}
    Path(__file__).with_suffix(".json").write_bytes((json.dumps(result,indent=2)+"\n").encode())
    print("PASS",result)
