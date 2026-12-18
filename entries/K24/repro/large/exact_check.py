"""Independent one-copy audit using direct quadrature and raw test scores.
Python 3.10+. No data files and no third-party packages. Numerical regression only.
"""
from math import exp,log,sqrt,isclose,fsum,e
from random import Random

def quad(f,a,b,cuts=()):
    # fixed 16-point Gauss-Legendre rule, split near all kinks and by factors of 1.5
    tab=[(.09501250983763744,.1894506104550685),(.2816035507792589,.1826034150449236),
         (.4580167776572274,.1691565193950025),(.6178762444026437,.1495959888165767),
         (.7554044083550030,.1246289712555339),(.8656312023878317,.0951585116824928),
         (.9445750230732326,.0622535239386479),(.9894009349916499,.0271524594117541)]
    pts=[a,b]+[x for x in cuts if a<x<b]
    x=a*1.5
    while x<b:
        pts.append(x);x*=1.5
    pts=sorted(set(pts))
    return fsum((r-l)/2*w*f((r+l+(r-l)*h*sgn)/2) for l,r in zip(pts,pts[1:]) for h,w in tab for sgn in (-1,1))

def check(th):
    d=e;c=1/d
    L=2*d/(exp(th-1)-th); Q=th*L
    v=1/L; A=2/(L-Q); B=1/A+Q
    tau=(L+Q-v)/4; eps=v/2; C=1+eps/tau
    x=d+Q/2
    m=d/(2*d+Q)
    def R(f,cuts=()):
        return quad(lambda a:f(a,1/a+Q)/(a*(2+Q*a)**2),A,c,cuts)+quad(lambda a:f(a,1/a)*m/(2*a),c,1,cuts)
    M=R(lambda a,b:1); W=R(lambda a,b:a*b); S=R(lambda a,b:a+b)
    assert isclose(M,m) and isclose(W,(1-th)/2) and isclose(S,eps*(1/A**2-1))
    m0=1-2*m; s0=2*tau-x*m0-S; h0=(1-W)/s0
    assert v<h0<A
    def Mixture(U,V):
        h=sum(U[:2]);j=sum(V[:2])
        first=m0*(abs(h*(j+x*sum(V[2:])))+abs(j*(h+x*sum(U[2:]))))/2
        second=third=0
        for u,y in zip(U[2:],V[2:]):
            second+=s0*(abs(y*(h+h0*u))+abs(u*(j+h0*y)))/2
            pts=[]
            for s,t in [(h,u),(j,y)]:
                if t:
                    p=-s/t
                    pts.append(p)
                    if p:pts.append(1/p)
                    if p!=Q:pts.append(1/(p-Q))
            third+=R(lambda a,b:(abs((h+b*u)*(j+a*y))+abs((h+a*u)*(j+b*y)))/2,pts)
        return first+second+third
    def Raw(U,V):
        return abs(U[0]*V[0]+U[1]*V[1]+U[2]*V[2])+abs(U[0]*V[1]+U[1]*V[0]+U[3]*V[3])+tau*sum(abs(U[i]*V[j]) for i in range(4) for j in range(4) if (i<2)!=(j<2))
    gamma=quad(lambda t:1/(2*t-Q)**2,d+Q,B)
    alpha=quad(lambda t:t/(2*t-Q)**2,d+Q,B)
    beta=gamma/v
    def K(f,cuts=()):
        return (quad(lambda t:f(t)/(t*(2+Q*t))**2,A,c,cuts)+quad(lambda t:f(t)/(4*t*t),c,d,cuts)
               +quad(lambda t:f(t)/(2*t-Q)**2,d+Q,B,cuts)+gamma/v**2*f(v)
               +f(A)/(A*(2+Q*A))+f(c)*Q/(2*(2+Q*c)))
    assert isclose(alpha+beta-2*tau*gamma,eps*K(lambda t:1+t*t))
    def gap(a,b):
        def val(t):
            # evaluated directly as two orientations and the unused submatrix
            h=(a*b-1)*t
            return t+(abs(h+a-b*t*t)+abs(h+b-a*t*t)-(a+b)*(1+t*t))/2
        return K(val,[a,b])-(2*alpha+beta*a*b-gamma*(a+b))
    rng=Random(433)
    samples=[v,A,c,1,d,d+Q,B,x,h0]+[exp(rng.uniform(log(A),log(B))) for _ in range(33)]
    for t in samples:
        U,V=[1,0,t,0],[-1,0,1/t,0]
        df=C*Raw(U,V)-Mixture(U,V)
        expected=(t-v)**2/(4*eps) if t<h0 else eps*(1-t/A)**2 if t<A else m*min((t-d)**2,(t-d-Q)**2)/(2*d) if d<t<d+Q else eps*(t-B)**2 if t>B else 0
        assert abs(df*t-expected)<1e-7*(1+abs(expected)+t*t*eps),(th,t,df*t,expected)
    for a in samples:
        for b in samples:
            assert gap(a,b)>-1e-6*max(1,a*b),(th,a,b,gap(a,b))
    for j in range(40):
        a=A+(c-A)*j/39; b=c+(1-c)*j/39
        assert abs(gap(a,1/a+Q))<1e-7 and abs(gap(b,1/b))<1e-7
        assert abs(gap(c,d+Q*j/39))<1e-7
    for j in range(180):
        U,V=([rng.uniform(-3,3) for _ in range(4)] for _ in range(2))
        if j==0:U,V=[1,-1,0,0],[1,1,0,0]
        if j%7==1:U[0]=-U[1]
        assert Mixture(U,V)<=C*Raw(U,V)+1e-7
    print('PASS',th,'mass',round(tau,6),'factor',round(C,10),'tests',len(samples),'dual pairs',len(samples)**2)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for th in [0,.05,.15,.25,.5,.65,.8,.9]:
        check(th)
