"""Exact checks of the marked sample experiment and the privacy frontier."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def law(n,p):
    return [comb(n,j)*p**j*(1-p)**(n-j) for j in range(n+1)]


def dot(X,Y):
    return sum(x*y for x,y in zip(X,Y))


def verify(a,e,m,j,gamma,D):
    p,q = (1+a)/2,(1+e)/2
    P,Q = law(m,p),law(m,q)
    test = [F(i>j)+gamma*(i==j) for i in range(m+1)]
    s,c = D*dot(P,test),D*dot(Q,test)
    lam = Q[j]/P[j]
    f = [min(F(1),lam*u/v) for u,v in zip(P,Q)]
    r = dot(Q,f)
    assert r<1 and D*(1-r)==c-lam*s and D*r-lam*s==D-c
    g = [r*(1-x)/(1-r) for x in f]
    assert 0<=min(g)<=max(g)<=1
    alpha,t0 = a*(1+e)/(1+a),(e-a)/(1-a*e)
    cells = [(F(1),1,alpha),(t0,1,(1-alpha)*(1+t0)/2),
             (t0,-1,(1-alpha)*(1-t0)/2)]
    assert sum(w for _,_,w in cells)==1 and alpha+(1-alpha)*t0==e
    near = [w*(1+sign*a)/(1+sign*e) for _,sign,w in cells]
    assert sum(near)==1 and near[1]==near[2] and near[0]==a
    # Direct dynamic program for each number of source reversals.
    for ell in range(m+1):
        dist = {(0,False): F(1)}
        for pos in range(m):
            new = defaultdict(F)
            for (i,bad),v in dist.items():
                for t,sign,w in cells:
                    b = -sign if pos<ell else sign
                    new[i+(b==1),bad or (t==1 and b==-1)] += v*w
            dist = new
        actual = [sum(v*(1 if bad else rule[i]) for (i,bad),v in dist.items())
                  for rule in [g,f]]
        conditional = sum(u*v*g[i+h] for i,u in enumerate(law(ell,(1-t0)/2))
                          for h,v in enumerate(law(m-ell,q)))
        rho = (1-alpha)**ell
        assert actual[0]==1-rho+rho*conditional
        if ell==0:
            assert actual==[r,r]
        else:
            assert min(actual)>r
    degree = max(h for h in range(m+1)
                 if sum((-1)**(h-i)*comb(h,i)*test[i] for i in range(h+1)))
    assert degree==m-(gamma==F(m-j,m))
    if degree<m:
        for u in [p,q,F(2,7),F(3,11)]:
            assert dot(law(m,u),test)==sum(law(m-1,u)[j:])
    print("m =",m,"j =",j,"split =",gamma,"D =",D,"s =",s,"c =",c,
          "r =",r,"alpha =",alpha,"eta =",D-c,"degree =",degree)
    return s,c,r,alpha


def shifted_priors():
    pi = {F(1,4):F(1,3),F(3,5):F(2,3)}
    cells = list(product(pi,[-1,1]))
    factors = [1+b*t for t,b in cells]
    n = 3
    heights = list(product(range(n),repeat=len(factors)))
    scale = [prod(g**j for g,j in zip(factors,h)) for h in heights]
    Z = sum(1/w for w in scale)
    EW = len(heights)/Z
    rho = F(3,5)
    checks = 0
    for visible in (-1,1):
        grouped = defaultdict(lambda: defaultdict(F))
        seen = {}
        for h,v in zip(heights,scale):
            w = v/(rho*EW)
            for t,b in cells:
                u = list(h)
                u[cells.index((t,visible*b))]+=1
                key = tuple(u)
                raw = w*(1+visible*b*t)
                assert raw==seen.setdefault(key,raw)
                grouped[key][t,b] += rho/(v*Z)*pi[t]/2*w
        assert sum(sum(row.values()) for row in grouped.values())==1
        for u,row in grouped.items():
            if not all(1<=x<n for x in u):
                continue
            for oracle in (-1,1):
                total = sum(row.values())
                for t,b in cells:
                    mass = row[t,oracle*b]*(1+b*t)/total
                    assert mass==pi[t]*(1+b*t)/2
                    checks += 1
    print("Interior posterior checks:",checks)


def offset_example():
    m,j,p,q = 8,1,F(1,2),F(3,4)
    P,Q = law(m,p),law(m,q)
    f = [min(F(1),Q[j]*x/(P[j]*y)) for x,y in zip(P,Q)]
    r = dot(Q,f)
    tau = [F(i==j+1,4) for i in range(m+1)]
    for scores in [f, [r*(1-z)/(1-r) for z in f]]:
        table = [v+x for v,x in zip(scores,tau)]
        assert max(table)<=1 and min(table)>=0
        assert all(0<table[i]<1 for i in range(j+1,m+1))
        for ell in range(1,m+1):
            tmp = sum(u*v*table[i+h] for i,u in enumerate(law(ell,1-q))
                      for h,v in enumerate(law(m-ell,q)))
            assert tmp>r+dot(Q,tau)
    print("Zero-threshold offset passed, r =",r)


def main():
    offset_example()
    a,e = F(1,2),F(9,10)
    p,q = (1+a)/2,(1+e)/2
    P,Q = law(8,p),law(8,q)
    s,c = F(1,3),F(2,3)
    lam = Q[6]/P[6]
    D = (c-lam*s)/(sum(Q[7:])-lam*sum(P[7:]))
    gamma = (s/D-sum(P[7:]))/P[6]
    assert 0<gamma<1 and c<D<1
    assert verify(a,e,8,6,gamma,D)[:2]==(s,c)
    assert (q/p)**2<c/s<(q/p)**3 and c<q**3
    assert F(2666723,10**8)<D-c<F(2666724,10**8)
    s,c,r,alpha = verify(F(1,10),F(1,2),2,0,F(1,2),F(4,5))
    assert (s,c,r,alpha)==(F(719,1000),F(31,40),F(25,81),F(3,22))
    verify(a,e,8,6,F(1,4),F(3,4))
    shifted_priors()
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
