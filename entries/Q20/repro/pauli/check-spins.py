"""Compare tensor-Pauli referee matrices, signed cube graphs and actual two-receiver win operators."""
from fractions import Fraction as F
from itertools import product
import json
import math
import random
import numpy as np

I=np.eye(2,dtype=int)
X=np.array([[0,1],[1,0]],dtype=int)
Z=np.diag([1,-1])
Y=np.array([[0,-1j],[1j,0]])

def tensor(operators):
    result=np.array([[1]])
    for operator in operators:
        result=np.kron(result,operator)
    return result

def clifford(n):
    generators=[]
    for j in range(n):
        for middle in (X,Y):
            generators.append(tensor([I]*(n-j-1)+[middle]+[Z]*j))
    return generators,tensor([Z]*n)

def graph(vertices,weights):
    # The graph construction has no access to the tensor matrices above.
    verts=list(vertices);index={v:i for i,v in enumerate(verts)}
    adjacency=np.zeros((len(verts),len(verts)),dtype=int)
    gauge={}
    consistent=True
    for root in verts:
        if root in gauge:continue
        gauge[root]=1
        queue=[root]
        while queue:
            u=queue.pop()
            for j,t in enumerate(weights):
                v=u^(1<<j)
                if not t or v not in index:continue
                sign=(-1)**((u% (1<<j)).bit_count())
                adjacency[index[u],index[v]]=t
                proposed=gauge[u]*sign
                if v not in gauge:
                    gauge[v]=proposed;queue.append(v)
                elif gauge[v]!=proposed:consistent=False
    return adjacency,gauge,consistent

def exact_integer_parts(a):
    # All inputs here are explicitly bounded Gaussian integer combinations of Pauli matrices.
    re=np.rint(a.real).astype(np.int64);im=np.rint(a.imag).astype(np.int64)
    assert np.array_equal(re,a.real) and np.array_equal(im,a.imag)
    return re,im

def realify(a):
    re,im=exact_integer_parts(a)
    return np.block([[re,-im],[im,re]])

def gmul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]

def graphs():
    masks=balanced=edge_checks=odd_squares=0
    for n in (1,2,3,4):
        gens,parity=clifford(n)
        weights=[5*(j+1) for j in range(n)]
        uv=[(3*(j+1),4*(j+1)) if j%2==0 else (4*(j+1),3*(j+1)) for j in range(n)]
        coeff=[w for pair in uv for w in pair]
        spin=sum(w*g for w,g in zip(coeff,gens));re,im=exact_integer_parts(spin)
        choices=list(range(1,1<<(1<<n))) if n<=3 else random.Random(63022).sample(range(1,65536),240)
        if n==4:
            choices.append(sum(1<<v for v in [0,1,3,7,15,14,12,8]))
        for mask in choices:
            vertices=[v for v in range(1<<n) if mask>>v&1]
            adj,sgn,ok=graph(vertices,weights);masks+=1
            pi=parity[np.ix_(vertices,vertices)];eye=np.eye(len(vertices),dtype=int)
            assert np.array_equal((adj+pi)@(adj+pi),adj@adj+eye)
            odd_squares+=1
            if not ok:continue
            balanced+=1
            phase={}
            for v in vertices:
                z=(F(sgn[v]),F(0))
                for j,(a,b) in enumerate(uv):
                    if (v>>j)&1:z=gmul(z,(F(a,weights[j]),F(b,weights[j])))
                phase[v]=z
            for i,u in enumerate(vertices):
                for j,v in enumerate(vertices):
                    left=gmul((phase[u][0],-phase[u][1]),gmul((int(re[u,v]),int(im[u,v])),phase[v]))
                    assert left==(int(adj[i,j]),0)
                    edge_checks+=1
    pos=[0,1,3,7,15,14,12,8]
    A,_,positive=graph(pos,[1]*4)
    assert positive and all(A.sum(axis=1)==2)
    A,_,negative=graph([0,1,2,3],[1,1])
    assert not negative and all(A.sum(axis=1)==2)
    return dict(support_masks=masks,balanced_supports=balanced,exact_gauge_entries=edge_checks,
                odd_parity_square_matrices=odd_squares,positive_eight_cycle=True,negative_square=True)

def edge_squares(rng):
    items=[5*I,-5*I,5*X,5*Y,5*Z,3*X+4*Y,4*Z-3*X,2*Y,2*X+Z,0*I]
    ident=np.eye(8,dtype=np.int64)
    J=np.block([[np.zeros((4,4),dtype=int),-np.eye(4,dtype=int)],
                [np.eye(4,dtype=int),np.zeros((4,4),dtype=int)]])
    total=0
    for _ in range(260):
        a,b,c,d=[rng.choice(items) for _ in range(4)]
        ba=realify(np.kron(a,I));ca=realify(np.kron(I,b))
        bb=realify(np.kron(c,I));cb=realify(np.kron(I,d))
        A,E=ba+ca,ba-ca;B,F_=bb+cb,bb-cb # All D,E matrices scaled by ten.
        for v in (-4,4):
            u=3
            U=u*A+v*J@B;V=u*E-v*J@F_
            rhs=u*u*(A@A+E@E)+v*v*(B@B+F_@F_)
            assert np.array_equal(U@U.T+V@V.T,rhs)
            # For these test observables every B^2,C^2 is scalar. Positivity is exact integer arithmetic.
            deficit=100*(u*u+v*v)*ident-rhs
            assert np.array_equal(deficit,deficit[0,0]*ident) and deficit[0,0]>=0
            total+=1
    return total

def physical(rng):
    mixed=cross=0
    items=[I,-I,X,Y,Z,(3*X+4*Z)/5,(3*Y-4*X)/5,(X+Z)/3]
    for n in (2,3,4):
        gs,parity=clifford(n)
        for trial in range(45):
            vs=sorted(rng.sample(range(1<<n),rng.randrange(1,min(12,1<<n)+1)))
            where=np.ix_(vs,vs)
            # Two independent receiver Hilbert factors, including nonprojective measurements.
            B=[np.kron(rng.choice(items),I) for _ in range(2*n+1)]
            C=[np.kron(I,rng.choice(items)) for _ in range(2*n+1)]
            D=[(b+c)/2 for b,c in zip(B,C)]; E=[(b-c)/2 for b,c in zip(B,C)]
            weights=[rng.randrange(1,5) for _ in range(2*n)]
            diag=1 if trial%2 else 0
            p=np.array(weights+[diag])/sum(weights+[diag])
            LD=sum(p[j]*np.kron(g[where],D[j]) for j,g in enumerate(gs))
            LE=sum(p[j]*np.kron(g[where],E[j]) for j,g in enumerate(gs))
            pi=np.kron(parity[where],np.eye(4)); e0=np.kron(np.eye(len(vs)),E[-1])
            pd=np.kron(parity[where],D[-1])
            assert np.allclose(LD@pd+pd@LD,pi@(e0@LE-LE@e0),atol=2e-13,rtol=0)
            cross+=1
            A,_,ok=graph(vs,[1]*n)
            A=A.astype(float)
            for i,u in enumerate(vs):
                for j,v in enumerate(vs):
                    if A[i,j]:
                        axis=(u^v).bit_length()-1
                        A[i,j]=math.hypot(p[2*axis],p[2*axis+1])
            bound=math.hypot(max(np.linalg.eigvalsh(A)),p[-1])
            penalty=sum(p[j]*(np.eye(4)-B[j]@C[j])/2 for j in range(2*n+1))
            score=LD+p[-1]*pd-np.kron(np.eye(len(vs)),penalty)
            assert max(np.linalg.eigvalsh(score))<=bound+2e-12
            if ok:
                scalar=sum(p[j]*g[where] for j,g in enumerate(gs))+p[-1]*parity[where]
                assert abs(max(abs(np.linalg.eigvalsh(scalar)))-bound)<2e-12
            mixed+=1
    return mixed,cross

def recent_examples(rng):
    # Integer vectors are unnormalised. Their equal mixture is divided by twelve.
    left=np.array([2,0,0,0,0,1,1,0])
    right=np.array([0,1,1,0,0,0,0,2])
    density=np.outer(left,left)+np.outer(right,right)
    blocks=density.reshape(2,2,2,2,2,2)
    ab=np.trace(blocks,axis1=2,axis2=5).reshape(4,4)
    ac=np.trace(blocks,axis1=1,axis2=4).reshape(4,4)
    data=[(density,4,[-2,-2,0,0,4,4,4,4]),(ab,2,[-3,5,5,5]),(ac,2,[-3,5,5,5])]
    for state,d,ev in data:
        pt=state.reshape(2,d,2,d).transpose(2,1,0,3).reshape(2*d,2*d)
        for power in range(1,2*d+1):
            assert int(np.trace(np.linalg.matrix_power(pt,power)))==sum(i**power for i in ev)
    assert 2*F(1,4)**2-F(1,3)**2==F(1,72)
    pauli=[X,Y,Z]
    for i,j in product(range(3),repeat=2):
        e=1 if i==j else 0
        for ops,expected in [( [pauli[i],pauli[j],I], 8*e*(-1 if i==1 else 1)),
                             ( [pauli[i],I,pauli[j]], 8*e*(-1 if i==1 else 1)),
                             ( [I,pauli[i],pauli[j]], 4*e)]:
            assert np.trace(density@tensor(ops))==expected
    for site in range(3):
        for op in pauli:
            ops=[I,I,I];ops[site]=op
            assert np.trace(density@tensor(ops))==0
    for _ in range(100):
        a=complex(rng.randrange(-5,6),rng.randrange(1,6))
        b=complex(rng.randrange(-5,6),rng.randrange(-5,6))
        amplitude=(a*left+b*right).reshape(2,4)
        rho=amplitude@amplitude.conjugate().T
        determinant=rho[0,0]*rho[1,1]-rho[0,1]*rho[1,0]
        weight=int((a.conjugate()*a+b.conjugate()*b).real)
        assert determinant==8*weight**2 and rho.trace()==6*weight
    for n in (1,2,3,4):
        gs,_=clifford(n)
        weights=np.arange(1,len(gs)+1,dtype=float)
        weights/=sum(weights)
        h=sum(p*g for p,g in zip(weights,gs))
        r=np.linalg.norm(weights)
        _,vecs=np.linalg.eigh(h)
        state=vecs[:,-1]
        refer=np.outer(state,state.conj())
        assert np.allclose(refer@refer,refer) and abs(np.trace(refer)-1)<1e-12
        for p,g in zip(weights,gs):
            assert np.count_nonzero(np.diag(g))==0
            assert abs(np.trace(refer@g)-p/r)<1e-12
    return dict(partial_transpose_spectra_exact=3,pauli_pair_correlations_exact=27,
                pure_support_determinants=100,equal_spectrum_examples=4,guo_squared_defect="1/72")

if __name__=="__main__":
    rng=random.Random(63017)
    result=graphs()
    result["exact_two_receiver_edge_identities"]=edge_squares(rng)
    result["direct_win_operators"],result["odd_cross_terms_numerical"]=physical(rng)
    result["december_examples"]=recent_examples(rng)
    result.update(verified=True,integer_matrix_and_rational_gauges=True,
                  within_2e_12_for_direct_spectra=True)
    print(json.dumps(result,sort_keys=True))
