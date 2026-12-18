"""Check the face-reflection identity and the one-coordinate Gaussian limit independently."""
from math import erf, exp, pi, sqrt
from pathlib import Path
from random import Random
import json

def trade(bits,n):
    d=1<<n
    seen={}
    for x in range(d):
        for y in range(x,d):
            a=(bits>>x)&1
            if (bits>>y)&1!=a:continue
            key=x&y,x^y
            if key in seen and seen[key]!=a:return True
            seen[key]=a
    return False

def reflect(bits,n):
    d=1<<n
    val=equal=loss=0
    for kept in range(d):
        missed=(d-1)^kept
        w=2**missed.bit_count()
        groups={}
        for x in range(d):
            z=(bits>>x)&1
            z2=(bits>>(x^missed))&1
            bins=groups.setdefault(x&kept,[0,0,0])
            bins[0]+=2*z-1
            if z==z2:
                bins[1+z]+=1
                equal+=w
        for s,m0,m1 in groups.values():
            val+=w*abs(s)
            loss+=2*w*min(m0,m1)
    assert equal-val==loss and (loss>0)==trade(bits,n)
    if loss==0 and bits.bit_count()*2==d:
        assert all(((bits>>x)^(bits>>(x^(d-1))))&1 for x in range(d))
    return not loss

def continuous():
    def integrate(fn,lo,hi):
        steps=4096
        h=(hi-lo)/steps
        # Use the limits from inside each smooth segment at either endpoint.
        from math import nextafter
        left,right=fn(nextafter(lo,hi)),fn(nextafter(hi,lo))
        return h*(left+right+4*sum(fn(lo+i*h) for i in range(1,steps,2))
                  +2*sum(fn(lo+i*h) for i in range(2,steps,2)))/3
    phi=lambda x:exp(-x*x/2)/sqrt(2*pi)
    half=lambda x:erf(x/sqrt(2))
    points=0
    maxerr=0
    for p in (.0625,.25,.4,.49):
        u,v=sqrt((1-p)/p),sqrt(p/(1-p))
        def direct(a):
            total=0
            for star,prob in ((False,p),(True,1-p)):
                cut=0 if star else -a/sqrt(p)
                limits=[-11]+([cut] if -11<cut<11 else [])+[11]
                for lo,hi in zip(limits,limits[1:]):
                    # Determine the sign on the open interval to avoid a rounded endpoint at a kink.
                    positive=((lo+hi)*sqrt(p)/2+(0 if star else a))>0
                    fn=lambda z:phi(z)*(1 if positive else -1)*half((a+sqrt(p)*z)/sqrt(1-p))
                    total+=prob*integrate(fn,lo,hi)
            return total
        def derivative(a):
            return 2*phi(a)*(p*half(a*u)-(1-p)*half(a*v))
        previous=direct(0)
        for a in (.1,.25,.7,1.5,3):
            from math import asin
            value=direct(a)
            alt=2*asin(sqrt(p))/pi+integrate(derivative,0,a)
            maxerr=max(maxerr,abs(value-alt))
            assert abs(value-alt)<1e-10 and value<previous and derivative(a)<0
            previous=value
            points+=1
    return dict(independent_quadratures=points,tolerance='1e-10')

if __name__=='__main__':
    rng=Random(49750)
    cases=[(3,x) for x in range(256)]+[(4,rng.randrange(1<<16)) for _ in range(512)]
    eq=sum(reflect(x,n) for n,x in cases)
    data=dict(verified=True,reflection_tests=len(cases),equality_cases=eq,continuous=continuous())
    (Path(__file__).parent/'erasure-reflection.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
    print(json.dumps(data))
