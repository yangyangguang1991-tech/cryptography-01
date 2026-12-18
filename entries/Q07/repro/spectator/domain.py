"""Exact tensor Bernstein test, with optional numerical cross-check.
Run python -B domain.py on the accompanying output logs.
Rebuild the exact coefficients by redirecting python -B -u box.py to box.log.
Rebuild the floating cross-check similarly with orthobox.py.
"""
from pathlib import Path
from math import comb
from fractions import Fraction as F
import sys

def read(file):
    data=Path(__file__).with_name(file).read_bytes()
    codec='utf-16' if data[:2] in [b'\xff\xfe',b'\xfe\xff'] else 'utf-8-sig'
    return [l.split() for l in data.decode(codec).splitlines() if l.strip()]

def blossom(x,j):
    # Endpoints x/4, (x+1)/4.  Entry d is 12*4**4 times the
    # Bernstein coefficient at index j of degree-d power, raised to 4.
    out=[]
    for d in range(5):
        num=sum(comb(j,i)*comb(4-j,d-i)*(x+1)**i*x**(d-i)
                for i in range(d+1))
        out.append(num*(12//comb(4,d))*4**(4-d))
    return out

def coefficients():
    z=read('box.log')
    W,=[int(v[1]) for v in z if v[0]=='W']
    p={(int(v[0]),int(v[1])):int(v[2]) for v in z
       if len(v)==3 and v[0].isdigit() and v[1].isdigit()}
    assert len(p)==12 and W>0
    return W,p

def run(W,p):
    D=32*W
    rounded=[537157041508,149011602,-109385330,-259424,1348138,
             124150453,91965223,-86561,-105980884,-67441,-207860,1262115]
    assert all(2*abs(10**12*p[k]-v*D)<D for k,v in zip(sorted(p),rounded,strict=True))
    lower=sum(v*(-1 if sum(k)==4 else 1) for k,v in p.items())
    upper=sum(p.values())
    assert 537303571033396*D < 10**15*lower <= 10**15*upper < 537308791538787*D
    xs=[(x,j,blossom(x,j)) for x in range(-20,20) for j in range(5)]
    val,x,y,i,j=max((sum(c*v[a]*w[b] for (a,b),c in p.items()),x,y,i,j)
               for x,i,v in xs for y,j,w in xs)
    den=D*(12*4**4)**2
    print('Maximum',x,y,i,j,'ceil(1e15 times upper bound)',-((-10**15*val)//den))
    print('Certified score <=',float(F(val,den)))
    assert 179*(2*val-den)**2<den**2
    assert 10**15*val<537312762906904*den
    assert 10**6*val<537313*den
    assert 179*(2*537313-10**6)**2<10**12
    if '--compare' in sys.argv:
        raw={(int(v[0]),int(v[1])):float(v[2]) for v in read('orthobox.log')
             if len(v)==3 and v[0].isdigit() and v[1].isdigit()}
        assert set(raw)==set(p)
        err=max(abs(raw[k]-float(F(c,D))) for k,c in p.items())
        print('max absolute coefficient error',err)
        assert err<1e-12
    print('PASS')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('run without optimization')
    run(*coefficients())
