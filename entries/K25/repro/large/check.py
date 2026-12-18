"""Exact checks for the large-mass comparison. No third-party modules."""
from fractions import Fraction as Q
from itertools import product

def mat(r,w,s,u,h):
    assert r*w==s*u and min(r,w,s,u)>=0
    return [[r if i<2 and j<2 else s if i<2 and j==h else u if i==h and j<2 else w if i==j==h else 0 for j in range(4)] for i in range(4)]

def slope(tau,atoms):
    assert sum(m for a,m in atoms)==Q(1,2)
    s0=2*tau-sum((a+1/a)*m for a,m in atoms)
    assert s0>=0
    blocks=[]
    for h in [2,3]:
        for a,m in atoms:
            for d in [a,1/a]:blocks.append(mat(m/2,m/2,d*m/2,m/(2*d),h))
        blocks.extend((mat(0,Q(1,4),s0/2,0,h),mat(0,Q(1,4),0,s0/2,h)))
    return blocks,s0

def alternative(tau):
    L=[[Q(1,2) if j<2 and i<2 else tau/2 if i<2 else 0 for j in range(4)] for i in range(4)]
    blocks=[L,list(zip(*L))]
    for h in [2,3]:
        blocks.extend((mat(0,Q(1,2),tau/2,0,h),mat(0,Q(1,2),0,tau/2,h)))
    return blocks

def check(blocks,tau):
    for i,j in product(range(4),repeat=2):
        assert sum(B[i][j] for B in blocks)==(1 if max(i,j)<2 or i==j else 0 if min(i,j)>=2 else tau)
    for B in blocks:
        for i,j,k,l in product(range(4),repeat=4):assert B[i][j]*B[k][l]==B[i][l]*B[k][j]

def evaluate(blocks,U,V):
    return sum(abs(sum(U[i]*V[j]*B[i][j] for i,j in product(range(4),repeat=2))) for B in blocks)

def den(tau,U,V):
    return (abs(U[0]*V[0]+U[1]*V[1]+U[2]*V[2])+abs(U[0]*V[1]+U[1]*V[0]+U[3]*V[3])
            +tau*sum(abs(U[i]*V[j]) for i,j in product(range(4),repeat=2) if (i<2)!=(j<2)))

def scorecheck(tau,blocks,method):
    check(blocks,tau)
    scores=list(product((-1,0,1),repeat=4))+[(9,-3,5,11),(-7,8,-23,-5)]
    for U,V in product(scores,repeat=2):
        A=evaluate(blocks,U,V);D=den(tau,U,V)
        if method=='alternative':
            z=max(0,2*tau*A-tau*D)
            assert z*z<=(tau*tau+1)*D*D
        else:
            assert (tau*A)**2<=(tau*tau+Q(1,4))*D*D
    return len(scores)**2

def main():
    n=0
    for tau in [Q(8,5),Q(2)]:
        blocks,s0=slope(tau,[(Q(1),Q(1,2))])
        n+=scorecheck(tau,blocks,'slope')
    for tau in [Q(4),Q(12)]:
        n+=scorecheck(tau,alternative(tau),'alternative')
    m=0
    for tau in [Q(2),Q(4),Q(10)]:
        atoms=[(Q(1,3),Q(1,10)),(Q(1,2),Q(2,10)),(Q(3,4),Q(2,10))]
        blocks,s0=slope(tau,atoms);check(blocks,tau)
        for i in range(1,101):
            t=Q(i,100)
            value=max(evaluate(blocks,[1,0,e*v,0],[-1,0,e/v,0]) for e in (-1,1) for v in (t,1/t))/(t+1/t)-tau
            g=sum(min(a,(a+1/a)*t*t/(1+t*t))*w for a,w in atoms)
            assert value==(t/2+max(0,t/2-s0*t*t))/(1+t*t)-g
            m+=1
    for i in range(14,24):
        b=Q(i,100)
        S=(1/b-b)/4
        tau=1/(2*b)-b/8
        T=tau+b/4
        assert S>=1 and T*T-tau*tau==Q(1,4)
        s0=2*tau-S
        assert s0==3/(4*b)
        for j in range(1,101):
            t=Q(j,100)
            if t<=b: L=S*t*t/(1+t*t)
            else: L=(t-b)/4+(1/t-t)/4*t*t/(1+t*t)
            f=t/(2*(1+t*t))
            assert f-L+max(0,t/2-s0*t*t)/(1+t*t)<=b/4
            if t>=b: assert f-L==b/4
            m+=1
    print("PASS",n,"score pairs;",m,"slope and cancellation identities")
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    main()
