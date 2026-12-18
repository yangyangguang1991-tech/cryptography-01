"""priors level three. Exact evaluation of the private-injection average."""
from lowmatch import matched,count
from mobius import setup,objective
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json,math
D=10**11
ns=[6,7,8,9,10,11,12,14,16,18,20,24,28,32,36,40,48,52,56,64,72,80,84,88,90,96,112,128]
def evaluate():
    B=setup(3)
    data=[]
    for k in ns:
        cfg,z,X=json.loads(Path('L%d.json'%k).read_text())
        assert cfg==[3,3,'all',3] and z==D and type(z) is int and len(X)==len(B)
        for Y,(_,rows) in zip(X,B):
            assert len(Y)==len(rows) and len(set(map(len,Y)))==1
            assert all(type(x) is int for row in Y for x in row)
        s=math.perm(k,5)
        data.append((k,s,X,Counter({w:a*s*z*z for w,a in objective().items()})))
    for l,i,j,coeff in matched(B):
        d=B[l][0]
        for k,s,X,L in data:
            weights,den=count(d,k)
            assert s%den==0
            g=(1+(i!=j))*sum(x*y for x,y in zip(X[l][i],X[l][j]))*(s//den)
            if not g:continue
            for w,v in coeff.items():
                L[w]+=g*sum(x*y for x,y in zip(weights,v))
    result={}
    for k,s,X,L in data:
        num=L[()]+sum(abs(x) for w,x in L.items() if w)
        b=F(num,4*s*D**2)
        result[k]=b
        print(k,str(b),float(b))
    return result
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    values=evaluate()
