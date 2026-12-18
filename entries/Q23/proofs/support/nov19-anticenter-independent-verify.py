"""Independent direct square verification of the frozen two-anchor witness.

Uses the independently audited general orbit-matching core, not the
producer's matrix/normalizer, cached matrices, optimizer, or eigenvectors.
"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import hashlib,importlib.util,json,sys,time
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parent
FACE_SHA='5f175d2d7feb3039649d7e29cb220f49ec7bbaa1bdc85732f026fc2a5cce668c'
CERT_SHA='21fe458dbc48d4427e5b7f7ebf3ed25d5ca21bf902566e46634dd91f9225c27e'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load_core():
    p=ROOT/'nov19-young-independent-verify.py'
    s=importlib.util.spec_from_file_location('anticenter_independent_core',p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def clean(p):return {w:a for w,a in p.items() if a}

def run():
    started=time.time();core=load_core()
    path=ROOT/'nov19-anticenter-short-negative.json';assert sha(path)==CERT_SHA
    cert=json.loads(path.read_text());facepath=ROOT/cert['source_moment']
    assert sha(facepath)==cert['source_moment_sha256']==FACE_SHA
    face=json.loads(facepath.read_text());K=cert['K'];assert K==face['K']==4096
    assert cert['H']==face['H']==5008
    D=int(face['moment_denominator'])
    vals={tuple(tuple(x) for x in w):int(a) for w,a in zip(face['moment_keys'],face['moment_numerators'])}
    assert vals[()]==D and len(vals)==176
    rows=[tuple(tuple(x) for x in w) for w in cert['row_words']]
    assert len(rows)==31 and len(set(rows))==31
    # Independently enumerate every normal degree<=2 moving-label orbit.
    enum=set()
    for length in range(3):
        for letters in product(('b','c'),repeat=length):
            for labels in product(range(4),repeat=length):
                sign,w=core.normal(tuple(zip(letters,labels)))
                seen={};normalized=[]
                for a,i in w:
                    if i>=2:
                        if i not in seen:seen[i]=2+len(seen)
                        i=seen[i]
                    normalized.append((a,i))
                enum.add(tuple(normalized))
    assert enum==set(rows)
    sizes=(1,1,K-2)
    def templ(w):return tuple((a,i,0) if i<2 else (a,2,i-2) for a,i in w)
    tr=[templ(w) for w in rows]
    orbit=[core.falling(K-2,len({i for _,i in w if i>=2})) for w in rows]*2
    assert orbit==[int(a) for a in cert['row_orbit_sizes']]
    coeff=[int(a) for a in cert['averaged_row_integer_coefficients']]
    assert len(coeff)==62 and sum(bool(a) for a in coeff)==cert['support']==16
    assert max(map(abs,coeff))==cert['max_integer_coefficient']==48
    # Ordinary concrete polynomials, BEFORE any moment symmetrization.
    b=(('b',0),);c=(('c',1),);bc=b+c
    units={(0,0):{():1,b:1},(1,1):{():1,b:-1},
           (0,1):{c:1,bc:1},(1,0):{c:1,bc:-1}}
    def multiply(A,B,adjoint=False):
        out=defaultdict(int)
        for u,a in A.items():
            for v,z in B.items():
                sign,w=core.normal((u[::-1] if adjoint else u)+v)
                out[w]+=a*z*sign
        return clean(out)
    for p,q,r,s in product(range(2),repeat=4):
        wanted={w:2*a for w,a in units[q,s].items()} if p==r else {}
        assert multiply(units[p,q],units[r,s],True)==wanted
    # q = sum_a F_0a P_a, where F=2E and P_a use orbit averages.
    qpoly=defaultdict(F)
    for a in range(2):
        for j,u in enumerate(tr):
            scalar=F(coeff[31*a+j],orbit[31*a+j])
            if not scalar:continue
            for mid,z in units[0,a].items():qpoly[templ(mid)+u]+=scalar*z
    qpoly=clean(qpoly)
    direct=defaultdict(F)
    for u,a in qpoly.items():
        for v,z in qpoly.items():
            for w,mult in core.pair_sum(u,v,sizes).items():direct[w]+=a*z*mult
    direct=clean(direct)
    assert all(len(w)<=6 and w in vals for w in direct)
    claimed={tuple(tuple(x) for x in item['word']):F(item['coefficient'])
             for item in cert['qstarq_moment_expansion']}
    assert direct==claimed and len(direct)==76
    value=sum(a*F(vals[w],D) for w,a in direct.items())
    assert value==F(cert['qstarq_expectation'])<F(-4,5)
    # Independently reconstruct the entire62x62 integer localizer matrix.
    A=[[0]*62 for _ in range(62)];unit_square=defaultdict(F)
    for i in range(62):
        a,u=divmod(i,31)
        for j in range(i,62):
            z,v=divmod(j,31);cell=defaultdict(int)
            for middle,c0 in units[a,z].items():
                for w,mult in core.pair_sum(tr[u],templ(middle)+tr[v],sizes).items():cell[w]+=c0*mult
            cell=clean(cell)
            assert all(w in vals for w in cell)
            A[i][j]=A[j][i]=sum(n*vals[w] for w,n in cell.items())
            weight=2*F(coeff[i]*coeff[j],orbit[i]*orbit[j])*(1 if i==j else 2)
            for w,n in cell.items():unit_square[w]+=weight*n
    assert clean(unit_square)==direct
    matrix_sha=hashlib.sha256(json.dumps(A,separators=(',',':')).encode()).hexdigest()
    assert matrix_sha==cert['matrix_integer_sha256']
    assert int(cert['matrix_denominator'])==2*D
    x=[int(a) for a in cert['integer_localizer_vector']]
    scales={F(xi*d,a) for xi,d,a in zip(x,orbit,coeff) if a}
    assert len(scales)==1 and all(xi==0 for xi,a in zip(x,coeff) if not a)
    scale=scales.pop();assert scale>0
    quad=sum(x[i]*A[i][j]*x[j] for i in range(62) for j in range(62))
    assert quad==int(cert['integer_localizer_quadratic_numerator'])<0
    assert F(2*quad,D)/scale**2==value
    out=dict(verified=True,K=K,H=5008,source_moment_sha256=FACE_SHA,
             source_short_certificate_sha256=CERT_SHA,verifier_sha256=sha(Path(__file__)),
             polynomial_core_sha256=sha(ROOT/'nov19-young-independent-verify.py'),
             row_orbits_independently_enumerated=31,matrix_dimension=62,
             matrix_integer_sha256=matrix_sha,matrix_entries_rebuilt=62**2,
             producer_matrix_hash_matches=True,
             all_16_matrix_unit_identities_exact=True,polynomial_support=16,
             direct_square_moment_coefficients_compared=76,maximum_square_moment_degree=6,
             direct_square_equals_matrix_unit_expansion=True,
             exact_expectation=str(value),exact_less_than_minus_four_fifths=True,
             display_expectation=float(value),
             square_identity='q=sum_a F_0a P_a, F=2E; q^*q=2 sum_ab P_a^* F_ab P_b=4 sum_ab P_a^* E_ab P_b',
             interpretation='A direct degree-four Hermitian-square obstruction to positive extension of this frozen degree-six moment point. No claim of a physical strategy or a conjecture counterexample.',
             arithmetic='Integer and Fraction only; producer code, numeric optimizer and cached matrices are not imported.',
             seconds=time.time()-started)
    (ROOT/'nov19-anticenter-independent-result.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=='__main__':run()
