"""Rational audit of the one-site four-matrix construction and endpoints."""
from fractions import Fraction as Q
from itertools import product

def construct(t,d):
    blocks=[]
    for h in (2,3):
        if d is None:
            R=[1 if i<2 else 2*t if i==h else 0 for i in range(4)]
            blocks.append([[r*s*Q(1,2) for s in R] for r in R])
            blocks.append([[(1-2*t*t)*int(i==j==h) for j in range(4)] for i in range(4)])
            continue
        for s in (-1,1):
            B=[[Q(0)]*4 for _ in range(4)]
            for i,j in product((0,1,h),repeat=2):
                B[i][j]=(Q(1) if i==j==h else t+s*d if j==h else t-s*d if i==h else Q(1,2))/2
            assert all(B[i][j]>=0 and B[i][j]*B[h][h]==B[i][h]*B[h][j] for i,j in product(range(4),repeat=2))
            blocks.append(B)
    for i,j in product(range(4),repeat=2):
        assert sum(B[i][j] for B in blocks)==(1 if max(i,j)<2 or i==j else 0 if min(i,j)>=2 else t)
    return blocks

def test(t,d):
    T2=t*t+Q(1,4)
    C2=T2/(t*t)
    if d is None: assert Q(1,2)<=2*t*t<1
    else: assert T2-d*d==Q(3,4) and T2>=(d+Q(1,4))**2
    B=construct(t,d)
    n=0
    # Compare the explicit mixture and the true denominator. Square to avoid irrationals.
    for U,V in product(scores,repeat=2):
        A=sum(abs(sum(U[i]*V[j]*b[i][j] for i,j in product(range(4),repeat=2))) for b in B)
        D=abs(U[0]*V[0]+U[1]*V[1]+U[2]*V[2])+abs(U[0]*V[1]+U[1]*V[0]+U[3]*V[3])
        D+=t*sum(abs(U[i]*V[j]) for i,j in product(range(4),repeat=2) if (i<2)!=(j<2))
        assert A*A<=C2*D*D
        n+=1
    return n

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    scores=list(product((-1,0,1),repeat=4))+[(7,-5,3,-2),(0,1,-3,2)]
    # (t+d)(t-d)=1/2. Choose t+d rational in the range of the theorem.
    vals=[Q(3,4),Q(1),Q(5,4),Q(2),Q(29,10)]
    n=sum(test(t,None) for t in (Q(1,2),Q(5,9),Q(2,3),Q(7,10)))
    for v in vals:
        t,d=(v+1/(2*v))/2,(v-1/(2*v))/2
        n+=test(t,d)
    # Boundary d=11/8 has T=13/8 and t^2=153/64, with equality in T-d >=1/4.
    assert Q(13,8)**2-Q(1,4)==Q(11,8)**2+Q(1,2)==Q(153,64)
    pairs = len(scores)**2
    if pairs != 6889 or n != 9*pairs:
        raise ArithmeticError("Unexpected comparison count")
    print('PASS', pairs, 'ordered score pairs at 9 mass points,', n, 'comparisons and boundary')
