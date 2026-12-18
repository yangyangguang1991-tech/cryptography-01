"""Independent integer-only verification of the supplied K9 certificate.

Does not import the root agent's word reducer, NPA builder, or reconstruction.
NumPy is used only for object arrays containing arbitrary-precision integers.
"""
from pathlib import Path
from collections import defaultdict
from math import gcd, lcm
from functools import reduce
import hashlib
import json
import numpy as np

path = Path(__file__).with_name('moe9-rational-certificate.json')
raw = path.read_bytes()
data = json.loads(raw)
K = data['K']
assert K == 9
basis = [()] + [((family, i),) for family in ('b', 'c') for i in range(K)]
basis += [(('b', i), ('b', j)) for i in range(K) for j in range(K) if i != j]
basis += [(('b', i), ('c', j)) for i in range(K) for j in range(K)]
basis += [(('c', i), ('c', j)) for i in range(K) for j in range(K) if i != j]
basis.sort(key=lambda w: (len(w), w))
n = len(basis)
assert n == data['basis_size'] == 244

def free_normal_form(word):
    # Move every b left of every c, counting only unlike-index crossings.
    # No relabelling, adjoint identification, family swap, or moment averaging.
    parity = sum(1 for r, (f, i) in enumerate(word) if f == 'c'
                 for g, j in word[r + 1:] if g == 'b' and i != j) % 2
    reduced = []
    for family in ('b', 'c'):
        stack = []
        for f, i in word:
            if f != family:
                continue
            if stack and stack[-1] == i:
                stack.pop()
            else:
                stack.append(i)
        reduced.extend((family, i) for i in stack)
    return (-1 if parity else 1), tuple(reduced)

def clifford_moment_numerator(word):
    # In the physical b_i=c_i=Gamma_i optimum: 3*L(Gamma_i)=1.
    blade = []
    parity = 0
    for _, i in word:
        parity += sum(j > i for j in blade)
        if i in blade:
            blade.remove(i)
        else:
            blade.append(i)
            blade.sort()
    value = 3 if len(blade) == 0 else 1 if len(blade) == 1 else 0
    return (-value if parity % 2 else value)

Znum = np.array([[int(v) for v in row] for row in data['dual_numerator']], dtype=object)
zd = int(data['dual_denominator'])
assert zd > 0 and Znum.shape == (n, n)
assert np.array_equal(Znum, Znum.T)

residual = defaultdict(int)
M = np.empty((n, n), dtype=object)
for r, u in enumerate(basis):
    for s, v in enumerate(basis):
        word = u[::-1] + v
        sign, normal = free_normal_form(word)
        residual[normal] += sign * Znum[r, s]
        M[r, s] = clifford_moment_numerator(word)
residual[()] -= 15 * zd
for i in range(K):
    residual[(('b', i),)] += zd
    residual[(('c', i),)] += zd
    residual[(('b', i), ('c', i))] += zd
nonzero = [(w, value) for w, value in residual.items() if value]
assert not nonzero, nonzero[:3]
print('PASS raw noncommutative identity: 15-H = v*Zv; no orbit averaging', flush=True)

I = np.eye(n, dtype=object)
Pnum = (18 * I - M) @ (24 * I - M) @ (36 * I - M)
pd = 18 * 24 * 36
divisor = reduce(gcd, (int(v) for v in Pnum.flat), pd)
Pnum //= divisor
pd //= divisor
assert pd == data['projection_denominator'] == 216
assert np.array_equal(Pnum, Pnum.T)
assert np.array_equal(Pnum @ Pnum, pd * Pnum)
assert np.array_equal(Pnum @ Znum, pd * Znum)
print('PASS exact projection and support identities', flush=True)

ad = lcm(zd, pd)
Anum = Znum * (ad // zd) + (pd * I - Pnum) * (ad // pd)
B = np.array(data['inverse_cholesky_integer'], dtype=object)
scale = data['inverse_cholesky_scale']
assert isinstance(scale, int) and scale > 0 and B.shape == (n, n)
E = B @ Anum @ B.T - ad * scale * scale * I
ss = sum(int(v) ** 2 for v in E.flat)
bound = (ad * scale * scale) ** 2
assert ss == int(data['positivity_residual_squared_numerator'])
assert bound == int(data['positivity_residual_squared_denominator'])
assert ss < bound
print('PASS exact Frobenius inequality; hence A>0 and Z>=0', flush=True)
print(json.dumps({
    'certificate_sha256': hashlib.sha256(raw).hexdigest(),
    'basis_size': n,
    'raw_word_residual_count': len(nonzero),
    'projection_denominator': pd,
    'dual_denominator': str(zd),
    'psd_residual_numerator': str(ss),
    'psd_residual_denominator': str(bound),
    'floating_point_arithmetic_used': False,
    'status': 'independent exact integer verification passed'
}, indent=2), flush=True)
