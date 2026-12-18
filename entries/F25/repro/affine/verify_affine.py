"""Independent finite-field checks. No packages or network required."""
from itertools import product,combinations
from random import Random
from collections import Counter
def field(a,modulus):
    q=1<<a
    def scalar(x,y):
        z=0
        while y:
            if y&1:z^=x
            x<<=1
            if x>=q:x^=modulus
            y>>=1
        return z
    M=[bytes(scalar(x,y) for y in range(q)) for x in range(q)]
    I=[0]+[row.index(1) for row in M[1:]]
    assert all(len(set(row))==q for row in M[1:])
    return M,I
def echelon(rows):
    B={}
    for x in rows:
        x=list(x)
        for i in range(len(x)):
            a=x[i]
            if not a:continue
            if i not in B:
                tab=M[inv[a]]
                B[i]=[tab[u] for u in x]
                break
            tab=M[a]
            x=[u^tab[v] for u,v in zip(x,B[i])]
    return B
def orthogonal(rows,d):
    B=echelon(rows)
    cols=[]
    for free in range(d):
        if free in B:continue
        v=[0]*d
        v[free]=1
        for i in sorted(B,reverse=True):
            for j in range(i+1,d):
                v[i]^=M[B[i][j]][v[j]]
        cols.append(v)
    return cols
def validate(V,tests):
    d=len(V[0])
    unit=[1]+[0]*(d-1)
    dual={}
    for family in tests:
        eq=[]
        for S in family:
            if S not in dual:dual[S]=orthogonal([V[i] for i in S],d)
            eq.extend(dual[S])
        if len(echelon(eq+[unit]))!=len(echelon(eq)):
            return False
    return True
def witness_sets(sets,n,k):
    result=[]
    for count in range(2,k+1):
        for combo in combinations(sets,count):
            if set.intersection(*map(set,combo)):continue
            if all(set.intersection(*map(set,combo[:i]+combo[i+1:])) for i in range(count)):
                result.append(combo)
    return result
def sparse():
    # Normalize a basis to (1,0,...),(1,1,0,...), ... by a change of coordinates.
    for n,L in ((3,2),(4,2),(4,3),(4,1)):
        sets=[s for i in range(1,L+1) for s in combinations(range(n),i)]
        tests=witness_sets(sets,n,L+1)
        tried=0
        for d in range(1,n+1):
            basis=[(1,)+tuple(int(j==i) for j in range(1,d)) for i in range(d)]
            extra=[(1,)+x for x in product(range(4),repeat=d-1) if (1,)+x not in basis]
            works=False
            for more in combinations(extra,n-d):
                tried+=1
                if validate(basis+list(more),tests):
                    works=True;break
            if works:break
        assert d==min(n,2*L)-int(n==2*L and L%2==0)
        print('GF(4) n,L,d,normal-form trials',n,L,d,tried)
def multipliers():
    # Direct average over all solutions (Z,C) versus geometric predictions.
    V=[(1,0),(1,1),(1,2)]
    check=0
    for size in range(4):
        for S in combinations(range(3),size):
            valid=[(x,y,c) for x,y,c in product(range(4),repeat=3) if
                   all((x^M[V[i][1]][y])==c for i in S)]
            assert len(set(Counter(c for x,y,c in valid).values()))==1
            for a,b,u in product(range(4),range(4),range(1,4)):
                def sign(t):return (-1)**(t^M[t][t])
                avg=sum(sign(M[x][a]^M[y][b]^M[u][c]) for x,y,c in valid)
                target=bool(S) and a==u and (len(S)>1 or b==M[u][V[S[0]][1]])
                assert avg==len(valid)*int(target)
                check+=1
    print('GF(4) character identities',check)
def vector(mask,forms):
    z=[1,0,0,0,0,0,0]
    for i,form in enumerate(forms):
        if not (mask>>i)&1:continue
        y=z[:]
        for j,w in enumerate(form):
            bit=1<<j
            for a,v in enumerate(z):
                if a&bit==0 and a+bit<7:
                    y[a+bit]^=M[w][v]
        z=y
    return z
def balls(m):
    n=1<<m
    sets=[tuple(x for x in range(n) if (x^j).bit_count()<=1) for j in range(n)]
    tests=witness_sets(sets,n,4)
    rng=Random(861217+m)
    for attempt in range(1,101):
        forms=[tuple(rng.randrange(256) for _ in range(3)) for i in range(m)]
        V=[vector(x,forms) for x in range(n)]
        if validate(V,tests):break
    else:raise AssertionError('no good forms found')
    assert not validate([v[:4] for v in V],tests)
    print('GF(256) cube',m,'minimal obstructions by size',sorted(Counter(map(len,tests)).items()))
    print('linear forms',forms,'trial',attempt)
    print('dimension 7 passes and truncating to 4 fails')
if __name__=='__main__':
    M,inv=field(2,0b111)
    sparse();multipliers()
    M,inv=field(8,0x11b)
    balls(3);balls(4);balls(5)
    print('PASS')
