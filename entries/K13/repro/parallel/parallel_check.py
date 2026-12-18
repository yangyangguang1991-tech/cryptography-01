"""Exact checks of the common-channel construction. Python >=3.10."""
from fractions import Fraction as Q
from itertools import product

L,M,H = Q(2,3),Q(4,5),Q(4,3)


def raw(z):
    if z<=L:
        return 1/z+1-z/4
    if z<=1:
        return 2/z-2+2*z
    return 2/z


def envelope(z):
    return 3-9*z/8 if M<=z<=H else raw(z)


def mixture(z):
    if M<z<H:
        return [(M,(H-z)/(H-M)),(H,(z-M)/(H-M))]
    return [(z,Q(1))]


def atom(v,sign):
    if v<=L:
        m,d=v/2,-v/2
    elif v<=1:
        m,d=1-v,1-2*v
    else:
        m,d=1-v,Q(1)
    return m*sign,d*sign


def channel(z):
    # z=B*x, v=B*h, y=x/B, so B^2=z/y and all checks are rational.
    y=envelope(z)
    B2=z/y
    if z<=L:
        assert (1+B2/4)*z*y-z-1==0
    if L<=z<=M:
        assert (1-2*B2)*z*y+2*z-2==0
    if M<=z<=H:
        assert (1+9*B2/8)*z==3*B2
    if z>=H:
        assert z*y==2
    total=[[Q(0)]*4 for _ in range(4)]
    for v,weight in mixture(z):
        for sign in (1,-1):
            m,d=atom(v,sign)
            p,q=(1+d)/2,(1-d)/2
            # Shared entries are in original units, private entries in units of x.
            a=[[p,q,(v-m-d)/(2*z),(v+m+d)/(2*z)],
               [q,p,(v-m+d)/(2*z),(v+m-d)/(2*z)],
               [p*(1-m-v)/(v*y),p*(1+m+v)/(v*y),2*p,0],
               [q*(1-m+v)/(v*y),q*(1+m-v)/(v*y),0,2*q]]
            assert all(min(row)>=0 for row in a)
            for i,row in enumerate(a):
                r,s,t,u=row
                if i<2:
                    assert z*(t+u)==v*(r+s)
                    assert s-r+z*(u-t)==m*(r+s)
                else:
                    assert v*y*(r+s)==t+u
                    assert y*(s-r)+u-t==m*y*(r+s)
                for j,c in enumerate(row):
                    total[i][j]+=weight*c
            assert (a[2][1]+a[3][0])*y==raw(v)
    for i,j in product(range(4),repeat=2):
        v=total[i][j]
        if (i,j) in [(2,0),(3,1)]:
            assert 0<=v<=1
        elif i>=2 and j>=2:
            assert v==2*(i==j)
        else:
            assert v==1


def main():
    assert [z/envelope(z) for z in (L,M,H)]==[Q(2,7),Q(8,21),Q(8,9)]
    cases=sorted(set([L,M,H]+[Q(i,96) for i in range(1,481)]))
    for z in cases:
        assert raw(z)>=envelope(z)
        assert (2/z-2+2*z-(3-9*z/8))*8*z==(5*z-4)**2
        assert (2/z-(3-9*z/8))*8*z==(3*z-4)**2
        channel(z)
    print(len(cases),"exact mirror channels including all positive regime boundaries")
    # Enumerate feasible outputs at a separate grid, independently of the minimizer.
    n=0
    for j in range(1,49):
        z=Q(j,16)
        for i in range(-32,33):
            m=Q(i,16)
            for k in range(-16,17):
                d=Q(k,16)
                if abs(m)+abs(d)>z:
                    continue
                if d>-1 and abs(m+z)>1 or d<1 and abs(m-z)>1:
                    continue
                assert (1+z+d*m)/z>=raw(z)
                n+=1
    print(n,"feasible output checks")
    # B=0, x=1. All four conditional row means are (0,1/2).
    for row in ((1,1,1,1),(1,1,1,1),(1,1,2,0),(1,1,0,2)):
        assert row[0]==row[1] and sum(row[:2])==sum(row[2:])


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    main()
