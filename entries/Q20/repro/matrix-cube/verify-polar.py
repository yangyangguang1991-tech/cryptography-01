"""Check the covariance proof on rational vector data, including biased and singular vertex laws."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import numpy as np


def dot(left, right):
    return sum(a*b for a,b in zip(left,right))


def audit():
    orthogonal = rational_fields = edges = singular = nonmatching = sharp = 0
    for k in range(2,9):
        e = tuple(tuple(F(i==j) for j in range(k)) for i in range(k))
        pool = [(1,0),(0,1),(F(3,5),F(4,5)),(F(-7,25),F(24,25)),(-1,0),(F(5,13),F(-12,13)),(0,-1),(F(-4,5),F(3,5))]
        for v in (e, tuple(tuple(map(F,w)) for w in pool[:k])):
            d=len(v[0])
            s=[[(-1)**((x.bit_count()-((x>>i)&1))%2) for i in range(k)] for x in range(2**k)]
            vtot=[tuple(sum(row[i]*v[i][j] for i in range(k)) for j in range(d)) for row in s]
            for kind in ('matched','unequal','singular','single'):
                if kind=='matched':
                    mass=[(k+2)**2-dot(w,w) for w in vtot]
                    moment=[tuple(2*a for a in w) for w in vtot]
                else:
                    mass=[F((1+(x*17+3)%11) if kind=='unequal' or (kind=='singular' and x<3) or (kind=='single' and x==0) else 0) for x in range(2**k)]
                    moment=[tuple(m*F(5,7)*a for a in v[(x*13+2)%k]) for x,m in enumerate(mass)]
                total=sum(mass)
                mass=[F(m,total) for m in mass]
                moment=[tuple(a/total for a in row) for row in moment]
                assert all(dot(u,u)<=a*a for u,a in zip(moment,mass))
                z=[[mass[x]+s[x][i]*dot(v[i],moment[x]) for i in range(k)] for x in range(2**k)]
                matched=all(z[x][i]==z[x^(1<<i)][i] for x in range(2**k) for i in range(k))
                A=sum(sum(row) for row in z)-k
                if matched:
                    assert A<=0 or A*A<=k
                    edges+=k*2**(k-1)
                else:
                    nonmatching+=1
                if kind=='matched':assert matched
                signs=np.asarray(s,dtype=float)
                alpha=np.asarray(mass,dtype=float)
                C=(signs.T*alpha)@signs
                vals,Q=np.linalg.eigh(C)
                if vals.min()<1e-10:
                    singular+=1
                    eta=0.002
                    C=(1-eta)*C+eta*np.eye(k)
                    alpha=(1-eta)*alpha+eta/len(alpha)
                    z0=(1-eta)*np.array(z,dtype=float)+eta/len(z)
                    m=(1-eta)*np.array(moment,dtype=float)
                    vals,Q=np.linalg.eigh(C)
                else:
                    m=np.array(moment,dtype=float)
                    z0=np.array(z,dtype=float)
                R=(Q*(1/np.sqrt(vals)))@Q.T
                B=R/np.diag(R)
                H=signs.T@m@np.asarray(v,dtype=float).T
                E=sum((np.sqrt(z0[x,i])-np.sqrt(z0[x^(1<<i),i]))**2/2 for x in range(len(z0)) for i in range(k) if not (x>>i)&1)
                g=k-np.sum(B*C)
                f=signs*(signs@(B-np.eye(k)))
                assert abs(np.trace(H)-(np.sum(B*H)-g-np.sum(f*z0)))<2e-10
                assert np.sum(alpha[:,None]*f*f)<=g+2e-10 and np.sum(B*H)<=np.sqrt(k)+2e-10
                assert np.trace(H)<=np.sqrt(k)+2*E+2e-10
                rational_fields+=1
            if v==e:
                orthogonal+=1
                # For the advertised lower bound, sqrt(k)*u is the signed sum.
                assert all(dot(w,w)==k and all(dot(v[i],w)*s[x][i]==1 for i in range(k)) for x,w in enumerate(vtot))
                sharp+=k*2**(k-1)
    return dict(verified=True,rational_fields=rational_fields,matched_edges=edges,
                unequal_fields=nonmatching,singular_covariances=singular,orthogonal_menus=orthogonal,
                sharp_edges=sharp)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',type=Path)
    args=parser.parse_args()
    result=audit()
    if args.write:
        args.write.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))
