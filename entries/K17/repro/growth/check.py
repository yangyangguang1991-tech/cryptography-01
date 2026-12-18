"""Additional numerical checks for growth. No external data."""
from math import log,log2,exp,expm1,sqrt,ceil
from itertools import product
import numpy as np
def powers(n, nz=False):
    return [tuple(j for j in range(n) if (k>>j)&1) for k in range(int(nz),1<<n)]
def kron(vs):
    t=np.array(1.)
    for v in vs:t=np.kron(t,v)
    return t
def schedule(z,c):
    rho=1/z
    B=log2(1/c**2)
    C=ceil(3/c**2)
    eps=rho*rho/4
    lam=2-eps
    L=C+ceil(log((B+1)/eps,1.5))
    u=[rho*sqrt(2*L)]
    assert u[0]<1
    while u[-1]<=1:
        i=len(u)-1
        inc=rho*rho/u[max(0,i-L)]
        assert 2*rho*rho*(L+i)<=u[i]**2+1e-11
        u.append(u[i]+inc)
    N=len(u)-2
    assert 1<rho*rho*(2*L+2*(N+1)+(4*L+1)*sum(1/i for i in range(1,N+2)))
    a=np.diff(np.log2(u[:N+1]))
    assert np.all(a[1:]<(lam-1)*a[:-1])
    assert u[N-1]>1-1/(z+2)+2*rho*rho
    assert u[N-2]+2*rho*rho/u[N-3]<=1
    return N
def taylor(z):
    rho=1/z
    a=log(2)*z*z/2
    L=1+4*rho*rho
    d=ceil(4*(1+a*L+4*a*L*exp(a*L)))
    # positive-coefficient recurrence for H'=4 a exp(a y) H
    G=np.empty(d+1);G[0]=1
    h=np.empty(d+1);h[0]=1
    for i in range(1,d+1):
        G[i]=G[i-1]*a/i
        h[i]=(4*a/i)*(G[:i]@h[i-1::-1])
    for y in np.linspace(0,L,41):
        val=np.polynomial.polynomial.polyval(y,h)
        der=np.polynomial.polynomial.polyval(y,h[1:]*np.arange(1,d+1))
        true=exp(4*expm1(a*y))
        assert val>=.75*true and der>=.75*4*a*exp(a*y)*true
    coeff=np.zeros(2*d+3)
    coeff[1::2]=h
    coeff[2::2]=h
    ind=np.argwhere(coeff>0).ravel()
    def logP(u):
        return np.logaddexp.reduce(np.log(coeff[ind])+ind*log(u))
    small=1e99
    for u,v in product([1e-3,.1,.4,.6,.9,1.],np.logspace(-6,6,25)):
        diff=logP(u+rho*rho/v)-logP(u)
        ratio=logP(v)-logP(u)+diff+log(-expm1(-diff))
        small=min(small,ratio)
        assert ratio>0
    return d,small
def support(n,x,seed):
    r=2/(x+1);q=(1-r)/2;rho=1/(x-1);t=x/(x+1)+2*rho*rho
    L=np.array([.5,.5,0,0])
    H=np.array([0,0,.5,.5])
    l=np.array([.5,-.5,0,0])
    chi=2*l;C=np.array([1,1,-1,-1])
    rel=np.array([[1,1,x,x],[1,1,x,x],[x,x,2,0],[x,x,0,2.]])/(8+8*x)
    m=np.array([L,H,[.25,.25,.5,0],[.25,.25,0,.5]])
    rng=np.random.default_rng(seed)
    f,g=rng.random((2,4**n))
    sets=powers(n,True)
    # class perturbation and full nonempty support
    weight={S:rng.uniform(.2,.8) for S in sets}
    scale=.2/sum(weight.values())
    sig=scale*sum(weight[S]*kron([chi if j in S else np.ones(4) for j in range(n)]) for S in sets)
    d=.12
    class_term=d*np.repeat(C,4**(n-1))
    ff=.5+sig+class_term;gg=.5+sig-class_term
    assert abs(ff@kron([rel]*n)@gg-.25-d*d*(x-1)/(x+1))<2e-13
    A={S:0 for S in sets};B=A.copy()
    dx=0;coarse={}
    # record symbols 0=I,1=J,2=active+,3=active-
    for rec in product(range(4),repeat=n):
        prob=np.prod([q if j<2 else r/2 for j in rec])
        X=m[list(rec)];Y=m[[1-j if j<2 else j for j in rec]]
        for S in sets:
            lX=kron([l if i in S else X[i] for i in range(n)])
            lY=kron([l if i in S else Y[i] for i in range(n)])
            assert abs(ff@lX-scale*weight[S])<1e-12
            assert abs(gg@lY-scale*weight[S])<1e-12
            A[S]+=prob*q**len(S)*(f@lX)**2
            B[S]+=prob*q**len(S)*(g@lY)**2
        mats=[np.outer(a,b)+(1 if j==2 else -1 if j==3 else 0)*np.outer(l,l)/4 for a,b,j in zip(X,Y,rec)]
        tag=tuple(min(j,2) for j in rec)
        M=kron(mats)
        coarse[tag]=coarse.get(tag,0)+prob*M
        I=[i for i,j in enumerate(rec) if j==0]
        for signs in product([-1,1],repeat=len(I)):
            mat2=mats.copy()
            for i,s in zip(I,signs):mat2[i]=np.outer(L+s*l,Y[i])
            N=kron(mat2)
            dx+=prob*abs(f@N@g-(f@N.sum(axis=1))*(g@N.sum(axis=0)))/2**len(I)
    for M in coarse.values():
        M=M/M.sum()
        assert abs(ff@M@gg-(ff@M.sum(axis=1))*(gg@M.sum(axis=0)))<1e-12
    b1=sqrt(sum(B[S]/2**len(S) for S in sets))*sum(sqrt(A[S]*t**len(S)) for S in sets)
    b2=sum(rho**len(S)*sqrt(B[S]*sum(A[U] for U in sets if set(S)<=set(U))) for S in sets)
    assert dx<=min(b1,b2)+1e-13
    return dx/min(b1,b2)
print("schedule steps",[schedule(z,c) for z in [64,101,241] for c in [.125,.25,1]])
print("truncation degree, minimum log ratio",[taylor(z) for z in [1,1.2,1.5,2,2.5]])
T=[support(n,x,seed) for n,x,seed in product(range(1,4),[5,12,33],[32,761,963])]
print("support tests",len(T),"largest ratio",max(T))
