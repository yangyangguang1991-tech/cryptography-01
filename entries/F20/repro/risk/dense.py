"""Two integer endpoint computations and tiny, exhaustive interior experiments."""
from fractions import Fraction as F
from itertools import product
from math import comb,factorial,exp,sqrt,log
from pathlib import Path
import json
def integers(m):
    arr=[1]+[0]*m
    for t in range(m):
        arr=[(2*m+3*j)*arr[j]+(6*(m-j+1)*arr[j-1] if j else 0) for j in range(m+1)]
    a=F(sum(arr),(8*m)**m)
    b=F(sum((-1)**j*comb(m,j)*2**(m-j)*(5*m-3*j)**m for j in range(m+1)),(8*m)**m)
    assert a==b
    return a
def L(xs,a):
    def prod(vals):
        out=F(1)
        for v in vals:out*=v
        return out
    return (prod(1+a*x for x in xs)+prod(1-a*x for x in xs))/2
def interior(m,S,a,al):
    symbols=[None]+list(product(range(m),(-1,1),(-1,1)))
    affinity=0.;tworisk=F(0);mass=F(0)
    for record in product(symbols,repeat=S):
        core=[z for z in record if z is not None]; t=len(core)
        base=(1-al)**(S-t)*(al/(4*m))**t; u=v=F(1)
        for b in range(m):
            u*=L([z[1] for z in core if z[0]==b],a)
            v*=L([z[2] for z in core if z[0]==b],a)
        mass+=base*u;tworisk+=base*min(u,v);affinity+=float(base)*sqrt(u*v)
    assert mass==1
    h=[sum(sqrt(L(x,a)) for x in product((-1,1),repeat=j))/2**j for j in range(S+1)]
    single=[sum(float((1-al)**(n-j)*al**j)*h[j]**2/(factorial(n-j)*factorial(j)) for j in range(n+1)) for n in range(S+1)]
    coeff=[1]+[0]*S
    for _ in range(m):coeff=[sum(coeff[n-j]*single[j] for j in range(n+1)) for n in range(S+1)]
    assert abs(affinity-factorial(S)*coeff[S]/m**S)<1e-11
    return str(tworisk/2)
def main():
    aa=[integers(m) for m in (8,32,128,512)]
    assert aa[0]/2==F(7085131037203,35184372088832)
    def mu(r):return r*(.25+.75*exp(.375*r)/(2*exp(.375*r)-1))
    lo,hi=1.,2.
    for _ in range(70):
        mid=(lo+hi)/2
        if mu(mid)<1:lo=mid
        else:hi=mid
    r=(lo+hi)/2; F0=exp(.25*r)*(2*exp(.375*r)-1)
    rate=1-log(F0)+log(r);sig=1+r*r*(-.75*.375*exp(.375*r)/(2*exp(.375*r)-1)**2)
    ratios=[float(v)/(exp(-m*rate)/sqrt(sig)) for m,v in zip((8,32,128,512),aa)]
    assert all(1<z<1.004 for z in ratios) and ratios==sorted(ratios,reverse=True)
    cases=[interior(2,s,F(1,2),F(3,4)) for s in range(1,5)]
    out=dict(verified=True,first_exact_risk=str(aa[0]/2),sizes=[8,32,128,512],interior_exact_risks=cases,scaled_ratios=[round(z,8) for z in ratios])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n',encoding='utf8')
    print(out)
if __name__=='__main__':main()
