"""Verify the K=9 Gram certificate using exact Python integers only.

Usage: python verify-moe9-certificate.py [moe9-rational-certificate.json]
No optimizer, floating-point package, or imported research module is used.
"""
import sys,json,hashlib,time
from pathlib import Path
from collections import defaultdict
from itertools import product
from math import lcm

def require(test,message):
    if not test:raise ValueError(message)

def normal(word):
    """Local rewriting: involution cancellation and c_i b_j crossing."""
    word=list(word);sign=1
    while True:
        for p in range(len(word)-1):
            a,b=word[p:p+2]
            if a==b:
                del word[p:p+2];break
            if a[0]=='c' and b[0]=='b':
                if a[1]!=b[1]:sign=-sign
                word[p:p+2]=[b,a];break
        else:return sign,tuple(word)

def transpose(a):return list(map(list,zip(*a)))
def mm(a,b):
    cols=list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in a]
def lin(a,sa,b,sb):return [[sa*x+sb*y for x,y in zip(u,v)] for u,v in zip(a,b)]
def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def clifford3(word):
    """Three times a real Clifford moment, evaluated without orbit merging."""
    sign=1;blade=[]
    for _,j in word:
        sign*=(-1)**sum(x>j for x in blade)
        if j in blade:blade.remove(j)
        else:blade.append(j);blade.sort()
    return sign*(3 if len(blade)==0 else 1 if len(blade)==1 else 0)

def main():
    start=time.time()
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('moe9-rational-certificate.json')
    raw=path.read_bytes();data=json.loads(raw)
    require(data['K']==9,'Wrong K')
    letters=[(s,i) for s in ('b','c') for i in range(9)]
    words={()}
    for length in (1,2):
        for w in product(letters,repeat=length):words.add(normal(w)[1])
    words=sorted(words,key=lambda w:(len(w),w));n=len(words)
    require(n==244 and data['basis_size']==n,'Wrong basis dimension')
    N=[[int(v) for v in row] for row in data['dual_numerator']]
    den=int(data['dual_denominator'])
    require(den>0 and len(N)==n and all(len(row)==n for row in N),'Invalid Gram matrix')
    require(N==transpose(N),'Gram matrix is not symmetric')
    poly=defaultdict(int)
    for i,u in enumerate(words):
        for j,v in enumerate(words):
            sign,w=normal(u[::-1]+v);poly[w]+=sign*N[i][j]
    poly[()]-=15*den
    for i in range(9):
        for w in [(('b',i),),(('c',i),),(('b',i),('c',i))]:poly[w]+=den
    require(not any(poly.values()),'Nonzero full polynomial coefficient')
    print('Full degree-four polynomial identity: PASS',flush=True)
    I=eye(n)
    M=[[clifford3(u[::-1]+v) for v in words] for u in words]
    Praw=mm(mm(lin(I,18,M,-1),lin(I,24,M,-1)),lin(I,36,M,-1))
    require(all(v%72==0 for row in Praw for v in row),'Projection division not integral')
    P=[[v//72 for v in row] for row in Praw];pd=216
    require(P==transpose(P),'Projection is not symmetric')
    require(mm(P,P)==[[pd*v for v in row] for row in P],'Projection is not idempotent')
    require(mm(P,N)==[[pd*v for v in row] for row in N],'Gram matrix is not supported on projection')
    print('Exact symmetric projection and support identities: PASS',flush=True)
    # A = Z+I-P. Prove positive definiteness by a rational congruence.
    ad=lcm(den,pd)
    AN=lin(N,ad//den,lin(I,pd,P,-1),ad//pd)
    B=data['inverse_cholesky_integer'];scale=int(data['inverse_cholesky_scale'])
    require(scale>0 and len(B)==n and all(len(row)==n for row in B),'Invalid congruence matrix')
    require(all(type(v) is int for row in B for v in row),'Noninteger congruence entry')
    C=lin(mm(mm(B,AN),transpose(B)),1,I,-ad*scale*scale)
    ss=sum(v*v for row in C for v in row);bound=(ad*scale*scale)**2
    require(ss<bound,'Strict positive-definiteness certificate failed')
    require(str(ss)==data['positivity_residual_squared_numerator'],'Stored residual disagrees')
    require(str(bound)==data['positivity_residual_squared_denominator'],'Stored bound disagrees')
    print('Exact Frobenius squared residual < 1: PASS',flush=True)
    out=dict(status='PASS: exact integer verification',K=9,basis_size=n,
             polynomial_coefficients_checked=len(poly),polynomial_nonzero_residuals=0,
             projection_denominator=pd,dual_denominator=str(den),
             strict_integer_positivity_inequality=True,
             residual_squared_numerator=str(ss),residual_squared_denominator=str(bound),
             certificate_sha256=hashlib.sha256(raw).hexdigest(),
             operator_upper_bound=15,game_value='2/3',seconds=round(time.time()-start,3),
             limitations='Computer-assisted proof, not proof-assistant formalization; originality not established.')
    destination=path.with_name('moe9-certificate-verification.json')
    destination.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
