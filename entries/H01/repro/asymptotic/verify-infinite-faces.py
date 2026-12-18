"""Independently evaluate the four-label root from its sets, then check exact one-sided slopes."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path

Q=(F(1,2),F(1,2),F(1,4),F(1,3))
BRANCH=({0,1},{1,2},{0,3})


def roots(prior,steps):
    root=sum(prior)
    terminal=list(prior)
    yield root
    for _ in range(steps):
        options=[]
        for i,q in enumerate(Q):
            surviving=sum(z for z,s in zip(terminal,BRANCH) if i not in s)
            options.append(q*root+(1-q)*surviving)
        root=min(options)
        terminal=[a*min(Q[i] for i in s) for a,s in zip(terminal,BRANCH)]
        yield root


def limit_value(x, y):
    if not x or not y:
        return F(1)
    total=F(1)
    while y<x:
        total+=y
        x/=2
        y*=F(2,3)
    return total+2*x


def check():
    budgets=priors=exact_slow=0
    for a in range(25):
        for b in range(25-a):
            h,x=F(a,24),F(b,24);y=1-h-x
            priors+=1
            slow=F(1)
            for t,value in enumerate(roots((h,x,y),44)):
                L=F(1,2)**t;M=F(2,3)**t
                normalized=value*2**t
                assert normalized<=min(2-h,L+3*h*(1-L)+9*y*(M-L))
                if h>F(3,4):
                    assert normalized==slow
                    assert 0<=limit_value(x,y)-slow<=2*x*L
                    exact_slow+=1
                if (h,x,y)==(F(1,2),F(1,4),F(1,4)):
                    assert normalized==(3-L)/2
                slow+=min(x*L,y*M)
                budgets+=1
    def coordinate(t):
        r=F(4,3)**t
        return F(1,8)*r/(1+r)
    def val(x):return limit_value(x,F(1,8)-x)
    for t in range(60):
        m=coordinate(t);l=(m+coordinate(t-1))/2;r=(m+coordinate(t+1))/2
        left=(val(m)-val(l))/(m-l);right=(val(r)-val(m))/(r-m)
        assert left-right==F(1,2)**t+F(2,3)**t
    return dict(verified=True,priors=priors,finite_comparisons=budgets,
                slow_only_equalities=exact_slow,strict_kinks_checked=60,worst_leading_coefficient='3/2')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--write',type=Path)
    args=p.parse_args(); result=check()
    if args.write:args.write.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))
