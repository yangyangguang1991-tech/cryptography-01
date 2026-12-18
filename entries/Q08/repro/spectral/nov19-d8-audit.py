"""Rebuild the game bounds and both rational lower points from polynomial columns."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import argparse
import importlib.util
import json

ROOT = Path(__file__).resolve().parent


def module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT/name)
    lib = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lib)
    return lib


def packed(data):
    return json.dumps(data,separators=(',',':')).encode()


def inputs(name):
    raw=(ROOT/name).read_bytes()
    return json.loads(raw),sha256(raw).hexdigest()


def parse_columns(src,sizes,level):
    result=[]
    for cells in src:
        col={tuple(map(tuple,w)):v for w,v in cells}
        assert col and len(col)==len(cells) and all(isinstance(v,int) and v for v in col.values())
        for w in col:
            assert len(w)<=level and all(f in ('b','c') and 0<=g<len(sizes) for f,g,i in w)
            for g,size in enumerate(sizes):
                ids={i for f,h,i in w if h==g}
                assert ids==set(range(len(ids))) and len(ids)<=size
        result.append(col)
    return result


def left_anchor(col,family,core):
    res=defaultdict(int)
    for w,num in col.items():
        original=((family,(1,0)),)+tuple((f,(g,i)) for f,g,i in w)
        sign,word=core.reduce_word(original)
        seen=defaultdict(dict)
        normal=tuple((f,g,seen[g].setdefault(i,len(seen[g]))) for f,(g,i) in word)
        assert len({i for _,g,i in w if g==0})==len({i for _,g,i in normal if g==0})
        res[normal]+=sign*num
    return {w:z for w,z in res.items() if z}


def calculate(cols,sizes,core,idx):
    out=[]
    for i,left in enumerate(cols):
        for j in range(i,len(cols)):
            terms=defaultdict(int)
            for u,a in left.items():
                for v,b in cols[j].items():
                    for w,z in core.polynomial_pair(u,v,sizes).items():terms[w]+=a*b*z
            out.append([i,j,sorted((idx[w],z) for w,z in terms.items() if z)])
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case',choices=('joint','extended','complete'),default='joint')
    parser.add_argument('--cache',type=Path,help='Optional local cache. Existing entries require a digest from a completed audit.')
    args=parser.parse_args();case=args.case
    core=module('verify-moe-degree4-sos.py');rep=module('verify-moe-level4-reduction.py')
    cert,chash=inputs('nov19-d8-'+case+'-upper.json');k=cert['K'];assert k==100
    names=['nov19-d8-four-point.json','nov19-d8-joint-point.json'];block_limits=[24,28]
    if case=='extended':
        names+=['nov19-d8-joint-tight-point.json','nov19-d8-extended-point.json'];block_limits+=[28,len(cert['meta'])]
    if case=='complete':
        names+=['nov19-d8-joint-tight-point.json','nov19-d8-complete-point.json'];block_limits+=[28,len(cert['meta'])]
    pd=module('nov19-d8-complete-primal-audit.py') if case=='complete' else None
    points=[inputs(n) for n in names];seeds,shash=inputs('moe41-level4-reduction.json')
    keys=[tuple(map(tuple,w)) for w in cert['moment_keys']];idx={w:i for i,w in enumerate(keys)}
    assert len(keys)==len(idx)==3099 and keys[0]==()
    exhaustive=set()
    for d in range(9):
        for labels in rep.patterns(d):
            for a in range(d+1):
                sign,w=core.coordinate(tuple(('b' if j<a else 'c',v) for j,v in enumerate(labels)))
                if sign:exhaustive.add(w)
    assert exhaustive==set(keys)
    values=[];pd_blocks=[[] for _ in points];formal=[]
    for p,_ in points:
        assert p['K']==100 and p['level']==4 and p['moment_keys']==cert['moment_keys']
        den=int(p['denominator']);vs=list(map(int,p['numerators']));values.append(vs)
        assert len(vs)==len(keys) and den>0 and vs[0]==den and max(map(abs,vs))==den
        H=F(100*(2*vs[idx[(('b',0),)]]+vs[idx[(('b',0),('c',0))]]),den)
        v=(100+H)/400;assert H==F(p['H']) and v==F(p['formal_probability']);formal.append(v)
    D=int(cert['factor_denominator']);assert D>0
    total=[0]*len(keys);blocks=[];covered=0;allcells=0
    verified_cache={}
    if args.cache:
        args.cache.mkdir(exist_ok=True,parents=True)
        for p in (ROOT/'nov19-d8-joint-audit.json',ROOT/'nov19-d8-extended-audit.json',
                  ROOT/'nov19-d8-complete-columns-audit.json',ROOT/'nov19-d8-complete-audit.json'):
            if p.exists():
                previous=json.loads(p.read_bytes())
                if previous['verified']:
                    verified_cache.update({b['columns_digest']:b['cells_digest'] for b in previous['blocks']})
    for s,(m,src,fs) in enumerate(zip(cert['meta'],cert['columns'],cert['factor_numerators'],strict=True)):
        sizes=tuple(m['sizes']);assert sum(sizes)==k and min(sizes)>0
        cols=parse_columns(src,sizes,4 if s<24 else 5);n=len(cols);assert n==m['dimension']
        if s<24:
            md=seeds['meta'][s];tail=tuple(md['tail']);assert sizes==(k-sum(tail),)+tail
            assert len(md['seeds'])==n
            for w,rc in zip(md['seeds'],cols):
                y=rep.projected_seed(tuple(map(tuple,w)),sizes,md['columns'],md['parity'])
                assert set(y)==set(rc) and all(y[z]*rc[min(y)]==y[min(y)]*rc[z] for z in y)
            covered+=n*rep.specht_dimension(sizes)
        elif s<28:
            signs=((1,1),(1,-1),(-1,1),(-1,-1))[s-24];assert sizes==(99,1) and n==29
            for rc in cols:
                for f,sign in zip(('b','c'),signs):assert left_anchor(rc,f,core)=={w:sign*z for w,z in rc.items()}
        cid=sha256(packed([sizes,src])).hexdigest();path=args.cache/(cid+'.json') if args.cache else None
        if path and path.exists() and cid in verified_cache and sha256(path.read_bytes()).hexdigest()==verified_cache[cid]:
            records=json.loads(path.read_bytes())
        else:
            records=calculate(cols,sizes,core,idx)
            if path:path.write_bytes(packed(records))
        digest=sha256(packed(records)).hexdigest();factor=[list(map(int,row)) for row in fs]
        assert len(factor)==n and all(len(row)==n for row in factor)
        metric=[[0]*n for _ in range(n)]
        active=[p for p in range(len(points)) if s<block_limits[p]]
        G={p:[[0]*n for _ in range(n)] for p in active}
        assert len(records)==n*(n+1)//2
        for i,j,terms in records:
            gamma=(1 if i==j else 2)*sum(a*b for a,b in zip(factor[i],factor[j]))
            for w,z in terms:total[w]+=gamma*z
            metric[i][j]=metric[j][i]=next((z for w,z in terms if w==0),0)
            for p in active:G[p][i][j]=G[p][j][i]=sum(z*values[p][w] for w,z in terms)
        if pd:pd.certify_pd(metric)
        else:assert len(rep.positive_integer_matrix(metric))==n
        for p in active:
            if pd:pd.certify_pd(G[p])
            else:assert len(rep.positive_integer_matrix(G[p]))==n
            pd_blocks[p].append(n)
        allcells+=len(records);blocks.append(dict(rank=n,columns_digest=cid,cells_digest=digest))
        if s%2:core.polynomial_pair.cache_clear();core.coordinate.cache_clear()
        if s%6==5:print('rebuilt',s+1,'blocks',flush=True)
    assert covered==492060001 and len(blocks)>=28
    for p,(obj,_) in enumerate(points):
        ranks=obj['positive_definite_block_ranks']+obj.get('joint_block_ranks',[]);assert pd_blocks[p]==ranks
    total[idx[(('b',0),)]]+=200*D**2;total[idx[(('b',0),('c',0))]]+=100*D**2
    assert total==list(map(int,cert['coefficients_scaled_by_D_squared']))
    residual=F(sum(map(abs,total[1:])),D**2);H=F(total[0],D**2)+residual;p=(100+H)/400;c=(100*p-1)/99
    assert (residual,H,p,c)==tuple(F(cert[n]) for n in ('residual_l1','H_upper','finite_cap','transferred_asymptotic'))
    assert formal[0]-p>F(1,800000) and formal[1]>F(11,20)
    if case=='extended':assert formal[2]-p>F(7,10**6) and formal[3]>F(11,20)
    if case=='complete':assert len(blocks)==53 and formal[2]>p and F(11,20)<formal[3]<=p
    out=dict(verified=True,K=k,case=case,blocks=blocks,moment_coordinates=len(keys),upper_triangle_cells=allcells,
             full_level_four_dimension=covered,positive_blocks=pd_blocks,point_sha256={s:h for s,(_,h) in zip(names,points)},
             upper_certificate_sha256=chash,young_seeds_sha256=shash,formal_values=list(map(str,formal)),
             exact_physical_upper=str(p),exact_transfer=str(c),exact_H_upper=str(H),exact_residual_l1=str(residual),
             optimal_level_four_minus_physical_at_least=str(formal[0]-p))
    if case in ('extended','complete'):out['full_four_plus_joint_invariant_minus_physical_at_least']=str(formal[2]-p)
    (ROOT/f'nov19-d8-{case}-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print('PASS',case,len(blocks),'physical',float(p),'degree-four gap',float(formal[0]-p),flush=True)


if __name__=='__main__':main()
