"""Check extremizers by enumeration and certify threshold brackets in real quadratic fields."""
from argparse import ArgumentParser
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
from pathlib import Path
import json
getcontext().prec=75
def partitions(n,largest):
    if not n:
        yield ()
    for a in range(min(n,largest),0,-1):
        for rest in partitions(n-a,a):
            yield (a,)+rest
def direct(xs):
    vals=[x/(1+x) for x in xs]
    return 2*sum((a*b for i,a in enumerate(vals) for b in vals[:i]),D(0))
def spiked(bound,r):
    L=1/r; m=D(bound)
    s=(L+max(D(0),(m-1)*(m-L*L)).sqrt())/m
    q=(L-s)/(m-1)
    x,y=s/(1+s),q/(1+q)
    return 2*(m-1)*x*y+(m-1)*(m-2)*y*y
def atom_value(bound,u):
    v=(1-u)/(bound-1); r=(u*u+(bound-1)*v*v).sqrt()
    x,y=u/(r+u),v/(r+v)
    return 2*(bound-1)*x*y+(bound-1)*(bound-2)*y*y
def certified_sign(bound,u):
    # 4 minus the criterion after multiplying by three strictly positive denominator factors.
    n=bound-1;v=(1-u)/n; rad=u*u+n*v*v
    def mul(x,y):return x[0]*y[0]+x[1]*y[1]*rad,x[0]*y[1]+x[1]*y[0]
    a,b=mul((u,1),mul((v,1),(v,1)))
    a=4*a-2*n*u*v*v-n*(n-1)*v*v*u
    b=4*b-2*n*u*v-n*(n-1)*v*v
    def sign(x):return (x>0)-(x<0)
    if a*b>=0:return sign(a+b)
    return sign(a)*sign(a*a-b*b*rad)
def main():
    pa=ArgumentParser();pa.add_argument('--write',type=Path,required=True);args=pa.parse_args()
    tol=D('1e-64'); count=0;maxparts=0
    for n in range(1,22):
        for vec in partitions(n,n):
            p=[D(z)/D(n) for z in vec];r=sum(x*x for x in p).sqrt();L=1/r
            actual=direct([x/r for x in p]);assert actual<=L*(L-1)+tol
            for m in sorted(set([max(2,len(p)),max(9,len(p)+2),len(p)+10])):
                assert actual<=spiked(m,r)+tol
                assert actual<=atom_value(m,max(p))+tol
                if len(p)==m and len(set(p[1:]))<=1:
                    assert abs(actual-spiked(m,r))<=tol and abs(actual-atom_value(m,max(p)))<=tol
                count+=1;maxparts=max(maxparts,m)
    # Integer dyad/decimal grid, quadratic signs without a floating-point square root.
    brackets={};den=10**9
    for m in (9,10,16,32,64,128,1000,10**6):
        low=(den+m-1)//m;high=den
        assert certified_sign(m,Q(low,den))<0 and certified_sign(m,Q(1))>0
        while high-low>1:
            middle=(low+high)//2
            if certified_sign(m,Q(middle,den))>=0:high=middle
            else:low=middle
        assert certified_sign(m,Q(low,den))<0<=certified_sign(m,Q(high,den))
        brackets[str(m)]=[low,high]
    limit=(D(17).sqrt()-1)/8
    assert abs(4*limit*limit+limit-1)<tol
    # Fixed collision and fixed atom approach their support-free supremum from below.
    for r in (D('0.25'),D('0.375'),D('0.4'),D('0.75')):
        target=(1/r)*(1/r-1)
        for get in (spiked,atom_value):
            values=[get(m,r) for m in (100,1000,10000,10**8)]
            assert all(a<b<=target for a,b in zip(values,values[1:]))
            assert target-values[-1]<D('0.00001')
    data=dict(verified=True,partition_support_checks=count,largest_enumerated_support=maxparts,
              exact_max_atom_threshold_numerators=brackets,threshold_denominator=den,
              collision_norm_threshold='(sqrt(17)-1)/8',collision_probability_threshold='(9-sqrt(17))/32')
    args.write.write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
    print(json.dumps(data))
if __name__=='__main__':main()
