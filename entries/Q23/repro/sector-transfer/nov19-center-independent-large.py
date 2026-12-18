"""Direct exact large-K check, including projection squares and spectral caps."""
from collections import defaultdict
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
import io
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent


def run(k, supplied_alpha=None):
    spec=importlib.util.spec_from_file_location('physical_blocks',ROOT/'nov19-center-independent-verify.py')
    audit=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(audit)
    cert_path=ROOT/f'nov19-centeropt-large-K{k}-exact-certificate.json'
    words_path=ROOT/f'npa-young-l3-K{k}.json'
    cert=json.loads(cert_path.read_bytes())
    definition=json.loads(words_path.read_bytes())
    assert cert['K']==definition['K']==k and k>=4096
    assert cert['source_files_sha256'][words_path.name]==audit.sha(words_path)
    # Only word definitions are used. The cached matrices never enter a sum.
    keys=[tuple(map(tuple,w)) for w in definition['keys']]
    assert keys[0]==() and len(set(keys))==len(keys)==176
    previous_p=audit.previous_cap()
    alpha0=(4096*previous_p-1)/4095
    assert alpha0==F('0.55566110343951')
    u=alpha0+(1-alpha0)/k
    desc=cert['block_descriptions']
    assert len(desc)==19 and desc[-1]['kind']=='certified_global_cap_localizer'
    assert F(desc[-1]['cap_probability'])==u and desc[-1]['sha256']==audit.sha(ROOT/audit.END)
    core=audit.load(ROOT/audit.CORE)
    factors=cert['gram_factor_numerators'];den=core.integer(cert['gram_factor_denominator'])
    assert den>0 and len(factors)==19
    with redirect_stdout(io.StringIO()):
        basic,stats=core.direct_coefficients(keys,definition['meta'],definition['columns'],factors[:14],k)
    sector=audit.load(ROOT/'nov19-sector4096-check.py')
    sl=sector.make_slice(core,k,'trivial',(),(),16)
    proj=defaultdict(int)
    for i,sg in enumerate(((1,1),(1,-1),(-1,1),(-1,-1)),14):
        assert desc[i]['kind']=='local_projector_4E' and (desc[i]['r'],desc[i]['s'])==sg
        for w,c in audit.projector_gram(core,sl['columns'],sl['sizes'],factors[i],*sg).items():
            proj[w]+=c
    assert set(proj)<=set(keys)
    assert len(factors[-1])==len(factors[-1][0])==1
    lam=F(core.integer(factors[-1][0][0]),den)**2
    capcheck=audit.load(ROOT/audit.CAPCHECK)
    h,_,ell=capcheck.localizer_coefficients(core,keys,k,k*u)
    pos=[F(x+proj[w],den**2) for x,w in zip(basic,keys)]
    total=[g+lam*l+z for g,l,z in zip(pos,ell,h)]
    assert list(map(F,cert['polynomial_coefficients']))==total
    residual=sum(map(abs,total[1:]));C=total[0]+residual
    assert residual==F(cert['residual_l1'])
    corrected=pos.copy();corrected[0]+=residual
    for j,w in enumerate(keys[1:],1):
        n=(len(w)+1)//2
        x,y=w[:n][::-1],w[n:]
        assert max(len(x),len(y))<=3
        assert core.normal(x[::-1]+x)==core.normal(y[::-1]+y)==(1,())
        assert core.canonical(x[::-1]+y)==core.canonical(y[::-1]+x)==(1,w)
        corrected[j]-=total[j]
    assert all(x==(C if j==0 else 0)-h[j]-lam*ell[j] for j,x in enumerate(corrected))
    U=(k+C)/4;raw=(U-1)/(k-1)
    bounds=dict(H=C,U_s=U,winning_probability=U/k,transferred_asymptotic=raw)
    assert {t:F(n) for t,n in cert['bounds'].items()}==bounds
    result=dict(verified=True,K=k,certificate_sha256=audit.sha(cert_path),
                verifier_sha256=audit.sha(Path(__file__)),word_definitions_sha256=audit.sha(words_path),
                old_4096_chain_reverified=True,old_cap_probability=str(u),spectral_multiplier=str(lam),
                old_transfer_constant=str(alpha0),gram_degree_three_blocks=14,
                gram_degree_three_entries_checked=stats['symmetric_gram_entries_expanded'],
                degree_four_projector_gram_blocks=4,retained_cap_localizer_blocks=1,
                polynomial_coefficients_checked=176,residual_square_checks=175,
                raw_bounds={t:str(z) for t,z in bounds.items()})
    if supplied_alpha is not None:
        alpha=F(supplied_alpha);p=(1+(k-1)*alpha)/k
        gap=lambda m:4*k*m-k+lam*m*(u-m)-C
        assert lam>0 and 0<p<u and alpha<raw
        assert gap(p)>0 and gap(u)>0
        result.update(sharpened_transfer_constant=str(alpha),sharpened_finite_cap=str(p),
                      gap_at_sharpened_cap=str(gap(p)),gap_at_old_cap=str(gap(u)),
                      endpoint_argument='Strictly positive endpoints and negative second derivative exclude the entire physical spectral interval [p,u].',
                      above_five_ninths=alpha>F(5,9),below_reported_numerical_level_three=alpha<F('0.555608131'))
    (ROOT/f'nov19-center-independent-large-K{k}.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('PASS',k,float(raw),supplied_alpha)


if __name__=='__main__':
    if len(sys.argv)==1:
        run(65536,'0.55560429722944')
    else:
        run(int(sys.argv[1]),sys.argv[2] if len(sys.argv)>2 else None)
