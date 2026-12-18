"""Independent rational checks of the reduced-degree testing comparison."""
from itertools import product,combinations
from math import comb,prod
from fractions import Fraction as Q
def prob(m,i,z):return comb(m,i)*z**i*(1-z)**(m-i)
def ev(b,z):return sum(a*prob(len(b)-1,i,z) for i,a in enumerate(b))
def odds(z):return z/(1-z)
def T(k,L,x,y):
    return sum((-1)**i*comb(L+i-1,i)*x**j*y**(k-i-j)
               for i in range(k+1) for j in range(k-i+1))
def support(m,d,h,p,r):
    L=m-d;u=odds(p);v=odds(r)
    coef=[Q(0)]*(m+1)
    mult=r**h*(1-r)**(d-h)
    for i in range(h):
        coef[i]=-comb(m,i)*mult*(1/u-1/v)*T(h-1-i,L,1/u,1/v)
    for i in range(h+L+1,m+1):
        coef[i]=comb(m,i)*mult*(v-u)*T(i-h-L-1,L,u,v)
    lam=prob(d,h,r)/prob(d,h,p)
    for j in range(d+1):
        b=[Q(comb(i,j)*comb(m-i,d-j),comb(m,d)) for i in range(m+1)]
        assert sum(x*y for x,y in zip(b,coef))==prob(d,j,r)-lam*prob(d,j,p)
    same=all(x<=0 for x in coef[:h]) and all(x>=0 for x in coef[h+L+1:])
    if L==1 and p>=Q(1,2):
        D=2*(h//2)
        assert same==((1-p)/u**D-(1-r)/v**D>=r-p)
    return same,lam
def vertices(m,d):
    # The degree-m Bernstein vector is polynomial on the grid in i
    # by the factorial moment formula for Bin(m,z).
    result=set()
    for nodes in combinations(range(m+1),d+1):
        M=[[prod(Q(i-j,t-j) for j in nodes if j!=t) for t in nodes]
           for i in range(m+1)]
        for bits in product((0,1),repeat=d+1):
            b=tuple(sum(x*y for x,y in zip(row,bits)) for row in M)
            if min(b)>=0 and max(b)<=1:result.add(b)
    return sorted(result)
def test():
    ct=vt=ft=0
    for m in range(1,10):
        for d in range(m):
            V=vertices(m,d) if m<=6 else []
            vt+=len(V)
            for i,j in [(1,4),(2,3),(3,5),(3,4),(3,7),(4,5),(4,6),(4,7),(5,7),(6,7)]:
                p,r=Q(i,8),Q(j,8)
                pairs=[(ev(b,p),ev(b,r)) for b in V]
                for h in range(d+1):
                    same,lam=support(m,d,h,p,r)
                    ct+=1
                    if V:
                        best=max(b-lam*a for a,b in pairs)
                        ref=sum(max(Q(0),prob(d,k,r)-lam*prob(d,k,p)) for k in range(d+1))
                        assert best>=ref and same==(best==ref),(m,d,p,r,h,best,ref)
                        ft+=1
    p=Q(3,4);r=Q(99,100)
    assert ev([1,0,0,1],p)==Q(7,16)
    assert ev([1,0,0,1],r)==Q(9703,10000)
    assert Q(7,16)*(r/p)**2<Q(77,100)
    print('exact coefficient cases',ct,'vertices',vt,'support comparisons',ft)
if __name__=='__main__':test()
