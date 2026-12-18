"""Integer and rational checks of interactive identities. Run python -B check.py."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def H(t, p, r):
    return ((1-p)*((1-p)/p)**t-(1-r)*((1-r)/r)**t)/(r-p)


def check_cones():
    # Extreme rays of nonnegative evaluations of degree-v polynomials
    # have v distinct zeros. Test all candidate zero sets directly.
    params = [(Q(i, 12), Q(j, 12)) for i in range(6, 11) for j in range(i+1, 12)]
    params += [(Q(3, 4), Q(99, 100)), (Q(5, 8), Q(7, 8))]
    rays = checks = 0
    for n in range(1, 10):
        for v in range(n):
            allowed = [(p, r) for p, r in params if H(v-v%2, p, r) >= 1]
            assert allowed
            values = [[H(t, p, r)-(-1)**t for t in range(n+2)]
                      for p, r in allowed]
            for zeros in combinations(range(n+1), v):
                b = [prod(i-z for z in zeros) for i in range(n+1)]
                if min(b) < 0 < max(b):
                    continue
                if min(b) < 0:
                    b = [-x for x in b]
                rays += 1
                original = [comb(n, i)*b[i] for i in range(n+1)]
                recovered = [0]*(n+1)
                for j in range(n-v):
                    win = [comb(v+1, i)*b[j+i] for i in range(v+2)]
                    assert sum((-1)**i*x for i, x in enumerate(win)) == 0
                    for i, x in enumerate(win):
                        recovered[i+j] += comb(n-v-1, j)*x
                assert original == recovered
                for row in values:
                    for l in range(1, n+2):
                        assert sum(original[i]*row[l-i] for i in range(l)) >= 0
                        checks += 1
    assert H(2, Q(3, 4), Q(99, 100)) < 1
    return rays, checks


def check_tree():
    cases = 0
    for m in range(2, 101):
        for J in range(2, m+1):
            for g in range(1, (J+1)//2+1 if m == J else 2):
                D = max(0, (J+g-1)//g-2)
                h = D*g
                assert h < J
                if D:
                    assert m-(D-1)*g > 2*g
                if m == J:
                    assert 1 <= m-h <= 2*g
                if g == 1:
                    assert h == J-2
                if g == 2:
                    assert D == max(0, (J+1)//2-2)
                cases += 1
    return cases


def check_moments():
    # Unnormalized matrix (k-1)D from all pair terms. Compute powers
    # directly on the sign cube, with no eigenvalue formulas in the loop.
    count = 0
    for k in range(2, 8):
        for P in (1, 2, 3, 4):
            total = [[0]*k for _ in range(k)]
            for x in product((-1, 1), repeat=k):
                D = [[0]*k for _ in range(k)]
                for i, j in combinations(range(k), 2):
                    D[i][j] = D[j][i] = x[i]*x[j]
                W = D
                for _ in range(2*P-1):
                    W = [[sum(row[l]*D[l][j] for l in range(k))
                          for j in range(k)] for row in W]
                for i, j in product(range(k), repeat=2):
                    total[i][j] += W[i][j]
            for i, j in product(range(k), repeat=2):
                rhs = (i == j)*((k-1)**(2*P)+k-1)*2**k
                assert k*total[i][j] == rhs
            count += 1
    return count


if __name__ == "__main__":
    print("cone rays and left inequalities", check_cones())
    print("depth parameter checks", check_tree())
    print("pair moment identities", check_moments())

def verify_transport():
    num=0
    for m in range(2,13):
        for J in range(2,m+1):
            d=J-1
            L=m-d
            for points in combinations(range(m+1),L+1):
                if any((x-y)%2==0 for x,y in zip(points,points[1:])):continue
                coeff=[Q(1,prod(abs(x-y) for y in points if x!=y)) for x in points]
                for z in range(L):
                    assert sum((-1)**x*v*x**z for x,v in zip(points,coeff))==0
                assert points[-1]-points[0]<=L+2*((J+1)//2)-1
                num+=1
    p,r=Q(3,5),Q(9,10)
    s,c=Q(9,125),Q(1,2)
    for (a,b),rat in zip([(1,1),(1,3),(3,1)],[Q(81,16),Q(33,8),Q(1017,152)]):
        def poly(x):return sum(v*x**i*(1-x)**(6-i) for i,v in zip((6-a-b,6-b,6),(b,a+b,a)))
        assert poly(r)/poly(p)==rat<c/s
    def F(x):return ((1-x)**6+6*x**5*(1-x)+5*x**6)/6
    assert F(p)==Q(53,750)<=s and F(r)==Q(6023,12000)>=c
    assert Q(25,27)*p**5==s and Q(25,27)*r**5>c
    print('Transport columns',num, 'strict case verified')
if __name__=='__main__':verify_transport()
