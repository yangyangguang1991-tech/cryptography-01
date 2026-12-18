"""Verify the signed moment balance and matched-trace bound over exact rational tight frames."""
import argparse,json
from fractions import Fraction as F
from itertools import product
from pathlib import Path


def dot(a,b):return sum(x*y for x,y in zip(a,b))


def check_redundancy_range():
    # Independent sign-safe squaring of c+sqrt(e)<=2*sqrt(K) for all tested ranks.
    checked = 0
    for K in range(49, 181):
        for d in range(1, K + 1):
            tau = F(K, d)
            if not F(5, 4) <= tau <= 3:
                continue
            c, h = 1 + tau, tau - 1
            energy = (K - 1) * h
            left = 4*K - c*c - energy
            assert left >= 0 and left*left >= 4*c*c*energy
            assert energy <= 4*K*h*h
            checked += 1
    # At tau=3 the first test is weakest and its polynomial after shifting K=49+t
    # has positive coefficients. The second follows for all h>=1/4 by multiplication.
    def squared_gap(k):
        return (4*k-16-2*(k-1))**2 - 128*(k-1)
    coeff = (squared_gap(49), (squared_gap(50)-squared_gap(48))//2, 4)
    assert coeff == (912, 208, 4)
    assert all(squared_gap(49+t)==sum(a*t**j for j,a in enumerate(coeff)) for t in range(4))
    return dict(integer_rank_pairs=checked, endpoint_polynomial=list(coeff))


def run():
    a,b=F(3,5),F(4,5)
    cases=[[(1,0),(0,1),(a,b),(-b,a)],[(1,0),(0,1),(a,b),(-b,a),(b,a),(-a,b)],
           [(1,0,0),(0,1,0),(0,0,1),(F(1,3),F(-2,3),F(-2,3)),(F(-2,3),F(1,3),F(-2,3)),(F(-2,3),F(-2,3),F(1,3))]]
    matched=other=0
    for basis in cases:
        V=[tuple(map(F,t)) for t in basis];K=len(V);d=len(V[0]);tau=F(K,d)
        G=[[dot(v,w) for w in V] for v in V]
        assert all(sum(v[i]*v[j] for v in V)==tau*(i==j) for i in range(d) for j in range(d))
        s={x:[(-1)**(x.bit_count()-((x>>i)&1)) for i in range(K)] for x in range(1<<K)}
        vec={x:tuple(sum(t*v[j] for t,v in zip(sign,V)) for j in range(d)) for x,sign in s.items()}
        for exact in (False,True):
            if exact:
                mass={x:(K+2)**2-dot(w,w) for x,w in vec.items()}
                coeff={x:tuple(2*v for v in w) for x,w in vec.items()}
            else:
                mass={x:F(2+x%7) for x in s}
                coeff={x:tuple(mass[x]*v*F(3,4) for v in V[x%K]) for x in s}
            tot=sum(mass.values())
            alpha={x:v/tot for x,v in mass.items()};m={x:tuple(y/tot for y in v) for x,v in coeff.items()}
            assert all(dot(m[x],m[x])<=alpha[x]**2 for x in s)
            A=sum(dot(m[x],w) for x,w in vec.items())
            q={(x,i):alpha[x]+s[x][i]*dot(m[x],v) for x in s for i,v in enumerate(V)}
            delta=sum(G[i][j]*sum(s[x][i]*s[x][j]*q[x,i] for x in s)
                      for i in range(K) for j in range(K) if i!=j)
            second=sum(alpha[x]*dot(w,w) for x,w in vec.items())
            assert A*A<=second and second==K-(tau-1)*A+delta
            if exact:
                assert all(q[x,i]==q[x^(1<<i),i] for x,i in q)
                assert delta==0 and A*A+(tau-1)*A<=K
                matched+=len(q)//2
            else:other+=len(q)//2
    return dict(verified=True,matched_edges=matched,additional_edges=other,distinct_tight_frames=len(cases),redundancy_range=check_redundancy_range())
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',type=Path);a=p.parse_args()
    o=run()
    if a.write:a.write.write_text(json.dumps(o,indent=2)+'\n',encoding='utf8')
    print(json.dumps(o))
