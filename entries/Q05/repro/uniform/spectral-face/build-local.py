"""Integer word coefficients for spectral interval, state stationarity and receiver best-response tests."""
from collections import Counter
from functools import lru_cache
from importlib import util
from itertools import combinations,permutations
import argparse,json
from pathlib import Path

HERE=Path(__file__).resolve().parent
ED=HERE.parent if (HERE.parent/'limit-four').is_dir() else HERE.parents[2]/'outputs'/'manuscript-2026-12-04-v2'
spec=util.spec_from_file_location('kernels',ED/'limit-four'/'generate-limit.py')
gen=util.module_from_spec(spec);spec.loader.exec_module(gen)
TABLE=ED/'limit-four'/'level4-integer-sdp.json'
NAMES={tuple(map(tuple,w)):i for i,w in enumerate(json.loads(TABLE.read_bytes())['variables'])}

@lru_cache(None)
def signed(word):
    phase,w=gen.normalized(word);s,name=gen.orbit(w)
    return (NAMES[name],phase*s) if s else (0,0)

def terms(poly):
    rr=Counter()
    for c,w in poly:
        j,s=signed(w);rr[j]+=c*s
    return tuple(sorted((i,c) for i,c in rr.items() if c))

def local_table(n,d,mode):
    allblocks=[];equalities=set()
    def make(t,kind,physical=False):
        if physical:
            # Slot zero is the receiver key in every entry. Other slots are numbered from one.
            rows0=[w for w in gen.shapes(t,1) if all(s==0 for s,_ in w)]
        else:rows0=gen.shapes(t)
        def ar(w):return len({i for _,i in w if not physical or i!=0})
        def H(f):return (((0,f),),((1,f),),((0,f),(1,f)))
        @lru_cache(None)
        def entry(a,b,match):
            ix=int(physical)
            assignment={j+ix:i+ix for i,j in match}
            if physical:assignment[0]=0
            right=tuple((s,assignment.get(i,20+i)) for s,i in b)
            left=a[::-1]
            if kind=='receiver':
                xr=tuple(i for _,i in left+right)
                if any(xr.count(j)%2 for j in set(xr)):return ()
                # Compare the referee Clifford product of the moment word to Gamma_i or the identity.
                def value(order,hasC):
                    labels=(0,)+order+((0,) if hasC else ())
                    phase=(-1)**sum(i>j for k,i in enumerate(labels) for j in labels[k+1:])
                    word=tuple((0,i) for i in labels[:len(labels)-int(hasC)])+(((1,0),) if hasC else ())
                    return phase,word
                return terms([value(xr,False),value(xr,True)])
            if kind=='state':
                poly=[(1,left+right+x) for x in H(40)]+[(1,x+left+right) for x in H(40)]
                poly.extend((-2,left+x+right) for x in H(40))
                return terms(poly)
            if kind=='top':
                poly=[(4*n-d,left+right)]+[(-d,left+x+right) for x in H(40)]
            elif kind=='positive':
                poly=[(1,left+right)]+[(1,left+x+right) for x in H(40)]
            elif kind=='product':
                P=((),)+H(40);R=((),)+H(41)
                poly=[(4*n,left+x+right) for x in P]+[(-d,left+x+z+right) for x in P for z in R]
            else:raise ValueError(kind)
            return terms(poly)
        for j in range(t+1):
            marks=[(k,anc) for k,w in enumerate(rows0) for anc in permutations(range(ar(w)),j)]
            upper=[]
            for i,(aa,anc) in enumerate(marks):
                for bb,bnc in marks[i:]:
                    match=tuple(zip(anc,bnc));rr=Counter();rr2=Counter()
                    for l in range(j+1):
                        sign=(-1)**(j-l)
                        for sub in combinations(match,l):
                            for ind,c in entry(rows0[aa],rows0[bb],tuple(sorted(sub))):rr[ind]+=sign*c
                            if physical:
                                rev=tuple(sorted((b,a) for a,b in sub))
                                for ind,c in entry(rows0[bb],rows0[aa],rev):rr2[ind]+=sign*c
                    if physical:
                        diff=Counter(rr);diff.subtract(rr2);tt=tuple(sorted((i,c) for i,c in diff.items() if c))
                        if tt:
                            if tt[0][1]<0:tt=tuple((i,-c) for i,c in tt)
                            equalities.add(tt)
                    upper.append(sorted((i,c) for i,c in rr.items() if c))
            allblocks.append(dict(kind=kind,degree=t,overlap=j,word_types=rows0,rows=marks,upper_row_major=upper))
    if mode in ('interval','all'):
        make(3,'top');make(3,'positive');make(2,'product')
    if mode in ('stationarity','all'):
        make(3,'state');make(3,'receiver',True)
        inserts=(((0,40),),((1,40),),((0,40),(1,40)))
        for word in gen.shapes(6):
            eq=terms([(1,word+x) for x in inserts]+[(-1,x+word) for x in inserts])
            if eq:
                if eq[0][1]<0:eq=tuple((i,-c) for i,c in eq)
                equalities.add(eq)
    return dict(target=[n,d],mode=mode,blocks=allblocks,equalities=sorted(equalities))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('n',type=int);p.add_argument('d',type=int)
    p.add_argument('--mode',choices=['interval','stationarity','all'],default='interval')
    p.add_argument('--write',type=Path,required=True)
    a=p.parse_args();table=local_table(a.n,a.d,a.mode)
    a.write.write_text(json.dumps(table,separators=(',',':'))+'\n')
    print('rows',[(b['kind'],len(b['rows'])) for b in table['blocks']],'stationarity equations',len(table['equalities']))
