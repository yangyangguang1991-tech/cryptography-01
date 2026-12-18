"""Exact symbolic S_K reduction of the real, swap-symmetric level-two NPA.

For K>=4, builds four blocks of sizes 7,9,3,3 with 18 free moments.
No full (3K^2+1)-square moment matrix is constructed by build_reduced().
Coefficients are derived by orbit counting, not polynomial interpolation.
Only NumPy is required; Fraction is used for symbolic coefficient arithmetic.

API:
    model = build_reduced(K, whiten=True, split_swap=False)
    # model['blocks'][s][a] is coefficient a of sector s, a=0,...,18.
    # y[0]=1; PSD means all sum_a y[a]*blocks[s][a] are PSD.
    # Maximize model['objective'] @ y for the operator H_K.
    # MoE winning bound is 1/4 + H_K/(4K).
    # model['weights'] are the sector multiplicities for logdet barriers.
    exact = evaluate_exact(K)  # integer coefficients, no whitening
    # split_swap=True further gives blocks 4,3,5,4,1,2,2,1.
    validate_full(K)          # diagnostic: compare against npa_explore.build

Run directly to validate K=8,9 and export the universal polynomial coefficients.
This constructs a relaxation. Numerical optimization is not an exact proof.
"""
from functools import lru_cache
from fractions import Fraction as F
from itertools import permutations, product
from collections import defaultdict
from pathlib import Path
import json
import time
import numpy as np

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

def swap_bases():
    """Constant integer bases for the + and - eigenspaces of b<->c.

    The signs include c_i b_j=-b_j c_i for i!=j.  Each matrix has
    original sector size rows and eigenspace dimension columns.
    """
    result=[]
    specs=[(7,[[{0:1},{1:1,2:1},{3:1},{4:1,6:1}],
               [{1:1,2:-1},{5:1},{4:1,6:-1}]]),
           (9,[[{0:1,1:1},{2:1},{3:1,5:1},{4:1},{6:1,8:1}],
               [{0:1,1:-1},{3:1,5:-1},{7:2,4:-1},{6:1,8:-1}]]),
           (3,[[{0:1,2:1}],[{0:1,2:-1},{1:1}]]),
           (3,[[{0:1,2:1},{1:1}],[{0:1,2:-1}]])]
    for size,spaces in specs:
        pair=[]
        for columns in spaces:
            W=np.zeros((size,len(columns)),dtype=object)
            for j,column in enumerate(columns):
                for i,c in column.items():W[i,j]=c
            pair.append(W)
        result.append(tuple(pair))
    return tuple(result)


def verify_symbolic_swap_split():
    """Check all cross-parity coefficients vanish as exact polynomials."""
    keys,sectors=symbolic_blocks();checks=0
    for sec,(Wp,Wm) in zip(sectors,swap_bases()):
        for key in keys:
            for a in range(Wp.shape[1]):
                for b in range(Wm.shape[1]):
                    ans=ZERO
                    for i in range(sec['size']):
                        if not Wp[i,a]:continue
                        for j in range(sec['size']):
                            if not Wm[j,b]:continue
                            ans=plus(ans,scale(sec['entries'][i,j].get(key,ZERO),Wp[i,a]*Wm[j,b]))
                    assert ans==ZERO,(sec['name'],key,a,b,ans)
                    checks+=1
    return checks


def evaluate_exact(K,split_swap=False):
    if not isinstance(K,int) or K<4:raise ValueError('K must be an integer >=4')
    keys,sectors=symbolic_blocks();out=[]
    for sec in sectors:
        m=K-sec['offset'];size=sec['size']
        array=np.zeros((len(keys),size,size),dtype=object)
        for a,key in enumerate(keys):
            for i in range(size):
                for j in range(size):array[a,i,j]=evaluate(sec['entries'][i,j].get(key,ZERO),m)
        out.append(array)
    if split_swap:
        out=[np.array([W.T@a@W for a in block],dtype=object)
             for block,pair in zip(out,swap_bases()) for W in pair]
    return keys,out

def build_reduced(K,whiten=True,split_swap=False):
    keys,exact=evaluate_exact(K,split_swap=split_swap);blocks=[];transforms=[]
    for raw in exact:
        a=np.array(raw,dtype=float)
        if whiten:
            transform=np.linalg.inv(np.linalg.cholesky(a[0]))
            a=np.array([transform@v@transform.T for v in a])
        else:transform=np.eye(a.shape[1])
        blocks.append(a);transforms.append(transform)
    objective=np.zeros(len(keys))
    for word,mult in [((('b',0),),2*K),((('b',0),('c',0)),K)]:
        sg,key=moment(word);objective[keys.index(key)]+=sg*mult
    weights=[1,K-1,K*(K-3)//2,(K-1)*(K-2)//2]
    sizes=[7,9,3,3]
    if split_swap:
        weights=[w for w in weights for _ in range(2)]
        sizes=[W.shape[1] for pair in swap_bases() for W in pair]
    return dict(K=K,keys=keys,number_free_variables=18,blocks=blocks,
                objective=objective,weights=weights,
                block_sizes=sizes,whitening_transforms=transforms,
                swap_split=split_swap,
                normalization_index=0,normalization_value=1,
                source='exact symbolic row-orbit counting; no interpolation or full-matrix construction')

def explicit_columns(K,basis,sector):
    m=K-sector['offset']
    def group(j):
        if j<m:return 0
        if sector['name'] in ('standard','symmetric'):return 1
        return 1+j-m
    group_of={j:group(j) for j in range(K)}
    V=np.zeros((len(basis),sector['size']),dtype=np.int64)
    for i,w in enumerate(basis):
        orb=orbit(w,group_of)
        for j,col in enumerate(sector['columns']):V[i,j]=evaluate(col.get(orb,ZERO),m)
    return V

def validate_full(K):
    # Imported only for independent comparison, never for reduced construction.
    from npa_explore import build
    basis,fullkeys,full,obj=build(K);keys,exact=evaluate_exact(K)
    assert tuple(fullkeys)==keys
    sectors=symbolic_blocks()[1];raw=full.astype(np.int64)
    checks=[]
    for sec,coeff in zip(sectors,exact):
        V=explicit_columns(K,basis,sec)
        for a in range(len(keys)):
            actual=V.T@raw[a]@V
            assert np.array_equal(actual.astype(object),coeff[a]),(K,sec['name'],a)
        assert np.linalg.matrix_rank(V)==sec['size']
        checks.append(dict(name=sec['name'],size=sec['size'],coefficient_matrices_checked=len(keys)))
    model=build_reduced(K);assert np.array_equal(model['objective'],obj)
    # An independent numerical spectral comparison, with sector repetition.
    rng=np.random.default_rng(2201+K);y=rng.normal(size=len(keys));y[0]=1
    full_ev=np.linalg.eigvalsh(np.einsum('a,aij->ij',y,full))
    small_ev=np.sort(np.concatenate([np.repeat(np.linalg.eigvalsh(np.einsum('a,aij->ij',y,a)),weight)
                                    for a,weight in zip(model['blocks'],model['weights'])]))
    err=float(np.max(abs(full_ev-small_ev)));assert err<1e-8
    split=build_reduced(K,split_swap=True)
    split_ev=np.sort(np.concatenate([np.repeat(np.linalg.eigvalsh(np.einsum('a,aij->ij',y,a)),weight)
                                    for a,weight in zip(split['blocks'],split['weights'])]))
    split_err=float(np.max(abs(full_ev-split_ev)));assert split_err<1e-8
    return dict(K=K,full_basis_size=len(basis),exact_coefficient_checks=checks,
                objective_exactly_matches=True,spectral_comparison_max_error=err,
                swap_split_block_sizes=split['block_sizes'],swap_split_spectral_error=split_err)

def export_symbolic(path):
    keys,sectors=symbolic_blocks();out={'minimum_K':4,'variable':'m=K-offset for each sector',
       'number_free_variables':18,'maximum_coefficient_polynomial_degree':4,
       'keys':[[list(a) for a in key] for key in keys],'sectors':[]}
    for sec in sectors:
        coefficients=[[[[int(a) for a in sec['entries'][i,j].get(key,ZERO)]
                        for j in range(sec['size'])] for i in range(sec['size'])] for key in keys]
        out['sectors'].append(dict(name=sec['name'],offset=sec['offset'],size=sec['size'],
                                  polynomial_coefficients_ascending=coefficients))
    Path(path).write_text(json.dumps(out,separators=(',',':')))

if __name__=='__main__':
    start=time.time();root=Path(__file__).parent
    symbolic_swap_checks=verify_symbolic_swap_split()
    reports=[validate_full(K) for K in (8,9)]
    export_symbolic(root/'npa-reduced-general-polynomials.json')
    result={'reports':reports,'symbolic_cross_parity_coefficients_verified_zero':symbolic_swap_checks,
            'elapsed_seconds':time.time()-start,
            'status':'Symbolic orbit construction and exact K8/K9 full-coefficient comparisons passed'}
    (root/'npa-reduced-general-validation.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))
