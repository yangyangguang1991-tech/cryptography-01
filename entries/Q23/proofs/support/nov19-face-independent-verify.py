"""Independent exact audit of the fixed H=5008, K=4096 moment witness.

Reconstructs all selected polynomial Gram congruences without cached arrays,
then optionally compares every cached coefficient as a separate audit target.
Uses fraction-free integer PSD verification, including every claimed LDL pivot.
No optimizer, discovery script, NumPy, or floating-point eigensolver imported.
All writes have the nov19-face-independent prefix.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import sys
import time

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)

FROZEN_WITNESS = '5f175d2d7feb3039649d7e29cb220f49ec7bbaa1bdc85732f026fc2a5cce668c'
FROZEN_BASIS = 'd374f749524f48846e0ddc3174ddc996348566fef906849b292e8f615e6cc4c1'
FROZEN_CAP = 'e252ef880180e8986860e5d9f0795256d944a82cbde2ea7a63358ef6ebf47b7e'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def partitions(length):
    # Independent restricted-growth construction, including the empty pattern.
    partial = [()]
    for _ in range(length):
        partial = [p+(j,) for p in partial
                   for j in range((max(p)+2) if p else 1)]
    return partial


def equation_rows(core, keys, K, theta):
    index = {w: j for j, w in enumerate(keys)}
    rows, words = [], []
    zero_own_moment_count = 0
    for length in range(5):
        for pattern in partitions(length):
            r = 1+max(pattern) if pattern else 0
            for colors in product(('b', 'c'), repeat=length):
                word = tuple(zip(colors, pattern))
                row = defaultdict(int)
                # Existing labels contribute individually; every unused label
                # is equivalent to a single fresh label, with multiplicity K-r.
                for label in range(r+1):
                    multiplicity = 1 if label < r else K-r
                    for suffix in ((('b', label),), (('c', label),),
                                   (('b', label), ('c', label))):
                        sign, key = core.canonical(word+suffix)
                        if sign:
                            assert key in index
                            row[index[key]] += multiplicity*sign
                sign, key = core.canonical(word)
                if sign:
                    row[index[key]] -= theta*sign
                else:
                    zero_own_moment_count += 1
                rows.append({j: v for j, v in row.items() if v})
                words.append(word)
    return rows, words, zero_own_moment_count


def primitive(row):
    row = {j: v for j, v in row.items() if v}
    common = 0
    for v in row.values():
        common = gcd(common, abs(v))
    if common > 1:
        row = {j: v//common for j, v in row.items()}
    return row


def affine_pivots(rows):
    # Integer cross-multiplication; column zero is the fixed constant y0=1.
    basis = {}
    divisions = 0
    for original in rows:
        row = primitive(original)
        for pivot in sorted(basis):
            a = row.get(pivot, 0)
            if not a:
                continue
            other = basis[pivot]
            b = other[pivot]
            row = primitive({j: b*row.get(j, 0)-a*other.get(j, 0)
                             for j in row.keys() | other.keys()})
            divisions += 1
        nonconstant = [j for j in row if j]
        if not nonconstant:
            assert not row, 'inconsistent affine equation after setting y0=1'
            continue
        pivot = min(nonconstant)
        if row[pivot] < 0:
            row = {j: -v for j, v in row.items()}
        basis[pivot] = row
    return sorted(basis), divisions


def integer_psd_with_claimed_ldl(A, claim):
    """Bareiss congruence with exact divisions and checked rational pivots."""
    n = len(A)
    assert all(len(row) == n for row in A)
    assert all(A[i][j] == A[j][i] for i in range(n) for j in range(n))
    assert claim['psd'] is True and claim['dimension'] == n
    order = claim['permutation']
    assert sorted(order) == list(range(n)) and all(type(i) is int for i in order)
    rank = claim['rank']
    assert type(rank) is int and 0 <= rank <= n
    assert len(claim['pivots']) == rank
    B = [[A[i][j] for j in order] for i in order]
    previous = 1
    exact_divisions = 0
    pivot_bit_lengths = []
    for k in range(rank):
        pivot = B[k][k]
        assert pivot > 0 and previous > 0, ('nonpositive integer pivot', k)
        assert F(pivot, previous) == F(claim['pivots'][k]), ('claimed LDL pivot mismatch', k)
        pivot_bit_lengths.append(pivot.bit_length())
        for i in range(k+1, n):
            for j in range(i, n):
                numerator = pivot*B[i][j]-B[i][k]*B[k][j]
                quotient, remainder = divmod(numerator, previous)
                assert remainder == 0, ('nonexact Bareiss division', k, i, j)
                B[i][j] = B[j][i] = quotient
                exact_divisions += 1
        for i in range(k+1, n):
            B[i][k] = B[k][i] = 0
        previous = pivot
    assert all(B[i][j] == 0 for i in range(rank, n) for j in range(rank, n)), 'nonzero terminal Schur block'
    return dict(dimension=n, rank=rank, checked_ldl_pivots=rank,
                exact_bareiss_divisions=exact_divisions,
                integer_pivot_bit_lengths=pivot_bit_lengths,
                terminal_schur_block_zero=True,
                integer_matrix_sha256=hashlib.sha256(json.dumps(A, separators=(',', ':')).encode()).hexdigest())


def verify(witness_path, basis_path, cap_path, cache_path):
    started = time.time()
    here = Path(__file__).resolve().parent
    witness_path, basis_path, cap_path = map(Path, (witness_path, basis_path, cap_path))
    assert sha(witness_path) == FROZEN_WITNESS
    assert sha(basis_path) == FROZEN_BASIS
    assert sha(cap_path) == FROZEN_CAP
    data = json.loads(witness_path.read_text(encoding='utf-8'))
    basis = json.loads(basis_path.read_text(encoding='utf-8'))
    cap = json.loads(cap_path.read_text(encoding='utf-8'))
    core = module(here/'nov19-young-independent-verify.py', 'face_polynomial_core')
    cap_core = module(here/'nov19-young-independent-cap-verify.py', 'face_cap_coefficients')
    K, theta = core.integer(data['K']), core.integer(data['H'])
    assert K == 4096 and theta == 5008 and basis['K'] == cap['K'] == K
    keys = tuple(tuple(tuple(letter) for letter in w) for w in data['moment_keys'])
    assert data['moment_keys'] == basis['keys']
    assert len(keys) == len(set(keys)) == 176 and keys[0] == ()
    assert all(core.canonical(w) == (1, w) for w in keys)
    index = {w: j for j, w in enumerate(keys)}
    D = core.integer(data['moment_denominator'])
    nums = [core.integer(v) for v in data['moment_numerators']]
    assert D > 0 and len(nums) == len(keys) and nums[0] == D
    assert data['normalization_y0'] == 1 and all(abs(v) <= D for v in nums)
    assert max(map(abs, nums)) == D
    rows, words, zero_own = equation_rows(core, keys, K, theta)
    assert len(rows) == data['word_orbit_equations'] == 291
    assert all(sum(coefficient*nums[j] for j, coefficient in row.items()) == 0 for row in rows)
    assert data['exact_equation_residuals_all_zero'] is True
    pivots, row_ops = affine_pivots(rows)
    assert len(pivots) == data['exact_affine_rank'] == 25
    free = [j for j in range(1, len(keys)) if j not in pivots]
    assert free == data['free_moment_indices'] and len(free) == data['free_moments'] == 150

    cache = None
    if cache_path:
        cache_path = Path(cache_path)
        assert sha(cache_path) == basis['source_cache_sha256']
        cache = json.loads(cache_path.read_text(encoding='utf-8'))
        assert cache['K'] == K and cache['level'] == 3
        assert all(cache[name] == basis[name] for name in ('keys', 'meta', 'columns'))
    assert len(basis['columns']) == len(basis['meta']) == len(data['raw_gram_blocks']) == 14
    block_results = []
    checked_cells = coefficient_cells = cache_comparisons = 0
    for block, (rawcols, meta, claim) in enumerate(zip(basis['columns'], basis['meta'], data['raw_gram_blocks'])):
        sizes = tuple(core.integer(x) for x in meta['sizes'])
        assert all(x > 0 for x in sizes) and sum(sizes) == K
        columns = core.parse_columns(rawcols, sizes)
        n = len(columns)
        assert n == meta['dimension']
        assert claim['name'] == meta['name'] and claim['parity'] == meta['parity']
        A = [[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                cell = defaultdict(int)
                for u, a in columns[i].items():
                    for v, b in columns[j].items():
                        for word, count in core.pair_sum(u, v, sizes).items():
                            cell[word] += a*b*count
                cell = {word: count for word, count in cell.items() if count}
                assert all(word in index for word in cell)
                A[i][j] = A[j][i] = sum(count*nums[index[word]] for word, count in cell.items())
                checked_cells += 1
                coefficient_cells += len(cell)
                if cache is not None:
                    for a, word in enumerate(keys):
                        expected = cell.get(word, 0)
                        assert core.integer(cache['blocks'][block][a][i][j]) == expected
                        assert core.integer(cache['blocks'][block][a][j][i]) == expected
                        cache_comparisons += 1
        result = integer_psd_with_claimed_ldl(A, claim)
        result.update(block=block, name=meta['name'], parity=meta['parity'])
        block_results.append(result)
        print(f'Independent face block {block+1}/14: dimension={n}, rank={result["rank"]}, '
              f'exact integer PSD passed', flush=True)
    assert data['all_fourteen_blocks_psd'] is True

    U = F(basis['bounds']['U_s'])
    assert F(cap['input_cap_U']) == U
    assert cap['input_cap_certificate_sha256'] == FROZEN_BASIS
    h, h2, ell = cap_core.localizer_coefficients(core, keys, K, U)
    def expectation(coefficients):
        return sum((a*n for a, n in zip(coefficients, nums)), F(0))/D
    mean_h, mean_h2 = expectation(h), expectation(h2)
    assert mean_h == theta and mean_h2 == theta*theta == 25080064
    variance_h = mean_h2-mean_h*mean_h
    mean_m = (K+mean_h)/4
    mean_m2 = (K*K+2*K*mean_h+mean_h2)/16
    assert variance_h == 0 and mean_m == 2276 and mean_m2 == 5180176
    assert mean_m2-mean_m*mean_m == 0
    localizer = expectation(ell)
    assert localizer == (U*mean_m-mean_m2)/(K*K) and localizer > 0
    assert list(map(F, cap['localizer_coefficients'])) == ell
    multiplier, C = F(cap['localizer_multiplier']), F(cap['bounds']['H'])
    strong_slack = C-mean_h-multiplier*localizer
    assert multiplier >= 0 and strong_slack > 0
    p, transfer = mean_m/K, (mean_m-1)/(K-1)
    assert p == F(569, 1024) and transfer == F(5, 9)
    ranks = [r['rank'] for r in block_results]
    assert ranks == [7, 7, 16, 15, 10, 11, 11, 10, 2, 2, 4, 4, 2, 2]
    result = dict(all_passed=True, K=K, H=theta,
        witness_sha256=sha(witness_path), basis_certificate_sha256=sha(basis_path),
        cap_certificate_sha256=sha(cap_path), verifier_sha256=sha(__file__),
        polynomial_core_sha256=sha(here/'nov19-young-independent-verify.py'),
        moment_normalization_exact=True, all_176_moments_bounded_by_one=True,
        eigenstate_word_equations_checked=len(rows), zero_own_moment_words_included=zero_own,
        exact_affine_rank=len(pivots), free_moment_count=len(free),
        affine_integer_elimination_steps=row_ops,
        reconstructed_upper_gram_cells=checked_cells,
        reconstructed_nonzero_coefficient_cells=coefficient_cells,
        cached_upper_coefficient_entries_compared=cache_comparisons,
        cached_symmetric_lower_entries_also_checked=cache is not None,
        cache_sha256=sha(cache_path) if cache is not None else None,
        cache_usage='Comparison target only; no cached array contributes to a reconstructed Gram entry.',
        gram_blocks=block_results, all_fourteen_blocks_psd=True, ranks=ranks,
        exact_moments=dict(H=str(mean_h), H_squared=str(mean_h2), variance_H=str(variance_h),
            M=str(mean_m), M_squared=str(mean_m2), variance_M=str(mean_m2-mean_m*mean_m)),
        exact_old_cap_localizer=str(localizer), exact_first_cap_strong_slack=str(strong_slack),
        formal_objective_probability=str(p), formal_subset_transfer_constant=str(transfer),
        cap_dependency_scope='The upper-bound certificates were independently proved in earlier cap audits; this run binds their frozen hashes and verifies their localizer values on this witness.',
        certified_scope='Exact feasibility of all 14 maintained polynomial Gram congruences, all 291 real invariant eigenstate equations through word length four, normalization and moment bounds, and the stated scalar cap localizer/strong inequality.',
        unproved_scope='No full degree-three NPA completeness or physical strategy is asserted here. Completeness of the 14 blocks is a separate representation-theoretic obligation.',
        ignored_discovery_metadata=['floating residuals before projection', 'floating projection distance', 'numerical search history'],
        arithmetic='Integers and Fraction only. Claimed rational LDL pivots are checked by independent fraction-free integer elimination, with exact divisions and a zero terminal Schur block.',
        elapsed_seconds=round(time.time()-started, 3))
    out = here/f'nov19-face-independent-K{K}-H{theta}.json'
    out.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k != 'gram_blocks'}, indent=2))
    return result


if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('witness', nargs='?', type=Path,
        default=here/'nov19-l3local-eigenstate-face-K4096-H5008.json')
    parser.add_argument('--basis', type=Path, default=here/'nov19-largeK-K4096-gram-residual-certificate.json')
    parser.add_argument('--cap', type=Path, default=here/'nov19-l3local-K4096-certified-exact.json')
    parser.add_argument('--cache-audit', type=Path, default=here/'npa-young-l3-K4096.json')
    args = parser.parse_args()
    verify(args.witness, args.basis, args.cap, args.cache_audit)
