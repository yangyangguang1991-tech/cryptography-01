"""Independent checks for the five-posterior theorem, standard library."""
from fractions import Fraction as Q
from math import isqrt


def multiply(p, q):
    out = [0]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                out[i+j] += x*y
    return tuple(out)


class Rat:
    """A rational function over Z[s], without cancellations."""
    def __init__(self, p=0, q=(1,)):
        if isinstance(p, Rat):
            self.p,self.q = p.p,p.q
        else:
            self.p = (p,) if isinstance(p,int) else p
            self.q = q
            assert any(q)

    def __mul__(self, other):
        t=Rat(other)
        return Rat(multiply(self.p,t.p),multiply(self.q,t.q))
    __rmul__=__mul__

    def __neg__(self):
        return Rat(tuple(-x for x in self.p),self.q)

    def __add__(self,other):
        t=Rat(other)
        a,b=multiply(self.p,t.q),multiply(self.q,t.p)
        n=max(len(a),len(b))
        return Rat(tuple(x+y for x,y in zip(a+(0,)*(n-len(a)),b+(0,)*(n-len(b)))),
                   multiply(self.q,t.q))
    __radd__=__add__

    def __sub__(self,t):
        return self+(-t)

    def __rsub__(self,t):
        return (-self)+t

    def __truediv__(self,t):
        t=Rat(t)
        return self*Rat(t.q,t.p)

    def __rtruediv__(self,t):
        return t*Rat(self.q,self.p)

    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        p=Rat(1)
        for _ in range(n):
            p=p*self
        return p

    def __eq__(self,t):
        return not any((self-t).p)


def data(s):
    d=8*s**3/((1+s*s)*(1-3*s*s))
    R=s*s*(3-s*s)/(1-3*s*s)
    alpha=2*s/(1-s*s)
    beta=1/alpha
    T=(1+s*s)/(1-s*s)
    mu=1-R
    q=mu/(1-s*s)
    return d,R,alpha,beta,T,mu,q


def curvature(s,J):
    d,R,alpha,beta,T,mu,q=data(s)
    x=alpha*alpha/2
    y=beta*x+alpha
    return (d*(x+1)**2/(alpha+beta)
            +(y*y*J+2*y*alpha*x*q+alpha**2*x**2*mu)/T**3
            -2*x*q/T-2*x-(beta*x-alpha)**2/(1+R))


def formal():
    s=Rat((0,1))
    d,R,alpha,beta,T,mu,q=data(s)
    assert T**2==1+alpha**2
    assert R==s*s+d*(1+s*s)**2/(4*s)
    assert 1+R==mu*T+d*(alpha+beta)
    assert q==T*(1-beta*d)
    J0=(q*q+(q-mu)**2)/mu
    h=4*(1-s*s)**2-(3*s**3-s)**2
    assert curvature(s,J0)==-mu*s**4*h/(1-s**4)**3
    assert curvature(s,J0+mu*s**2*h/(9*(1-s*s)**4))==0
    print("Six identities checked by polynomial multiplication over the integers.")


def root(q):
    r=Q(isqrt(q.numerator),isqrt(q.denominator))
    assert r>0 and r*r==q
    return r


def modulus_derivatives(real,imag):
    # Start from the degree-two polynomial inside a complex modulus.
    p=multiply(real,real)
    q=multiply(imag,imag)
    z=[x+y for x,y in zip(p,q)]
    r=root(z[0])
    slope=z[1]/(2*r)
    return r,slope,(z[2]-slope*slope)/r


def direct(s):
    d,R,alpha,beta,T,mu,q=data(s)
    P=1-q
    assert d<P and mu<q
    # Four-posterior candidates preserving sign balance and radial stationarity.
    for shift in (0, (q-mu)/2, q-mu):
        laws=[]
        for sign in (1,-1):
            a=sign*d/P
            laws.append((P/2,a,a,Q(1)))
            m=(q+sign*shift)/2
            b=sign*mu/(2*m)
            laws.append((m,Q(0),b,1-abs(b)))
        assert sum(m for m,a,b,r in laws)==1
        assert sum(m*a for m,a,b,r in laws)==sum(m*b for m,a,b,r in laws)==0
        assert sum(m*r for m,a,b,r in laws)==R
        assert sum(m*abs(a) for m,a,b,r in laws)==d
        assert all(1+i*a+j*b+i*j*r>=0 for m,a,b,r in laws
                   for i in (1,-1) for j in (1,-1))
        radial=real=Q(0)
        x=alpha**2/2
        for m,a,b,r in laws:
            c=alpha*b+beta*a
            v=modulus_derivatives([r-1,-1,0],[c,beta*a,0])
            w=modulus_derivatives([r-1,x*b+a,x],[c,beta*x+alpha,0])
            radial+=m*v[1]
            real+=m*w[2]
        assert radial==1
        score=modulus_derivatives([R+1,0,x],[0,beta*x-alpha,0])
        J=sum(m/abs(b) for m,a,b,r in laws if a==0)
        assert J==(q*q+shift*shift)/mu
        assert real-score[2]==curvature(s,J)<0


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    formal()
    for j in range(1,42):
        direct(Q(j,100))
    print("Both variations checked on 123 rational four-posterior laws.")
