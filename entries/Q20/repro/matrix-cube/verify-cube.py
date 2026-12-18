"""Check the cube formula against the original winning projections and direct optimal Charlie measurements."""
from argparse import ArgumentParser
from pathlib import Path
from functools import reduce
from itertools import combinations
import json
import numpy as np
rng=np.random.default_rng(421306)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
def kron(*xs):return reduce(np.kron,xs)
def cliff(k):
    return [kron(*([Z]*(i//2)+([X] if i%2==0 else [Y])+[I]*((k-i-1)//2))) for i in range(k)]
def adj(A):return A.conj().T
def noise(n,m):return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
def reflection(b):
    U=np.linalg.qr(noise(b,b))[0];sg=np.ones(b);sg[::2]=-1
    return (U*sg)@adj(U)
def obs(g):
    d=len(g[0]);N=1<<len(g);ms=[]
    for x in range(N):
        m=np.eye(d)
        for i,a in enumerate(g):
            if x>>i&1:m=m@a
        ms.append(m.reshape(-1))
    M=np.column_stack(ms);assert np.array_equal(adj(M)@M,d*np.eye(N))
    for i,a in enumerate(g):
        J=kron(a,a.conj());L=kron(a,np.eye(d))
        for x in range(N):
            s=1-2*((x&~(1<<i)).bit_count()%2);v=ms[x^(1<<i)]
            assert np.array_equal(J@ms[x],s*ms[x])
            u=L@ms[x];phase=np.vdot(v,u)/d
            assert phase in (1,-1,1j,-1j) and np.array_equal(u,phase*v)
    return M/d**.5
def direct(g,Ds,L,p,explicit=False):
    d=len(g[0]);b=len(Ds[0]);score=0.;trace_result=0.
    for i,(a,D,pi) in enumerate(zip(g,Ds,p)):
        if not pi:continue
        A=kron(a,np.eye(d),np.eye(b));B=kron(np.eye(d),a.conj(),D)
        diff=adj(L)@((A+B)@L);diff=(diff+adj(diff))/2
        vals,U=np.linalg.eigh(diff)
        score+=pi*(1+(adj(L)@(A@(B@L))).trace().real+np.abs(vals).sum())/4
        if explicit:
            # A maximally coherent purification vec(L): right multiplication by C^T acts on its last register.
            barC=(U*np.where(vals>=0,1,-1))@adj(U)
            V=(L+A@(B@L)+(A+B)@(L@barC))/4
            trace_result+=pi*np.vdot(L,V).real
    if explicit:assert abs(score-trace_result)<2e-12
    return score
def cube_case(k,b,iteration):
    even=k+(k%2);g=cliff(even);M=obs(g);N=1<<k;ambient=1<<even
    p=rng.integers(1,10,size=k).astype(float)
    if k>1 and iteration%3==0:p[0]=0
    p/=p.sum();Ds=[reflection(b) for _ in range(k)]
    d=len(g[0]);Ls=[noise(b,b) for _ in range(N)]
    for x,L in enumerate(Ls):
        if (x+iteration)%3==0:L[:,1:]=0
        if (x+2*iteration)%7==1:L[:]=0
    mass=sum(np.vdot(L,L).real for L in Ls)**.5;Ls=[L/mass for L in Ls]
    L=np.column_stack([kron(M[:,x:x+1],z) for x,z in enumerate(Ls)])
    v=direct(g,Ds,L,p,explicit=True);sumv=0
    for i,D in enumerate(Ds):
        for x,Lx in enumerate(Ls):
            y=x^(1<<i);s=1-2*((x&~(1<<i)).bit_count()%2);P=(np.eye(b)+s*D)/2
            f=np.linalg.svd(adj(Ls[y])@P@Lx,compute_uv=False).sum()
            sumv+=p[i]*(np.vdot(Lx,P@Lx).real+f)/2
    assert abs(sumv-v)<5e-12
    return abs(sumv-v)
def pinch(k,b):
    g=cliff(k);M=obs(g);N=1<<k;L=noise(N*b,b);L/=np.linalg.norm(L)
    Ds=[reflection(b) for _ in g];p=np.arange(1,k+1);p=p/p.sum();new=[]
    for x in range(N):
        V=kron(M[:,x:x+1],np.eye(b));new.append(V@(adj(V)@L))
    v=direct(g,Ds,L,p);w=direct(g,Ds,np.column_stack(new),p)
    assert w+3e-12>=v
    return w-v
def star(p):
    k=len(p);mat=np.diag(p)+np.sqrt(p[:,None]*p[None,:])
    lam=np.linalg.eigvalsh(mat)[-1]/2
    f=np.zeros((k+1,k))
    for i,a in enumerate(p):f[0,i]=f[i+1,i]=a**.5
    eig,V=np.linalg.eigh(f@f.T/2);vec=abs(V[:,-1]);z=sum(a*(vec[0]+vec[i+1])**2/2 for i,a in enumerate(p))
    assert abs(z-lam)<2e-13 and abs(sum(a/(2*lam-a) for a in p if a)-1)<1e-12
    return lam
def projectors():
    g=cliff(4);d=len(g[0]);b=2
    # Bob uses an anticommuting menu and Charlie uses generic noncommuting reflections.
    W=[]
    for a in g:
        C=reflection(b)
        A0=kron(a,np.eye(d),np.eye(b));B0=kron(np.eye(d),a.conj(),np.eye(b));C0=kron(np.eye(d),np.eye(d),C)
        W.append((np.eye(d*d*b)+A0@B0+A0@C0+B0@C0)/4)
    for i,j in combinations(range(len(g)),2):
        assert np.max(abs(W[i]@W[j]@W[i]-W[i]/4))<1e-14
def cap_checks():
    from fractions import Fraction as F
    tested=0
    for n in range(2,9):
        cap=F(3,2*n)
        j=int(1/cap);r=1-j*cap
        extremal=[cap]*j+([r] if r else [])
        weights=[j*(cap-r),(j+1)*r]
        assert sum(weights)==1 and all(x>=0 for x in weights)
        mixed=[weights[0]*F(i<j,j)+weights[1]*F(i<j+1,j+1) for i in range(n)]
        assert mixed==extremal+[0]*(n-len(extremal))
        for trial in range(5):
            values=sorted([F(int(x),100) for x in rng.integers(0,101,n)],reverse=True)
            # Independently solve a capped linear objective by recursive greedy placement.
            def fill(i,remaining):
                if i==n:return F(0)
                m=min(remaining,cap)
                return m*values[i]+fill(i+1,remaining-m)
            assert sum(a*b for a,b in zip(mixed,values))==fill(0,F(1))
            tested+=1
    return tested
def integer_energy_fields():
    cases=[([3,4],5),([1,2,2],3),([1,1,1,1],2),([1,1,1,2,3],4),([1,1,1,1,2,1],3)]
    edges=0
    for weights,a in cases:
        k=len(weights);g=cliff(k+k%2)[:k];d=len(g[0]);eye=np.eye(d);blocks=[];projections=[]
        assert sum(p*p for p in weights)==a*a
        for x in range(1<<k):
            signed=[(1-2*((x&~(1<<i)).bit_count()%2))*G for i,G in enumerate(g)]
            L=sum(p*A for p,A in zip(weights,signed))
            state=a*eye+L
            assert np.array_equal(L@L,a*a*eye) and np.array_equal(L@state,a*state)
            assert np.trace(state)==a*d
            blocks.append(state);projections.append([eye+A for A in signed])
        for x,state in enumerate(blocks):
            for i,T in enumerate(projections[x]):
                y=x^(1<<i)
                if y>x:
                    val=T@state@T
                    assert np.array_equal(val,T@blocks[y]@T) and np.array_equal(val,2*(a+weights[i])*T)
                    edges+=1
    return edges
def run():
    errs=[cube_case(k,b,r) for k in range(1,7) for b in (2,3) for r in range(2)]
    gains=[pinch(k,2) for k in (2,4)]
    for k in range(1,17):
        p=np.arange(1,k+1);star(p/p.sum());assert abs(star(np.ones(k)/k)-(1+1/k)/2)<1e-13
    projectors()
    return dict(verified=True,integer_clifford_key_counts=[2,4,6],direct_games=len(errs),
                max_absolute_discrepancy=float(max(errs)),pinching_gains=gains,star_spectral_tests=32,
                tested_physical_keys=list(range(1,7)),includes_zero_weights=True,includes_singular_states=True,
                prior_cap_checks=cap_checks(),exact_Bures_saturating_edges=integer_energy_fields(),controlled_random_seed=421306)
if __name__=='__main__':
    a=ArgumentParser();a.add_argument('--write',type=Path);arg=a.parse_args();o=run()
    if arg.write:arg.write.write_text(json.dumps(o,indent=2)+'\n',encoding='utf8')
    print(json.dumps(o))
