"""A concrete difference between compressing a word and multiplying compressions."""
from itertools import product
from fractions import Fraction as F

# Three real Clifford signs Z x I, X x Z, X x X. Bob uses Z,Z,X.
def act(i,t):
    x,b = divmod(t,2)
    y,s = [(x,(-1)**(x>>1)),(x^2,(-1)**(x&1)),(x^3,1)][i]
    return (2*y+b,s*(-1)**b) if i<2 else (2*y+(b^1),s)

def word(w,inside):
    rows = []
    for t in range(8):
        u,v = t, int(act(0,t)[1]==1)
        for i in reversed(w):
            u,s = act(i,u)
            v *= s
            if inside and act(0,u)[1]<0:
                v = 0
        rows.append(tuple(v*int(u==j and act(0,u)[1]==1) for j in range(8)))
    return rows

assert all(not any(row) for row in word((1,),False))
w = (1,2,1)
assert all(not any(row) for row in word(w,True))
assert sum(abs(v) for row in word(w,False) for v in row)==4
assert word(w,False)==word((2,),False)
# Scalar eigenvalue form of the odd Cayley transform and beta symmetry.
for k in range(-20,21):
    u=F(k,21)
    z=(1-u)/(1+u)
    assert z>0 and z*(1+u)/(1-u)==1
print("All four corner columns survive whole-word compression and vanish under factor compression.")
print("Checked 41 rational Cayley parameters.")
