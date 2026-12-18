"""Exact independent checker for a scalar spectral-cap localizer certificate.

Reuses only our own independent no-cache polynomial routines. The input-cap
certificate is reverified from its columns and factors in the same run.
No optimizer, cache arrays, NumPy, or floating-point feasibility checks.
"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import re
import time


def load_verifier(path):
    spec = importlib.util.spec_from_file_location('independent_polynomial_core', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def localizer_coefficients(core, keys, K, U):
    index = {w: j for j, w in enumerate(keys)}
    h = [F(0)]*len(keys)
    h[index[(('b', 0),)]] = 2*K
    h[index[(('b', 0), ('c', 0))]] = K
    def local_terms(i):
        return [(('b', i),), (('c', i),), (('b', i), ('c', i))]
    h2 = [F(0)]*len(keys)
    diagonal = [F(0)]*len(keys)
    cross = [F(0)]*len(keys)
    # H^2 = K R(h_0^2) + K(K-1) R(h_0 h_1).
    for i, weight, destination in ((0, K, diagonal), (1, K*(K-1), cross)):
        for left in local_terms(0):
            for right in local_terms(i):
                sign, word = core.canonical(left+right)
                if sign:
                    assert word in index
                    destination[index[word]] += weight*sign
    for j in range(len(keys)):
        assert diagonal[j] == 2*h[j]+(3*K if j == 0 else 0)
        h2[j] = diagonal[j]+cross[j]
    # Independently check the projector that makes M positive.
    projector_numerator = [(), (('b', 0),), (('c', 0),), (('b', 0), ('c', 0))]
    square = defaultdict(int)
    for left in projector_numerator:
        for right in projector_numerator:
            sign, word = core.normal(left+right)
            square[word] += sign
    assert {w: c for w, c in square.items() if c} == {w: 4 for w in projector_numerator}
    for word in projector_numerator:
        assert core.normal(word[::-1]) == (1, word)
    # L=(U M-M^2)/K^2, M=(K+H)/4, directly in the normalized orbit basis.
    ell = []
    for j in range(len(keys)):
        identity = 1 if j == 0 else 0
        ell.append(F(U, 4*K*K)*(K*identity+h[j])
                   -F(1, 16*K*K)*(K*K*identity+2*K*h[j]+h2[j]))
    return h, h2, ell


def verify(path, core_path, base_override=None):
    start = time.time()
    path, core_path = Path(path), Path(core_path)
    blob = path.read_bytes()
    cert = json.loads(blob)
    core = load_verifier(core_path)
    K = core.integer(cert['K'])
    assert K >= 2 and core.integer(cert['level']) == 3
    assert isinstance(cert['kind'], str) and re.fullmatch(r'[A-Za-z0-9_-]+', cert['kind'])
    # Require a named, hashed, acyclic base proof, not a numerical provenance note.
    base_name = cert['input_cap_certificate']
    assert Path(base_name).name == base_name
    assert cert['basis_reference_certificate'] == base_name
    base_path = Path(base_override) if base_override else path.parent/base_name
    base_hash = digest(base_path)
    assert cert['input_cap_certificate_sha256'] == base_hash
    assert cert['basis_reference_certificate_sha256'] == base_hash
    assert base_path.resolve() != path.resolve()
    base = json.loads(base_path.read_text(encoding='utf-8'))
    assert base['format'] == 'young-rational-gram-residual-v1' and core.integer(base['K']) == K
    base_result = core.verify(base_path)
    U = F(base_result['exact_bounds']['U_s'])
    assert U > 0 and F(cert['input_cap_U']) == U
    keys = tuple(tuple(tuple(letter) for letter in w) for w in base['keys'])
    assert len(keys) == 176 and len(cert['gram_factor_numerators']) == 14
    D = core.integer(cert['gram_factor_denominator'])
    assert D > 0
    numerators, stats = core.direct_coefficients(keys, base['meta'], base['columns'],
                                                cert['gram_factor_numerators'], K)
    gram = [F(x, D*D) for x in numerators]
    h, h2, ell = localizer_coefficients(core, keys, K, U)
    multiplier = F(cert['localizer_multiplier'])
    assert multiplier >= 0
    assert len(cert['localizer_coefficients']) == len(keys)
    assert list(map(F, cert['localizer_coefficients'])) == ell
    polynomial = [q+multiplier*l+c for q, l, c in zip(gram, ell, h)]
    assert len(cert['polynomial_coefficients']) == len(keys)
    assert list(map(F, cert['polynomial_coefficients'])) == polynomial
    slack = sum(map(abs, polynomial[1:]), F(0))
    assert F(cert['residual_l1']) == slack
    C = polynomial[0]+slack
    split_count = 0
    # The remainder is an independently checked degree-three SOS correction.
    corrected_gram = gram.copy()
    corrected_gram[0] += slack
    for j, word in enumerate(keys[1:], 1):
        cut = (len(word)+1)//2
        x, y = word[:cut][::-1], word[cut:]
        assert len(x) <= 3 and len(y) <= 3
        assert core.normal(x[::-1]+x) == (1, ())
        assert core.normal(y[::-1]+y) == (1, ())
        assert core.canonical(x[::-1]+y) == (1, word)
        assert core.canonical(y[::-1]+x) == (1, word)
        corrected_gram[j] -= polynomial[j]
        split_count += 1
    assert all(corrected_gram[j] == (C if j == 0 else 0)-h[j]-multiplier*ell[j]
               for j in range(len(keys)))
    # Certified stronger inequality: H + multiplier L <= C.
    newU = (K+C)/4
    probability = newU/K
    transfer = (newU-1)/(K-1)
    expected = dict(H=C, U_s=newU, probability=probability,
                    transferred_asymptotic_probability=transfer)
    for name, number in expected.items():
        assert F(cert['bounds'][name]) == number
    improvement = U-newU
    assert F(cert['exact_improvement']) == improvement
    assert cert['improves_input_bound'] is (improvement > 0)
    assert cert['below_five_ninths'] is (probability < F(5, 9))
    assert cert['transferred_below_five_ninths'] is (transfer < F(5, 9))
    assert core.integer(cert['evaluated_coefficient_count']) == 176
    assert core.integer(cert['positive_gram_block_count']) == 14
    result = dict(K=K, kind=cert['kind'], all_passed=True,
        certificate_file=path.name, certificate_sha256=hashlib.sha256(blob).hexdigest(),
        independent_verifier_sha256=digest(__file__),
        polynomial_core_sha256=digest(core_path),
        base_certificate_file=base_path.name, base_certificate_sha256=base_hash,
        base_certificate_reverified=True, exact_input_cap_U=str(U),
        exact_localizer_multiplier=str(multiplier), exact_strong_rhs_C=str(C),
        stronger_inequality='H + lambda (U M-M^2)/K^2 <= C I, M=(K I+H)/4',
        exact_localizer_coefficients_checked=len(ell),
        nonzero_H_squared_coefficients=sum(x != 0 for x in h2),
        nonzero_localizer_coefficients=sum(x != 0 for x in ell),
        exact_total_polynomial_coefficients_checked=len(polynomial),
        exact_residual_sos_splits_checked=split_count, **stats,
        exact_residual_l1=str(slack), exact_bounds={k: str(v) for k, v in expected.items()},
        exact_improvement_in_U=str(improvement), strict_improvement=improvement > 0,
        probability_below_five_ninths=probability < F(5, 9),
        transferred_bound_below_five_ninths=transfer < F(5, 9),
        positivity='M is a sum of the verified projections (I+b_i+c_i+b_i c_i)/4. The independently reverified cap 0<=M<=U I gives M(U I-M)>=0 by commuting functional calculus. lambda>=0 exactly.',
        scope='Physical MoE and the relaxation augmented with this certified cap localizer. No assertion that the bare degree-three NPA value satisfies the new bound.',
        arithmetic='Integers/Fraction only for proof checks. Direct orbit expansion; no cached matrices, numerical candidate, NumPy, or optimizer imported.',
        endpoint_scope='No endpoint search or spectral-root sharpening performed; the stronger inequality is retained for the root agent.',
        elapsed_seconds=round(time.time()-start, 3))
    out = Path(__file__).resolve().parent/f'nov19-young-independent-cap-K{K}-{cert["kind"]}.json'
    out.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2), flush=True)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path)
    parser.add_argument('--base', type=Path)
    parser.add_argument('--polynomial-verifier', type=Path,
                        default=Path(__file__).with_name('nov19-young-independent-verify.py'))
    args = parser.parse_args()
    verify(args.certificate, args.polynomial_verifier, args.base)
