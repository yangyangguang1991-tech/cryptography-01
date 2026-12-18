"""Rational checks of the two scalar identities in the restricted dual."""
from fractions import Fraction as F

# A pair (x,y) denotes x + y sqrt(2). Put D = 1+(sqrt(2)-1)b.
def times(u,v):
    x,y=u
    a,b=v
    return x*a+2*y*b, x*b+y*a

for k in range(2,4097):
    b=F(1,k)
    D=(1-b,b)
    a=(b,(1-b)/2)
    # 2t=1/D and c=1-(1+b)t. Clear 2D(1-b).
    left=((2*D[0]-1-b)*(1-b)+2*b,2*D[1]*(1-b))
    if left!=times((2,0),times(a,a)):
        raise ArithmeticError(k)
    # 4t(a-b)/(1-b)=1/a, after multiplying by D a(1-b).
    if times((2,0),times((a[0]-b,a[1]),a))!=times(D,(1-b,0)):
        raise ArithmeticError(k)
print("PASS 4095 pairs of exact identities")
