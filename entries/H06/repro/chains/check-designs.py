"""Compare optimal secret-chain and response-chain games on four finite incidence systems."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb

def check(m, family, weights, q, horizon):
    top=(1<<m)-1
    sizes=sorted({s.bit_count() for s in family})
    def children(R):
        lower=[s for s in family if s!=R and s&R==s]
        return [s for s in lower if not any(t!=s and s&t==s for t in lower)]
    @cache
    def landing(R,i):
        if not R&1<<i:return {R:F(1)}
        moves=children(R)
        if not moves:return {0:F(1)}
        w=weights(R,moves)
        assert sum(w)==1 and all(x>=0 for x in w)
        for j in range(m):
            if R&1<<j:
                assert sum(x for x,s in zip(w,moves) if s&1<<j)==F(moves[0].bit_count(),R.bit_count())
        result={}
        for s,x in zip(moves,w):
            for u,y in landing(s,i).items():result[u]=result.get(u,0)+x*y
        return result
    @cache
    def chains(R):
        cs=children(R)
        if not cs:return [(R,)]
        return [(R,)+suffix for s in cs for suffix in chains(s)]
    @cache
    def value(R,t,upper):
        if not R or not t:return F(bool(R))
        if upper:
            results=[]
            for chain in chains(R):
                win=F(0)
                for i in range(m):
                    if not R&1<<i:continue
                    s=next((s for s in chain if not s&1<<i),0)
                    win+=value(s,t-1,upper)/R.bit_count()
                results.append(win)
            z=max(results)
        else:
            z=min(sum(x*value(s,t-1,upper) for s,x in landing(R,i).items()) for i in range(m) if R&1<<i)
        return q*value(R,t-1,upper)+(1-q)*z
    u={r:F(1) for r in sizes}
    for t in range(horizon+1):
        assert all(value(s,t,True)==value(s,t,False)==u[s.bit_count()] for s in family)
        u={r:q*u[r]+(1-q)*sum(F(y-x,r)*u[x] for x,y in zip(sizes,sizes[1:]) if y<=r) for r in sizes}
    return str(value(top,horizon,True))

def run():
    uniform=lambda R,moves:[F(1,len(moves))]*len(moves)
    def bits(indices):return sum(1<<i for i in indices)
    cases={}
    fano=set([127]+[1<<i for i in range(7)])
    for a,b in combinations(range(1,8),2):fano.add(bits([a-1,b-1,(a^b)-1]))
    cases['fano']=check(7,fano,uniform,F(1,2),4)
    affine=set([511]+[1<<i for i in range(9)])
    for b in range(3):
        affine.add(bits(3*x+b for x in range(3)))
        for a in range(3):affine.add(bits(3*((a*x+b)%3)+x for x in range(3)))
    cases['affine_plane_order_3']=check(9,affine,uniform,F(2,3),4)
    path={1,2,4,8,3,6,12,15}
    def ends(R,moves):
        if R==15:return [F(int(s!=6),2) for s in moves]
        return uniform(R,moves)
    cases['nontransitive_path']=check(4,path,ends,F(3,5),5)
    full={s for s in range(1,16) if s.bit_count() in (1,2,4)}
    cases['all_1_2_4_sets']=check(4,full,uniform,F(3,5),5)
    assert cases['nontransitive_path']==cases['all_1_2_4_sets']
    return cases
