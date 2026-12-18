"""Finite exact independent checks. Python >=3.9, standard library only."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod


def interpolation(A, d):
    xs = [A**i for i in range(4)] + [A**4 * j*j for j in range(1, d+1)]
    # Invert the power constraints by elimination, independently of the product formula.
    rows = [[F(x**h) for x in xs] + [F(h == 0)] for h in range(len(xs))]
    for i, row in enumerate(rows):
        a = row[i]
        row[:] = [v/a for v in row]
        for j, other in enumerate(rows):
            if i != j and other[i]:
                a = other[i]
                other[:] = [v-a*t for v,t in zip(other, row)]
    lam = dict(zip(xs, (row[-1] for row in rows)))
    for x in xs:
        assert lam[x] == prod(F(y, y-x) for y in xs if y != x)
    for j in range(1, d+1):
        x = A**4*j*j
        tail = prod(F(y, y-x) for y in xs[4:] if y != x)
        assert abs(tail) == F(2*factorial(d)**2, factorial(d-j)*factorial(d+j))
        assert abs(lam[x]) <= F(32, A**10*j**8)
    light = [(x, 0 if lam[x] > 0 else 2*x, abs(lam[x])/(4*x)) for x in xs]
    rem = 1 - sum(p for x,w,p in light)
    assert rem >= F(1,2)
    light += [(0, 1/(4*rem), rem)]
    moments = [sum(p*(x-w)*x**r for x,w,p in light) for r in range(d+5)]
    assert moments[:-1] == [0]*(d+4) and moments[-1] != 0
    assert sum(p*w for x,w,p in light if x > 0) < F(3,A)
    return light


def marks(r, h, b, bp, pat):
    prob = F()
    for sigma in (-1,1):
        q = F(1,2)
        for j,(arm,z) in enumerate(pat):
            q *= (1+arm*z*sigma*(bp if j<r else b))/4
        prob += q
    return prob


def cancellation(light, b):
    count = 0
    for r,h in product(range(2), range(4)):
        total = 0
        for pat in product(list(product((-1,1), repeat=2)), repeat=r+h):
            ref = marks(r,h,b,b,pat)
            total += ref
            special = marks(r,h,b,F(),pat)
            if h == 0:
                assert special == ref
            for degree in range(h,5):
                # Coefficients of u * v**degree at fixed marks.
                y = sum(p*x*x**degree for x,w,p in light)*ref
                n = sum(p*w*x**degree*(ref if x else special) for x,w,p in light)
                assert y == n
                count += 1
        assert total == 1
    return count


def two_marks():
    for b in (F(3,4),F(7,8),F(1)):
        support_fail = False
        for pattern in product(list(product((-1,1),repeat=2)), repeat=2):
            ref = marks(2,0,b,b,pattern)
            alt = marks(2,0,b,F(),pattern)
            assert ref >= (1-b*b)*alt
            support_fail |= ref == 0 < alt
        assert support_fail == (b == 1)


def majority():
    for d in range(1,25):
        for j in range(10,21):
            p = F(j,20)
            value = sum(comb(d,r)*p**r*(1-p)**(d-r)*((2*r>d)-(2*r<d))
                        for r in range(d+1))
            assert value >= 2*p-1
            assert value == 2*p-1 or (d >= 3 and 10 < j < 20)


def fejer():
    # Coefficients of shifted Chebyshev polynomials by the cosine recurrence.
    prev = [1,-2]  # T_{-1} = T_1
    now = [1]
    for j in range(22):
        assert sum(map(abs,now)) <= 7**j
        for z in (F(0), F(1,4), F(1,2), F(3,4), F(1)):
            # Independently expand Re (cos(theta)+i sin(theta))**j.
            c = 1-2*z
            expected = sum(comb(j,2*h)*c**(j-2*h)*(c*c-1)**h for h in range(j//2+1))
            assert sum(a*z**h for h,a in enumerate(now)) == expected
        nxt = [0]*(len(now)+1)
        for i,t in enumerate(now):
            nxt[i] += 2*t
            nxt[i+1] -= 4*t
        for i,t in enumerate(prev):
            nxt[i] -= t
        prev,now = now,nxt
    for r in range(8):
        for h in range(14):
            # Taylor coefficient of a Poisson falling-factorial expectation.
            coef = sum(F((-1)**(h-u),factorial(u-r)*factorial(h-u)) for u in range(r,h+1))
            assert coef == (r == h)

def table():
    # Enumerate random shifts at all breakpoints for rational cumulative masses.
    for n in [2,4,7,16]:
        for i,j in product(range(10),repeat=2):
            if i+j>9:
                continue
            p = [F(i,9), F(j,9), F(9-i-j,9)]
            rows = []
            for shift in range(9):
                counts = [0]*len(p)
                for col in range(n):
                    q = F(9*col+shift,9*n)
                    sym = next(t for t in range(len(p)) if q < sum(p[:t+1]))
                    counts[sym] += 1
                rows.append(counts)
            for t in range(3):
                assert sum(c[t] for c in rows) == len(rows)*n*p[t]
                assert max(c[t] for c in rows) <= 1+min(c[t] for c in rows)
                for row in rows:
                    smooth = F(row[t]+1,n+3)
                    assert F(max(c[t] for c in rows),n) <= (1+F(3,n))*smooth


def covariance():
    # Exact two-batch product, one draw per arm in each batch.
    for p in [(F(2,3),F(1,3),F(0)), (F(1,4),F(1,4),F(1,2))]:
        for q in [p, (F(1,3),)*3, p[::-1]]:
            mu = sum((a-b)**2 for a,b in zip(p,q))
            s1 = s2 = F()
            for i,j,l,h in product(range(3),repeat=4):
                t = (i==l)-(i==h)-(j==l)+(j==h)
                mass = p[i]*q[j]*p[l]*q[h]
                s1 += mass*t
                s2 += mass*t*t
            assert s1 == mu
            assert s2-s1*s1 <= 2*mu*max(p[i]+q[i] for i in range(3))+sum((a+b)**2 for a,b in zip(p,q))


if __name__ == '__main__':
    assert __debug__
    for A,d in product((8,13,20), (1,2,4,8,16,28)):
        light = interpolation(A,d)
    count = sum(cancellation(interpolation(8,4),b) for b in (F(3,4),F(1)))
    two_marks()
    majority()
    fejer()
    table()
    covariance()
    print('PASS 18 interpolation systems,', count, 'marked coefficients, two-hit support, majority, polynomial identities, stratified tables, covariance')
