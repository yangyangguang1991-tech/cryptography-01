"""Check the graph weights, error allowance, and edge dual via independent integer and matrix implementations."""
import argparse
from fractions import Fraction as F
from itertools import combinations
import json
from math import isqrt
from pathlib import Path
import numpy as np

SCALE=10**12


def graph(n,edges):
    N=[set() for _ in range(n)]
    for i,j in edges:
        if i!=j:
            N[i].add(j);N[j].add(i)
    return N


def analyze(N):
    groups=[]
    for hood in N:
        color={}
        local_isolated=set()
        for a in hood:
            if not (N[a]&hood):local_isolated.add(a)
            if a in color:continue
            color[a]=0;stack=[a]
            while stack:
                i=stack.pop()
                for j in N[i]&hood:
                    if j in color:
                        if color[i]==color[j]:return None
                    else:
                        color[j]=1-color[i];stack.append(j)
        groups.append([(j,1 if j in local_isolated else 2) for j in sorted(hood)])
    return groups


def stats(row,u):
    s=sum(u[j] for j,_ in row)
    q=sum(c*u[j]**2 for j,c in row)
    return s,min(s*s,q)


def map_bound(row,u,lam,up):
    s,q=stats(row,u)
    numerator=SCALE*lam*(lam+s)
    denominator=(lam+s)**2-q
    return (numerator+denominator-1)//denominator if up else numerator//denominator


def enclose(N,rows,error=False):
    n=len(N);D=SCALE
    a=isqrt(4*n*D*D);b=a+(a*a!=4*n*D*D)
    lo=[0]*n;hi=[D]*n
    for _ in range(800):
        ll=[map_bound(row,hi,a,False) for row in rows]
        hh=[map_bound(row,lo,b,True) for row in rows]
        assert all(l<=p<=q<=h for l,p,q,h in zip(lo,ll,hh,hi))
        stable=(ll==lo and hh==hi)
        lo,hi=ll,hh
        if stable or max(q-p for p,q in zip(lo,hi))<=9:break
    assert max(q-p for p,q in zip(lo,hi))<=24
    # A rational lower bound for each summand of lambda*gamma.
    slacks=[]
    for i,row in enumerate(rows):
        s,_=stats(row,lo);_,q=stats(row,hi)
        slack=1-F(hi[i]**2,D**2)-F(hi[i]*q,D**2*(a+s))
        assert slack>0 if row else slack==0
        slacks.append(slack)
    gamma=sum(slacks)*F(D,b)
    tol=None
    if error and gamma:
        allpairs=(sum(hi)**2-sum(x*x for x in hi))//2
        stars=sum(hi[i]*(sum(hi[j] for j in hood)**2-sum(hi[j]**2 for j in hood))//2 for i,hood in enumerate(N))
        # Recompute the paired-neighbour count directly for a second check.
        assert stars==sum(hi[i]*sum(hi[j]*hi[k] for j,k in combinations(hood,2)) for i,hood in enumerate(N))
        slope=F(2*allpairs,a*D)+F(8*stars,a*a*D)
        tol=gamma/slope
    return lo,hi,gamma,tol


def cycle(n):return graph(n,[(i,(i+1)%n) for i in range(n)])


def multipartite(parts):
    block=[i for i,s in enumerate(parts) for _ in range(s)]
    return graph(len(block),[(i,j) for i,j in combinations(range(len(block)),2) if block[i]!=block[j]])


def scalar_checks():
    eligible=excluded=0
    chosen=[]
    for n in range(1,6):
        pairs=list(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            N=graph(n,[p for j,p in enumerate(pairs) if mask>>j&1])
            rows=analyze(N)
            if rows is None:
                excluded+=1;continue
            enclose(N,rows)
            eligible+=1
            if n<=3 or mask%(13 if n==4 else 173)==1:
                chosen.append(N)
    # Wheels with even and odd rims test a locally bipartite graph and a genuine obstruction.
    def wheel(m):return graph(m+1,[(i,(i+1)%m) for i in range(m)]+[(i,m) for i in range(m)])
    assert analyze(wheel(6)) is not None and analyze(wheel(5)) is None
    examples={'cycle_64':cycle(64),'cycle_65':cycle(65),'star_64':graph(64,[(0,j) for j in range(1,64)]),
              'tripartite_19_22_23':multipartite([19,22,23]),'wheel_64_rim':wheel(64),
              'disjoint_triangles_with_shared_hub':graph(71,[(0,i) for i in range(1,71)]+[(i,i+1) for i in range(1,71,2)])}
    bounds={}
    for name,N in examples.items():
        _,_,gap,tol=enclose(N,analyze(N),True)
        bounds[name]={'K':len(N),'edges':sum(map(len,N))//2,'gamma_at_least':str(F((gap*10**9).__floor__(),10**9)),
                      'uniform_defect_allowed':str(F((tol*10**9).__floor__(),10**9))}
    return chosen,dict(eligible_graphs=eligible,excluded_graphs=excluded,large_graphs=bounds)


def menus(N):
    n=len(N);d=2**n;out=[]
    for i in range(n):
        mask=sum(1<<j for j in range(i) if j not in N[i])
        A=np.zeros((d,d),dtype=complex)
        for x in range(d):A[x^(1<<i),x]=(-1)**((x&mask).bit_count())
        out.append(A)
    return out


def matrix_checks(chosen):
    total=near=0
    for N in chosen:
        n=len(N);rows=analyze(N);lo,hi,gamma,_=enclose(N,rows)
        u=(np.array(lo,dtype=float)+np.array(hi,dtype=float))/(2*SCALE)
        lam=2*np.sqrt(n);nominal=menus(N);I=np.eye(2**n)
        for perturbed in (False,True) if n>=2 else (False,):
            D=nominal.copy()
            if perturbed:
                A=np.diag([(-1)**((x&3).bit_count()) for x in range(2**n)])
                beta=1/257
                D[0]=((1-beta*beta)*D[0]+2j*beta*A@D[0])/(1+beta*beta)
            defect=np.zeros((n,n))
            for i,j in combinations(range(n),2):
                sign=1 if j in N[i] else -1
                defect[i,j]=defect[j,i]=np.linalg.norm(D[i]@D[j]-sign*D[j]@D[i],2)/2
                if not perturbed:assert defect[i,j]<1e-12
            assert all(np.linalg.norm(v@v-I)<5e-12 for v in D)
            if perturbed:assert defect[0,1]>0.001
            pairs=sum(u[i]*u[j]*defect[i,j] for i,j in combinations(range(n),2))
            stars=sum(u[i]*sum(u[j]*u[k]*defect[j,k] for j,k in combinations(N[i],2)) for i in range(n))
            claimed=n+np.sqrt(n)-float(gamma)+2*pairs/lam+8*stars/lam**2
            for vertex in range(2**n):
                X=[D[i]*((-1)**((vertex^(vertex&(1<<i))).bit_count())) for i in range(n)]
                H=np.zeros_like(D[0])
                for i in range(n):
                    P=(I+X[i])/2
                    J0=sum((u[j]*X[j] for j in N[i]),start=0*I)
                    J=(J0+X[i]@J0@X[i])/2
                    L=lam+sum(u[j] for j in N[i])
                    rx=np.linalg.solve(L*I+J,L*I-J)
                    ry=np.linalg.solve(L*I-J,L*I+J)
                    assert np.linalg.norm((rx@ry-I)@P)<1e-10
                    assert np.linalg.eigvalsh(rx)[0]>0 and np.linalg.norm(P@rx-rx@P)<1e-10
                    H+=P@(I+rx)
                assert np.linalg.eigvalsh(H)[-1]<=claimed+4e-9
                total+=1;near+=int(perturbed)
    return dict(vertices=total,perturbed_vertices=near)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',type=Path)
    args=parser.parse_args()
    chosen,values=scalar_checks()
    result=dict(verified=True,integer_intervals=values,operator_matrices=matrix_checks(chosen))
    if args.write:args.write.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))
