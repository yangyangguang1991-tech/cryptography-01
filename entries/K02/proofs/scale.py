"""Check the two parameter readings at cross mass two, including all minors.
Cryptography, Volume I. MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
import json
if not __debug__:
    raise SystemExit("Enable Python assertions.")

from fractions import Fraction as F
# Raw weights. The common normalization is 24.
shared = [[(0,0,1),(1,1,1),(2,2,2)],[(0,1,1),(1,0,1),(3,3,2)]]
cells = [(i,j) for i in range(4) for j in range(4) if i//2 != j//2]
for b,alpha,beta,z in [([0,4,8,15],[3,4,7,0,0,14,0,0],[4,3,0,7,0,0,14,0],F(2,5)),
                      ([0,1,2,9],[6,1,7,0,0,14,0,0],[1,6,0,7,0,0,14,0],F(1,6))]:
    assert all(a>=0 and d>=0 and a+d<=14 for a,d in zip(alpha,beta))
    for w,route in enumerate((alpha,beta)):
        m=[0]*4
        q=[0]*4
        table = shared[w]+[(i,j,F(2*k,14)) for (i,j),k in zip(cells,route)]
        for i,j,t in table:
            m[i]+=t
            q[i]+=t*F(b[j],b[-1])
        assert m==[2,2,4*(1-w),4*w] and sum(m)==8
        assert all(q[i]==m[i]*(z if w==0 else F(1,2)) for i in range(4))
        assert all(q[i]*m[j]==q[j]*m[i] for i in range(4) for j in range(i))
print(json.dumps(dict(verified=True, witnesses=2, minors=24, shared_masses=["1/3","1/3"])))
