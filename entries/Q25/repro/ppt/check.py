"""Exact ppt Bell, partial-transpose and two-copy checks. No dependencies."""
from fractions import Fraction as F
from itertools import product


def bell(s, t, i, j, k, l):
    # Twice the matrix entry of the Bell projection with signs s,t.
    return t**(i+k) if (-1)**(i+j) == s == (-1)**(k+l) else 0


for s, t in product((1, -1), repeat=2):
    for i, j, k, l in product(range(2), repeat=4):
        assert bell(s, t, k, j, i, l) + bell(-s, -t, i, j, k, l) == (
            (i, j) == (k, l))


def E(i, j, k, l):
    # 21 times the original, untransposed effect.
    return 3*(i == j == k == l) + 2*(i == k and j == l) - 2*(i == l and j == k)


def G(i, j, k, l):
    return E(k, j, i, l)


def vec(r, s):
    # 2 u_r tensor v_s, in helper order A_1 A_2 B_1 B_2.
    return [(0, r, 0, s, 1), (0, r, s, 0, -1),
            (r, 0, 0, s, 1), (r, 0, s, 0, -1)]


def pair(op, x, y):
    return sum(a*b*op(i, k, m, o)*op(j, l, n, p)
               for i, j, k, l, a in x for m, n, o, p, b in y)


u, v, x, y = vec(1, 1), vec(2, 2), vec(1, 2), vec(2, 1)
assert [pair(G, w, w) for w in (u, v, x, y)] == [18, 18, 20, 20]
assert pair(G, u, v) == pair(G, v, u) == -20
witness = F(pair(G, u+v, u+v), 8*21**2)
assert witness == F(-1, 882)

# Original inputs projected directly onto the two effects and the Bell target.
b = F(sum(pair(E, w, w) for w in (u, v, x, y)), 16*21**2)
z = y + [(i, j, k, l, -a) for i, j, k, l, a in x]
h = F(pair(E, z, z), 32*21**2)
assert b == F(19, 1764) and h == F(10, 1764)
assert h-b/2 == -witness/4 and h/b == F(10, 19)
if not __debug__:
    raise RuntimeError("Run without -O for exact checks.")
print("Bell PT passed. Witness, event, joint hit, conditional:", witness, b, h, h/b)
