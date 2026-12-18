"""Second arithmetic check. Reads only the choice of rows from mobius.py.
This version counts crossings in the unreduced string. It uses the largest
signed orbit word after numbering labels by last occurrence."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction
from mobius import setup
import json,sys

@lru_cache(None)
def canonical(raw):
    cand=[]
    for word in [raw,raw[::-1]]:
        for change in (1,-1):
            W=[x*change for x in word]
            parity=sum(x<0<y and -x!=y for j,y in enumerate(W) for x in W[:j])
            left=[x for x in W if x>0]
            right=[x for x in W if x<0]
            for u in [left,right]:
                while any(a==b for a,b in zip(u,u[1:])):
                    i=next(i for i in range(len(u)-1) if u[i]==u[i+1])
                    del u[i:i+2]
            A=left+right
            names=list(dict.fromkeys(abs(x) for x in reversed(A)))
            key=tuple((names.index(abs(x))+1)*(1 if x>0 else -1) for x in A)
            cand.append((key,(-1)**parity))
    a,s=max(cand)
    return a,0 if (a,-s) in cand else s

def check(file):
    with open(file,encoding='utf8') as f:config,D,factors=json.load(f)
    t=config[0]
    blocks=setup(*config)
    assert type(D) is int and D>0 and len(blocks)==len(factors)
    result=defaultdict(int)
    step=defaultdict(int)
    for word in [(),(1,),(-1,),(1,-1)]:
        a,s=canonical(word)
        result[a]+=D**2*s
    for (d,rows),F in zip(blocks,factors):
        assert len(rows)==len(F) and len(set(map(len,F)))==1
        assert all(type(z) is int for vec in F for z in vec)
        for i,row in enumerate(rows):
            for j,col in enumerate(rows[:i+1]):
                h=sum(x*y for x,y in zip(F[i],F[j]))*(1 if i==j else 2)
                if h==0:continue
                for u,a in row:
                    for v,b in col:
                        for w in (u,v):
                            assert len(w)<=t and set(range(1,d+1))<=set(map(abs,w))<=set(range(1,t+1))
                        mult=h*a*b
                        for mask in range(1<<d):
                            z=mult*(-1)**mask.bit_count()
                            for same in [False,True] if t>d else [False]:
                                def label(x):
                                    r=abs(x)
                                    new=(r>d and not same) or (r<=d and (mask>>(r-1))&1)
                                    return x+(t if x>0 else -t)*new
                                key,s=canonical(u[::-1]+tuple(map(label,v)))
                                if not same:result[key]+=s*z
                                step[key]+=s*z*(t-d)*(1 if same else -1)
    def bound(coeff):
        return Fraction(coeff[()]+sum(abs(x) for w,x in coeff.items() if w),4*D**2)
    print(file,bound(result),bound(step),flush=True)
if __name__=='__main__':
    for path in sys.argv[1:] or ['fine4.json']: check(path)

