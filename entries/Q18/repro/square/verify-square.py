"""Check weighted SOS identities, exact physical sharpness compression, and nonuniform game examples."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from math import isqrt,sqrt
from pathlib import Path
import json
import numpy as np


def paulis(k):
    sx=np.array([[0,1],[1,0]],complex)
    sy=np.array([[0,-1j],[1j,0]],complex)
    sz=np.diag([1.,-1.])
    n=k//2
    result=[]
    for i in range(k):
        x=np.ones((1,1),complex)
        for j in range(n):
            factor=sz if j<i//2 else (sx,sy)[i%2] if j==i//2 else np.eye(2)
            x=np.kron(x,factor)
        result.append(x)
    return result


def row(actual):
    return np.concatenate(actual,axis=1)


def integer_parts(x):
    return np.rint(x.real).astype(np.int64),np.rint(x.imag).astype(np.int64)


def mul(x,y):
    return x[0]@y[0]-x[1]@y[1],x[0]@y[1]+x[1]@y[0]


def physical_square(k):
    g=paulis(k)
    dim=len(g[0])
    ident=np.eye(dim,dtype=int)
    # Bob first in this computational basis, followed by the referee. Charlie always outputs +1.
    v=np.zeros((k,k+1),dtype=int)
    for i in range(k):
        v[i,0]=99
        v[i,i+1]=20
    q=sum(np.outer(w,w) for w in v)
    qfull=np.kron(q,ident)
    y=sum(-np.kron(np.outer(w,w),z) for w,z in zip(v,g))
    y2=mul(integer_parts(y),integer_parts(y))
    yy=(y2[0]-qfull@qfull,y2[1])
    a=row(g)
    d=row([ident]*k)
    m=integer_parts(a.conj().T@a-d.T@d)
    for part,target in zip(yy,m):
        assert np.array_equal(part[dim:,dim:],400*9801*target)
    assert np.array_equal(qfull[dim:,dim:],400*np.eye(k*dim,dtype=int))
    cube=mul(mul(m,m),m)
    for part,target in zip(cube,m):
        assert np.array_equal(part,k*(k-1)*target)
    assert np.count_nonzero(m[0])+np.count_nonzero(m[1])>0 and np.trace(m[0])==0
    return k*dim


def reflect(rng,n):
    q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    signs=rng.choice([-1,1],n)
    return (q*signs)@q.conj().T


def maxe(a):
    return float(np.linalg.eigvalsh((a+a.conj().T)/2)[-1])


def norm(a):
    return np.linalg.norm(a,ord='fro')


def direct_checks():
    rng=np.random.default_rng(450719)
    cases=games=outside=0
    for k in (2,3,4,5,6,7,8,9):
        g=paulis(k)
        d=len(g[0])
        eye=np.eye(4*d)
        for _ in range(4):
            bob=[np.kron(np.kron(np.eye(d),reflect(rng,2)),np.eye(2)) for _ in g]
            charlie=[np.kron(np.kron(np.eye(d),np.eye(2)),reflect(rng,2)) for _ in g]
            gi=[np.kron(x,np.eye(4)) for x in g]
            qi=[(eye-b@c)/2 for b,c in zip(bob,charlie)]
            pi=[eye-q for q in qi]
            xi=[gg@(b+c)/2 for gg,b,c in zip(gi,bob,charlie)]
            yi=[gg@(b-c)/2 for gg,b,c in zip(gi,bob,charlie)]
            for aw in ([1]*k,list(range(1,k+1)),[99]+[1]*(k-1)):
                a=np.array(aw)/sum(aw)
                s=sum(a);r2=a@a;lam=sqrt(s*s-r2)
                q=sum(t*m for t,m in zip(a,qi))
                x=sum(t*m for t,m in zip(a,xi))
                y=sum(t*m for t,m in zip(a,yi))
                rhs=lam*sum(t*m for t,m in zip(a,pi))
                for i in range(k):
                    for j in range(i):
                        pair=xi[i]+xi[j]
                        rhs+=a[i]*a[j]*(pair@pair)
                lhs=y@y-(lam+s)*(q-lam*eye)
                assert norm(lhs-rhs)<1e-9 and maxe(-rhs)<1e-9
                assert maxe(y@y-q@q-lam*q)<1e-9
                for theta in (0.,0.125,1.75,12.):
                    bound=((1-theta)*s+sqrt((1+theta)**2*s*s-4*theta*r2))/2
                    assert maxe(y@y-theta*q@q-bound*q)<1e-9
                    # Rise of the exact row spectrum from the two explicit Gram matrices.
                    base=row([sqrt(t)*gg for t,gg in zip(a,g)])
                    plain=row([sqrt(t)*np.eye(len(g[0])) for t in a])
                    assert abs(maxe(base.conj().T@base-theta*plain.conj().T@plain)-bound)<1e-9
                r=sqrt(r2)
                b=a/(r+a)
                status=(sum(b)**2-b@b)<=4+1e-13
                if status:
                    assert maxe(x@x-(r*eye+q)@(r*eye+q))<1e-9
                    assert maxe(x-q)<=r+1e-9
                    lambda0=sqrt(max(0.,sum(b)**2-b@b))/2
                    alpha=max(0.,1-lambda0)*(r+min(a))/(r+1)
                    assert maxe(x-(1-alpha)*q)<=r+1e-9
                    games+=1
                else:outside+=1
                cases+=1
    return cases,games,outside


def main():
    parser=ArgumentParser()
    parser.add_argument('--write',type=Path,required=True)
    args=parser.parse_args()
    dims=[physical_square(k) for k in (2,3,5,8,9)]
    # At K=9 the physical Rayleigh ratio exceeds the required 8, using rational arithmetic.
    t=F(99**2,101**2)
    assert t*t*9*8>64
    # For unnormalized unit weights, compare K(K-1) with 4(K+1+2 sqrt K) by integers.
    inrange=[]
    for k in range(1,2001):
        h=k*(k-1)-4*(k+1)
        ok=h<=0 or h*h<=64*k
        if ok:inrange.append(k)
    assert inrange==list(range(1,9))
    cases,games,outside=direct_checks()
    out=dict(verified=True,integer_compression_keys=[2,3,5,8,9],integer_compression_dimensions=dims,
             exact_nine_key_witness='(9801/10201)^2 * 72 > 64',weighted_operator_identities=cases,
             game_matrices_inside_criterion=games,game_matrices_outside_criterion=outside,
             uniform_integer_comparisons=2000,additional_square_weights=4*cases)
    args.write.write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print(json.dumps(out))

if __name__=='__main__':
    main()
