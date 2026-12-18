"""Small arithmetic and noncommutative tests for the simultaneous converse."""
from fractions import Fraction as Q
from itertools import product,combinations
from collections import defaultdict
import numpy as np
from math import sqrt
def cancellation():
    total=0
    for z,L in product([Q(1,5),Q(2,3),Q(97,100)],range(2,10)):
        R=(1+z)/(1-z)
        for side in [1,-1]:
            data=defaultdict(list)
            for h,s in product(range(L),[-1,1]):
                data[R**h*(1+side*z*s)].append((s,1/R**h,R**h))
            assert len(data)==L+1
            assert sum(len(t)==1 for t in data.values())==2
            for t in data.values():
                if len(t)==2:
                    assert sum(s*p*w for s,p,w in t)==0
                    total+=1
    print('weighted cancellations',total)
    for j,C in product(range(1,9),range(70)):
        lhs=sum(2**l*(C-2*l+1)**j for l in range(C//2+1))
        # The integer sum on the right uses even t and rounds down 2^(C/2).
        rhs=2**(C//2)*sum(Q((2*t+2)**j,2**t) for t in range(C+1))
        assert lhs<=rhs
    print('length sums',8*70)
def incidence():
    rows=[set(s) for i in (1,2) for s in combinations(range(3),i)]
    tested=0
    for p in (1,2,3):
        good=0
        for seq in product(rows,repeat=2*p):
            tested+=1
            if any(all(i==j or not u&v for j,v in enumerate(seq)) for i,u in enumerate(seq)):
                continue
            hits=sum(any(u&v for v in seq[:i]) for i,u in enumerate(seq))
            assert hits*3>=2*p
            good+=1
        print('no isolated row',2*p,good,len(rows)**(2*p))
    print('ordered tuples',tested)
def matrices():
    g=np.random.default_rng(810531)
    I=np.eye(2)
    P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    def pauli():
        v=g.normal(size=3)
        return np.einsum('i,ijk->jk',v/np.linalg.norm(v),P)
    psi=np.array([2,0,0,1j])/sqrt(5)
    def moment(A,B=I):return np.vdot(psi,np.kron(A,B)@psi).real
    rows=[s for i in (1,2) for s in combinations(range(4),i)]
    A=np.array([[pauli() for _ in rows] for y in range(2)])
    assert np.linalg.norm(A[0,0]@A[0,1]-A[0,1]@A[0,0])>.01
    for p in (1,2,3,4):
        stats=np.zeros(3)
        kill=np.zeros((2,2),complex)
        for v in product((-1,1),repeat=4):
            H=A*np.array([np.prod([v[i] for i in s]) for s in rows])[None,:,None,None]
            kill+=H[0,1]@H[1,0]@H[0,1]@H[0,1]/16
            D=H.mean(axis=1)
            B=(I+pauli())/2
            for y,b in enumerate([B,I-B]):
                d=D[y]
                d2=np.linalg.matrix_power(d,2*p)
                stats+=np.array([moment(d,b),moment(d2,b),moment(d2)])/16
        a,b,c=stats
        assert abs(a)**(2*p)<=b+1e-14 and b<=c+1e-14
        assert np.linalg.norm(kill)<1e-14
        print('operator test',2*p,abs(a)**(2*p),b,c)
if __name__=='__main__':
    cancellation()
    incidence()
    matrices()
