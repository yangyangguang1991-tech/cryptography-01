"""Independent normalized occupation check for the 179-direction model.
Reuses the exploratory sparse routines but no integer-verifier transitions.
Requires NumPy and SciPy.  Run from this directory with python -B numeric.py.
"""
import sys
sys.dont_write_bytecode=True
from response import Vector, report, csc_matrix, np
from math import sqrt

def cross(u,L,R):
    # Common occupation columns. The first bit is the exponent of
    # the distinguished site generator, not its eigenvalue.
    def packed(A):
        labels=np.unique(A.indices//288)
        p=np.searchsorted(labels,A.indices//288)
        W=csc_matrix((A.data,(A.indices%288,p)),shape=(288,len(labels)))
        return labels,W
    a,x=packed(L);b,y=packed(R)
    out=0.
    c,ix,iy=np.intersect1d(a,b,assume_unique=True,return_indices=True)
    parity=np.array([sum(w[12:])%2 for w in u.occ])
    for e in (0,1):
        indices=np.flatnonzero(parity[c]==e)
        for i in range(0,len(indices),2048):
            v=indices[i:i+2048]
            A=u.ops[0][0][e]@x[:,ix[v]]
            B=u.ops[1][0][e]@y[:,iy[v]]
            out+=A.conj().multiply(B).sum().real
    return out

def evaluate(folder='big'):
    u=Vector(folder)
    u.init()
    Z=[]
    a0=u.q*4/u.K
    a1=c3=e3=b4=0.
    for side,T in enumerate(u.T):
        F=u.diag(T,side)
        G=u.diag(T,1-side,True)
        a1+=u.inner(F,G)
        del F
        S=u.op(T,side)
        b4+=np.vdot(S.data,S.data).real
        c3+=u.inner(S,G)
        del G
        O=u.diag(u.T[1-side],side)
        e3+=u.inner(S,O)
        del O
        report('second action',side,S.nnz)
        Z.append(S)
    g=cross(u,*Z)
    score=(a0+.5*a1-.125*c3-.5*e3+.25*g-.44*b4)/4
    print('A0 A1 C E B4 G',a0,a1,c3,e3,b4,g)
    print('lower score',score,'threshold',.5+.5/sqrt(u.K))
    assert score>.5+.5/sqrt(u.K)
if __name__=='__main__':
    evaluate()
