"""Exact scalar and table checks for the cubic measurement lemma.
No external packages. This does not replace the full integer calculation.
"""
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path

def lemma(x,y):
    # Test the polynomial identities on an interpolation grid.
    # Each displayed identity has degree <= 8 in either variable.
    assert (1-x/2)**2+x*(1-x/8)**2==1+x**3/64
    assert (1+x**2/32)**2-1-x**3/64==x**2*(x-8)**2/1024
    R=x*x+y*y
    a=(1-x/2)*(1-y/2)
    b=1-x/2-y/8
    c=1-x/8-y/2
    d=1-x/8-y/8
    n=a*a+y*b*b+x*c*c+x*y*d*d
    assert n==1+(x**3+y**3-8*x*y*(x+y)+x*y*(R+6*x*y))/64
    e=y*((1-x/2)*(1-y/8)-b)**2+x*((1-x/8)*(1-y/2)-c)**2+x*y*((1-x/8)*(1-y/8)-d)**2
    assert e==x*x*y*y*(x*y+16*(x+y))/4096
    assert 2+x**3-3*x==(x-1)**2*(x+2)
    assert 1+2*x**3-3*x**2==(x-1)**2*(2*x+1)

def check():
    for i in range(9):
        for j in range(9):lemma(Q(i),Q(j))
    assert Q(1,32)+Q(1,320)+Q(23,4096)<Q(1,25)
    assert (Q(63,200)-Q(1,32))**2>Q(2,25)
    assert Q(63,200)+Q(1,8)==Q(11,25)
    base=Path(__file__).resolve().parent
    data=[l.split()[0] for l in (base/'state.dat').read_text().splitlines()]
    assert len(set(data))==8500
    assert all(''.join(sorted(s[1:]))==s[1:] for s in data)
    assert dict(Counter(len(s)-1 for s in data))==dict(enumerate([6,70,468,1420,3412,2386,738]))
    rot=[l.split() for l in (base/'rot.dat').read_text().splitlines()]
    assert len(rot)==1212
    for side,d,w,a,i,j,re,im in rot:
        allowed=['d'+str(k) for k in range(4-int(side))]
        allowed += [tag+str(k) for k in range(2+int(side)) for tag in 'xy']
        assert w in allowed
    print('Cubic polynomial identities, rational constants and physical tables passed.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    check()
