"""Independent exact checker for rational Gram plus residual certificates.

Standard library only. No cached matrices, discovery code, numpy, or floating
point arithmetic are used to establish any check. Integer orbit matching is
adapted from the earlier independently written Young polynomial verifier.
Certificate columns are treated merely as polynomials, never as a complete
representation-theoretic decomposition.

Usage: python -B work/nov19-young-independent-verify.py CERTIFICATE [CERT...]
Writes only work/nov19-young-independent-K*.json beside this script.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import argparse
import hashlib
import json
import re
import time


def integer(x):
    if type(x) is int:
        return x
    assert isinstance(x, str) and re.fullmatch(r'-?(0|[1-9][0-9]*)', x), ('not an integer', x)
    return int(x)


def falling(n, r):
    out = 1
    for j in range(r):
        out *= n-j
    return out


def normal(word):
    # Move every c past later b's; then freely reduce each involution chain.
    parity = sum(1 for p, (a, i) in enumerate(word) if a == 'c'
                 for b, j in word[p+1:] if b == 'b' and i != j)
    chains = []
    for family in ('b', 'c'):
        chain = []
        for a, j in word:
            if a == family:
                if chain and chain[-1] == j:
                    chain.pop()
                else:
                    chain.append(j)
        chains.extend((family, j) for j in chain)
    return (-1 if parity % 2 else 1), tuple(chains)


def rename(word):
    labels = {}
    out = []
    for a, j in word:
        if j not in labels:
            labels[j] = len(labels)
        out.append((a, labels[j]))
    return tuple(out)


@lru_cache(None)
def canonical(word):
    # Real-part Reynolds quotient: global renaming, family swap, adjoint.
    # No cyclic trace identity and no same-family commutativity are used.
    forms = defaultdict(set)
    for reverse, swap in product((False, True), repeat=2):
        w = word[::-1] if reverse else word
        if swap:
            w = tuple(('c' if a == 'b' else 'b', j) for a, j in w)
        sign, w = normal(w)
        forms[rename(w)].add(sign)
    key = min(forms)
    return (0, ()) if len(forms[key]) != 1 else (next(iter(forms[key])), key)


@lru_cache(None)
def matchings(ru, rv, size):
    """Enumerate overlaps of the V labels with U and ordered fresh labels."""
    out = []
    for assignment in permutations(range(ru+rv), rv):
        fresh = tuple(j for j in assignment if j >= ru)
        if fresh != tuple(range(ru, ru+len(fresh))):
            continue
        count = falling(size, ru+len(fresh))
        if count:
            out.append((assignment, count))
    return tuple(out)


@lru_cache(None)
def pair_sum(u, v, sizes):
    """Reynolds coefficients of P_u^* P_v by exact injection counting."""
    ru = [len({j for _, gg, j in u if gg == g}) for g in range(len(sizes))]
    rv = [len({j for _, gg, j in v if gg == g}) for g in range(len(sizes))]
    answer = defaultdict(int)
    for choices in product(*(matchings(a, b, n) for a, b, n in zip(ru, rv, sizes))):
        count = 1
        mapping = {}
        labels = {}
        for g, (assignment, c) in enumerate(choices):
            count *= c
            for j, target in enumerate(assignment):
                mapping[g, j] = (g, target)
        def label(x):
            if x not in labels:
                labels[x] = len(labels)
            return labels[x]
        uw = tuple((a, label((g, j))) for a, g, j in u)
        vw = tuple((a, label(mapping[g, j])) for a, g, j in v)
        sign, key = canonical(uw[::-1]+vw)
        if sign:
            answer[key] += count*sign
    return {w: c for w, c in answer.items() if c}


def parse_columns(raw, sizes):
    columns = []
    for column in raw:
        parsed = {}
        for rawword, rawcoefficient in column:
            word = tuple(tuple(letter) for letter in rawword)
            coefficient = integer(rawcoefficient)
            assert len(word) <= 3
            for letter in word:
                assert len(letter) == 3
                a, g, j = letter
                assert a in ('b', 'c') and type(g) is int and type(j) is int
                assert 0 <= g < len(sizes) and 0 <= j < 3
            for g, size in enumerate(sizes):
                used = {j for _, gg, j in word if gg == g}
                assert used == set(range(len(used))) and len(used) <= size
            assert word not in parsed
            parsed[word] = coefficient
        columns.append(parsed)
    assert columns
    return columns


def direct_coefficients(keys, meta, rawcolumns, rawfactors, K):
    index = {w: j for j, w in enumerate(keys)}
    answer = [0]*len(keys)
    dimensions = []
    ranks = []
    pair_entries = 0
    coefficient_entries = 0
    start = time.time()
    for block, (m, rawc, rawb) in enumerate(zip(meta, rawcolumns, rawfactors)):
        sizes = tuple(integer(x) for x in m['sizes'])
        assert all(x > 0 for x in sizes) and sum(sizes) == K
        columns = parse_columns(rawc, sizes)
        n = len(columns)
        assert integer(m['dimension']) == n and len(rawb) == n
        B = [[integer(x) for x in row] for row in rawb]
        rank = len(B[0])
        assert rank > 0 and all(len(row) == rank for row in B)
        dimensions.append(n)
        ranks.append(rank)
        # Gram = B B^T is PSD identically, including singular factors.
        for i in range(n):
            for j in range(i, n):
                gij = sum(B[i][h]*B[j][h] for h in range(rank))
                cell = defaultdict(int)
                for u, a in columns[i].items():
                    for v, b in columns[j].items():
                        for w, c in pair_sum(u, v, sizes).items():
                            cell[w] += a*b*c
                multiplier = gij*(1 if i == j else 2)
                for w, c in cell.items():
                    if c:
                        assert w in index, ('unrecorded polynomial coefficient', w)
                        answer[index[w]] += multiplier*c
                        coefficient_entries += 1
                pair_entries += 1
        print(f'K={K} direct polynomial block {block+1}/{len(meta)} dimension={n} '
              f'elapsed={time.time()-start:.2f}s', flush=True)
    return answer, dict(block_dimensions=dimensions, factor_column_counts=ranks,
                       symmetric_gram_entries_expanded=pair_entries,
                       nonzero_coefficient_cells=coefficient_entries)


def verify(path):
    start = time.time()
    path = Path(path)
    blob = path.read_bytes()
    data = json.loads(blob)
    assert data['format'] == 'young-rational-gram-residual-v1'
    K = integer(data['K'])
    assert K >= 2 and integer(data['level']) == 3
    D = integer(data['factor_denominator'])
    assert D > 0
    denominator = D*D
    keys = tuple(tuple(tuple(letter) for letter in w) for w in data['keys'])
    assert len(keys) == len(set(keys)) == 176 and keys[0] == ()
    for w in keys:
        assert len(w) <= 6
        assert all(len(x) == 2 and x[0] in ('b', 'c') and type(x[1]) is int
                   and 0 <= x[1] < K for x in w)
        assert canonical(w) == (1, w)
    assert len(data['meta']) == len(data['columns']) == len(data['factors']) == 14
    actual, stats = direct_coefficients(keys, data['meta'], data['columns'], data['factors'], K)
    claimed = [integer(x) for x in data['claimed_sos_numerators']]
    assert actual == claimed, ('direct polynomial coefficient mismatch',
                              [(j, a, b) for j, (a, b) in enumerate(zip(actual, claimed)) if a != b])
    objective = [0]*len(keys)
    objective[keys.index((('b', 0),))] = 2*K
    objective[keys.index((('b', 0), ('c', 0)))] = K
    assert [integer(x) for x in data['objective_coefficients']] == objective
    residual = [actual[j]+objective[j]*denominator for j in range(1, len(keys))]
    assert [integer(x) for x in data['residual_numerators']] == residual
    slack = sum(abs(x) for x in residual)
    # Every residual term is itself a degree-three SOS after Reynolds averaging.
    # Split w=x^* y, so I-sign(r) Re(w)=(x-sign(r)y)^*(x-sign(r)y)/2.
    splits = 0
    corrected = actual.copy()
    corrected[0] += slack
    for j, r in enumerate(residual, 1):
        w = keys[j]
        cut = (len(w)+1)//2
        x, y = w[:cut][::-1], w[cut:]
        assert len(x) <= 3 and len(y) <= 3
        assert normal(x[::-1]+x) == (1, ())
        assert normal(y[::-1]+y) == (1, ())
        assert canonical(x[::-1]+y) == (1, w)
        assert canonical(y[::-1]+x) == (1, w)
        corrected[j] -= r
        splits += 1
    assert all(corrected[j] == -objective[j]*denominator for j in range(1, len(keys)))
    constant = Fraction(actual[0], denominator)
    correction = Fraction(slack, denominator)
    H = constant+correction
    U = (K+H)/4
    omega = U/K
    transfer = (U-1)/(K-1)
    bounds = dict(sos_constant=constant, l1_slack=correction, H_upper=H,
                  U_s=U, omega_s_upper=omega, asymptotic_transfer=transfer)
    for name, exact in bounds.items():
        assert Fraction(data['bounds'][name]) == exact, ('bound mismatch', name)
    # Exact comparison with (39+sqrt(41))/80; no decimal approximation.
    q = 80*transfer-39
    beats41 = q < 0 or q*q < 41
    assert data['bounds']['beats_s41_exact'] is beats41
    assert H > 0 and U > 1 and transfer < 1
    result = dict(K=K, all_passed=True, certificate_file=path.name,
        certificate_sha256=hashlib.sha256(blob).hexdigest(),
        verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        exact_polynomial_coefficients_checked=len(keys),
        exact_nonconstant_residuals_checked=len(residual),
        degree_three_residual_sos_splits_checked=splits,
        residuals_nonzero=sum(x != 0 for x in residual),
        factor_denominator=str(D), **stats,
        exact_bounds={name: str(x) for name, x in bounds.items()},
        beats_s41_exact=beats41,
        PSD_method='Integral factors: Y=B B^T/D^2, positive semidefinite identically.',
        coefficient_method='Direct orbit-column polynomial products and exact injection counting; cached coefficient arrays are neither read nor imported.',
        residual_justification='For w=x^*y with degrees at most three, I-sign(r)Re(w)=(x-sign(r)y)^*(x-sign(r)y)/2. Reynolds averaging proves |r|I-rW is degree-three SOS. All 175 splits and final coefficient cancellations were checked.',
        scope='Physical operator upper bound; also full degree-3 NPA. Does not claim a bound for a bare incomplete Young relaxation without moment bounds.',
        transfer_scope='Arithmetic of U_s and (U_s-1)/(s-1) checked; the separate subset-transfer theorem is not reproved by this coefficient checker.',
        arithmetic='Python integers and Fraction only in proof checks; no numerical eigensolver or floating-point feasibility test.',
        elapsed_seconds=round(time.time()-start, 3))
    output = Path(__file__).resolve().parent/f'nov19-young-independent-K{K}.json'
    output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2), flush=True)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificates', nargs='+', type=Path)
    args = parser.parse_args()
    for certificate in args.certificates:
        verify(certificate)
