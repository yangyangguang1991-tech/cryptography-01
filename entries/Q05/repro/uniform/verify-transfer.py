"""Substitute the finite signed-cube blocks into the fixed spectral dual and collect every collision exactly."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from importlib import util
from itertools import combinations,permutations
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
def mod(n,p):
    sp=util.spec_from_file_location(n,p);m=util.module_from_spec(sp);sp.loader.exec_module(m);return m
@lru_cache(None)
def pis(r,s):
    return tuple(tuple(zip(A,B)) for k in range(min(r,s)+1) for A in combinations(range(r),k) for B in permutations(range(s),k))
@lru_cache(None)
def polynomial(r,s,j,u,f):
    N=r+s-u-2*j+f;assert N>=0
    a=[0]*(u-f)+[(-1)**(j-f)]
    for k in range(2*j-f,2*j-f+N):
        b=a+[0]
        for i,x in enumerate(a):b[i+1]-=k*x
        a=b
    return tuple((i,x) for i,x in enumerate(a) if x)
@lru_cache(None)
def allowed(r,s,I,J):
    j=len(I);rs=[]
    for h,pi in enumerate(pis(r,s)):
        match=[(u,v) for u,v in pi if u in I and v in J]
        if all(I.index(u)==J.index(v) for u,v in match):
            rs.append((h,polynomial(r,s,j,len(pi),len(match))))
    return rs

def run(certificate,reference):
    cert=json.loads(certificate.read_bytes())
    tb=json.loads((src/'limit-four'/'level4-integer-sdp.json').read_bytes())
    names={tuple(map(tuple,w)):i for i,w in enumerate(tb['variables'])};N=len(names)
    types=[tuple(map(tuple,w)) for w in tb['word_types']];r=[len({i for s,i in w}) for w in types]
    n,d=cert['target'];P=cert['scale'];L=cert['lambda_scale'];den=P**2*L*d
    @lru_cache(None)
    def entries(a,b):
        E=[]
        for pi in pis(r[a],r[b]):
            assign={v:u for u,v in pi}
            right=tuple((s,assign.get(i,20+i)) for s,i in types[b])
            sg,name=adj.moment(adj.canonical(types[a][::-1]+right));E.append((names[name],sg) if sg else (0,0))
        return E
    R=[[0]*N for _ in range(9)];constant=[0]*N
    for block,X in zip(tb['blocks'],cert['factors'],strict=True):
        it=iter(block['upper_row_major'])
        for k,(a,A) in enumerate(block['rows']):
            for ell,(b,B) in enumerate(block['rows'][k:],k):
                dot=sum(x*y for x,y in zip(X[k],X[ell]))*(1 if k==ell else 2)
                for i,c in next(it):constant[i]+=dot*c
                if not dot:continue
                E=entries(a,b)
                for pos,poly in allowed(r[a],r[b],tuple(A),tuple(B)):
                    idx,sg=E[pos]
                    if sg:
                        z=dot*sg
                        for degree,c in poly:R[degree][idx]+=z*c
    assert R[0]==constant
    R=[[z*L*d for z in row] for row in R];R[0][0]-=(4*n-d)*P**2*L
    R[0][names[((0,0),)]]+=2*den;R[0][names[((0,0),(1,0))]]+=den
    pairs=q.equations(n,d);h0=q.equations(1,4);h1=q.equations(1,2);lookup={}
    for (old,corr),(x,_),(z,_) in zip(pairs,h0,h1):
        if not old:continue
        grad=Counter({i:2*u for i,u in z});grad.subtract(dict(x))
        for sg in (1,-1):
            key=tuple((i,sg*k) for i,k in old)
            lookup.setdefault(key,(tuple((i,sg*c) for i,c in corr),tuple((i,sg*c) for i,c in grad.items() if c)))
    # derivative wrt the probability v, since a shift dv changes h by 4 dv.
    G=[0]*N;G[0]=-4*den
    for target,m in zip(cert['eq'],cert['multipliers'],strict=True):
        target=tuple(map(tuple,target));corr,grad=lookup[target]
        for i,z in target:R[0][i]-=m*z*P**2*d
        for i,z in corr:R[1][i]-=m*z*P**2*d
        for i,z in grad:G[i]-=m*z*P**2*d*d
    def residue(v):
        delta=v-F(n,d)
        return [r+delta*g for r,g in zip(R[0],G)]
    def gap(v):
        vec=residue(v)
        return (-vec[0]-sum(map(abs,vec[1:])))/den
    assert gap(F(n,d))==F(json.loads(reference.read_bytes())['exact_negative_margin'])
    from math import comb
    ia=names[((0,0),)];iz=names[((0,0),(1,0))]
    assert len({0,ia,iz})==3
    def endpoints(v):
        # p_{+-}=p_{-+}=(1+a)/2-v and p_{--}=v-a in the symmetrized state.
        return (2*v-1,v)
    def evaluate(v,K=None):
        e=v.denominator
        base=residue(v)
        # Use a common integer denominator before evaluating the support function.
        num=[[int(x*e) for x in base]]+[[x*e for x in row] for row in R[1:]]
        assert all(y==x*e for x,y in zip(base,num[0]))
        other=[i for i in range(N) if i not in (0,ia,iz)]
        def support(row):
            ab=sum(abs(row[i]) for i in other)
            return max(row[0]+ab+a*row[ia]+(4*v-1-2*a)*row[iz] for a in endpoints(v))
        if K is None:return -F(support(num[0]),e*den)
        # Bernstein on 0 <= 1/K_actual <= 1/K. A common factor lcm_j binom(8,j)=280.
        common=280
        assert all(common%comb(8,j)==0 for j in range(9))
        mul=[(common//comb(8,j))*K**(8-j) for j in range(9)]
        for k in range(9):
            alpha=[comb(k,j)*mul[j] for j in range(k+1)]
            row=[sum(a*x for a,x in zip(alpha,col)) for col in zip(*num[:k+1])]
            if support(row)>=0:return False
        return True
    orig=F(n,d)
    assert evaluate(orig)>=gap(orig)>0
    low=500000000;high=int(orig*10**9)
    assert evaluate(F(high,10**9))>0
    # The search returns an explicitly valid rational. No monotonicity is needed for validity.
    while low+1<high:
        j=(low+high)//2
        if evaluate(F(j,10**9))>0:high=j
        else:low=j
    tightened=F(high,10**9)
    def onset(v):
        left=7;right=8
        while not evaluate(v,right):left=right;right*=2
        while left+1<right:
            mid=(left+right)//2
            if evaluate(v,mid):right=mid
            else:left=mid
        k=max(right,1+int(1/(2*v-1)**2),8);assert evaluate(v,k)
        return k
    # Nine rational interpolation points check the conversion on the full power basis.
    for z in [F(i,8) for i in range(9)]:
        for j in range(9):
            assert sum(F(comb(k,j),comb(8,j))*comb(8,k)*z**k*(1-z)**(8-k) for k in range(j,9))==z**j
    interval=[]
    for v in (F(544,1000),F(545,1000),F(55,100),F(555,1000),F(56,100),F(565,1000),F(57,100)):
        m=evaluate(v)
        if m>0:
            interval.append(dict(v=str(v),margin=str(m),valid_from=onset(v)))
    return dict(verified=True,additional_uniform_bounds=interval,power_basis_identities=81,target=str(orig),ordinary_box_margin=str(gap(orig)),
                pair_probability_margin=str(evaluate(orig)),target_finite_from=onset(orig),
                tightened_target=str(tightened),tightened_pair_margin=str(evaluate(tightened)),
                tightened_finite_from=onset(tightened),maximum_collision_degree=len(R)-1,
                vector_dimension=N,bernstein_coefficients=9,grid_denominator=10**9)
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--source',type=Path,required=True)
    p.add_argument('--certificate',type=Path,required=True);p.add_argument('--reference',type=Path,required=True)
    p.add_argument('--write',type=Path);a=p.parse_args();src=a.source.resolve()
    q=mod('finite',src/'spectral-face'/'finite-equations.py');adj=mod('adj',src/'limit-four'/'verify-limit.py')
    o=run(a.certificate,a.reference)
    if a.write:a.write.write_text(json.dumps(o,indent=2)+'\n',encoding='utf8')
    print(json.dumps(o))
