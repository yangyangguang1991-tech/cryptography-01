"""Numerical independent integration, standard library only."""
from math import atan,pi,cos,sin,hypot,sqrt,acos,atan2
from random import Random
from itertools import product
a,b=0.,1.
for i in range(64):
    m=(a+b)/2
    if hypot(m,1)*atan(m)>1:b=m
    else:a=m
L=(a+b)/2
# y=tan(t), probability C cos(t)/2 dt. Split at each change of sign.
def integral(a,b,c,B):
    cuts=[-B,B];r=hypot(b,c)
    if r>abs(a):
        p=atan2(b,c);q=acos(-a/r)
        cuts.extend(t for s,j in product([-1,1],[-1,0,1]) if -B<(t:=p+s*q+2*pi*j)<B)
    F=[a*x-b*cos(x)+c*sin(x) for x in sorted(cuts)]
    return sum(abs(f-g) for f,g in zip(F,F[1:]))
def scores(U,V):
    B=atan(l)
    p,q=sum(U[:2]),sum(V[:2])
    r=tau*C*B/h;w=tau*C*B*h
    assert 2*r<=1+1e-12 and w<=1+1e-12
    A=(1-2*r)*abs(p*q)
    D=abs(U[0]*V[0]+U[1]*V[1]+U[2]*V[2])+abs(U[0]*V[1]+U[1]*V[0]+U[3]*V[3])
    D+=tau*sum(abs(U[i]*V[j]) for i,j in product(range(4),repeat=2) if (i<2)!=(j<2))
    for i in (2,3):
        m=U[i]*V[i]
        A+=(1-w)*abs(m)+C*tau/2*integral(p*q/h+m*h,-p*q/h+m*h,U[i]*q+V[i]*p,B)
    return A,D
if not __debug__:raise RuntimeError("Enable assertions")
rng=Random(18283)
print('l0',L,'tau0',L/2,'x0',L/sqrt(2))
n=0
for i in range(1,26):
    l=L*i/20 if i<=20 else L+(1-L)*(i-20)/5
    R=hypot(1,l);C=R/l
    h=max(1.,R*atan(l));tau=l/(1+R*atan(l)) if i<=20 else l/2
    for j in range(200):
        U,V=([rng.randrange(-3,4) for _ in range(4)] for _ in (0,1))
        A,D=scores(U,V)
        assert A<=C*D+3e-12
        n+=1
    for j in range(21):
        z=l*j/20;t=hypot(1,z)-z
        for e in (1,-1):
            A,D=scores([1,0,t*e,0],[-1,0,e/t,0])
            assert A<=C*D+3e-12
            if i<=20 or (j==20 and e==1):assert abs(A-C*D)<2e-12,(i,j,e,A,C*D)
            n+=1
print('PASS',n)
