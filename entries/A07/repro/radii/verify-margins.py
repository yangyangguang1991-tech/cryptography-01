"""A second, radial construction checks the noise-radius scale and majority asymptotics."""
from fractions import Fraction as Q
from math import asin,comb,isqrt,log,pi,sqrt
from pathlib import Path
import json


def atan_bracket(d):
    terms=[Q((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(24)]
    value=sum(terms)
    return value,value+Q(1,49*d**49)


def pi_bracket():
    a,b=atan_bracket(5);c,d=atan_bracket(239)
    return 16*a-4*d,16*b-4*c


def tail_record(n,pi_low,pi_high):
    h=n//2;N=1<<n;central=comb(n-1,h)
    # Squaring the total first-degree coefficient and dividing by n N^2 gives W1.
    lower=2*n*N*N/pi_high;upper=2*n*N*N/pi_low
    below=isqrt(lower.numerator//lower.denominator)
    above=isqrt(upper.numerator//upper.denominator)+1
    mass=moment=0;count=1;prior=2*n*central
    for j in range(h+1):
        mass+=count;moment+=(n-2*j)*count
        total=2*n*central-4*moment
        if 0<=total<=below:
            assert prior>=above
            mu=Q(2*mass,N)
            return dict(n=n,extreme_minority_count=j,scaled_distance=round(n*sqrt(log(n))*float(mu),9),
                        W1_below_two_over_pi=True,previous_full_layer_above=True)
        prior=total;count=count*(n-j)//(j+1)
    raise AssertionError(n)


def gap(n,rho):
    h=n//2;b=comb(2*h,h)/4**h;mass=n*b*b
    power=rho;value=mass*power
    for j in range(h):
        mass*=((2*j+1)**2*(2*(h-j)))/((2*j+2)*(2*j+3)*(2*(h-j)-1))
        power*=rho*rho;value+=mass*power
        if power<1e-24:break
    return n*(value-2*asin(rho)/pi)


def run():
    lo,hi=pi_bracket()
    tails=[tail_record(n,lo,hi) for n in (127,511,2047,8191,32767)]
    checks=[]
    for rho in (.25,.5,.75):
        limit=rho/(pi*sqrt(1-rho*rho));numbers=[gap(n,rho) for n in (63,255,1023,4095)]
        assert abs(numbers[-1]/limit-1)<.002
        checks.append(dict(rho=rho,dimensions=[63,255,1023,4095],scaled_majority_gaps=[round(x,9) for x in numbers],
                           predicted_limit=round(limit,9)))
    return dict(radial_tail_examples=tails,limiting_scaled_radius=round(1/(8*sqrt(pi)),9),fixed_noise_checks=checks)


if __name__=='__main__':
    info=run();Path(__file__).with_name('margin-evidence.json').write_text(json.dumps(info,indent=2)+'\n',encoding='utf8')
    print(json.dumps(info),flush=True)
