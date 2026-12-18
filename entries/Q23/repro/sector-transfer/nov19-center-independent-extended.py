"""Independently expand the twenty-one block 65536-key upper certificate."""
from collections import defaultdict
from contextlib import redirect_stdout
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import importlib.util
import io
import json
import sys

ROOT=Path(__file__).resolve().parent
def load(name):
    path=ROOT/name
    spec=importlib.util.spec_from_file_location(path.stem,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def normal_distinct_rows(core):
    words=set()
    for n in range(3):
        for raw in product(product(('b','c'),range(4)),repeat=n):
            _,word=core.normal(raw)
            moving={}
            words.add(tuple((a,moving.setdefault(i,len(moving)+2) if i>=2 else i) for a,i in word))
    rows=sorted(words,key=lambda w:(len(w),w))
    assert len(rows)==31
    return rows


def check_units(core):
    b=(('b',0),); c=(('c',1),)
    units={(0,0):{():1,b:1},(0,1):{c:1,b+c:1},
           (1,0):{c:1,b+c:-1},(1,1):{():1,b:-1}}
    for a,i,g,j in product(range(2),repeat=4):
        coeff=defaultdict(int)
        for x,s in units[a,i].items():
            for y,t in units[g,j].items():
                sign,w=core.normal(x[::-1]+y)
                coeff[w]+=s*t*sign
        expect={w:2*v for w,v in units[i,j].items()} if a==g else {}
        assert {w:v for w,v in coeff.items() if v}==expect
    return units


def distinct(core,k,raw_factor):
    units=check_units(core)
    def template(w):
        return tuple((a,i,0) if i<2 else (a,2,i-2) for a,i in w)
    rows=[(q,template(w)) for q in range(2) for w in normal_distinct_rows(core)]
    f=[list(map(core.integer,row)) for row in raw_factor]
    assert len(f)==len(rows)==62 and all(len(row)==40 for row in f)
    poly=defaultdict(int)
    for i,(q,u) in enumerate(rows):
        for j in range(i,len(rows)):
            r,v=rows[j]
            gram=sum(x*y for x,y in zip(f[i],f[j]))*(1 if i==j else 2)
            if not gram:continue
            for mid,s in units[q,r].items():
                for w,z in core.pair_sum(u,template(mid)+v,(1,1,k-2)).items():
                    poly[w]+=s*gram*z
    # Since F=2E, F_0q^* F_0r=2F_qr. Each column is thus 1/2
    # of a squared word polynomial on the row-sum basis, before averaging.
    return poly


def standard(core,sector,k,raw_factor):
    sl=sector.make_slice(core,k,'standard',(1,),((1,3),),15)
    cols=sl['columns']; sizes=sl['sizes']
    f=[list(map(core.integer,row)) for row in raw_factor]
    assert len(f)==len(cols)==15 and len(set(map(len,f)))==1
    b=(('b',0,0),);c=(('c',0,0),)
    poly=defaultdict(int)
    for i,col in enumerate(cols):
        for j in range(i,len(cols)):
            gram=sum(x*y for x,y in zip(f[i],f[j]))*(1 if i==j else 2)
            if not gram:continue
            for u,a in col.items():
                for v,d in cols[j].items():
                    for mid in ((),b,c,b+c):
                        for w,z in core.pair_sum(u,mid+v,sizes).items():
                            poly[w]+=gram*a*d*z
    return poly


def run(alpha=None):
    audit=load('nov19-center-independent-verify.py')
    core=load(audit.CORE)
    sect=load('nov19-sector4096-check.py')
    source=ROOT/'nov19-centeropt-extended-K65536-exact-certificate.json'
    cert=json.loads(source.read_bytes());k=cert['K'];assert k==65536
    words_path=ROOT/f'npa-young-l3-K{k}.json'
    assert cert['source_files_sha256'][words_path.name]==audit.sha(words_path)
    words=json.loads(words_path.read_bytes())
    keys=[tuple(map(tuple,w)) for w in words['keys']]
    assert len(set(keys))==len(keys)==176 and keys[0]==()
    f=cert['gram_factor_numerators'];desc=cert['block_descriptions'];den=core.integer(cert['gram_factor_denominator'])
    assert len(f)==len(desc)==21 and den>0
    with redirect_stdout(io.StringIO()):
        base,stats=core.direct_coefficients(keys,words['meta'],words['columns'],f[:14],k)
    sl=sect.make_slice(core,k,'trivial',(),(),16)
    poly=defaultdict(int)
    for i,(r,s) in enumerate(product((1,-1),repeat=2),14):
        assert (desc[i]['r'],desc[i]['s'])==(r,s)
        for w,z in audit.projector_gram(core,sl['columns'],sl['sizes'],f[i],r,s).items():
            poly[w]+=z
    for result in (distinct(core,k,f[18]),standard(core,sect,k,f[19])):
        for w,n in result.items():
            poly[w]+=n
    assert set(poly)<=set(keys)
    # The previous, larger-K physical cap was separately independently
    # established. Bind it to its exact certificate and endpoint.
    previous_source=ROOT/f'nov19-centeropt-large-K{k}-exact-certificate.json'
    with redirect_stdout(io.StringIO()):
        load('nov19-center-independent-large.py').run(k,'0.55560429722944')
    previous_report=json.loads((ROOT/'nov19-center-independent-large-K65536.json').read_bytes())
    assert previous_report['verified'] and previous_report['certificate_sha256']==audit.sha(previous_source)
    u=F(previous_report['sharpened_finite_cap'])
    assert u==F(desc[-1]['cap_probability'])
    path=ROOT/'nov19-centeropt-large-endpoint.json'
    assert desc[-1]['sha256']==audit.sha(path)
    endpoint=json.loads(path.read_bytes())
    assert F(endpoint['sharpened_finite_probability_cap'])==u
    assert len(f[-1])==len(f[-1][0])==1
    lam=F(core.integer(f[-1][0][0]),den)**2
    h,_,ell=load(audit.CAPCHECK).localizer_coefficients(core,keys,k,k*u)
    pos=[F(x+poly[w],den*den) for w,x in zip(keys,base)]
    composite=[p+lam*l+z for p,l,z in zip(pos,ell,h)]
    assert composite==list(map(F,cert['polynomial_coefficients']))
    residual=sum(map(abs,composite[1:]));C=composite[0]+residual
    assert residual==F(cert['residual_l1'])
    corrected=pos.copy();corrected[0]+=residual
    for j,w in enumerate(keys[1:],1):
        n=(len(w)+1)//2;x,y=w[:n][::-1],w[n:]
        assert max(len(x),len(y))<=3 and core.normal(x[::-1]+x)==core.normal(y[::-1]+y)==(1,())
        assert core.canonical(x[::-1]+y)==core.canonical(y[::-1]+x)==(1,w)
        corrected[j]-=composite[j]
    assert all(x==(C if j==0 else 0)-h[j]-lam*ell[j] for j,x in enumerate(corrected))
    U=(k+C)/4;raw=(U-1)/(k-1)
    bounds=dict(H=C,U_s=U,winning_probability=U/k,transferred_asymptotic=raw)
    assert {i:F(x) for i,x in cert['bounds'].items()}==bounds
    out=dict(verified=True,K=k,certificate_sha256=audit.sha(source),verifier_sha256=audit.sha(Path(__file__)),
             input_cap_probability=str(u),prior_certificate_sha256=audit.sha(previous_source),spectral_multiplier=str(lam),
             gram_blocks=21,original_gram_entries=stats['symmetric_gram_entries_expanded'],
             distinct_key_factor_shape=[len(f[18]),len(f[18][0])],standard_positive_sector_factor_shape=[len(f[19]),len(f[19][0])],
             all_sixteen_matrix_unit_identities=True,all_previous_cap_certificates_reverified=True,
             nonconstant_residual_word_squares=175,exact_coefficients_checked=176,
             raw_bounds={i:str(x) for i,x in bounds.items()})
    if alpha is not None:
        alpha=F(alpha);p=(1+(k-1)*alpha)/k
        def gap(x):return 4*k*x-k+lam*x*(u-x)-C
        assert 0<p<u and lam>0 and gap(p)>0 and gap(u)>0
        endpoint_path=ROOT/'nov19-centeropt-extended-endpoint.json'
        claimed=json.loads(endpoint_path.read_bytes())
        assert F(claimed['sharpened_transfer'])==alpha and F(claimed['sharpened_finite_probability_cap'])==p
        assert F(claimed['gap_at_sharpened_finite_cap'])==gap(p) and F(claimed['gap_at_input_finite_cap'])==gap(u)
        out.update(sharpened_finite_cap=str(p),sharpened_transfer_constant=str(alpha),
                   positive_left_gap=str(gap(p)),positive_right_gap=str(gap(u)),
                   below_five_ninths=alpha<F(5,9),endpoint_sha256=audit.sha(endpoint_path),
                   exact_separation_below_five_ninths=str(F(5,9)-alpha))
    (ROOT/'nov19-center-independent-extended.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print('PASS',float(raw),alpha)


if __name__=='__main__':
    run(sys.argv[1] if len(sys.argv)>1 else '0.55535105821599')
