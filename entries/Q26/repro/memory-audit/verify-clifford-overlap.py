"""Gaussian-integer verification of the phase-average Clifford identity.

Independent implementation; no imports from discovery or other checkers.
Finite diagnostics do not replace the accompanying all-parameter proof.
"""
from itertools import product
from pathlib import Path
from fractions import Fraction as F
import random,json,hashlib

class G:
    def __init__(self,a=0,b=0):
        if isinstance(a,G):self.a,self.b=a.a,a.b
        else:self.a,self.b=int(a),int(b)
    def __add__(self,y):
        y=G(y);return G(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __neg__(self):return G(-self.a,-self.b)
    def __sub__(self,y):return self+-G(y)
    def __mul__(self,y):
        y=G(y);return G(self.a*y.a-self.b*y.b,self.a*y.b+self.b*y.a)
    __rmul__=__mul__
    def conj(self):return G(self.a,-self.b)
    def norm(self):return self.a*self.a+self.b*self.b
    def __eq__(self,y):
        y=G(y);return self.a==y.a and self.b==y.b

def eye(n):return [[G(i==j) for j in range(n)] for i in range(n)]
def tensor(A,B):return [[x*y for x in ar for y in br] for ar in A for br in B]
def act(A,u):return [sum(x*y for x,y in zip(row,u)) for row in A]
def inner(u,v):return sum(x.conj()*y for x,y in zip(u,v))
I=eye(2);X=[[G(),G(1)],[G(1),G()]];Y=[[G(),G(0,-1)],[G(0,1),G()]]
Z=[[G(1),G()],[G(),G(-1)]];PHASE=[G(1),G(0,1),G(-1),G(0,-1)]

def clifford(K):
    n=(K+1)//2;out=[]
    for j in range(n):
        for local in [X,Y]:
            A=[[G(1)]]
            for k in range(n):A=tensor(A,Z if k<j else local if k==j else I)
            out.append(A)
    return out[:K]

def orthogonal_columns(d,r,rng):
    # Gaussian-integer multiple of a unitary: Hadamard, row phases,
    # followed by two non-Clifford rational Givens rotations.
    rows=[[G((-1)**((i&j).bit_count())) for j in range(r)] for i in range(d)]
    for i in range(d):
        phase=rng.choice(PHASE);rows[i]=[phase*x for x in rows[i]]
    for rep in range(2):
        i,j=rng.sample(range(d),2);u,v=rows[i],rows[j]
        rows=[[5*x for x in row] for row in rows]
        if rep==0:
            rows[i]=[3*a+4*b for a,b in zip(u,v)];rows[j]=[-4*a+3*b for a,b in zip(u,v)]
        else:
            rows[i]=[3*a+G(0,4)*b for a,b in zip(u,v)]
            rows[j]=[G(0,4)*a+3*b for a,b in zip(u,v)]
    return [list(c) for c in zip(*rows)]

def check(gam,cols,amplitudes):
    r=len(cols);N=inner(cols[0],cols[0]).a
    for a,u in enumerate(cols):
        for b,v in enumerate(cols):assert inner(u,v)==N*(a==b)
    weights=[a*a for a in amplitudes];W=sum(weights);den=N*N*W*W
    mats=[[[inner(u,act(A,v)) for v in cols] for u in cols] for A in gam]
    S=sum(weights[a]*weights[b]*M[a][b].norm() for M in mats for a in range(r) for b in range(r))
    mean2=sum(sum(weights[a]*M[a][a].a for a in range(r))**2 for M in mats)
    diagonal=sum(weights[a]**2*M[a][a].a**2 for M in mats for a in range(r))
    purity=N*N*sum(w*w for w in weights)
    total=0;phases=0
    for zeta in product(PHASE,repeat=r):
        value=0
        for M in mats:
            e=sum(amplitudes[a]*amplitudes[b]*zeta[a].conj()*zeta[b]*M[a][b]
                  for a in range(r) for b in range(r))
            assert e.b==0;value+=e.a*e.a
        assert value<=den
        total+=value;phases+=1
    assert total==phases*(mean2+S-diagonal)
    assert diagonal<=purity
    assert S<=den+purity-mean2
    assert S<=2*den-purity
    assert 2*S+mean2<=3*den
    return phases,F(S,den),F(mean2,den),F(purity,den)

def main():
    rng=random.Random(98201);states=0;phase_states=0
    for K in range(1,9):
        gam=clifford(K);d=len(gam[0])
        for r in range(1,min(d,4)+1):
            for repeat in range(2):
                cols=orthogonal_columns(d,r,rng)
                a=[rng.randint(1,3) for _ in range(r)]
                phases,*_=check(gam,cols,a);phase_states+=phases;states+=1
    equality=[]
    for K in range(3,9):
        gam=clifford(K);d=len(gam[0]);cols=[[G() for _ in range(d)] for _ in range(2)]
        for b in range(2):cols[b][b*d//2]=cols[b][b*d//2+d//4]=G(1)
        for a in [[1,1],[1,2]]:
            phases,S,mean2,purity=check(gam,cols,a);phase_states+=phases
            assert 2*S+mean2==3
            if a==[1,1]:assert S==F(3,2)
            equality.append({'K':K,'weights':[x*x for x in a],'overlap':str(S),'mean_square':str(mean2)})
    for K in [1,2]:
        gam=clifford(K);d=len(gam[0]);u=[G() for _ in range(d)];u[0]=u[d//2]=G(1)
        phases,S,mean2,purity=check(gam,[u],[1]);phase_states+=phases
        assert S==mean2==purity==1
        equality.append({'K':K,'weights':[1],'overlap':str(S),'mean_square':str(mean2)})
    p=Path(__file__);result={'status':'PASS','arithmetic':'Gaussian integers and fractions only',
      'random_spectral_states':states,'enumerated_phase_states':phase_states,
      'K_values':list(range(1,9)),'ranks_checked':[1,2,3,4],
      'phase_identity':'E sum_i <v_zeta,Gamma_i v_zeta>^2 = ||a(rho)||^2 + S(rho) - D(rho)',
      'tradeoff':'2 S(rho)+||a(rho)||^2 <=3','equality_examples':equality,
      'scope':'Exact finite diagnostics; general proof and maximum/equality claims are analytic, not inferred from enumeration',
      'checker_sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
    p.with_name('clifford-overlap-verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))

if __name__=='__main__':main()
