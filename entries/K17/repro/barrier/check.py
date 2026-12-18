"""Direct rational tests of barrier. No third-party libraries or numerical tolerances."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import ceil, prod


def recurrence(rho, c, us, vs):
    m = ceil(8/rho**2)
    N = ceil(4*(1+c)*2**m/rho**2)

    @lru_cache(None)
    def value(t):
        # Unreduced numerator and denominator for the polynomial in the text.
        a, b = t.as_integer_ratio()
        den = (2**m*b**m)**N
        return (((2**m-1)*b**m+(a+b)**m)**N - den, den)

    for u, v in product(us, vs):
        U, Du = value(u)
        V, Dv = value(v)
        Y, Dy = value(u + rho**2/v)
        # V/Dv * (Y/Dy - U/Du) >= c * (U/Du)^2.
        lhs = c.denominator * V * (Y*Du - U*Dy) * Du
        rhs = c.numerator * U**2 * Dy * Dv
        assert lhs >= rhs, (rho, c, u, v)
    print(f"rho={rho}, c={c}, m={m}, N={N}, degree={m*N}: "
          f"{len(us)*len(vs)} direct comparisons")


def realisation():
    n, x = 3, 2
    q = F(x-1, 2*(x+1))
    words = list(product(range(4), repeat=n))
    chi = (1, -1, 0, 0)
    a = (1, 2, 3)
    scale = 2*sum(a)
    num = {z: scale//2+sum(a[d-1]*prod(chi[j] for j in z[:d])
                           for d in range(1, n+1)) for z in words}
    assert min(num.values()) >= 0 and max(num.values()) <= scale

    # Four conditional measures and the contrast, all scaled by four.
    marginals = ((2,2,0,0), (0,0,2,2), (1,1,2,0), (1,1,0,2))
    ell = (2,-2,0,0)
    wanted = [q**d * F(w, scale)**2 for d, w in enumerate(a, 1)]
    checks = 0
    for rec in product(marginals, repeat=n):
        coefficients = [F(0) for _ in range(n)]
        for mask in range(1, 1 << n):
            weights = [ell if mask & (1 << j) else rec[j] for j in range(n)]
            total = sum(num[z]*prod(weights[j][z[j]] for j in range(n)) for z in words)
            value = F(total, scale*4**n)
            d = mask.bit_count()
            expected = F(a[d-1], scale) if mask == (1 << d)-1 else F(0)
            assert value == expected, (rec, mask)
            coefficients[d-1] += q**d * value**2
            checks += 1
        assert coefficients == wanted
    print(f"{checks} nonempty contrasts and {len(marginals)**n} coefficient lists")

    # Enumerate joint word pairs independently of the moment argument.
    table = ((1,1,x,x), (1,1,x,x), (x,x,2,0), (x,x,0,2))
    bits = [[0,0], [0,0]]
    for z, w in product(words, repeat=2):
        mass = prod(table[i][j] for i, j in zip(z, w))
        for i, j in product((0,1), repeat=2):
            ra = num[z] if i else scale-num[z]
            rb = num[w] if j else scale-num[w]
            bits[i][j] += mass*ra*rb
    assert all(4*h == (8*(1+x))**n * scale**2 for row in bits for h in row)
    print(f"{len(words)**2} joint word pairs, all four bit masses equal 1/4")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run Python without -O to enable checks.")
    recurrence(F(1), F(1),
               [F(0), F(1,16), F(1,3), F(3,4), F(1)],
               [F(1,128), F(1,3), F(7,8), F(1), F(3,2), F(2), F(17,8), F(4), F(128)])
    recurrence(F(9,10), F(1,3),
               [F(1,2), F(1)], [F(1,4), F(1), F(2), F(5)])
    realisation()
    print("All exact checks passed.")
