"""Dimension-independent certificate for the all-K finite gain."""
from moments import *
# Raw scale factors: base=4 centre, expansion=8 full ket, P=64 Pi, Ac=256 A.
psi=expand(base)
assert dot(psi,psi)==64
p0=F(17,32)
assert A(base)==scale(136,base)
pr=P(psi)
assert pr==transform(transform(psi,1),0)
assert P(pr)==scale(64,pr)
w=plus(pr,scale(-34,psi))
assert not squeeze(w)
moments=[]
u=w
for j in range(4):
    moments.append(F(dot(w,u),512**2*256**j))
    u=Ac(u)
assert moments==[F(255,1024),F(655,32768),F(13043,4194304),F(174593,268435456)]
m0,m1,m2,m3=moments
a=F(7,4)
x=a*(m0+4*m1)
t=a*a*(m0+8*m1+16*m2)
y=a*a*(m1+8*m2+16*m3)
z=plus(scale(a/512,w),scale(a/(512*64),Ac(w)))
assert not squeeze(z)
assert x==F(dot(z,pr),512) and dot(z,z)==t and dot(z,Ac(z))==256*y
assert dot(z,P(z))>=64*x*x/p0
delta=F(4,7)
slope=2*x+y-p0*t-delta
at218=slope*218+x*x/p0-y-delta*t
assert slope==F(5647277,1879048192)>0
assert at218==F(9809714499,31943819264)>0
# d(K) = (K/32+4/7)^2 - K/4, shown by positive coefficients about 218.
poly=[(F(218,32)+delta)**2-F(218,4),2*(F(218,32)+delta)/32-F(1,4),F(1,32**2)]
assert all(c>0 for c in poly)
print('moments',*[str(c) for c in moments])
print('x,t,y',x,t,y)
print('affine excess at K=218 and slope',at218,slope)
print('squared margin in powers of (K-218)',*[str(c) for c in poly])
print('PASS all integers K >= 218')
