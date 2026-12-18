"""Exact arithmetic checks for the feedback classical prover-view comparison."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb


def binomial(n, p, j):
    return comb(n, j) * p**j * (1 - p)**(n-j)


def roc(n, u, v, alpha):
    assert 0 < u < v < 1 and 0 <= alpha <= 1
    power = F(0)
    for j in range(n, -1, -1):
        null = binomial(n, u, j)
        rate = min(F(1), alpha / null)
        power += rate * binomial(n, v, j)
        alpha -= rate * null
    assert alpha == 0
    return power


def check_site(r, L):
    R = r / (1-r)
    e = 2*r-1
    norm = sum(R**(-h) for h in range(L))
    table = defaultdict(list)
    for h, sign in product(range(L), (-1, 1)):
        mass = R**(-h)/(2*norm)
        w = R**h * norm/L
        u, v = w*(1+e*sign), w*(1-e*sign)
        table[u].append((mass, w, v, sign))
    assert len(table) == L+1
    endpoint = F(0)
    for u, rows in table.items():
        if len(rows) == 1:
            mass, w, v, sign = rows[0]
            endpoint += mass*w
            continue
        assert len(rows) == 2
        assert sum(m*w*s for m,w,v,s in rows) == 0
        for tilt, answer in [(False,r),(True,1-r)]:
            law = [(m*(v if tilt else 1), s) for m,w,v,s in rows]
            assert sum(p for p,s in law if s == 1) == answer*sum(p for p,s in law)
    assert endpoint == F(1,L)


def check_roc(r, M):
    # Directly sort all binary outcomes by likelihood, including every
    # partial increment within a group with common likelihood ratio.
    u = 1-r
    for n in range(M+1):
        outcomes = []
        for row in product([0,1], repeat=n):
            a = b = F(1)
            for bit in row:
                a *= u if bit else 1-u
                b *= r if bit else 1-r
            outcomes.append((b/a, a, b))
        x = y = F(0)
        for ratio, a, b in sorted(outcomes, reverse=True):
            for frac in (F(1,3), F(1)):
                size = x + frac*a
                power = y + frac*b
                assert roc(n, u, r, size) == power
                assert power <= roc(M, u, r, size) <= (r/u)**M * size
            x += a
            y += b
        assert x == y == 1


def check_redraw():
    # Exhaust a nonuniform hidden prior and all distinct two-name tapes.
    # Compare errors for a deliberately input-dependent consistency event.
    r = F(3,4)
    R = r/(1-r)
    ratios = [R, R**2, R**3]
    worlds = list(product([0,1], repeat=len(ratios)))
    prior = {}
    v = {}
    for signs in worlds:
        prior[signs] = r**sum(signs)*(1-r)**(len(signs)-sum(signs))
        v[signs] = [u*R**(1-2*s) for s,u in zip(signs,ratios)]
    mass = actual = redraw = F(0)
    for i,j in product(range(len(ratios)), repeat=2):
        if i == j:
            continue
        def fails(s):
            return (s[i] and s[j]) or (i > j and s[i] and s[3-i-j])
        post = {s: prior[s]*v[s][i]*v[s][j] for s in worlds}
        m = sum(post.values())
        alpha = sum(post[s] for s in worlds if fails(s))/m
        beta = sum(prior[s] for s in worlds if fails(s))
        assert beta <= roc(2,1-r,r,alpha)
        mass += m
        actual += m*alpha
        redraw += m*beta
    assert redraw/mass <= roc(2,1-r,r,actual/mass)


def check_views(P, Q):
    laws = P,Q
    assert sum(P) == sum(Q) == 1
    tv = sum(abs(x-y) for x,y in zip(P,Q))/2
    local = defaultdict(F)
    ideal = defaultdict(F)
    masked = defaultdict(F)
    best = randomized = F(0)
    for x,(u,v) in enumerate(zip(P,Q)):
        if not u+v:
            continue
        guess = int(v > u)
        for source in (0,1):
            joint = laws[source][x]/2
            ideal[x,source] += joint
            best += joint*(guess == source)
            for reply in (0,1):
                prob = joint*laws[reply][x]/(u+v)
                local[x,reply] += prob
                randomized += prob*(reply == source)
            for first,second in product([0,1], repeat=2):
                masked[x,first^guess,second] += joint/4
        for bit,pad in product([0,1], repeat=2):
            assert masked[x,bit,pad] == (u+v)/8
    assert local == ideal
    assert best == (1+tv)/2
    assert randomized >= (1+tv**2)/2


def main():
    for r in (F(3,5), F(3,4), F(19,20)):
        for L in range(2,9):
            check_site(r,L)
        check_roc(r,6)
    check_redraw()
    p,r,s,c = F(11,20), F(19,20), F(1,3), F(2,3)
    assert roc(1,p,r,s) == F(19,33) < c
    assert p**2 < s and r**2 > c
    assert F(181,200)**2 > c
    distributions = [tuple(F(x,5) for x in row)
                     for row in product(range(6), repeat=3) if sum(row) == 5]
    for P,Q in product(distributions, repeat=2):
        check_views(P,Q)
    print("Exact checks passed: 21 site laws, binary experiments through 6 trials,")
    print("two-draw change of measure, error thresholds, and",
          len(distributions)**2, "ordered pairs for both view examples.")


if __name__ == "__main__":
    main()
