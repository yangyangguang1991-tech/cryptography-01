"""Exact checks of the four-letter erasure calculations, standard library only."""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from random import Random
rng=Random(40113)
C=[1,1,-1,-1]
def cell(x):
    for a,row in enumerate([[1,1,x,x],[1,1,x,x],[x,x,2,0],[x,x,0,2]]):
        for b,v in enumerate(row):
            if not v:continue
            w=Q(v,8*(x+1))
            if C[a]==C[b]:
                mark=(a^b) if a<2 else a-2
                yield a,b,mark,'A',(-1)**mark,w
            else:
                mark=4*a+b+2
                yield a,b,mark,'A',(-1)**(max(a,b)-2),w/x
                yield a,b,mark,str(C[a]),0,w*(1-Q(1,x))
def suffix(x,d):
    nu=Q(x,x+1); lam=Q(x-1,x+1)
    # Marginalize the cells exactly to (private, A, B).
    site=defaultdict(Q)
    for a,b,z,i,h,p in cell(x):site[(z>=2,C[a],-C[b])]+=p
    law={(True,1,1):Q(1)}
    for _ in range(d):
        new=defaultdict(Q)
        for (f,A,B),p in law.items():
            for (v,u,w),q in site.items():new[(v and f,A*u,B*w)]+=p*q
        law=new
    assert sum(law.values())==1
    assert sum(p for (f,A,B),p in law.items() if f)==nu**d
    assert sum(p*A*B for (f,A,B),p in law.items())==lam**d
    assert all(not f or A==B for f,A,B in law)
    assert all(law[f,-A,-B]==p for (f,A,B),p in law.items())
    return law
def check(x,n,F,G):
    vals=defaultdict(lambda:[Q(0) for _ in range(4)])
    raw=defaultdict(lambda:[Q(0),Q(0)])
    for cells in product(list(cell(x)),repeat=n):
        ai=bi=0;w=Q(1)
        for a,b,z,i,h,p in cells:ai=ai*4+a;bi=bi*4+b;w*=p
        R=tuple(c[3] for c in cells)
        H=tuple(c[4] for c in cells if c[4])
        Z=tuple(c[2] for c in cells)
        pr=vals[R,H]
        u=F[ai];v=G[bi]
        for j,f in enumerate([1,u,v,u*v]):pr[j]+=f*w
        raw[Z][0]+=w;raw[Z][1]+=w*u*v
    assert sum(t[0] for t in raw.values())==1
    groups=0;gain=0
    d=1
    lam=Q(x-1,x+1);nu=Q(x,x+1)
    while (lam/nu)**d*(2-(lam/nu)**d)>Q(1,2**n):d+=1
    law=suffix(x,d)
    th=nu**d;delta=lam**d
    neg=(th-delta)*2/(1-delta)
    assert 0<=neg<=1
    for R in set(k[0] for k in vals):
        seq={h:row for (k,h),row in vals.items() if k==R}
        weight=sum(row[0] for row in seq.values())
        assert len(seq)==2**R.count('A')
        assert all(row[0]*len(seq)==weight for row in seq.values())
        r=sum(row[3] for row in seq.values())/weight
        gain+=sum(min(p,max(0,u*v/p)) for p,u,v,_ in seq.values())
        terms=[]
        for mask in range(len(seq)):
            uv=[]
            for i in [1,2]:
                ans=Q(0)
                for h,row in seq.items():
                    bit=1
                    for k,a in enumerate(h):
                        if (mask>>k)&1:bit*=a
                    ans+=bit*row[i]/weight
                uv.append(ans)
            terms.append((uv[0]*uv[1],mask))
        assert sum(g for g,_ in terms)==r
        if not r:continue
        g,mask=max(terms,key=lambda t:t[0]*r)
        assert g*r>0 and abs(g)*len(terms)>=abs(r)
        t2=delta*(2*th-delta)*r/(th**2*g)
        assert 0<t2<=1
        # For each output compute its unnormalized moments as linear
        # polynomials in the unknown scale t. Check at t^2 exactly.
        for branch in [-1,0,1]:
            rows=[[Q(0),Q(0)] for _ in range(4)]
            for h,(p,u,v,w) in seq.items():
                s=1
                for k,a in enumerate(h):
                    if (mask>>k)&1:s*=a
                for (f,A,B),prob in law.items():
                    flag=1 if f else neg if A*B==-1 else 0
                    a0=Q(flag,2) if branch else 1-flag
                    a1=Q(branch*A*s,2) if f else 0
                    for arr,y in zip(rows,[p,A*u,B*v,A*B*w]):
                        arr[0]+=prob*a0*y
                        arr[1]+=prob*a1*y
            m,a,b,c=rows
            assert m[1]==c[1]==a[0]==b[0]==0
            assert m[0]*c[0]==a[1]*b[1]*t2
        groups+=1
    return groups,sum(min(p,v) for p,v in raw.values())-gain
def transport():
    # Nonconstant base scores on the original label space. Check the
    # signs, the consumed masses, and the leftover moment separately.
    tested=0
    for x in [2,3,6]:
        for d in [30,50,75]:
            law=suffix(x,d);theta=Q(x,x+1)**d;delta=Q(x-1,x+1)**d
            if theta>Q(1,5):continue
            for _ in range(8):
                U=[rng.randint(-2,5) for i in range(4)]
                V=[rng.randint(-2,5) for i in range(4)]
                raw=defaultdict(lambda:[Q(0) for _ in range(4)])
                for a,b,z,i,h,p in cell(x):
                    for j,f in enumerate([1,U[a],V[b],U[a]*V[b]]):raw[z][j]+=p*f
                r=sum(v[3] for v in raw.values())
                if r<=0:continue
                hz={z:abs(c)/p for z,(p,a,b,c) in raw.items()}
                pool=[h for h in hz.values() if h and sum(v[0]*hz[k] for k,v in raw.items() if hz[k]>=h)>=4*delta*r]
                if not pool:continue
                t=max(pool)
                H=sum(v[0]*hz[k] for k,v in raw.items() if hz[k]>=t)
                # A rational conservative substitute for min(g,sqrt(t*g)).
                cap={z:theta*p*min(t,max(0,a*b/p**2))/4 for z,(p,a,b,c) in raw.items()}
                if sum(cap.values())<delta*r:continue
                used=Q(0)
                for z,(p,a,b,c) in raw.items():
                    y=delta*r*cap[z]/sum(cap.values())
                    donor=Q(0);score=Q(0)
                    for k,(w,_,_,v) in raw.items():
                        if hz[k]>=t:
                            donor+=w*y/H
                            score+=abs(v)*y/H
                    assert y==score and donor<=y/t
                    if y:
                        assert y*(2*theta*p+donor)<=theta**2*a*b
                    used+=score
                assert used==delta*r and used/H<=Q(1,4)
                for eps in [1,-1]:
                    assert sum(p for (f,A,B),p in law.items() if A*B==eps)-theta>=used/H
                tested+=1
    assert tested>10
    print('transport tests',tested)
def core():
    # Exactly rational family D^2=m^2+r, r=2m+m^2.
    for t in [Q(3,2),Q(2),Q(3),Q(5)]:
        m=2/(t*t-2);D=t*m;r=2*m+m*m;z=2*(D+m)
        assert D**2==m*m+r
        b=-m/D;k=r/(z*D)
        assert abs(b)+abs(k)<=1
        for w in [-1,1]:
            mean=w*k*z/(1+w*b)
            assert mean==m+w*D
            assert r+2*m*mean==mean**2
    print('biased sign branches',8)
if __name__=='__main__':
    groups=0
    for x,n in product([2,3,9],[1,2,3]):
        U=[rng.randint(-5,5) for _ in range(4**n)]
        V=[rng.randint(-5,5) for _ in range(4**n)]
        groups+=check(x,n,U,V)[0]
    _,loss=check(3,1,[-1,1,Q(1,5),Q(20,3)],[Q(3,20),5,-1,1])
    assert loss==Q(23,1600)
    print('nonzero Fourier groups',groups,'failed domination gap',loss)
    core()
    transport()
