"""Exact rational physical counterexample to an UNPROVED stronger penalty.

Standard library only. Checks actual tensor operators, contraction
positivity by strict Gershgorin, and a Q(sqrt(5)) score separation.
Does not import or trust the numerical discovery implementation.
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json,hashlib

def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conj(x):return (x[0],-x[1])
def total(xs):
    out=(0,0)
    for x in xs:out=add(out,x)
    return out
def dot(u,v):return total(mul(conj(a),b) for a,b in zip(u,v))
def mm(A,B):return [[total(mul(x,y) for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def local(U,A,party):
    out=[(0,0)]*64
    for a in range(4):
        for b in range(4):
            for c in range(4):
                if party=='B':out[16*a+4*b+c]=total(mul(A[b][k],U[16*a+4*k+c]) for k in range(4))
                else:out[16*a+4*b+c]=total(mul(A[c][k],U[16*a+4*b+k]) for k in range(4))
    return out

def gamma(U,key):
    # Gamma=(XI,YI,ZX,ZY,ZZ) on Alice's two qubits.
    out=[(0,0)]*64
    for a in range(4):
        if key<2:
            src=a^2;phase=(1,0) if key==0 else (0,1 if a&2 else -1)
        elif key<4:
            src=a^1;s=-1 if a&2 else 1
            phase=(s,0) if key==2 else (0,s*(1 if a&1 else -1))
        else:src=a;phase=((-1)**a.bit_count(),0)
        for b in range(4):
            for c in range(4):out[16*a+4*b+c]=mul(phase,U[16*src+4*b+c])
    return out

def rational(x):return {'numerator':str(x.numerator),'denominator':str(x.denominator)}

def main():
    root=Path(__file__).parent;p=root/'moe-penalty-obstruction-certificate.json';c=json.loads(p.read_text())
    assert c['K']==5 and c['dimensions']==[4,4,4]
    q=c['measurement_denominator'];U=list(map(tuple,c['state_gaussian_integers']))
    assert len(U)==64 and q>0
    B=[[[tuple(z) for z in row] for row in A] for A in c['Bob_numerators']]
    C=[[[tuple(z) for z in row] for row in A] for A in c['Charlie_numerators']]
    assert len(B)==len(C)==5
    norm=dot(U,U);assert norm[1]==0 and norm[0]>0;N=norm[0]
    margins=[];deviation_rows=[]
    for A in B+C:
        assert len(A)==4 and all(len(row)==4 for row in A)
        assert all(A[i][j]==conj(A[j][i]) for i in range(4) for j in range(4))
        sq=mm(A,A)
        for i in range(4):
            assert sq[i][i][1]==0
            off=sum(abs(sq[i][j][0])+abs(sq[i][j][1]) for j in range(4) if j!=i)
            margin=q*q-sq[i][i][0]-off
            assert margin>0;margins.append(margin)
            deviation=q*q-sq[i][i][0]+off
            assert 100000*deviation<=q*q;deviation_rows.append(deviation)
    # Exact gamma square and anticommutation checks on all64 coordinates.
    relation_entries=0
    for a in range(64):
        e=[(int(a==b),0) for b in range(64)]
        for i in range(5):
            assert gamma(gamma(e,i),i)==e;relation_entries+=1
            for j in range(i):
                lhs=gamma(gamma(e,j),i);rhs=gamma(gamma(e,i),j)
                assert all(add(x,y)==(0,0) for x,y in zip(lhs,rhs));relation_entries+=1
    x=z=0
    for i in range(5):
        bu=local(U,B[i],'B');cu=local(U,C[i],'C')
        xx=dot(U,gamma([add(a,b) for a,b in zip(bu,cu)],i))
        zz=dot(U,local(cu,B[i],'B'));assert xx[1]==zz[1]==0
        x+=xx[0];z+=zz[0]
    X=F(x,N*q);Z=F(z,N*q*q);H=X+Z;D=5-Z
    assert D>=0
    # eta=(sqrt(5)-1)/2. Excess H+eta D-5-2sqrt(5)=A+R sqrt(5).
    A=X+F(3,2)*Z-F(15,2);R=(1-Z)/2
    scale=10**40;low=isqrt(5*scale*scale);high=low+1
    assert low*low<5*scale*scale<high*high
    lo,hi=F(low,scale),F(high,scale)
    lower=A+R*(lo if R>=0 else hi);upper=A+R*(hi if R>=0 else lo)
    assert lower>F(4,100)
    rational_penalty_excess_lower=X+F(2,5)*Z-2-2*hi
    assert rational_penalty_excess_lower>F(1,50)
    original_gap_lower=5+2*lo-H;assert original_gap_lower>F(1,5000)
    assert 9*313>53*53
    result={'status':'PASS','arithmetic':'Gaussian integers, Fraction, and integer square-root enclosure',
            'K':5,'dimensions':[4,4,4],'measurement_type':'Exact Hermitian contractions, hence valid binary POVMs',
            'Gershgorin_rows':len(margins),'minimum_integer_Gershgorin_margin':str(min(margins)),
            'near_reflection_Gershgorin_rows':len(deviation_rows),
            'operator_bound':'0 < I-B_i^2,I-C_i^2 <= (1/100000) I',
            'spectral_sign_replacement_norm_bound':'1/100000 per measurement',
            'projectivization_score_error_bound':'1/5000',
            'projective_strong_penalty_excess_lower_bound':'199/5000',
            'Clifford_basis_vector_relations':relation_entries,'state_norm_integer':str(N),
            'X':rational(X),'Z':rational(Z),'H':rational(H),'disagreement_D':rational(D),
            'strong_penalty_excess_interval':[rational(lower),rational(upper)],
            'excess_lower_bound':'1/25','original_MoE_conjecture_gap_lower':rational(original_gap_lower),
            'eta_3_over_5_excess_lower':rational(rational_penalty_excess_lower),
            'not_an_original_MoE_counterexample':True,
            'additional_analytic_K4_counterexample':{'dimensions':[4,1,4],
                 'eta':'2/3','R':'9/10','score':'(67+3 sqrt(313))/15',
                 'target':'8','exact_separation':'9*313=2817 >2809=53^2'},
            'certificate_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (root/'moe-penalty-obstruction-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','Gershgorin_rows':len(margins),'exact_excess_lower_bound':'1/25',
                     'approx_excess':float(lower),'approx_X':float(X),'approx_Z':float(Z),
                     'original_conjecture_gap_lower_approx':float(original_gap_lower)}))

if __name__=='__main__':main()
