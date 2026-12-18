"""Exact central tests. Standard library, no output files or floating point."""
from fractions import Fraction as Q
from itertools import product

# State keys are (x,y,h,f,j). Coefficient keys 0..7 are masks of sqrt(2,3,13).
radicand = [1, 2, 3, 6, 13, 26, 39, 78]
zero = {}
r, p, q = Q(1, 2), Q(1, 2), Q(5, 8)
a, e = p*r, q*r


def add(*vs):
    w = {}
    for v in vs:
        for k, x in v.items():
            w[k] = w.get(k, 0) + x
    return {k: x for k, x in w.items() if x}


def graded_mul(a, b):
    # D^r F^s D^t F^u = (-1)^(s*t) D^(r+t) F^(s+u).
    return add(*({(r+t, s+u): c*d*(-1)**(s*t)}
                 for (r, s), c in a.items() for (t, u), d in b.items()))


for sign in (-1, 1):
    linear = {(1, 0): 12, (0, 1): sign*5}
    assert graded_mul(linear, linear) == {(2, 0): 144, (0, 2): 25}
    one = graded_mul({(2, 0): 1}, {(0, 0): 13, (1, 0): -12, (0, 1): -sign*5})
    two = graded_mul({(0, 0): 5, (2, 0): -5}, {(0, 0): 1, (0, 1): -sign})
    assert add(one, two) == {(0, 0): 5, (2, 0): 8, (3, 0): -12, (0, 1): -5*sign}


def scale(v, c=1, mask=0):
    return {(k, i ^ mask): Q(c)*x*radicand[i & mask]
            for (k, i), x in v.items() if c*x}


def ket(x, y, h, f, j):
    return {((x, y, h, f, j), 0): Q(1)}


def inner(u, v):
    w = {}
    for (k, i), x in u.items():
        for (l, j), y in v.items():
            if k == l:
                m = i ^ j
                w[m] = w.get(m, 0) + x*y*radicand[i & j]
    return {m: x for m, x in w.items() if x}


def extend(rule):
    def op(v):
        return add(*(scale(rule(*k), c, m) for (k, m), c in v.items()))
    return op


@extend
def B(x, y, h, f, j):
    target = ket(1-x, y, h, f, j)
    if h:
        target = add(scale(ket(x, y, h, f, j), r*(2*x-1)),
                     scale(target, Q(1, 2), 2))
    return scale(target, (-1)**f)


@extend
def C(x, y, h, f, j):
    return add(scale(ket(x, y, h, 1-f, j), r*(2*y-1)),
               scale(ket(x, 1-y, h, 1-f, j), Q(1, 2), 2))


def cubic(t):
    return 3*t-4*t**3


def g(b, t):
    return cubic(t*(1-t*t)/(2*b*(1-b*b)))


def filter_diag(pos, b):
    assert 27*(b*(1-b*b))**2 > 1 and g(b, 0) == 0 and g(b, b) == 1
    return extend(lambda *k: scale(ket(*k), g(b, b*k[pos])))


def filtered_op(P, op):
    def u(v):
        return P(op(P(v)))

    return lambda v: add(scale(u(v), 3), scale(u(u(u(v))), -4))


Pa, Pe = filter_diag(0, a), filter_diag(1, e)
D, F = filtered_op(Pa, B), filtered_op(Pe, C)
basis = [ket(*k) for k in product(range(2), repeat=5)]
for v in basis:
    assert B(B(v)) == C(C(v)) == v
    assert B(C(v)) == scale(C(B(v)), -1)
    assert B(Pe(v)) == Pe(B(v)) and C(Pa(v)) == Pa(C(v))
    assert D(F(v)) == scale(F(D(v)), -1)
    ((x, y, h, f, j), mask), = v.keys()
    assert D(v) == scale(v, x*h*(-1)**f)
    assert F(v) == scale(ket(x, y, h, 1-f, j), y)
    for sign in (1, -1):
        d2, d3 = D(D(v)), D(D(D(v)))
        lhs = add(scale(v, 5), scale(d2, 8), scale(d3, -12),
                  scale(F(v), -5*sign))
        rhs = add(scale(d2, 13), scale(d3, -12), scale(F(d2), -5*sign),
                  scale(v, 5), scale(d2, -5), scale(F(v), -5*sign),
                  scale(F(d2), 5*sign))
        assert lhs == rhs

eta = add(scale(ket(1, 0, 1, 0, 0), Q(1, 2), 1),
          scale(ket(1, 0, 0, 0, 0), Q(1, 2)),
          scale(ket(1, 0, 0, 1, 1), Q(1, 2)))
xi = add(scale(ket(0, 1, 1, 0, 0), Q(1, 8), 5),
         scale(ket(0, 1, 1, 1, 0), Q(1, 8), 5),
         scale(ket(0, 1, 1, 0, 1), Q(1, 8), 3),
         scale(ket(0, 1, 1, 1, 1), Q(-1, 8), 3))
assert inner(eta, eta) == inner(xi, xi) == {0: 1}
assert inner(eta, xi) == zero
psi = scale(add(eta, xi), Q(1, 2), 1)
assert scale(Pa(psi), 1, 1) == eta and scale(Pe(psi), 1, 1) == xi


def compression(op):
    return [[inner(v, op(w)) for w in (eta, xi)] for v in (eta, xi)]


def diag(s, t):
    return [[({0: s} if s else zero), zero], [zero, ({0: t} if t else zero)]]


assert compression(B) == diag(a, 0) and compression(C) == diag(0, e)
assert compression(D) == compression(lambda v: D(D(v))) == diag(p, 0)
assert compression(lambda v: D(D(D(v)))) == diag(p, 0)
assert compression(F) == diag(0, q)
m = Q(3, 32)
assert compression(lambda v: B(C(v))) == [[zero, {4: m}], [{4: -m}, zero]]
assert p+q*q == Q(57, 64) and p+q > 1
H = 1 + (8*p-12*p)/5
threshold = Q(49, 80)
assert H == Q(3, 5) and threshold-H == q-threshold == Q(1, 80)
if not __debug__:
    raise RuntimeError("Run without -O for exact checks.")
print("basis vectors checked:", len(basis))
print("variance sum, H on eta, J on xi:", p+q*q, H, q)
print("nonzero G entry = 3 i sqrt(13)/32; separation verified")
