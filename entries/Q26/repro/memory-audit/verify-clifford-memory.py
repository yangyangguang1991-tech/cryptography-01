"""Exact diagnostics for a Clifford correlation bound with quantum memory.

Gaussian integers and rational scalars only; no numerical search imports.
Finite diagnostics support the independent general Bessel proof.
"""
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
def act(A,v):return [sum(x*y for x,y in zip(row,v)) for row in A]
def inner(u,v):return sum(x.conj()*y for x,y in zip(u,v))
I=eye(2);X=[[G(),G(1)],[G(1),G()]]
Y=[[G(),G(0,-1)],[G(0,1),G()]];Z=[[G(1),G()],[G(),G(-1)]]

def clifford(K):
    n=(K+1)//2;out=[]
    for j in range(n):
        for P in [X,Y]:
            A=[[G(1)]]
            for k in range(n):A=tensor(A,Z if k<j else P if k==j else I)
            out.append(A)
    return out[:K]

def check_state(gam,cols,rng):
    d=len(cols);norms=[inner(u,u).a for u in cols];N=sum(norms)
    images=[[act(A,u) for u in cols] for A in gam]
    f=[[[inner(cols[b],im[c]) for c in range(d)] for b in range(d)] for im in images]
    gram=[[inner(u,v) for v in cols] for u in cols]
    orth_entries=0;deficit=0
    for b,u in enumerate(cols):
        basis1=[[G(0,1)*x for x in u]]+[im[b] for im in images]
        basis2=[u]+[[G(0,1)*x for x in im[b]] for im in images]
        for basis in [basis1,basis2]:
            for i,x in enumerate(basis):
                for j,y in enumerate(basis):
                    assert inner(x,y).a==norms[b]*(i==j);orth_entries+=1
        for c,v in enumerate(cols):
            r1=norms[b]*norms[c]-gram[b][c].b**2-sum(Fi[b][c].a**2 for Fi in f)
            r2=norms[b]*norms[c]-gram[b][c].a**2-sum(Fi[b][c].b**2 for Fi in f)
            assert r1>=0 and r2>=0
            gap=2*norms[b]*norms[c]-gram[b][c].norm()-sum(Fi[b][c].norm() for Fi in f)
            assert gap==r1+r2;deficit+=gap
    purity_num=sum(x.norm() for row in gram for x in row)
    M=sum(x.norm() for Fi in f for row in Fi for x in row)
    assert 2*N*N-purity_num-M==deficit>=0
    assert d*purity_num>=N*N
    # Parseval with diagonal matrix units (norm^2=1) and off-diagonal
    # Hermitian real/imaginary matrix units (norm^2=2).
    parseval=sum(Fi[b][b].a**2 for Fi in f for b in range(d))
    for Fi in f:
        for b in range(d):
            assert Fi[b][b].b==0
            for c in range(b+1,d):
                assert Fi[b][c].conj()==Fi[c][b]
                real_expect=Fi[b][c]+Fi[c][b]
                imag_expect=G(0,-1)*Fi[b][c]+G(0,1)*Fi[c][b]
                assert real_expect.b==imag_expect.b==0
                num=real_expect.a**2+imag_expect.a**2
                assert num%2==0;parseval+=num//2
    assert parseval==M
    # Nonuniform positive integer weights, arbitrary rank-one reflections
    # on the memory, evaluated directly without an operator-basis expansion.
    weights=[rng.randint(1,5) for _ in gam];score=F(0)
    for w,Fi in zip(weights,f):
        v=[G(rng.randint(-2,2),rng.randint(-2,2)) for _ in range(d)]
        if all(x.norm()==0 for x in v):v[0]=G(1)
        nv=sum(x.norm() for x in v)
        diag=sum(Fi[b][b] for b in range(d))
        rankone=sum(Fi[b][c]*v[b]*v[c].conj() for b in range(d) for c in range(d))
        numerator=nv*diag-2*rankone
        assert numerator.b==0;score+=w*F(numerator.a,nv)
    assert score*score<=sum(w*w for w in weights)*d*M
    assert score*score<=sum(w*w for w in weights)*(2*d-1)*N*N
    return orth_entries,deficit,M,purity_num,N

def main():
    rng=random.Random(46271);states=0;orth=0
    for K in range(1,9):
        base=clifford(K)
        for d in range(1,7):
            for repeat in range(4):
                ancilla=1+(repeat%2)
                gam=[tensor(A,eye(ancilla)) for A in base]
                size=len(gam[0]);cols=[[G(rng.randint(-2,2),rng.randint(-2,2)) for _ in range(size)] for _ in range(d)]
                if repeat==3 and d>1:cols[-1]=[G() for _ in range(size)]
                count,*_=check_state(gam,cols,rng);orth+=count;states+=1
    equality=0
    # A Bell pair on Alice's first qubit and B, with Alice's second qubit
    # in |+>, makes Gamma_1,2,3 act as a Pauli triple on the two-column span.
    for K in range(3,9):
        gam=clifford(K);size=len(gam[0]);step=size//4
        cols=[[G() for _ in range(size)] for _ in range(2)]
        for b in range(2):
            cols[b][b*(size//2)]=G(1);cols[b][b*(size//2)+step]=G(1)
        count,gap,M,purity,N=check_state(gam,cols,rng)
        assert gap==0 and F(M,N*N)==F(3,2) and F(purity,N*N)==F(1,2)
        equality+=1;orth+=count
    p=Path(__file__)
    result={'status':'PASS','arithmetic':'Gaussian integers and fractions only',
            'random_states':states,'K_values':list(range(1,9)),'memory_dimensions':list(range(1,7)),
            'mixed_AB_purification_ancilla_dimensions':[1,2],
            'real_Gram_entries':orth,'equality_examples':equality,
            'identities':['Two real Bessel deficits sum to the complex deficit',
              '2 N^2 - Tr(reduced_memory^2) - sum_i ||f_i||_HS^2 equals sum of complex deficits',
              'Hermitian-matrix-unit Parseval with exact norm weights'],
            'weighted_reflection_guessing_checks':states+equality,
            'scope':'Finite exact diagnostics of a general proof. Dimension-dependent upper bound, not the unrestricted sharp MoE conjecture.',
            'checker_sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
    p.with_name('clifford-memory-verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))

if __name__=='__main__':main()
