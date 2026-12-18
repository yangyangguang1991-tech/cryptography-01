"""Independent substitution check of given rational spectral endpoints.

Does not search, bisect, optimize, or solve a numerical quadratic. Re-verifies
the exact cap/SOS dependency chain and checks the supplied two endpoint signs.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def check(endpoint_path, certificate_path):
    here = Path(__file__).resolve().parent
    endpoint_path, certificate_path = Path(endpoint_path), Path(certificate_path)
    spec = importlib.util.spec_from_file_location('independent_cap_audit',
        here/'nov19-young-independent-cap-verify.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    cap = module.verify(certificate_path, here/'nov19-young-independent-verify.py')
    endpoint = json.loads(endpoint_path.read_text(encoding='utf-8'))
    k = cap['K']
    assert endpoint['K'] == k and endpoint['verified'] is True
    deps = endpoint['dependencies_sha256']
    expected_deps = {cap['certificate_file']: cap['certificate_sha256'],
                     cap['base_certificate_file']: cap['base_certificate_sha256']}
    assert deps == expected_deps
    U = F(cap['exact_input_cap_U'])
    C = F(cap['exact_strong_rhs_C'])
    multiplier = F(cap['exact_localizer_multiplier'])
    old = U/k
    raw = (k+C)/(4*k)
    p = F(endpoint['sharpened_cap_probability'])
    alpha = F(endpoint['transferred_upper_bound'])
    assert multiplier >= 0 and 0 <= p < raw < old
    assert F(endpoint['old_cap_probability']) == old
    assert F(endpoint['localizer_multiplier']) == multiplier
    assert F(endpoint['H_upper']) == C
    assert F(endpoint['raw_localized_cap_probability']) == raw
    assert alpha == (k*p-1)/(k-1)
    def gap(t):
        return 4*k*t-k+multiplier*t*(old-t)-C
    left_gap, right_gap = gap(p), gap(old)
    assert left_gap > 0 and right_gap > 0
    assert F(endpoint['positive_gap_at_sharpened_cap']) == left_gap
    assert F(endpoint['positive_gap_at_old_cap']) == right_gap
    prior_alpha = (U-1)/(k-1)
    discarded_alpha = (k*raw-1)/(k-1)
    assert alpha < discarded_alpha < prior_alpha
    result = dict(K=k, all_passed=True,
        endpoint_input_file=endpoint_path.name, endpoint_input_sha256=sha(endpoint_path),
        dependencies_sha256=expected_deps, verifier_sha256=sha(__file__),
        full_cap_dependency_chain_reverified=True,
        exact_finite_probability_bound=str(p), exact_transferred_constant=str(alpha),
        exact_old_cap_probability=str(old), exact_discarded_cap_probability=str(raw),
        exact_positive_gap_at_new_endpoint=str(left_gap),
        exact_positive_gap_at_old_endpoint=str(right_gap),
        strict_improvement_over_discarded_cap=True,
        below_277851_over_500000=alpha < F(277851, 500000),
        below_five_ninths=alpha < F(5, 9),
        proof='g(t)=4Kt-K+lambda*t*(old_cap-t)-C is concave because lambda>=0. Its two endpoint values at p and old_cap are strictly positive, so g>0 throughout that interval. Physical eigenvalues satisfy g<=0 and lie in [0,old_cap]; therefore the averaged winning operator is bounded above by p I.',
        transfer_scope='The conversion alpha=(Kp-1)/(K-1) is checked exactly. Extending the bound to more keys uses the parent task\'s separately proved subset-transfer theorem.',
        arithmetic='Fraction and integer comparisons only; supplied endpoint is checked directly; no search or bisection.')
    output = here/f'nov19-young-independent-endpoint-K{k}.json'
    output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('endpoint', type=Path)
    parser.add_argument('certificate', type=Path)
    args = parser.parse_args()
    check(args.endpoint, args.certificate)
