"""sharpness. Exact rational checks with directed square-root bounds."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

UNIT = 10**40


def root(x):
    x = F(x)
    n,den = isqrt(x.numerator),isqrt(x.denominator)
    if n*n == x.numerator and den*den == x.denominator:
        return F(n,den), F(n,den)
    k = isqrt(x.numerator*UNIT**2//x.denominator)
    lo, hi = F(k, UNIT), F(k+1, UNIT)
    assert lo*lo <= x < hi*hi
    return lo, (lo if lo*lo == x else hi)


def add(z, w):
    return z[0]+w[0], z[1]+w[1]


def mul(z, w):
    x,y = z
    a,b = w
    return x*a-y*b, x*b+y*a


def conj(z):
    return z[0], -z[1]


def scale(s,z):
    return s*z[0], s*z[1]


def sq(z):
    return z[0]**2+z[1]**2


def source(mu,c,j):
    d,R = F(1,j**3), c/j**2
    p,q = (1-mu-2*d+R)/2, (1-mu-R)/2
    law = [(p,[(1,1),(-1,-1)]), (q,[(1,-1),(-1,1)]),
           (mu/2,[(1,1),(-1,1)]), (mu/2,[(1,-1),(-1,-1)]),
           (d/2,[(1,1)]), (d/2,[(-1,-1)])]
    assert sum(m for m,C in law) == 1 and min(m for m,C in law)>0
    for fn,r in [(lambda a,b:a,0), (lambda a,b:b,0), (lambda a,b:a*b,R)]:
        assert sum(m*sum(fn(a,b) for a,b in C)/len(C) for m,C in law) == r
    assert sum(m*abs(sum(a for a,b in C))/len(C) for m,C in law) == d
    return law,R


def check(u,v,law,R):
    w = mul(u,v)
    x,y = add(w,(1,0)),add(u,v)
    means = [x, add(w,(-1,0)), add(w,u), add(w,scale(-1,u)),
             add(x,y), add(x,scale(-1,y))]
    low = high = F(0)
    num = (0,0)
    for expected,(mass,cells) in zip(means,law):
        mean = (0,0)
        for a,b in cells:
            U,V = add(u,(a,0)),add(v,(b,0))
            mean = add(mean,mul(U,V))
            num = add(num,scale(mass/len(cells),mul(conj(U),V)))
        assert mean == scale(len(cells),expected)
        lo,hi = root(sq(expected))
        low += mass*lo
        high += mass*hi
    assert num == add(mul(conj(u),v),(R,0))
    assert sq(num)-sq(add(w,(R,0))) == 4*R*u[1]*v[1]
    # K geometric bound after isolating a radical and squaring.
    cross = mul(y,conj(x))[1]
    assert cross == (1-sq(v))*u[1]+(1-sq(u))*v[1]
    if sq(x):
        rhs = sq(x)-sq(y)+2*cross**2/sq(x)
        assert rhs<=0 or rhs**2 <= sq(add(x,y))*sq(add(x,scale(-1,y)))
    assert high-low <= F(1,UNIT)
    return low,high,sq(num)


def exact_probes():
    # Parameterize the exact minimizer so all radicals on the matching
    # imaginary ray are rational. Also probe its three local coordinates.
    count = 0
    for j in (12, 50, 200, 1000):
        s = F(1,j)
        d = 8*s**3/((1+s*s)*(1-3*s*s))
        R = s*s*(3-s*s)/(1-3*s*s)
        alpha = 2*s/(1-s*s)
        mu = 1-R
        assert R == s*s + d*(1+s*s)**2/(4*s)
        assert R > d and mu > 0
        law = [(R-d,[(1,1),(-1,-1)]),
               (mu/2,[(1,1),(-1,1)]), (mu/2,[(1,-1),(-1,-1)]),
               (d/2,[(1,1)]), (d/2,[(-1,-1)])]
        assert sum(m for m,C in law) == 1
        # Insert the omitted label at zero weight for the six-slice checker.
        law.insert(1,(F(0),[(1,-1),(-1,1)]))
        for du,dv,dr in product((-s,F(0),s), repeat=3):
            def angled(a):
                return 2*a/(1+a**2), (1-a**2)/(1+a**2)
            u = scale(alpha*(1+dr),angled(du))
            v = scale(1/alpha,angled(dv))
            lo,hi,num2 = check(u,v,law,R)
            if du==dv==dr==0:
                assert lo == hi == 1+R
                assert lo**2 == num2
            else:
                assert lo**2 > num2
            count += 1
    return count


def main():
    law,R = source(F(27,64),F(1,2),100)
    grid = list(map(F,[-10,-1,0,1,3,100]))+[F(1,10)]
    count = 0
    for a,b,f,g in product(grid, repeat=4):
        low,high,num2 = check((a,b),(f,g),law,R)
        assert low**2 >= num2 or b*g <= 0  # otherwise use the sign identity
        count += 1
    # Test imaginary scores at the minimizer, on both sides of
    # the asymptotic threshold c = 3 mu^(1/3) / 4.
    for alpha in [F(1,2), F(3,4), F(99,100)]:
        for offset in [F(-1,100),F(1,100)]:
            c = 3*alpha/4+offset
            for j in [100,1000,10000]:
                law,R = source(alpha**3,c,j)
                b = alpha*j
                lo,hi,num2 = check((0,1/b),(0,b),law,R)
                assert num2 == (1+R)**2
                assert -2*offset-F(5,j**2) <= (lo-1-R)*j**2
                assert (hi-1-R)*j**2 <= -2*offset+F(5,j**2)
                assert lo>1+R if offset<0 else hi<1+R
    print("PASS:",count,"complex pairs, 18 extremal probes,",exact_probes(),"five-label probes.")


if __name__ == "__main__":
    main()
