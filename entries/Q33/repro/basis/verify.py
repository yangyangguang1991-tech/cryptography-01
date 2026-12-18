"""Integer-only verification of the two-source construction.  Python 3, no packages.
For any pair of source registers the order is qubit, Bob, Charlie.
The coordinates are coefficients of 1, i, sqrt(6), i sqrt(6).
"""
from fractions import Fraction as F
from itertools import product

Z = (0,0,0,0)
def real(n):
    return (n,0,0,0)
def add(x,y):
    return tuple(i+j for i,j in zip(x,y))
def bar(x):
    a,b,c,d=x
    return a,-b,c,-d
def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f+6*(c*g-d*h), a*f+b*e+6*(c*h+d*g),
            a*g-b*h+c*e-d*f, a*h+b*g+c*f+d*e)
def accum(d,k,t):
    d[k]=add(d.get(k,Z),t)
def combine(*terms):
    d={}
    for n,x in terms:
        for k,t in x.items():accum(d,k,mul(real(n),t))
    return {k:v for k,v in d.items() if v!=Z}
def dot(x,y,denominator=1):
    s=Z
    for k,t in x.items():s=add(s,mul(bar(t),y.get(k,Z)))
    assert s[1:]==(0,0,0),s
    return F(s[0],denominator)
def outer(u,v):
    return {(a,b):mul(x,y) for a,x in u.items() for b,y in v.items()}
def matrix(groups):
    columns=[{} for _ in range(12)]
    for w,locations in groups:
        if isinstance(w,int):w=real(w)
        for i,j in locations:
            assert 0<=i<j<12 and i not in columns[j]
            columns[j][i]=w
            columns[i][j]=bar(w)
    for i,j in product(range(12),repeat=2):
        assert dot(columns[i],columns[j])==16*(i==j)
    return columns
# Column dictionaries for 4P and 4Q.
Y=(0,-4,0,0)
R=(0,0,1,0)
N=(0,0,-1,0)
P=matrix([(Y,[(0,1)]),(2,[(2,3)]),(R,[(2,5),(2,9),(3,8)]),
          (N,[(3,4)]),(3,[(4,5)]),(-1,[(4,9)]),(1,[(5,8)]),
          (4,[(6,11),(7,10)]),(-3,[(8,9)])])
Q=matrix([(Y,[(0,3)]),(3,[(1,4)]),(-1,[(1,5)]),(N,[(1,9)]),
          (1,[(2,4)]),(-3,[(2,5)]),(R,[(2,9),(4,6),(5,6)]),
          (2,[(6,9)]),(-4,[(7,11)]),(4,[(8,10)])])
# Tensors for 2U and sqrt(8)V.
u={(j,b,c):real(1) for j in (0,1) for b,c in [(0,j),(j+1,j+2)]}
v={(f,b,c):real((-1)**(f*j)) for f,j in product((0,1),repeat=2)
   for b,c in [(j,0),(2+j,1+j)]}
assert dot(u,u)==4 and dot(v,v)==8
uv=outer(u,v)
assert dot(uv,uv)==32
def first(x):
    """4 Z_R Z_F P"""
    d={}
    for ((r,b,c),(f,l,m)),val in x.items():
        for t,g in P[4*b+l].items():
            a,h=divmod(t,4)
            accum(d,((r,a,c),(f,h,m)),mul(g,mul(real((-1)**(r+f)),val)))
    return d
def second(x):
    """4 X_R X_F Q"""
    d={}
    for ((r,b,c),(f,l,m)),val in x.items():
        for t,g in Q[3*c+m].items():
            a,h=divmod(t,3)
            accum(d,((1-r,b,a),(1-f,l,h)),mul(g,val))
    return d
def proj(x):
    """64 Pi"""
    temp=combine((4,x),(1,second(x)))
    return combine((4,temp),(1,first(temp)))
def project_leaf(x):
    d={}
    for (i,j),a in x.items():
        if j in v:accum(d,i,mul(a,bar(v[j])))
    return combine((1,d))
def center(y):
    """512 A on one central system"""
    return project_leaf(proj(outer(y,v)))
def act(x):
    """512 A tensor identity on a central system and one leaf"""
    cached={}
    d={}
    for (i,j),val in x.items():
        if i not in cached:cached[i]=center({i:real(1)})
        for h,g in cached[i].items():accum(d,(h,j),mul(g,val))
    return combine((1,d))
p=F(17,32)
M=[dot(uv,first(uv),32*4),dot(uv,second(uv),32*4),
   dot(uv,first(second(uv)),32*16)]
assert M==[F(3,16),F(3,16),F(3,4)]
win=proj(uv)
assert dot(win,win,32*64**2)==dot(uv,win,32*64)==p
assert center(u)==combine((272,u))
d=combine((1,win),(-34,uv))
x=act(d)
w=combine((512**2,d),(2*512,x),(8,act(x)))
D=64*512**2
assert not project_leaf(d) and not project_leaf(w)
z=dot(d,w,32*64*D)
t=dot(w,w,32*D**2)
a=dot(w,act(w),32*512*D**2)
b=dot(w,proj(w),32*64*D**2)
r=F(9,5)
constant=2*r*z+r*r*(a-p*t)
loss=r*r*(a+F(4,7)*t)
assert constant-loss/218>F(4,7)
assert (218*(p-F(1,2))+F(4,7))**2>F(218,4)
assert 218>16**2/4
print("P,Q involutions; moments",*[str(x) for x in M],"p",p)
print("z,t,a,b",z,t,a,b)
print("constant,loss",constant,loss)
print("excess over target in reduced expression at 218",constant-loss/218-F(4,7))
