"""Independent exact tests of the two-sided Latin formula and public quotient simulation."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
import json
import random
from entropy_tools import cmi, combine, entropy, logform

ROOT = Path(__file__).resolve().parent
RNG = random.Random(689103)
SIDES = ('L', 'H')

def atoms(table, x):
    n = len(table)
    den = 2*n*n*(1+x)
    for i,j in product(range(n), repeat=2):
        yield ('L',i),('L',j),('shared',table[i][j]),F(1,den)
        if x:
            yield ('L',i),('H',j),('LH',i,j),x/den
            yield ('H',j),('L',i),('HL',i,j),x/den
    for i in range(n):
        yield ('H',i),('H',i),('shared',i),F(n,den)

def image(coord, maps):
    flag,i = coord
    return flag,maps[SIDES.index(flag)][i]

def flag_term(x):
    return combine((1,logform(2)),(-1,entropy([1,x]))) if x<1 else {}

def mixture_test(table, maps, x, channel):
    n = len(table)
    gamma = min(F(1),1/x) if x else F(1)
    raw = Counter()
    for a,b,z,mass in atoms(table,x):
        u,v = image(a,maps[:2]),image(b,maps[2:])
        h = z[-1]
        for alpha,prob in enumerate(channel[h]):
            pooled = prob if z[0]=='shared' else gamma*prob
            if pooled: raw[u,v,('pool',alpha)] += mass*pooled
        if z[0]!='shared' and gamma<1: raw[u,v,z] += mass*(1-gamma)
    actual = cmi(raw,(0,),(1,),(2,))
    target = flag_term(x)
    for alpha in range(len(channel[0])):
        light,heavy = Counter(),Counter()
        weight = sum(row[alpha] for row in channel)/n
        if not weight: continue
        for i,j in product(range(n), repeat=2):
            light[maps[0][i],maps[2][j]] += channel[table[i][j]][alpha]
        for h in range(n):
            heavy[maps[1][h],maps[3][h]] += channel[h][alpha]
        target = combine((1,target),(weight/(2*(1+x)),cmi(light,(0,),(1,))),
                         (weight/(2*(1+x)),cmi(heavy,(0,),(1,))))
    assert sum(raw.values())==1 and actual==target
    return actual

def normal_subgroups(g):
    n=len(g)
    closed=[]
    for bits in range(1,1<<n,2):
        sub=frozenset(i for i in range(n) if bits>>i&1)
        if all(g[i][j] in sub for i,j in product(sub,repeat=2)) and all(
                {g[k][h] for h in sub}=={g[h][k] for h in sub} for k in range(n)):
            closed.append(sub)
    return closed

def quotients(g, subs, x):
    n=len(g)
    A,B,C,D=subs
    def join(a,b): return frozenset(g[i][j] for i,j in product(a,b))
    def cosets(a): return [min(g[i][j] for j in a) for i in range(n)]
    R,P=join(A,B),join(C,D)
    N=join(R,P)
    a,b,c,d,p,k=map(cosets,(A,B,C,D,P,N))
    maps=[a,c,b,d]
    base=sorted(set(k))
    ranks={v:i for i,v in enumerate(base)}
    qtable=[[ranks[k[g[i][j]]] for j in base] for i in base]
    kernel=sorted({p[i] for i in N})
    channel=[[F(p[h]==v) for v in sorted(set(p))] for h in range(n)]
    value=mixture_test(g,maps,x,channel)
    assert value==combine((1,flag_term(x)),(1/(2*(1+x)),logform(len(base))))
    original, projected, refined=Counter(),Counter(),Counter()
    for u,v,z,mass in atoms(g,x):
        o1,o2=image(u,maps[:2]),image(v,maps[2:])
        w=(z[0],p[z[1]]) if z[0]=='shared' else (
            z[0],(a if z[0]=='LH' else b)[z[1]],p[z[2]])
        original[o1,o2,w]+=mass
        zq=(z[0],ranks[k[z[1]]]) if z[0]=='shared' else (
            z[0],ranks[k[z[1]]],ranks[k[z[2]]])
        uq=(u[0],ranks[k[u[1]]]);vq=(v[0],ranks[k[v[1]]])
        projected[uq,vq,zq]+=mass
        refined[uq,vq,zq,z]+=mass
    quotient_law=Counter()
    sim=Counter()
    for u,v,z,mass in atoms(qtable,x):
        quotient_law[u,v,z]+=mass
        for pub in kernel:
            def heavylift(q): return p[g[base[q]][pub]]
            def options(coord, visible):
                kind,idx=coord
                return [(kind,t) for t in sorted(set(visible)) if
                        (k[t]==base[idx] if kind=='L' else p[t]==heavylift(idx))]
            left=options(u,a if u[0]=='L' else c)
            right=options(v,b if v[0]=='L' else d)
            for i,j in product(left,right):
                w=(z[0],heavylift(z[1])) if z[0]=='shared' else (
                    z[0],(i if z[0]=='LH' else j)[1],heavylift(z[2]))
                heavy=w[-1]; dest=k[heavy]
                assert [h for h in kernel if p[g[dest][h]]==heavy]==[pub]
                recovered=(w[0],ranks[dest]) if z[0]=='shared' else (
                    w[0],ranks[k[w[1]]],ranks[dest])
                assert recovered==z
                sim[i,j,w]+=mass/(len(kernel)*len(left)*len(right))
    assert projected==quotient_law and original==sim
    assert not cmi(refined,(0,1),(3,),(2,))
    return len(base)

def group_tables():
    cyclic=lambda n:[[ (i+j)%n for j in range(n)] for i in range(n)]
    xor=lambda n:[[i^j for j in range(n)] for i in range(n)]
    sym=list(permutations(range(3)))
    s3=[[sym.index(tuple(i[j[t]] for t in range(3))) for j in sym] for i in sym]
    # Represent a reflection/rotation as (exponent mod 4, reflection bit).
    d4=[[( (i%4+(-1 if i//4 else 1)*(j%4))%4)+4*((i//4)^(j//4)) for j in range(8)] for i in range(8)]
    return [('trivial',cyclic(1)),('C2',cyclic(2)),('C3',cyclic(3)),('C4',cyclic(4)),
            ('V4',xor(4)),('S3',s3),('D4',d4),('F2^3',xor(8))]

def main():
    counts={}; quot=Counter(); ensembles=0
    for label,g in group_tables():
        n=len(g)
        subs=normal_subgroups(g)
        configs=list(product(subs,repeat=4))
        if n>=6:
            configs=RNG.sample(configs,min(len(configs),82))+[(s,s,s,s) for s in subs]
        counts[label]=0
        for j,cfg in enumerate(configs):
            x=(F(0),F(2,3),F(1),F(3,2))[j%4]
            size=quotients(g,cfg,x)
            counts[label]+=1;quot[size]+=1
        for j in range(12):
            nout=1+j%4
            channel=[]
            for h in range(n):
                row=[RNG.randrange(4) for _ in range(nout)]
                if not sum(row):row[h%nout]=1
                channel.append([F(w,sum(row)) for w in row])
            maps=[[RNG.randrange(1+h%n) for _ in range(n)] for h in range(1,5)]
            # Independent permutations of rows, columns and symbols also exercise Latin squares
            # whose displayed multiplication is not a group law.
            perms=[RNG.sample(range(n),n) for _ in range(3)]
            table=[[perms[2][g[i][j]] for j in perms[1]] for i in perms[0]]
            mixture_test(table,maps,(F(0),F(2,3),F(1),F(7,4))[j%4],channel)
            ensembles+=1
    result=dict(exact=True,group_configurations=counts,by_quotient_order=dict(quot),
                total_group_simulations=sum(counts.values()),arbitrary_partition_ensembles=ensembles,
                checks=['raw versus public simulation atomwise','raw Eve independent of projected observations given quotient Eve',
                        'reconstruct public coins and quotient Eve','exact rational prime-log entropy of optimal garbling'])
    (ROOT/'group-checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)
if __name__=='__main__':main()
