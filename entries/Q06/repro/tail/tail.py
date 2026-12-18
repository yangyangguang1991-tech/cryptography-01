"""Certificate for all integer score comparisons, relative to p_n plus 1e-23."""
from fractions import Fraction as Q
from pathlib import Path
import json
from math import isqrt
def witness(k):
    obj=json.loads(Path(__file__).with_name(f'raw{k}.json').read_bytes())
    D=obj['D']; assert k==obj['K'] and D>0
    t={tuple(map(tuple,w)):Q(a,D) for w,a in zip(obj['keys'],obj['nums'],strict=True)}
    A=2*k*t[(('b',0),)]
    d=k*(1-t[(('b',0),('c',0))])
    return A,d
def comparisons():
    eps=Q(1,10**23)
    for k in range(71,86):
        A,d=witness(k)
        z=A-d-4*k*eps
        assert z>0 and z*z>4*k
        print('direct',k,'lower gap in units of 10^(-25)',(A-d-Q(2*isqrt(k*10**80)+2,10**40))*10**25//(4*k))
    for k,lo,hi in [(100,86,131),(177,132,276)]:
        A,d=witness(k)
        assert d>0 and A>d
        z=(A-d)/k-4*eps
        assert z>0 and lo*z*z>4
        w=d+4*hi*eps
        h=A*A-4*k-w*w
        assert h>0 and h*h>16*w*w*hi
        cut=((A*A-4*k-d*d)/(4*d))**2
        assert hi<cut<hi+1
        print('endpoints',k,lo,hi,'A',A,'d',d,'cut',float(cut))
    assert 257*(Q(1,16)-2*eps)**2>1
    print('PASS')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    comparisons()
