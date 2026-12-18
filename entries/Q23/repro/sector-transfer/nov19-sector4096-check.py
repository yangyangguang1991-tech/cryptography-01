"""One finite exact screen of fixed-key E_rs localizers at the frozen point.

Rows have degree <=2. Tests S_(K-1) Young slices of dimensions16,15,3,3
for each of four projectors, with no family-swap reduction or optimization.
All entries use the existing degree<=6 rational moments.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import reduce
from itertools import permutations, product
from math import factorial, gcd, lcm
from pathlib import Path
import hashlib
import importlib.util
import json
import sys
import time

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
ROOT = Path(__file__).resolve().parent
WITNESS_SHA = '5f175d2d7feb3039649d7e29cb220f49ec7bbaa1bdc85732f026fc2a5cce668c'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_core():
    p = ROOT/'nov19-young-independent-verify.py'
    spec = importlib.util.spec_from_file_location('sector_exact_core', p)
    core = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(core)
    return core


def primitive(vector):
    vector = {w: c for w, c in vector.items() if c}
    if not vector:
        return vector
    common = reduce(gcd, map(abs, vector.values()))
    if vector[min(vector)] < 0:
        common = -common
    return {w: c//common for w, c in vector.items()}


def independent(vector, basis):
    v = primitive(vector)
    for pivot in sorted(basis):
        a = v.get(pivot, 0)
        if not a:
            continue
        row = basis[pivot]
        b = row[pivot]
        v = primitive({w: b*v.get(w, 0)-a*row.get(w, 0)
                       for w in v.keys() | row.keys()})
    if not v:
        return False
    basis[min(v)] = v
    return True


def row_orbit(word, groups):
    labels = defaultdict(dict)
    out = []
    for family, index in word:
        group = groups[index]
        if index not in labels[group]:
            labels[group][index] = len(labels[group])
        out.append((family, group, labels[group][index]))
    return tuple(out)


def seeds():
    out = [()]
    out += [((a, i),) for a in ('b', 'c') for i in range(5)]
    out += [((a, i), (a, j)) for a in ('b', 'c')
            for i in range(5) for j in range(5) if i != j]
    out += [(('b', i), ('c', j)) for i in range(5) for j in range(5)]
    return sorted(set(out), key=lambda w: (len(w), w))


def column_actions(columns):
    choices = []
    for column in columns:
        choices.append([(p, (-1)**sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p))))
                        for p in permutations(column)])
    actions = []
    for choices_row in product(*choices):
        mapping = list(range(5))
        sign = 1
        for column, (permuted, parity) in zip(columns, choices_row):
            for old, new in zip(column, permuted):
                mapping[old] = new
            sign *= parity
        actions.append((mapping, sign))
    return actions


def make_slice(core, K, name, tail, antisym_columns, expected):
    moving = K-1
    m = moving-sum(tail)
    groups = {i: (0 if i == 0 else 1) for i in range(5)}
    cursor = 3
    for group, size in enumerate(tail, 2):
        for i in range(cursor, cursor+size):
            groups[i] = group
        cursor += size
    sizes = (1, m)+tail
    common = core.falling(m, 2)
    for size in tail:
        common *= factorial(size)
    selected, selected_seeds, echelon = [], [], {}
    actions = column_actions(antisym_columns)
    for seed in seeds():
        counts = defaultdict(int)
        for mapping, sign in actions:
            word = tuple((a, mapping[i]) for a, i in seed)
            normal_sign, word = core.normal(word)
            counts[row_orbit(word, groups)] += sign*normal_sign
        column = {}
        for word, count in counts.items():
            if not count:
                continue
            orbit_size = 1
            for group, size in enumerate(sizes):
                orbit_size *= core.falling(size, len({j for _, g, j in word if g == group}))
            coefficient = F(count*common, orbit_size)
            assert coefficient.denominator == 1
            column[word] = coefficient.numerator
        column = primitive(column)
        if column and independent(column, echelon):
            selected.append(column)
            selected_seeds.append(seed)
    assert len(selected) == expected, (name, len(selected), expected)
    return dict(name=name, sizes=sizes, columns=selected, seeds=selected_seeds,
                dimension=expected, moving_tail=tail, antisym_columns=antisym_columns)


def integer_vector(vector):
    common = lcm(*(x.denominator for x in vector))
    out = [int(x*common) for x in vector]
    divisor = reduce(gcd, (abs(x) for x in out))
    assert divisor
    out = [x//divisor for x in out]
    if next(x for x in out if x) < 0:
        out = [-x for x in out]
    return out


def quadratic(A, v):
    return sum(v[i]*A[i][j]*v[j] for i in range(len(A)) for j in range(len(A)))


def exact_psd(A):
    """Exact PSD test and a rational negative direction if one exists."""
    n = len(A)
    assert all(len(row) == n for row in A)
    assert all(A[i][j] == A[j][i] for i in range(n) for j in range(n))
    # Prefer a short exact certificate if a one/two-row obstruction exists.
    for i in range(n):
        if A[i][i] < 0:
            v = [0]*n
            v[i] = 1
            return dict(psd=False, method='negative diagonal', vector=v,
                        numerator=quadratic(A, v))
    for i in range(n):
        for j in range(i+1, n):
            determinant = A[i][i]*A[j][j]-A[i][j]*A[i][j]
            if determinant < 0:
                v = [F(0)]*n
                if A[j][j] > 0:
                    v[i], v[j] = F(A[j][j]), F(-A[i][j])
                elif A[i][i] > 0:
                    v[i], v[j] = F(-A[i][j]), F(A[i][i])
                else:
                    v[i], v[j] = F(1), F(-1 if A[i][j] > 0 else 1)
                v = integer_vector(v)
                q = quadratic(A, v)
                assert q < 0
                return dict(psd=False, method='negative two-by-two principal minor',
                            vector=v, numerator=q, rows=[i, j])
    B = [[F(x) for x in row] for row in A]
    vectors = [[F(int(i == j)) for i in range(n)] for j in range(n)]
    pivots = []
    for k in range(n):
        bad = next((i for i in range(k, n) if B[i][i] < 0), None)
        if bad is not None:
            v = integer_vector(vectors[bad])
            q = quadratic(A, v)
            assert q < 0
            return dict(psd=False, method='negative rational Schur pivot',
                        vector=v, numerator=q, positive_pivots_before=len(pivots))
        positive = next((i for i in range(k, n) if B[i][i] > 0), None)
        if positive is None:
            bad_pair = next(((i, j) for i in range(k, n) for j in range(i+1, n)
                             if B[i][j]), None)
            if bad_pair:
                i, j = bad_pair
                sign = 1 if B[i][j] > 0 else -1
                v = integer_vector([a-sign*b for a, b in zip(vectors[i], vectors[j])])
                q = quadratic(A, v)
                assert q < 0
                return dict(psd=False, method='zero Schur diagonal with nonzero offdiagonal',
                            vector=v, numerator=q)
            return dict(psd=True, rank=k, positive_pivots=[str(p) for p in pivots],
                        terminal_zero=True)
        if positive != k:
            B[k], B[positive] = B[positive], B[k]
            for row in B:
                row[k], row[positive] = row[positive], row[k]
            vectors[k], vectors[positive] = vectors[positive], vectors[k]
        pivot = B[k][k]
        pivots.append(pivot)
        coefficients = [B[i][k]/pivot for i in range(k+1, n)]
        for i, coefficient in zip(range(k+1, n), coefficients):
            vectors[i] = [a-coefficient*b for a, b in zip(vectors[i], vectors[k])]
        for i in range(k+1, n):
            for j in range(i, n):
                B[i][j] -= B[i][k]*B[k][j]/pivot
                B[j][i] = B[i][j]
        for i in range(k+1, n):
            B[i][k] = B[k][i] = F(0)
    return dict(psd=True, rank=n, positive_pivots=[str(p) for p in pivots], terminal_zero=True)


def polynomial_cell(core, ucolumn, vcolumn, middle, sizes):
    cell = defaultdict(int)
    for u, a in ucolumn.items():
        for v, b in vcolumn.items():
            for word, count in core.pair_sum(u, middle+v, sizes).items():
                cell[word] += a*b*count
    return {word: count for word, count in cell.items() if count}


def serialize_columns(columns):
    return [[[[list(x) for x in word], str(coefficient)] for word, coefficient in sorted(c.items())]
            for c in columns]


def run():
    start = time.time()
    witness_path = ROOT/'nov19-l3local-eigenstate-face-K4096-H5008.json'
    assert sha(witness_path) == WITNESS_SHA
    data = json.loads(witness_path.read_text(encoding='utf-8'))
    core = load_core()
    K = data['K']
    assert K == 4096
    keys = tuple(tuple(tuple(letter) for letter in w) for w in data['moment_keys'])
    index = {w: j for j, w in enumerate(keys)}
    D = core.integer(data['moment_denominator'])
    nums = [core.integer(v) for v in data['moment_numerators']]
    assert D > 0 and nums[0] == D and len(nums) == len(keys) == 176
    specifications = [('trivial', (), (), 16),
                      ('standard', (1,), ((1, 3),), 15),
                      ('symmetric2', (2,), ((1, 3), (2, 4)), 3),
                      ('alternating2', (1, 1), ((1, 3, 4),), 3)]
    slices = [make_slice(core, K, *spec) for spec in specifications]
    n = K-1
    irreducible_dimensions = [1, n-1, n*(n-3)//2, (n-1)*(n-2)//2]
    full_rows = sum(s['dimension']*d for s, d in zip(slices, irreducible_dimensions))
    assert full_rows == 1+3*K*K == 50331649
    middle_words = [(), (('b', 0, 0),), (('c', 0, 0),), (('b', 0, 0), ('c', 0, 0))]
    results = []
    negatives = []
    for sl, irrepdim in zip(slices, irreducible_dimensions):
        columns, sizes = sl['columns'], sl['sizes']
        d = len(columns)
        coefficient_cells = [[[None for _ in range(d)] for _ in range(d)] for _ in range(4)]
        delta = [[0]*d for _ in range(d)]
        components = [[[0]*d for _ in range(d)] for _ in range(4)]
        for i in range(d):
            for j in range(i, d):
                for a, middle in enumerate(middle_words):
                    cell = polynomial_cell(core, columns[i], columns[j], middle, sizes)
                    assert all(len(w) <= 6 and w in index for w in cell)
                    coefficient_cells[a][i][j] = cell
                    value = sum(count*nums[index[word]] for word, count in cell.items())
                    components[a][i][j] = components[a][j][i] = value
                    if a == 0:
                        delta[i][j] = delta[j][i] = cell.get((), 0)
                elementary_delta = 0
                for word in columns[i].keys() & columns[j].keys():
                    size = 1
                    for group, group_size in enumerate(sizes):
                        size *= core.falling(group_size, len({j for _, g, j in word if g == group}))
                    elementary_delta += columns[i][word]*columns[j][word]*size
                assert elementary_delta == delta[i][j]
        delta_check = exact_psd(delta)
        assert delta_check['psd'] and delta_check['rank'] == d
        sector_sum = [[0]*d for _ in range(d)]
        for r, s in product((1, -1), repeat=2):
            signs = [1, r, s, r*s]
            A = [[sum(sign*components[a][i][j] for a, sign in enumerate(signs))
                  for j in range(d)] for i in range(d)]
            for i in range(d):
                for j in range(d):
                    sector_sum[i][j] += A[i][j]
            checked = exact_psd(A)
            record = dict(slice=sl['name'], r=r, s=s, dimension=d,
                          irrep_dimension=irrepdim, psd=checked['psd'])
            if checked['psd']:
                record.update(rank=checked['rank'], positive_pivots=checked['positive_pivots'])
            else:
                vector = checked['vector']
                q = quadratic(A, vector)
                assert q == checked['numerator'] and q < 0
                polynomial = defaultdict(int)
                for multiplier, column in zip(vector, columns):
                    for word, coefficient in column.items():
                        polynomial[word] += multiplier*coefficient
                polynomial = {w: c for w, c in polynomial.items() if c}
                record.update(method=checked['method'], integer_row_vector=[str(x) for x in vector],
                    exact_negative_value=str(F(q, 4*D)), quadratic_numerator=str(q),
                    group_sizes=sizes,
                    polynomial=[[[list(x) for x in w], str(c)] for w, c in sorted(polynomial.items())],
                    matrix_numerator=[[str(x) for x in row] for row in A],
                    matrix_denominator=str(4*D), columns=serialize_columns(columns))
                negatives.append(record)
            results.append(record)
            print(f'Sector ({r:+d},{s:+d}), {sl["name"]}, dim={d}: '
                  f'{"PSD rank="+str(record["rank"]) if checked["psd"] else "STRICT NEGATIVE"}', flush=True)
        assert sector_sum == [[4*x for x in row] for row in components[0]]
        sl['delta_e_rank'] = d
        sl['irrep_dimension'] = irrepdim
    out = dict(K=K, witness_sha256=WITNESS_SHA, verifier_sha256=sha(__file__),
        polynomial_core_sha256=sha(ROOT/'nov19-young-independent-verify.py'),
        fixed_label=0, maximum_row_degree=2, maximum_moment_degree=6,
        number_of_sectors=4, number_of_tested_small_blocks=16,
        moving_group='S_(K-1), no family-swap restriction',
        multiplicities=[s['dimension'] for s in slices],
        irrep_dimensions=irreducible_dimensions, full_W_at_most_two_dimension=full_rows,
        formal_product_row_count=4*full_rows,
        all_delta_e_column_grams_positive_definite=True,
        negative_blocks=len(negatives), all_blocks_psd=not negatives,
        slices=[dict(name=s['name'],group_sizes=s['sizes'],dimension=s['dimension'],
                     irrep_dimension=s['irrep_dimension'],selected_seeds=s['seeds'],
                     antisym_columns=s['antisym_columns'],columns=serialize_columns(s['columns'])) for s in slices],
        tests=results,
        interpretation='Tests mu(u^* E_rs v), E_rs=(I+r b_0)(I+s c_0)/4. It is the E_rs u Gram subspace inside the degree-four rows {I,b_0,c_0,b_0 c_0} times W_at_most_two; E_rs^2=E_rs reduces the needed moments to degree six.',
        scope='Exact finite exclusion test of this fixed moment point. A negative block excludes extension to a positive full moment functional; passing does not establish physical realizability.',
        arithmetic='Integers and Fraction only; no numerical solver or optimizer; exact negative directions integerized and re-evaluated against the original matrices.',
        elapsed_seconds=round(time.time()-start,3))
    (ROOT/'nov19-sector4096-results.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    if negatives:
        first=dict(K=K,witness_sha256=WITNESS_SHA,negative_certificate=negatives[0],
                   definition='P is the stored integer combination of distinct row-group orbit sums. The stored exact value is mu(P^* E_rs P)<0.')
        (ROOT/'nov19-sector4096-negative-certificate.json').write_text(json.dumps(first,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in out.items() if k not in ('slices','tests')},indent=2))
    return out


if __name__ == '__main__':
    run()
