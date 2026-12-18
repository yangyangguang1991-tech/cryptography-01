"""Exact orbit coefficients for the unsplit degree-two test."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import permutations, product
from collections import defaultdict
from pathlib import Path
import json
import time


ZERO=(F(0),);ONE=(F(1),)
def trim(p):
    p=list(p)
    while len(p)>1 and not p[-1]:p.pop()
    return tuple(p)
def plus(p,q):
    r=[F(0)]*max(len(p),len(q))
    for i,a in enumerate(p):r[i]+=a
    for i,a in enumerate(q):r[i]+=a
    return trim(r)
def times(p,q):
    r=[F(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):r[i+j]+=a*b
    return trim(r)
def scale(p,s):return trim([s*a for a in p])
def falling_poly(r):
    p=ONE
    for j in range(r):p=times(p,(F(-j),F(1)))
    return p
def falling(n,r):
    ans=1
    for j in range(r):ans*=n-j
    return ans
def evaluate(p,m):
    ans=F(0)
    for a in reversed(p):ans=ans*m+a
    assert ans.denominator==1
    return ans.numerator

def reduce_word(word):
    b=[];c=[];sign=1
    for kind,j in word:
        if kind=='b':
            sign*=(-1)**sum(i!=j for i in c)
            if b and b[-1]==j:b.pop()
            else:b.append(j)
        elif c and c[-1]==j:c.pop()
        else:c.append(j)
    return sign,tuple(('b',i) for i in b)+tuple(('c',i) for i in c)
def renamed(word):
    names={}
    return tuple((kind,names.setdefault(j,len(names))) for kind,j in word)
def moment(word):
    candidates=[]
    for reverse,swap in product((False,True),repeat=2):
        w=word[::-1] if reverse else word
        if swap:w=tuple(('c' if kind=='b' else 'b',j) for kind,j in w)
        sign,w=reduce_word(w);candidates.append((renamed(w),sign))
    key=min(w for w,sg in candidates)
    signs={sg for w,sg in candidates if w==key}
    return (0,()) if len(signs)>1 else (signs.pop(),key)

def orbit(word,group_of):
    names=defaultdict(dict);out=[]
    for kind,j in word:
        g=group_of[j];out.append((kind,g,names[g].setdefault(j,len(names[g]))))
    return tuple(out)
def ranks(orb,number_groups):
    return [len({j for _,g2,j in orb if g2==g}) for g in range(number_groups)]

def column_permutations(shape):
    if shape=='trivial':return [(tuple(range(4)),1)]
    if shape=='standard':
        p=list(range(4));p[0],p[2]=p[2],p[0]
        return [(tuple(range(4)),1),(tuple(p),-1)]
    if shape=='symmetric':
        result=[]
        for a,b in product((False,True),repeat=2):
            p=list(range(4))
            if a:p[0],p[2]=p[2],p[0]
            if b:p[1],p[3]=p[3],p[1]
            result.append((tuple(p),(-1)**(a+b)))
        return result
    result=[]
    for p3 in permutations((0,2,3)):
        p=list(range(4))
        for a,b in zip((0,2,3),p3):p[a]=b
        inversions=sum(p3[i]>p3[j] for i in range(3) for j in range(i+1,3))
        result.append((tuple(p),(-1)**inversions))
    return result

def sector_specs():
    b=lambda i:('b',i);c=lambda i:('c',i)
    return [
      dict(name='trivial',offset=0,small_sizes=(),factor=1,group_of={i:0 for i in range(4)},
           seeds=[(),(b(0),),(c(0),),(b(0),c(0)),(b(0),b(1)),(b(0),c(1)),(c(0),c(1))]),
      dict(name='standard',offset=1,small_sizes=(1,),factor=1,group_of={0:0,1:0,2:1,3:0},
           seeds=[(b(0),),(c(0),),(b(0),c(0)),(b(0),b(2)),(b(0),c(2)),(c(0),c(2)),
                  (b(0),b(1)),(b(0),c(1)),(c(0),c(1))]),
      dict(name='symmetric',offset=2,small_sizes=(2,),factor=2,group_of={0:0,1:0,2:1,3:1},
           seeds=[(b(0),b(1)),(b(0),c(1)),(c(0),c(1))]),
      dict(name='antisymmetric',offset=2,small_sizes=(1,1),factor=1,group_of={0:0,1:0,2:1,3:2},
           seeds=[(b(0),b(2)),(b(0),c(2)),(c(0),c(2))])]

def make_columns(spec):
    columns=[];ng=1+len(spec['small_sizes'])
    for seed in spec['seeds']:
        orbit_counts=defaultdict(int)
        for perm,sg in column_permutations(spec['name']):
            w=tuple((kind,perm[j]) for kind,j in seed)
            orbit_counts[orbit(w,spec['group_of'])]+=sg
        col={}
        for orb,count in orbit_counts.items():
            if not count:continue
            r=ranks(orb,ng)
            # Common scaling is factor*m*(m-1). Divide by orbit size.
            numerator=[(F(0),F(-1),F(1)),(F(-1),F(1)),ONE][r[0]]
            denom=1
            for size,rk in zip(spec['small_sizes'],r[1:]):denom*=falling(size,rk)
            assert denom>0
            col[orb]=scale(numerator,F(count*spec['factor'],denom))
        columns.append(col)
    return columns

@lru_cache(None)
def orbit_pair_moments(u,v,small_sizes):
    """Sum moment(u* v) over two complete row-group orbits, symbolically.

    Each partial matching of v's abstract indices with u's indices specifies
    one equality pattern. Count it by (m)_t times falling factorials of the
    fixed small groups. No evaluation at sample K is involved.
    """
    ng=1+len(small_sizes);ru=ranks(u,ng)
    vvars=[]
    for _,g,j in v:
        if (g,j) not in vvars:vvars.append((g,j))
    result={}
    def visit(pos,mapping,used,new_counts):
        if pos==len(vvars):
            counts=[ru[g]+new_counts[g] for g in range(ng)]
            multiplicity=1
            for size,rk in zip(small_sizes,counts[1:]):multiplicity*=falling(size,rk)
            if multiplicity==0:return
            labels={}
            def label(g,j):return labels.setdefault((g,j),len(labels))
            wu=tuple((kind,label(g,j)) for kind,g,j in u)
            wv=tuple((kind,label(g,mapping[g,j])) for kind,g,j in v)
            sg,key=moment(wu[::-1]+wv)
            if sg:result[key]=plus(result.get(key,ZERO),scale(falling_poly(counts[0]),sg*multiplicity))
            return
        g,j=vvars[pos]
        for target in list(range(ru[g]))+[ru[g]+new_counts[g]]:
            if target in used[g]:continue
            fresh=target>=ru[g]
            mapping[g,j]=target;used[g].add(target);new_counts[g]+=fresh
            visit(pos+1,mapping,used,new_counts)
            new_counts[g]-=fresh;used[g].remove(target);del mapping[g,j]
    visit(0,{},[set() for _ in range(ng)],[0]*ng)
    return {key:p for key,p in result.items() if p!=ZERO}

@lru_cache(None)
def symbolic_blocks():
    sectors=[];keys=set()
    for spec in sector_specs():
        columns=make_columns(spec);size=len(columns);entries={}
        for i in range(size):
            for j in range(i,size):
                cell={}
                for ou,cu in columns[i].items():
                    for ov,cv in columns[j].items():
                        for key,count in orbit_pair_moments(ou,ov,spec['small_sizes']).items():
                            term=times(times(cu,cv),count)
                            cell[key]=plus(cell.get(key,ZERO),term)
                cell={key:p for key,p in cell.items() if p!=ZERO}
                for key,p in cell.items():
                    assert len(p)<=5,('Degree > 4',spec['name'],i,j,key,p)
                    assert all(a.denominator==1 for a in p)
                entries[i,j]=cell;entries[j,i]=cell;keys.update(cell)
        sectors.append(dict(spec,columns=columns,size=size,entries=entries))
    keys=tuple(sorted(keys,key=lambda w:(len(w),w)))
    assert len(keys)==19 and keys[0]==()
    return keys,tuple(sectors)

def evaluate_exact(K,split_swap=False):
    if split_swap:raise ValueError("Unsplit verification only")
    if not isinstance(K,int) or K<4:raise ValueError('K must be an integer >=4')
    keys,sectors=symbolic_blocks();out=[]
    for sec in sectors:
        m=K-sec['offset'];size=sec['size']
        array={}
        for a,key in enumerate(keys):
            for i in range(size):
                for j in range(size):array[a,i,j]=evaluate(sec['entries'][i,j].get(key,ZERO),m)
        out.append(array)
    return keys,out
