"""Test both design moments in exact arithmetic using fourth-root phase averaging."""
from fractions import Fraction as F
from itertools import product
for r in range(1,7):
    d=2*r
    # Sum over the basis and fourth-root alternatives separately in each half.
    def phase(first,second):
        n=len(first)
        if n==0:return F(1)
        root=1
        for j in set(first+second):
            delta=first.count(j)-second.count(j)
            root *= int(delta%4==0)
        basis=int(len(set(first+second))==1)
        return F(basis,r*(r+1))+F(r*root,(r+1)*r**n)
    for h in (1,2):
        for indices in product(range(d),repeat=2*h):
            a,b=indices[:h],indices[h:]
            j=sum(i<r for i in a)
            val=F(0)
            if j==sum(i<r for i in b):
                val=F(1,2) if h==1 else F((r+1 if j!=1 else r),2*(2*r+1))
                for side in (False,True):
                    val*=phase(tuple(i for i in a if (i<r)==side),
                               tuple(i for i in b if (i<r)==side))
            target=F(int(a==b),d) if h==1 else F(int(a==b)+int(a==b[::-1]),d*(d+1))
            assert val==target
    assert 4*F(r+1,2*(2*r+1))-1==F(1,d+1)
    print("Dimension and moment entries:",d,d*d+d**4)
