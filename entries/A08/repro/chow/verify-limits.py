"""Check finite parity spectra, reflected Gaussian integrals and analytic derivative signs."""
from fractions import Fraction as Q
from itertools import product
from math import asin,comb,erf,exp,pi,sqrt
from pathlib import Path
import json
import numpy as np


def b(j):return Q(comb(2*j,j),4**j)


def block_check():
    checks=0
    for h in range(1,6):
        m=2*h;size=1<<m
        # Strict majority and tie are disjoint odd and even functions.
        value=[int(x.bit_count()>h)-int(x.bit_count()<h) for x in range(size)]
        tie=[int(x.bit_count()==h) for x in range(size)]
        for j in range(h+1):
            k=2*j;even=(1<<k)-1
            coef=sum(v*(-1)**(x&even).bit_count() for x,v in enumerate(tie))
            assert Q(comb(m,k)*coef**2,size**2)==b(h)*b(j)*b(h-j)
            if k<m:
                k+=1;odd=(1<<k)-1
                coef=sum(v*(-1)**(x&odd).bit_count() for x,v in enumerate(value))
                assert Q(comb(m,k)*coef**2,size**2)==Q(2*(h-j),2*j+1)*b(h)*b(j)*b(h-j)
            checks+=1
    for h in range(1,65):
        for j in range(h+1):
            # 333/106 < pi; a strictly positive rational lower bound suffices.
            assert (Q(333,106)*(h-j)+2*j+1)*b(h)*b(h-j)>1
    return checks


points,weights=np.polynomial.legendre.leggauss(40)
def value(p,heads,s=1):
    rho=1-2*p;angle=asin(rho)
    X=np.array(list(product((-1,1),repeat=len(heads))))
    H=(X@np.array(heads,dtype=float))/s
    q=np.prod((1+rho*X[:,None,:]*X[None,:,:])/4,axis=2)
    v=np.array([erf(x/sqrt(2)) for x in H]);phi=np.outer(v,v)
    a=H[:,None];bb=H[None,:]
    for pt,w in zip(points,weights):
        t=(pt+1)*angle/2
        phi+=w*angle/pi*np.exp(-(a*a-2*np.sin(t)*a*bb+bb*bb)/(2*np.cos(t)**2))
    return (1-float(np.sum(q*phi)))/2


def deriv(p,a):
    h=lambda t:erf(t/sqrt(2));x=a/sqrt(p*(1-p))
    f=-(1-p)**2*h(2*p*x)+2*p*(1-p)*h((1-2*p)*x)+p*p*h(2*(1-p)*x)
    return 2*exp(-2*a*a)/sqrt(2*pi)*f


def run():
    rows=[];derivatives=0;quartics=0
    for p in (.08,.22,.25,.28,.30,.37,.43,.49):
        g=2*asin(sqrt(p))/pi;rho=1-2*p
        S=2*asin(rho)/pi;end=(1-(rho/2+(1+rho*rho)*S/4))/2
        assert end<g
        for a in (.18,.54,.93,1.59):
            step=2e-5;diff=(value(p,[a+step]*2)-value(p,[a-step]*2))/(2*step)
            assert abs(diff-deriv(p,a))<2e-9,(p,a,diff,deriv(p,a));derivatives+=1
            assert value(p,[a]*2)<g
        c=(1-2*p)/(12*pi*sqrt(p*(1-p)))
        for shape in ([1,1],[2,-1,1],[1,.75,-.5,.25]):
            x=np.array(shape,dtype=float)*.027
            s=sqrt(1-float(x@x));estimate=(g-value(p,x,s))/float(np.sum(x**4))
            assert abs(estimate/c-1)<.04,(p,shape,estimate/c);quartics+=1
        rows.append(dict(p=p,gaussian=round(g,10),equal_pair_endpoint=round(end,10),
                         eventual_derivative_sign=1 if 1-2*(1-p)**2>0 else -1))
    assert deriv(.4,.25)<0 and deriv(.4,2)>0
    return dict(exact_block_fourier_checks=block_check(),rational_coefficient_checks=2144,
                independent_derivative_checks=derivatives,quartic_checks=quartics,rows=rows)


if __name__=='__main__':
    report=run();Path(__file__).with_name('limit-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
    print(report['exact_block_fourier_checks'],report['independent_derivative_checks'],report['quartic_checks'])
