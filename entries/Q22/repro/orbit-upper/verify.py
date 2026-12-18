"""Exact rational verification with integer arithmetic. Requires Python 3.10+."""
from mobius import entry, objective,setup,entries
from fractions import Fraction
from collections import Counter
import json,sys

def verify(filename):
    with open(filename,encoding='utf-8-sig') as f:
        cfg,scale,factors=json.load(f)
    assert type(scale) is int and scale>0
    blocks=setup(*cfg)
    assert len(blocks)==len(factors)
    for (d,block),X in zip(blocks,factors):
        assert len(block)==len(X) and all(len(y)==len(X[0]) for y in X)
        assert all(type(x) is int for r in X for x in r)
    delta=Counter()
    residual=Counter({w:v*scale**2 for w,v in objective().items()})
    for k,i,j,terms in entries(blocks):
        d,block=blocks[k]
        gram=sum(u*v for u,v in zip(factors[k][i],factors[k][j]))
        gram*=1 if i==j else 2
        for w,v in terms.items():residual[w]+=v*gram
        if d<cfg[0]:
            shared=entry(block[i],block[j],d,True)
            for w in terms.keys() | shared.keys():
                delta[w]+=gram*(cfg[0]-d)*(shared.get(w,0)-terms.get(w,0))
    base=Fraction(residual[()],4*scale**2)
    err=Fraction(sum(abs(v) for w,v in residual.items() if w),4*scale**2)
    finite=Fraction(delta[()]+sum(abs(v) for w,v in delta.items() if w),4*scale**2)
    print(filename,cfg,'base',base,'residual',err)
    print('upper',base+err,'correction',finite)
    return base+err,finite
if __name__=='__main__':
    for filename in sys.argv[1:] or ['fine4.json']:
        p,j=verify(filename)
        if filename=='fine4.json':
            assert p==Fraction(10877169575227983043199,2*10**22)
            assert j==Fraction(1377675194876360269583731,2*10**22)
            assert p<Fraction(543858479,10**9) and j<69

