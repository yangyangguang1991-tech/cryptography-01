"""Check small PSD blocks and reconstruct Z using explicit ordered S9 orbits.

No Young symmetrizers, irreducible-dimension formulas, eigensolvers,
Frobenius certificate, or original compression implementation are used.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import permutations
from math import lcm
import hashlib
import json
import numpy as np

folder = Path(__file__).parent
certificate_raw = (folder / 'moe9-rational-certificate.json').read_bytes()
blocks_raw = (folder / 'moe9-symmetry-blocks.json').read_bytes()
certificate = json.loads(certificate_raw)
compressed = json.loads(blocks_raw)
K = 9
basis = [()] + [((f, i),) for f in ('b', 'c') for i in range(K)]
basis += [(('b', i), ('b', j)) for i in range(K) for j in range(K) if i != j]
basis += [(('b', i), ('c', j)) for i in range(K) for j in range(K)]
basis += [(('c', i), ('c', j)) for i in range(K) for j in range(K) if i != j]
basis.sort(key=lambda w: (len(w), w))
index = {w: i for i, w in enumerate(basis)}
n = len(basis)
assert n == 244
Z = np.array([[int(a) for a in row] for row in certificate['dual_numerator']], dtype=object)
zd = int(certificate['dual_denominator'])
assert Z.shape == (n, n) and np.array_equal(Z, Z.T)

def exact_psd_rank(M):
    C = [[Q(int(a)) for a in row] for row in M]
    rank = 0
    while C:
        assert all(C[i][i] >= 0 for i in range(len(C)))
        pivot = next((i for i in range(len(C)) if C[i][i]), None)
        if pivot is None:
            assert all(a == 0 for row in C for a in row)
            break
        C[0], C[pivot] = C[pivot], C[0]
        for row in C:
            row[0], row[pivot] = row[pivot], row[0]
        d = C[0][0]
        assert d > 0
        C = [[C[i][j] - C[i][0] * C[0][j] / d
              for j in range(1, len(C))] for i in range(1, len(C))]
        rank += 1
    return rank

def integer_inverse(G):
    size = len(G)
    C = [[Q(int(G[i, j])) for j in range(size)] +
         [Q(i == j) for j in range(size)] for i in range(size)]
    for j in range(size):
        p = next(i for i in range(j, size) if C[i][j])
        C[j], C[p] = C[p], C[j]
        d = C[j][j]
        C[j] = [a / d for a in C[j]]
        for i in range(size):
            if i != j:
                d = C[i][j]
                C[i] = [a - d * b for a, b in zip(C[i], C[j])]
    inverse = [row[size:] for row in C]
    den = lcm(*(a.denominator for row in inverse for a in row))
    N = np.array([[a.numerator * (den // a.denominator) for a in row]
                  for row in inverse], dtype=object)
    assert np.array_equal(G @ N, den * np.eye(size, dtype=object))
    assert np.array_equal(N, N.T)
    return N, den

# Enumerate true ordered-entry orbits by all injective images of the support.
# Every injection extends to (9-support_size)! permutations, so averaging
# uniformly over these entries equals averaging over all of S9.
visited = set()
orbits = []
for i, u in enumerate(basis):
    for j, v in enumerate(basis):
        if (i, j) in visited:
            continue
        support = list(dict.fromkeys(k for _, k in u + v))
        orbit = set()
        for targets in permutations(range(K), len(support)):
            mapping = dict(zip(support, targets))
            ui = index[tuple((f, mapping[k]) for f, k in u)]
            vi = index[tuple((f, mapping[k]) for f, k in v)]
            orbit.add((ui, vi))
        assert not (visited & orbit)
        visited.update(orbit)
        orbits.append(tuple(orbit))
assert len(visited) == n * n
print('Ordered S9 entry orbits:', len(orbits), flush=True)

reconstructed = [Q(0) for _ in orbits]
ranks = []
for block in compressed['blocks']:
    V = np.array([[int(a) for a in row] for row in block['basis_numerator']], dtype=object)
    S = np.array([[int(a) for a in row] for row in block['compressed_numerator']], dtype=object)
    sd = int(block['compressed_denominator'])
    size = block['block_size']
    assert sd > 0 and V.shape == (n, size) and S.shape == (size, size)
    assert np.array_equal(S, S.T)
    G = V.T @ V
    recorded = np.array([[int(a) for a in row] for row in block['basis_gram']], dtype=object)
    assert np.array_equal(G, recorded)
    assert exact_psd_rank(G) == size
    rank = exact_psd_rank(S)
    assert rank == block['exact_positive_semidefinite_ldl']['rank']
    assert np.array_equal(zd * S, sd * (V.T @ Z @ V))
    Gi, gd = integer_inverse(G)
    lift = V @ Gi @ S @ Gi @ V.T
    assert np.array_equal(lift, lift.T)
    factor = block['irreducible_dimension']
    assert isinstance(factor, int) and factor > 0
    for t, orbit in enumerate(orbits):
        reconstructed[t] += Q(factor * sum(int(lift[i, j]) for i, j in orbit),
                              gd * gd * sd * len(orbit))
    ranks.append(rank)
    print('PASS block size', size, 'exact rank', rank, flush=True)

for value, orbit in zip(reconstructed, orbits):
    assert all(value == Q(int(Z[i, j]), zd) for i, j in orbit)
print(json.dumps({
    'certificate_sha256': hashlib.sha256(certificate_raw).hexdigest(),
    'blocks_sha256': hashlib.sha256(blocks_raw).hexdigest(),
    'block_sizes': [b['block_size'] for b in compressed['blocks']],
    'block_ranks': ranks,
    'ordered_entry_orbits': len(orbits),
    'exact_reconstruction_entries': n * n,
    'reconstruction_nonzero_residuals': 0,
    'relies_on_young_completeness': False,
    'uses_frobenius_certificate': False,
    'floating_point_arithmetic_used': False,
    'status': 'independent small-block PSD and full reconstruction verified'
}, indent=2), flush=True)
