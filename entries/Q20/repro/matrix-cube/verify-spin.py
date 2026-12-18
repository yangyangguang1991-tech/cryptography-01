"""Exact finite edge certificates and independent deterministic angle integration."""
import argparse
from fractions import Fraction as F
from itertools import product
from math import cos,exp,lgamma,log,pi,sin,sqrt
from pathlib import Path
import json
import numpy as np


def star():
    checks=0
    for n in range(2,9):
        t=[F(i,n*(n+1)//2) for i in range(1,n+1)]
        lam=1/sum(x/(1+x) for x in t)
        p=[lam*x/(1+x) for x in t]
        for raw in (0,1,(1<<n)-1,((1<<n)-1)//3):
            opened={}; value={}
            for x in range(1<<n):
                opened[x]=[
                    i for i in range(n) if ((x.bit_count()-((x>>i)&1)+(raw>>i&1))%2)==0]
                value[x]=sum(t[i] for i in opened[x])
            for x,S in opened.items():
                assert sum(p[i]*(value[x]+value[x^(1<<i)]) for i in S)==lam*value[x]
                checks+=1
    return checks


def axes():
    count=0
    for t,parts in [(2,(1,3)),(3,(2,3,4)),(4,(1,2,3,10)),(5,(2,4,7,12)),
                    (8,(1,3,8,16,36)),(10,(1,2,3,4,90))]:
        K=sum(parts);L=2*t;assert K==t*t
        rows=[]
        for n in parts:
            group=[]
            for j in range(n+1):
                if n>=L:
                    group.append((F(n+1),F(0)));continue
                c=F(L-n,2)
                a=F((L+1)*j,c+j);b=F((L+1)*(n-j),c+n-j)
                h=(a+b)/2;v=(a-b)/2
                assert L*(h-n)+v*v<=n
                group.append((h,v))
            rows.append(set(group))
        for vals in product(*rows):
            h=sum(a for a,b in vals); norm2=sum(b*b for a,b in vals)
            assert h<=K+t and (K+t-h)**2>=norm2
            count+=1
    return count


def frames():
    d=8;K=2*d;L=8;count=0
    for h in ((1,)*8,(1,2,1,2,1,2,1,2),(1,2,3,4,3,2,1,0)):
        h2=sum(x*x for x in h)
        basis=[tuple(F(i==j) for j in range(d)) for i in range(d)]
        V=basis+[tuple(F(i==j)-F(2*h[i]*h[j],h2) for j in range(d)) for i in range(d)]
        assert all(sum(row[i]*row[j] for row in V)==2*int(i==j)
                   for i in range(d) for j in range(d))
        for x in [0,(1<<K)-1]+[(12345+22427*j)%65536 for j in range(110)]:
            W=[tuple((-1)**((x>>i)&1)*z for z in v) for i,v in enumerate(V)]
            total=list(map(sum,zip(*W)))
            z=[sum(a*b for a,b in zip(w,total)) for w in W]
            f=[L+u for u in z]
            assert min(f)>0
            for i,fi in enumerate(f):
                assert fi+L+sum(a*(2*a-b) for a,b in zip(W[i],total))==2*(L+1)
            h0=sum(F(L+1,fi) for fi in f)
            M=[sum(w[j]/fi for w,fi in zip(W,f)) for j in range(d)]
            scale=K+4-h0
            assert scale>=0 and scale*scale>=(L+1)**2*sum(v*v for v in M)
            count+=1
    return count


def angles():
    # Integrate the eigenvalue ratio and orientation of a two-dimensional Wishart matrix.
    # Relative gap squared has law Beta(1,(m-1)/2) after integrating out its trace.
    nodes,weights=np.polynomial.laguerre.laggauss(64)
    phi=np.arange(256)*(2*pi/256)
    counts=0;maximum=0.; examples=[]
    for m in (32,64,256,1024):
        gap=np.sqrt(-np.expm1(-2*nodes/(m-1)))[:,None]
        for theta in (.001,.13,.55,1.,pi/2,2.,2.9,pi-.001):
            den=np.sqrt((1+gap*np.cos(phi-theta))*(1+gap*np.cos(phi+theta)))
            corr=np.clip((cos(theta)+gap*np.cos(phi))/den,-1,1)
            sine=np.sqrt(np.maximum(0.,1-gap*gap))*sin(theta)/den
            # Evaluate each half angle without subtracting two nearby unit numbers.
            g=np.where(corr>=0,np.sqrt((1+corr)/2),
                       sine/np.sqrt(np.maximum(1e-300,2*(1-corr))))
            mean=float(weights@np.mean(g,axis=1))
            mean_angle=float(weights@np.mean(np.arctan2(sine,corr),axis=1))
            assert abs(mean_angle-theta)<2e-7
            scaled=m*(1-mean/cos(theta/2));target=sin(theta)**2/8
            assert abs(scaled-target)<1.0/m
            maximum=max(maximum,abs(scaled-target))
            if theta==pi/2:
                u=(m-1)/2
                log_ratio=log(2)/2+lgamma(u+.5)+lgamma(2*u)-lgamma(2*u+.5)-lgamma(u)
                assert abs(mean/cos(theta/2)-exp(log_ratio))<4e-10
                examples.append(dict(m=m,scaled_error=round(scaled,9)))
            counts+=1
    return dict(quadratures=counts,worst_scaled_deviation=round(maximum,9),right_angles=examples)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',type=Path);a=p.parse_args()
    res=dict(verified=True,weighted_star_vertices=star(),axis_vertex_types=axes(),
             rational_dense_frame_vertices=frames(),projection=angles())
    if a.write:a.write.write_text(json.dumps(res,indent=2)+'\n',encoding='utf8')
    print(json.dumps(res))
