"""Integer checks for the phase four-letter phase paper. Python >=3.10."""
from collections import defaultdict
from itertools import product
from math import isqrt,prod
from random import Random

# Scores on each heavy symbol have already been multiplied by sqrt(2).
# Each shared entry has mass 1 and each private entry has mass tau=x/sqrt(2).
LABELS = ((0,1,2,3),(1,0,4,5),(6,7,0,None),(8,9,None,1))
CELLS = [(i,j,z) for i,row in enumerate(LABELS) for j,z in enumerate(row)
         if z is not None]
SCALE = 10**30
RNG = Random(830101)
ZERO = (0,0)
ONE = (1,0)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def conjugate(a):
    return a[0],-a[1]


def scale(a,k):
    return a[0]*k,a[1]*k


def sq(a):
    return a[0]**2+a[1]**2


def draw():
    return RNG.randint(-8,8),RNG.randint(-8,8)


def direct(n,U,V,p=1,q=1):
    """Enumerate the actual labels at tau=p/q. Multiply by q^n."""
    labels=defaultdict(lambda:ZERO)
    corr=ZERO
    for path in product(CELLS,repeat=n):
        i,j,z=zip(*path)
        mass=prod(q if t<2 else p for t in z)
        labels[z]=add(labels[z],scale(mul(U[i],V[j]),mass))
        corr=add(corr,scale(mul(conjugate(U[i]),V[j]),mass))
    return corr,labels


def verify(n,U,V,p=1,q=1):
    corr,labels=direct(n,U,V,p,q)
    lower=sum(isqrt(sq(w)*SCALE**2) for w in labels.values())
    assert sq(corr)*SCALE**2*min(p,q)**(2*n)<=lower**2*q**(2*n)
    return corr,labels


def scalar_word(v):
    return {(i,):x for i,x in enumerate(v)}


def random_word(n):
    return {i:draw() for i in product(range(4),repeat=n)}


def constrained(n):
    # Independent light directions on the first n-1 sites,
    # arbitrary (including nonproduct) coefficients on the reduced grid.
    modes=[[(0,draw()),(0,draw()),(1,ONE),(2,ONE)] for _ in range(n-1)]
    table={}
    out={}
    for w in product(range(4),repeat=n):
        idx=tuple(m[j][0] for m,j in zip(modes,w))+(w[-1],)
        if idx not in table:
            table[idx]=draw()
        v=table[idx]
        for m,j in zip(modes,w):
            v=mul(v,m[j][1])
        out[w]=v
    return out


def linear(k):
    # C-D=k(A-B), with k on both sides of the threshold at one.
    out={}
    for i in range(4):
        A,B,D=draw(),draw(),draw()
        C=add(D,scale(add(A,scale(B,-1)),k))
        for j,x in enumerate([A,B,C,D]):
            out[j,i]=x
    return out


def asymmetric():
    # theta=1/3, mu=0, nu=1 in case (ii).
    out={}
    for i in range(4):
        A,B,C=draw(),draw(),draw()
        D=add(scale(add(C,B),2),scale(A,-1))
        for j,x in enumerate([A,B,C,D]):
            out[j,i]=x
    return out


def roots():
    for _ in range(3000):
        u=RNG.randint(0,100)
        v=RNG.randint(0,100)
        r=RNG.randint(-u,u)
        s=RNG.randint(-v,v)
        n=RNG.randint(1,15)
        vals=[]
        for X,Y in ((1,n*n),(n,n),(n*n,1)):
            a=X*Y*u*v+r*s-abs(X*u*s+Y*v*r)
            vals.append(a)
            assert a==min((X*u-e*r)*(Y*v-e*s) for e in (-1,1)) and a>=0
            for e in (-1,1):
                h=RNG.randint(1,12)
                L=h*h*(X*u-e*r)
                M=Y*v-e*s
                assert (L+M)**2-4*h*h*a >= (L-M)**2
        assert 2*vals[1]>=vals[0]+vals[2]


def missing():
    for _ in range(100):
        S,C,D,a,b,c,d=[random_word(1) for _ in range(7)]
        plus=lambda x,y:{k:add(x[k],y[k]) for k in x}
        x={(r,i):col[i,] for r,col in enumerate((S,scalar_word([ZERO]*4),C,D))
           for i in range(4)}
        y={(r,i):col[i,] for r,col in enumerate((a,b,c,d)) for i in range(4)}
        corr,_=verify(2,x,y)
        expansion=ZERO
        for f,g in [(plus(S,C),plus(a,c)),(plus(S,D),plus(b,d)),(D,a),(C,b)]:
            expansion=add(expansion,direct(1,f,g)[0])
        assert corr==expansion


def obstruction():
    f=scalar_word([(1,0),(1,0),ZERO,ZERO])
    h=scalar_word([(1,0),(-1,0),ZERO,ZERO])
    assert direct(1,f,f)[1][0,]==direct(1,f,f)[1][1,]==(2,0)
    assert direct(1,h,h)[1][0,]==(2,0)
    assert direct(1,h,h)[1][1,]==(-2,0)
    assert all(v==ZERO for v in direct(1,f,h)[1].values())
    assert all(v==ZERO for v in direct(1,h,f)[1].values())


def tests():
    roots()
    missing()
    obstruction()
    for _ in range(300):
        for p,q in [(1,1),(2,3),(5,4)]:
            verify(1,random_word(1),random_word(1),p,q)
    for n,reps in [(2,40),(3,5)]:
        for _ in range(reps):
            for p,q in [(1,1),(2,3),(5,4)]:
                verify(n,constrained(n),constrained(n),p,q)
    for k in (-5,-1,0,1,4):
        for p,q in [(1,1),(2,3),(5,4)]:
            verify(2,linear(k),random_word(2),p,q)
    for _ in range(40):
        verify(2,asymmetric(),random_word(2))
    basis=(ONE,ZERO,(0,1),ZERO)
    for n in (1,2,3):
        U={}
        for w in product(range(4),repeat=n):
            v=ONE
            for i in w:
                v=mul(v,basis[i])
            U[w]=v
        corr,labels=verify(n,U,U,2,3)
        assert corr==(6**n,0)
        assert sum(isqrt(sq(v)) for v in labels.values())==4**n
        assert all(isqrt(sq(v))**2==sq(v) for v in labels.values())
    print("3000 root checks and 100 missing-letter identities verified.")
    print("900 one-letter, 190 word inequalities and three sharp witnesses verified.")
    print("The crossed-product overlap estimate fails on one site.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    tests()
