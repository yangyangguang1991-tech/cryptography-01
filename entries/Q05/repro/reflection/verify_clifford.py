"""Integer proof checks for the all-K Clifford construction. Python >= 3.10, stdlib."""
from itertools import product
from fractions import Fraction as F

def tr(A): return list(map(list,zip(*A)))
def mul(A,B): return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def scale(a,A): return [[a*x for x in row] for row in A]
def eye(n): return [[int(x==y) for x in range(n)] for y in range(n)]
def dot(A,B): return sum(x*y for r,s in zip(A,B) for x,y in zip(r,s))
def neg(A): return scale(-1,A)
E=eye(4)
J=[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]
A=[[2,-1,-1,0],[1,2,0,1],[1,0,2,-1],[0,-1,1,2]]
assert mul(A,tr(A))==scale(6,E) and tr(J)==neg(J) and mul(J,tr(J))==E
# These 4 x 4 integer blocks encode four times the two local measurements.
p={(0,1):scale(4,J),(6,11):scale(4,E),(7,10):scale(4,E),
   (2,3):scale(2,E),(2,5):A,(2,9):A,(4,3):neg(tr(A)),(8,3):tr(A),
   (4,5):scale(3,E),(4,9):neg(E),(8,5):E,(8,9):scale(-3,E)}
q={(0,3):scale(-4,J),(8,10):scale(4,E),(7,11):scale(-4,E),
   (6,9):scale(2,E),(1,9):neg(A),(2,9):A,(6,4):tr(A),(6,5):tr(A),
   (1,4):scale(3,E),(1,5):neg(E),(2,4):E,(2,5):scale(-3,E)}
zero=scale(0,E)
for side,M in enumerate([p,q]):
    M.update({(j,i):tr(V) for (i,j),V in M.items()})
    T=[[M.get((i//4,j//4),zero)[i%4][j%4] for j in range(48)] for i in range(48)]
    assert tr(T)==T and mul(T,T)==scale(16,eye(48))
    stride=(1,3)[side]
    assert all(((i//stride)^(j//stride))&1 for i,j in M)
    print('reflection',side,'dimension',len(T),'nonzero blocks',len(M),'square 16 I, flip OK')

# All spectator dependence reduces to two parities l,r of k before and after i.
# Use three abstract generators instead of the normal form in the proof.
# Distinct spectator words anticommute exactly when both cardinalities are odd.
def word_eval(seq,l,r):
    sign=1
    mult=[0,0,0]
    for x in seq:
        sign*=(-1)**(((l,1,r)[x])*sum(mult[y]*(l,1,r)[y] for y in range(x+1,3)))
        mult[x]+=1
    # left and right stand for WHOLE words, adjoint words cancel in opposite order.
    # Each pair is one word with its adjoint, no internal word has to be squared.
    assert mult[0]==mult[2]==2
    return sign,mult[1]%2

def check_phase(l,r,j,k,b,c):
    jp,kp=j^c,k^b
    s=(-1)**(j*(l+k+r)+jp*(l+kp+r)+r*b)
    t,e=word_eval([2]+[1]*kp+[0]+[1]*c+[0]+[1]*k+[2],l,r)
    return s*t,e

for l,r,j,k,b,c in product(range(2),repeat=6):
    assert check_phase(l,r,j,k,b,c)==((-1)**(b*j+c*k+b*c),b^c)
print('64 Clifford-word parity cases passed')

# Sum the local contractions with no reduction to the compressed effect.
def coords(v):
    j,k,s,t=v
    return 4*s*(1+j)+2*t+k,3*(2*s+j)+t*(1+k)
states=list(product(range(2),repeat=4))
for left,right in product(range(2),repeat=2):
    W=[[F(0) for _ in range(4)] for _ in range(4)]
    tot=[F(0) for _ in range(4)]
    for a,b in product(states,repeat=2):
        j,k,s,t=a
        jj,kk,ss,tt=b
        x,y=coords(a); xx,yy=coords(b)
        for h,g in product(range(2),repeat=2):
            if (jj,kk)!=(j^g,k^h):continue
            P=p.get((xx,x),zero) if h else scale(4*int(xx==x),E)
            Q=q.get((yy,y),zero) if g else scale(4*int(yy==y),E)
            sign,power=check_phase(left,right,j,k,h,g)
            assert power==(h+g)%2
            w=F(sign*dot(P,Q),4*4*4)
            if h==g==1:
                joint=[[8,0,0,0],[0,1,3,0],[0,3,1,0],[0,0,0,8]]
                assert 8*w==joint[2*ss+tt][2*s+t],(j,k,ss,tt,s,t,w)
            tot[h+2*g]+=w/16
            W[2*ss+tt][2*s+t]+=w/16
    assert tot==[1,F(3,16),F(3,16),F(3,4)]
    assert scale(32,W)==[[16,0,0,0],[0,15,3,0],[0,3,15,0],[0,0,0,16]]
    assert sum(tot)/4==F(17,32)
print('16 by 16 local transitions for each spectator parity:',*(str(u) for u in tot))
print('exact joint probability',sum(tot)/4)
# K=260 is an allowed parameter of the encryption family. The strict gap
# after squaring is exact. K=257 suffices for the abstract norm inequality.
assert 2*130+(130%2)==260
for K in [257,260]:
    gap=(K*F(1,8))**2-4*K
    assert gap>0
    print(K,'excess in squared comparison',gap)
print('PASS')
