"""Check explicit cube edge duals by exact ball/box moments and vertex inequalities."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import json

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def rank(rows):
    rows = [list(row) for row in rows]
    pivots = 0
    for j in range(len(rows[0])):
        k = next((i for i in range(pivots,len(rows)) if rows[i][j]), None)
        if k is None:
            continue
        rows[pivots],rows[k] = rows[k],rows[pivots]
        p = rows[pivots]
        for i in range(pivots+1,len(rows)):
            if rows[i][j]:
                scale = rows[i][j]/p[j]
                rows[i] = [v-scale*w for v,w in zip(rows[i],p)]
        pivots += 1
    return pivots

def weights_by_sign(vectors, model):
    d = rank(vectors)
    @lru_cache(None)
    def moment(ids):
        if not ids: return F(1)
        if len(ids)%2: return F(0)
        if model == 'ball':
            return sum(dot(vectors[ids[0]],vectors[i])*moment(tuple(j for j in ids[1:] if j!=i))
                       for i in ids[1:])/(d+len(ids))
        powers=[0]*len(vectors[0]); coef=F(1)
        for i in ids:
            j=next(k for k,a in enumerate(vectors[i]) if a)
            assert abs(vectors[i][j])==1
            powers[j]+=1;coef*=vectors[i][j]
        for k in powers:
            if k%2:return F(0)
            coef/=k+1
        return coef
    n=len(vectors)
    # Walsh transform of the unsigned moment table evaluates the integral at all signs.
    Z=[moment(tuple(i for i in range(n) if mask>>i&1)) for mask in range(1<<n)]
    for i in range(n):
        for mask in range(1<<n):
            if not mask>>i&1:
                k=mask^(1<<i); Z[mask],Z[k]=Z[mask]+Z[k],Z[mask]-Z[k]
    assert min(Z)>0
    return Z

def check(vectors, weights, model):
    vectors=[tuple(map(F,a)) for a in vectors]
    assert all(dot(v,v)==1 for v in vectors)
    weights=list(map(F,weights));weights=[x/sum(weights) for x in weights]+[F(0)]
    n=len(vectors);ambient=len(vectors[0])
    groups=[]
    for m in range(1,n+1):
        dw=weights[m-1]-weights[m]
        assert dw>=0
        if dw:
            groups.append((m,dw,rank(vectors[:m]),weights_by_sign(vectors[:m],model)))
    bound=(1+sum(dw*d for m,dw,d,Z in groups))/2
    # Track p_i*A at each edge. Its 2-by-2 positivity includes the weighted mixture.
    cert={}; vertices=0
    for x in range(1<<n):
        signs=[(x.bit_count()-((x>>i)&1))%2 for i in range(n)]
        mask=sum(v<<j for j,v in enumerate(signs))
        h=F(0); vec=[F(0)]*ambient
        for i in range(n):
            coeff=F(0)
            for m,dw,d,Z in groups:
                if i>=m:continue
                trunc=(1<<m)-1; u=mask&trunc; v=u^(trunc^(1<<i))
                coeff+=dw*Z[v]/Z[u]
            cert[x,i]=coeff
            a=(weights[i]+coeff)/4
            h+=a
            for j in range(ambient):
                vec[j]+=a*(-1)**signs[i]*vectors[i][j]
        c=bound-h
        if model=='ball':
            assert c>=0 and c*c>=dot(vec,vec)
        else:
            for corner in product((-1,1),repeat=ambient):
                assert c>=dot(vec,corner)
        vertices+=1
    for (x,i),a in cert.items():
        assert a>=0 and a*cert[x^(1<<i),i]>=weights[i]**2
    return dict(labels=n,span=rank(vectors),model=model,
                threshold=str(bound),vertices=vertices,undirected_edges=n*vertices//2)

def run():
    a=F(3,5); b=F(4,5)
    cases=[
        ('box',[(1,),(-1,),(1,),(1,),(-1,),(1,),(1,)]),
        ('box',[(1,0),(0,1),(-1,0),(0,-1),(0,1),(1,0)]),
        ('ball',[(1,0),(a,b),(-b,a),(b,a),(0,1),(-a,b),(a,-b)]),
        ('ball',[(1,0,0),(a,b,0),(b,-a,0),(0,a,b),(0,0,1),(F(2,3),F(2,3),F(1,3)),(-a,0,b),(0,1,0)]),
        ('ball',[(1,0,0,0),(0,1,0,0),(a,0,b,0),(0,0,0,1),(0,a,0,b),
                 (F(1,2),)*4,(a,0,0,-b),(0,0,b,a),(0,1,0,0)])
    ]
    results=[]
    for model,V in cases:
        for weights in ([1]*len(V),list(reversed(range(1,len(V)+1))),[3]*(len(V)//2)+[1]*(len(V)-len(V)//2)):
            results.append(check(V,weights,model))
    return dict(verified=True,arithmetic='exact rational',menus=results,
                checked_vertices=sum(r['vertices'] for r in results),
                checked_edges=sum(r['undirected_edges'] for r in results))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',type=Path);a=p.parse_args()
    res=run()
    if a.write:a.write.write_text(json.dumps(res,indent=2)+'\n',encoding='utf8')
    print(json.dumps({k:v for k,v in res.items() if k!='menus'}))
