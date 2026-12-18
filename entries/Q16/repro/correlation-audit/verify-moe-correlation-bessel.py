"""Exact diagnostics for the general Clifford / two-qubit correlation theorem.

Uses Gaussian integers only (and exact divisions by 2 for the magic basis).
No numerical discovery code or solver is imported. Finite examples check
the identity; the all-K proof is the real-Hilbert-space Bessel argument.
"""
from pathlib import Path
from itertools import product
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
    def half(self):
        assert self.a%2==self.b%2==0
        return G(self.a//2,self.b//2)
    def __eq__(self,y):
        y=G(y);return self.a==y.a and self.b==y.b
    def norm(self):return self.a*self.a+self.b*self.b


def eye(n):return [[G(i==j) for j in range(n)] for i in range(n)]
def adj(A):return [[x.conj() for x in row] for row in zip(*A)]
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tensor(A,B):return [[x*y for x in ar for y in br] for ar in A for br in B]
def inner(u,v):return sum(x.conj()*y for x,y in zip(u,v))
def trace(A):return sum(A[i][i] for i in range(len(A)))
def act(A,v):return [sum(x*y for x,y in zip(row,v)) for row in A]

I=eye(2);X=[[G(),G(1)],[G(1),G()]]
Y=[[G(),G(0,-1)],[G(0,1),G()]];Z=[[G(1),G()],[G(),G(-1)]]
P=[I,X,Y,Z]
# U0/sqrt(2) has columns (i Phi+, Phi-, Psi+, i Psi-).
U0=[[G(0,1),G(1),G(),G()],
    [G(),G(),G(1),G(0,1)],
    [G(),G(),G(1),G(0,-1)],
    [G(0,1),G(-1),G(),G()]]


def magic(A):return [[x.half() for x in row] for row in mul(mul(adj(U0),A),U0)]


def clifford(K):
    n=(K+1)//2;out=[]
    for j in range(n):
        for local in (X,Y):
            A=[[G(1)]]
            for k in range(n):A=tensor(A,Z if k<j else local if k==j else I)
            out.append(A)
    return out[:K]


def expectation(cols,A,L):
    images=[act(A,u) for u in cols]
    z=sum(inner(cols[b],images[c])*L[b][c] for b in range(4) for c in range(4))
    assert z.b==0
    return z.a


def one_state(gamma,cols,local,pairs):
    N=sum(inner(u,u).a for u in cols);d=len(cols[0])
    local_sum=sum(expectation(cols,A,L)**2 for A in gamma for L in local)
    pair_sum=sum(expectation(cols,eye(d),T)**2 for T in pairs)
    R=[[inner(u,v).a for v in cols] for u in cols]
    assert pair_sum==4*sum(x*x for row in R for x in row)-N*N
    imag_sum=0;residual=0;orthogonal_checks=0
    for b in range(4):
        u=cols[b];length=inner(u,u).a
        basis=[u]+[[G(0,1)*x for x in act(A,u)] for A in gamma]
        for i,x in enumerate(basis):
            for j,y in enumerate(basis):
                assert inner(x,y).a==length*(i==j);orthogonal_checks+=1
        for c in range(b+1,4):
            v=cols[c]
            component_sum=sum(inner(u,act(A,v)).b**2 for A in gamma)
            r=length*inner(v,v).a-inner(u,v).a**2-component_sum
            assert r>=0
            imag_sum+=component_sum;residual+=r
    assert local_sum==8*imag_sum
    deficit=3*N*N-local_sum-pair_sum
    assert deficit==8*residual>=0
    return orthogonal_checks,deficit


def main():
    assert mul(adj(U0),U0)==[[2*x for x in row] for row in eye(4)]
    local=[magic(tensor(a,I)) for a in P[1:]]+[magic(tensor(I,a)) for a in P[1:]]
    pairs=[magic(tensor(a,b)) for a in P[1:] for b in P[1:]]
    for A in local:
        assert A==adj(A) and all(x.a==0 for row in A for x in row)
        assert all(A[i][j]==-A[j][i] for i in range(4) for j in range(4))
    for A in pairs:
        assert all(x.b==0 for row in A for x in row) and trace(A)==0
        assert A==list(map(list,zip(*A)))
    basis=[eye(4)]+local+pairs
    for i,A in enumerate(basis):
        for j,B in enumerate(basis):assert trace(mul(A,B))==4*(i==j)
    checks=0;states=0
    for K in range(1,9):
        gamma=clifford(K);d=len(gamma[0]);rng=random.Random(19271+K)
        for i,A in enumerate(gamma):
            assert A==adj(A) and mul(A,A)==eye(d)
            for B in gamma[:i]:
                AB=mul(A,B);BA=mul(B,A)
                assert all(AB[r][c]==-BA[r][c] for r in range(d) for c in range(d))
        for sample in range(12):
            cols=[[G(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(d)] for _ in range(4)]
            if sample==0:cols[1]=[G() for _ in range(d)]
            count,_=one_state(gamma,cols,local,pairs);checks+=count;states+=1
    # Bell state on BC (one magic-basis column) saturates for every Alice.
    gamma=clifford(6);d=len(gamma[0]);cols=[[G() for _ in range(d)] for _ in range(4)]
    cols[0][0]=G(2,1);cols[0][3]=G(1,-1)
    count,deficit=one_state(gamma,cols,local,pairs);assert deficit==0;checks+=count
    # Product equality: Gamma=X, Alice |+>, BC |00>, all unnormalized.
    gamma=[X];u=[G(1),G(1)]
    cols=[[G(0,-1)*x for x in u],u,[G(),G()],[G(),G()]]
    count,deficit=one_state(gamma,cols,local,pairs);assert deficit==0;checks+=count
    out=dict(all_passed=True,arithmetic='Gaussian integers; exact division by two only',
        magic_basis_orthogonality_entries=16*16,
        random_unnormalized_states=states,K_values=list(range(1,9)),
        equality_examples=2,real_Bessel_Gram_entries_checked=checks,
        homogeneous_identity='3 N^2 - correlation_sum = 8 sum_pair Bessel_residual',
        theorem='correlation_sum <=3 for every K and two qubit receivers',
        scope='Finite exact diagnostics of the general analytic Bessel proof; no unrestricted-dimensional MoE conclusion',
        checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    Path(__file__).with_name('moe-correlation-bessel-verification.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
