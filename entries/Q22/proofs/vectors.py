"""Reconstruct the coherent and projected vectors in an exact quartic number field.
Cryptography, Volume I. MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
if not __debug__:
    raise SystemExit("Enable Python assertions.")

from fractions import Fraction as F
# Compute in Q[h]/(h^4+2h^2-1), h=sqrt(sqrt(2)-1).
class E(tuple):
    def __new__(cls, z):
        return tuple.__new__(cls, z if isinstance(z,tuple) else (F(z),0,0,0))
    def __add__(s,t): return E(tuple(a+b for a,b in zip(s,E(t))))
    __radd__=__add__
    def __neg__(s): return E(tuple(-a for a in s))
    def __sub__(s,t): return s+-E(t)
    def __rsub__(s,t): return -s+t
    def __mul__(s,t):
        c=[0]*7
        for j,a in enumerate(s):
            if a:
                for k,b in enumerate(E(t)): c[j+k]+=a*b
        for j in (6,5,4):
            c[j-4]+=c[j]
            c[j-2]-=2*c[j]
        return E(tuple(c[:4]))
    __rmul__=__mul__
    def __truediv__(s,t): return s*F(1,t)
    def __bool__(s): return any(s)
h=E((0,1,0,0))
q=h*h
r=(q+1)/2
assert 2*r*r==E(1)
T=[[-q,-h,-h],[-h,r,r-1],[-h,r-1,r]]
# Sparse ket indexed by (central bit, x sign, y sign, final bit).
def add(*vs):
    ans={}
    for v in vs:
        for k,z in v.items(): ans[k]=ans.get(k,E(0))+z
    return {k:z for k,z in ans.items() if z}
def dot(u,v):
    return sum(z*v[k] for k,z in u.items() if k in v)
def act(letter,v):
    w=[]
    for (a,x,y,b),z in v.items():
        if letter=='B': w.append({(a,k,y,b):(-1)**b*z*T[x][k] for k in range(3)})
        if letter=='C': w.append({(a,x,k,1-b):z*T[y][k] for k in range(3)})
        if letter=='A': w.append({(a,x,y,b):z*[0,r,-r][x]})
        if letter=='E': w.append({(a,x,y,b):z*[0,r,-r][y]})
        if letter=='X': w.append({(1-a,x,y,b):z})
        if letter=='Z': w.append({(a,x,y,b):z*(-1)**a})
    return add(*w)
def calc(v):
    def apply(word):
        w=v
        for op in reversed(word): w=act(op,w)
        return w
    assert dot(v,v)==E(1) and apply('BB')==apply('CC')==v
    assert apply('ZBXC')==apply('XCZB')
    p=dot(add(v,apply('ZB')),add(v,apply('XC')))/4
    m=add(apply('AB'),apply('BA'))
    t=apply('CEEC')
    a=apply('AA')
    return [dot(m,m),4*dot(a,a),4*dot(a,t)-dot(v,t),dot(t,t)],p
v={(i,i+1,0,i):E(1)/2 for i in range(2)}
for a in range(2):
    for b in range(2):
        for s in (1,2): v[a,0,s,b]=E((-1)**((s-1)*(a+b)))/4
assert {k:2*z for k,z in v.items() if k[1]==1}=={(0,1,0,0):E(1)}
mom,score=calc(v)
assert mom==[(6*r-1)/4,E(1)/2,3*r/2-1,r/4] and score==(3*r-1)/2
for i in range(2):
    m,p=calc({(i,1,0,0):E(1)})
    assert m==[1+q/2,E(1),q,q/2] and p==(1+(-1)**i*r)/4
bound=F(556793,10**6)+F(443207,525*10**6)
assert bound==F(73189883,131250000) and (bound+F(1,2))**2<F(9,8)
print(json.dumps(dict(verified=True, coherent_second="1/2", projected_second="1",
                      score="(3 sqrt(2) - 2)/4", physical_bound=str(bound))))
