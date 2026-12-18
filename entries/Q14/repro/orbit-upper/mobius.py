"""Signed moment orbits and shared-label difference blocks. Pure Python."""
from itertools import permutations
from collections import Counter
from functools import lru_cache

def rename(w,keep=0):
    table={x:x for x in range(1,keep+1)}
    return tuple((1 if x>0 else -1)*table.setdefault(abs(x),len(table)+1) for x in w)

def reduce_word(w):
    b,c=[],[]
    sign=1
    for x in w:
        if x>0:
            if (len(c)-c.count(-x))%2: sign=-sign
            side=b
        else: side=c
        if side and side[-1]==x: side.pop()
        else: side.append(x)
    return sign,tuple(b+c)

@lru_cache(None)
def orbit(w):
    vals=[]
    for raw in (w,w[::-1]):
        for sw in (1,-1):
            s,word=reduce_word(tuple(sw*x for x in raw))
            vals.append((rename(word),s))
    a,s=min(vals)
    return a,0 if (a,-s) in vals else s

def moment(w):
    s,word=reduce_word(w)
    a,g=orbit(rename(word))
    return a,s*g

def word_list(level,extra=99,parts='all'):
    words=[]
    def add(w,m):
        k=len(w)
        if k<level or (m<=extra and (parts=='all' or str(min(sum(x>0 for x in w),sum(x<0 for x in w))) in parts)):
            words.append((w,m))
        if k==level:return
        for i in range(1,m+2):
            if not w or w[-1]>0 and w[-1]!=i:
                add(w+(i,),max(m,i))
            if not w or w[-1]!=-i:
                add(w+(-i,),max(m,i))
    add((),0)
    return words

def seeds(words,d):
    ans=[]
    for w,m in words:
        for marks in permutations(range(1,m+1),d):
            ix={x:i+1 for i,x in enumerate(marks)}
            ans.append(tuple((1 if x>0 else -1)*ix.setdefault(abs(x),len(ix)+1) for x in w))
    return ans

def symmetry(w,d,bits):
    v=[]
    for x in w:
        i=abs(x)
        if i<=2*(d//2) and bits>>((i+1)//2)&1:
            i=1+((i-1)^1)
        v.append((-1 if bits&1 else 1)*(1 if x>0 else -1)*i)
    s,r=reduce_word(v)
    return s,rename(r,d)

def sectors(words,d):
    rows=seeds(words,d)
    seen=set()
    group=range(2**(1+d//2))
    blocks=[[] for j in group]
    for w in rows:
        if w in seen: continue
        terms=[symmetry(w,d,g) for g in group]
        seen.update(v for s,v in terms)
        for chi in group:
            x=Counter()
            for g,(s,v) in enumerate(terms):
                x[v]+=s*(-1)**((g&chi).bit_count())
            vec={v:a for v,a in x.items() if a}
            if vec:
                den=abs(next(iter(vec.values())))
                blocks[chi].append(tuple((v,a//den) for v,a in sorted(vec.items())))
    assert len(seen)==sum(map(len,blocks))==len(rows)
    return [b for b in blocks if b]

def entry(row,col,d,local=False):
    val=Counter()
    for w,alpha in row:
        for v,beta in col:
            off=max([d]+list(map(abs,w+v)))
            for mask in range(1<<d):
                vv=tuple(x if ((abs(x)>d and local) or (abs(x)<=d and (mask>>(abs(x)-1))&1)) else (x+off if x>0 else x-off) for x in v)
                m,s=moment(w[::-1]+vv)
                if s: val[m]+=alpha*beta*s*(-1)**(d-mask.bit_count())
    return {m:c for m,c in val.items() if c}

def setup(level=3,extra=99,parts='all',dmax=99):
    return [(d,b) for d in range(min(level,dmax)+1) for b in sectors(word_list(level,extra,parts),d)]

def objective():
    val=Counter({():1})
    for w in [(1,),(-1,),(1,-1)]:
        m,s=moment(w)
        val[m]+=s
    return val

def entries(blocks):
    for k,(d,block) in enumerate(blocks):
        for j,col in enumerate(block):
            for i in range(j+1):
                yield k,i,j,entry(block[i],col,d)

if __name__=='__main__':
    for level in range(1,5):
        blocks=setup(level)
        print(level,[(d,len(b)) for d,b in blocks],flush=True)

