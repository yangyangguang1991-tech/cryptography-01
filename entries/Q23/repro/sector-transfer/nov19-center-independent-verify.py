"""Direct rational verification of the twenty-block physical game bound.

Only word definitions and integer Gram factors enter the polynomial proof.
Run in the directory containing the listed certificate chain and checkers.
"""
from collections import defaultdict
from contextlib import redirect_stdout
from fractions import Fraction as F
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
BASE = 'nov19-largeK-K4096-gram-residual-certificate.json'
PRIOR = 'nov19-l3local-K4096-certified-exact.json'
END = 'nov19-cap-endpoint.json'
ANTI = 'nov19-anticenter-short-negative.json'
CERT = 'nov19-centeropt-exact-certificate.json'
CORE = 'nov19-young-independent-verify.py'
CAPCHECK = 'nov19-young-independent-cap-verify.py'
ENDCHECK = 'nov19-young-independent-endpoint-check.py'


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def previous_cap():
    # Prior checkers emit JSON siblings; isolate them from the saved reports.
    with TemporaryDirectory(prefix='nov19-center-independent-',dir=ROOT) as d:
        tmp = Path(d)
        for name in (CORE, CAPCHECK, ENDCHECK, BASE, PRIOR, END):
            shutil.copyfile(ROOT/name,tmp/name)
        with redirect_stdout(io.StringIO()):
            previous = load(tmp/ENDCHECK).check(tmp/END,tmp/PRIOR)
        assert previous['all_passed'] and previous['full_cap_dependency_chain_reverified']
        return F(previous['exact_finite_probability_bound'])


def projector_gram(core, columns, sizes, rows, r, s):
    # N=4E=1+rb+sc+rsbc, with commuting self-adjoint b,c at the anchor.
    b,c=('b',0),('c',0)
    nterms={():1,(b,):r,(c,):s,(b,c):r*s}
    squared=defaultdict(int)
    for u,a in nterms.items():
        for v,z in nterms.items():
            sign,w=core.normal(u[::-1]+v)
            squared[w]+=sign*a*z
    assert dict(squared)=={w:4*m for w,m in nterms.items()}
    terms = [(tuple((a,0,0) for a,_ in w),z) for w,z in nterms.items()]
    out=defaultdict(int)
    assert len(rows)==len(columns)==16
    for i,col in enumerate(columns):
        for j in range(i,len(columns)):
            assert len(rows[i])==len(rows[j])==9
            g=sum(core.integer(x)*core.integer(y) for x,y in zip(rows[i],rows[j]))
            if not g:
                continue
            mult=(1 if i==j else 2)*g
            for u,au in col.items():
                for v,av in columns[j].items():
                    for middle,z in terms:
                        for w,count in core.pair_sum(u,middle+v,sizes).items():
                            out[w]+=mult*au*av*z*count
    return out


def anti_square(core, data):
    # Expand q=(1+b0)P+(c1+b0c1)Q as an actual square. Labels 0,1
    # are distinct anchors and the remaining orbit rows use moving labels.
    k=data['K']
    def template(w):
        return tuple((a,i,0) if i<2 else (a,2,i-2) for a,i in w)
    rows=[tuple(map(tuple,w)) for w in data['row_words']]
    weights=[core.integer(x) for x in data['averaged_row_integer_coefficients']]
    assert len(weights)==2*len(rows)
    q=defaultdict(F)
    for t,weight in enumerate(weights):
        if weight==0:
            continue
        part,j=divmod(t,len(rows))
        word=rows[j]
        n=core.falling(k-2,len({i for _,i in word if i>=2}))
        mids=((),(('b',0),)) if part==0 else ((('c',1),),(('b',0),('c',1)))
        for middle in mids:
            q[template(middle)+template(word)]+=F(weight,n)
    result=defaultdict(F)
    for u,x in q.items():
        for v,y in q.items():
            for w,n in core.pair_sum(u,v,(1,1,k-2)).items():
                result[w]+=x*y*n
    actual={w:c for w,c in result.items() if c}
    expected={tuple(map(tuple,t['word'])):F(t['coefficient']) for t in data['qstarq_moment_expansion']}
    assert actual==expected and len(actual)==76
    return actual


def verify():
    cert=json.loads((ROOT/CERT).read_bytes())
    base=json.loads((ROOT/BASE).read_bytes())
    k=cert['K']
    assert k==base['K']==4096
    for name in (BASE,ANTI,END):
        assert cert['source_files_sha256'][name]==sha(ROOT/name)
    u=previous_cap()
    core=load(ROOT/CORE)
    capcheck=load(ROOT/CAPCHECK)
    keys=[tuple(map(tuple,w)) for w in base['keys']]
    assert len(keys)==len(set(keys))==176 and keys[0]==()
    factors=cert['gram_factor_numerators']
    desc=cert['block_descriptions']
    assert len(factors)==len(desc)==20
    assert all(d['kind']=='original_L3' and d['index']==i for i,d in enumerate(desc[:14]))
    den=core.integer(cert['gram_factor_denominator'])
    assert den>0
    with redirect_stdout(io.StringIO()):
        basic, stats=core.direct_coefficients(keys,base['meta'],base['columns'],factors[:14],k)
    sector=load(ROOT/'nov19-sector4096-check.py')
    sl=sector.make_slice(core,k,'trivial',(),(),16)
    proj=defaultdict(int)
    for factor, descriptor, signs in zip(factors[14:18],desc[14:18],((1,1),(1,-1),(-1,1),(-1,-1))):
        assert descriptor['kind']=='local_projector_4E' and (descriptor['r'],descriptor['s'])==signs
        expansion=projector_gram(core,sl['columns'],sl['sizes'],factor,*signs)
        for w,c in expansion.items():
            proj[w]+=c
    assert set(proj)<=set(keys)
    a=anti_square(core,json.loads((ROOT/ANTI).read_bytes()))
    assert set(a)<=set(keys)
    h,_,ell=capcheck.localizer_coefficients(core,keys,k,k*u)
    assert all(len(block)==len(block[0])==1 for block in factors[-2:])
    wa,lam=(F(core.integer(block[0][0]),den)**2 for block in factors[-2:])
    pos=[F(g+proj[w],den**2)+wa*a.get(w,0) for w,g in zip(keys,basic)]
    total=[v+hh+lam*l for v,hh,l in zip(pos,h,ell)]
    assert total==list(map(F,cert['polynomial_coefficients']))
    tail=sum(map(abs,total[1:]))
    assert tail==F(cert['residual_l1'])
    C=total[0]+tail
    # Residual is the orbit average of degree-three Hermitian squares.
    corrected=pos.copy()
    corrected[0]+=tail
    for j,w in enumerate(keys[1:],1):
        n=(len(w)+1)//2
        x,y=w[:n][::-1],w[n:]
        assert max(len(x),len(y))<=3
        assert core.normal(x[::-1]+x)==core.normal(y[::-1]+y)==(1,())
        assert core.canonical(x[::-1]+y)==core.canonical(y[::-1]+x)==(1,w)
        corrected[j]-=total[j]
    assert all(v==(C if j==0 else 0)-h[j]-lam*ell[j] for j,v in enumerate(corrected))
    U=(k+C)/4
    actual={'H':C,'U_s':U,'winning_probability':U/k,'transferred_asymptotic':(U-1)/(k-1)}
    assert actual=={x:F(z) for x,z in cert['bounds'].items()}
    assert actual['transferred_asymptotic']<(k*u-1)/(k-1)
    result=dict(verified=True,K=k,certificate_sha256=sha(ROOT/CERT),
                verifier_sha256=sha(Path(__file__)),
                dependencies_sha256={n:sha(ROOT/n) for n in (BASE,ANTI,END,PRIOR,CORE,CAPCHECK,ENDCHECK,'nov19-sector4096-check.py')},
                prior_physical_cap_chain_reverified=True,old_finite_cap_probability=str(u),
                original_gram_blocks=14,original_gram_entries=stats['symmetric_gram_entries_expanded'],
                same_key_projector_blocks=4,projector_square_identities=4,
                distinct_key_square_coefficients=len(a),exact_total_coefficients_checked=176,
                residual_sos_splits_checked=175,exact_residual_l1=str(tail),
                distinct_key_square_multiplier=str(wa),spectral_multiplier=str(lam),
                strong_inequality='H+lambda*(u*M/K-(M/K)^2)<=C*I, with u the prior finite probability cap.',
                bounds={x:str(z) for x,z in actual.items()},
                scope='Unrestricted physical strategies at K=4096, then all K>=4096 by the subset transfer theorem. The scalar spectral constraint uses the preceding certified cap.')
    (ROOT/'nov19-center-independent-result.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('PASS; finite probability',float(actual['winning_probability']),'transfer constant',float(actual['transferred_asymptotic']),'lambda',float(lam))
    return result


if __name__=='__main__':
    verify()
