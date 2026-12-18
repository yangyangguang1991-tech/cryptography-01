"""CRY-01-Q08. Independent leading-minor check of the 100-key formal point.

MIT License. Copyright (c) 2026 Yang-Guang Yang.

The inputs are the linear forms in the cell archive and the integer
numerators in the strong point. D029 checks the cells against the words.
The elimination below uses neither a matrix library nor a stored factor.
"""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile


def require(condition, message):
    if not condition:
        raise ValueError(message)


def leading(a):
    """Return the positive leading minors of a symmetric integer matrix."""
    n = len(a)
    require(n and all(len(row) == n for row in a), "matrix dimensions")
    require(all(a[i][j] == a[j][i] for i in range(n) for j in range(i)), "symmetry")
    pivots = []
    previous = 1
    for k, row in enumerate(a):
        pivot = row[k]
        require(pivot > 0, "nonpositive leading minor")
        pivots.append(pivot)
        # Only the upper triangle is read after the symmetry check.
        for i in range(k + 1, n):
            target, factor = a[i], row[i]
            for j in range(i, n):
                q, rem = divmod(pivot * target[j] - factor * row[j], previous)
                require(rem == 0, "inexact division")
                target[j] = q
        previous = pivot
    return pivots


def controls():
    require(leading([[3, 2], [2, 4]]) == [3, 8], "positive control")
    for a in ([[1, 1], [1, 1]], [[1, 2], [2, 1]]):
        try:
            leading(a)
        except ValueError as exc:
            require(str(exc) == "nonpositive leading minor", "control failure")
        else:
            raise ValueError("accepted a nonpositive determinant")


def main():
    controls()
    root = Path(__file__).resolve().parents[1] / "repro" / "spectral"

    def read(name):
        return json.loads((root / name).read_bytes())

    point = read("dec01b-strong-point.json")
    columns = read("nov19-d8-complete-upper.json")
    index = read("nov19-d8-complete-audit.json")
    den = int(point["denominator"])
    nums = list(map(int, point["numerators"]))
    keys = point["moment_keys"]
    require(keys == columns["moment_keys"] and len(nums) == len(keys) == 3099, "coordinate order")
    require(nums[keys.index([])] == den > 0, "normalization")
    b = nums[keys.index([["b", 0]])]
    bc = nums[keys.index([["b", 0], ["c", 0]])]
    value = (1 + Fraction(2 * b + bc, den)) / 4
    first = Fraction(index["exact_physical_upper"])
    cut = read("dec01b-cut-audit.json")
    target = Fraction(read("dec01b-spectral-upper.json")["probability_upper_before_inversion"])
    cap = Fraction(55414177593, 10**11)
    u, g = Fraction(138537, 250000), Fraction(11, 20)

    def f(x):
        return x + 32 * (x - g) * (u - x)

    require(cap < first == Fraction(cut["old_bound_rederived"]) < u, "first bound")
    require(1 - 32 * (u - g) > 0, "monotonicity")
    require(target == Fraction(cut["f_lambda_upper"]), "quadratic target")
    require(f(cap - Fraction(1, 10**12)) <= target < f(cap), "inversion interval")
    require(value == Fraction(55414587, 100000000) == Fraction(point["formal_probability"]), "score")
    require(value - cap == Fraction(409407, 10**11), "strict gap threshold")
    records = []
    total_cells = 0
    with ZipFile(root / "dec01b-independent-cells.zip") as archive:
        for number, (block, meta, cols) in enumerate(
            zip(index["blocks"], columns["meta"], columns["columns"], strict=True)
        ):
            packed = json.dumps([meta["sizes"], cols], separators=(",", ":")).encode()
            digest = sha256(packed).hexdigest()
            require(digest == block["columns_digest"], "column hash")
            data = archive.read(digest + ".json")
            require(sha256(data).hexdigest() == block["cells_digest"], "cell hash")
            n = meta["dimension"]
            a = [[None] * n for _ in range(n)]
            found = set()
            for i, j, terms in json.loads(data):
                require(0 <= i <= j < n and (i, j) not in found, "cell indices")
                found.add((i, j))
                require(all(0 <= w < len(nums) and type(c) is int for w, c in terms), "linear form")
                a[i][j] = a[j][i] = sum(nums[w] * c for w, c in terms)
            require(len(found) == n * (n + 1) // 2, "missing cell")
            total_cells += len(found)
            values = leading(a)
            label = "\n".join(format(x, "x") for x in values) + "\n"
            bits = max(x.bit_length() for x in values)
            records.append(dict(block=number, order=n, maximum_bits=bits,
                                positive=len(values), minors_hex_lines_sha256=sha256(label.encode()).hexdigest()))
    count = sum(x["positive"] for x in records)
    require((len(records), total_cells, count) == (53, 63411, 1652), "archive totals")
    print(json.dumps(dict(score=str(value), strict_physical_upper=str(cap), strict_gap_lower=str(value - cap), cells=total_cells,
                          positive_minors=count, blocks=records, rejected_controls=2), indent=2))


if __name__ == "__main__":
    main()
