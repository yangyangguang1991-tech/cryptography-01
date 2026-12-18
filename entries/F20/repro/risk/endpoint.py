"""Exact birthday experiment by labeled partitions, forward recursion and adaptive transcripts."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json,itertools
def risk(m,n,q):
    row=[F(1)]+[F(0)]*m
    for _ in range(n):
        row=[v*(1-q+q*j/(2*m))+(row[j-1]*q*(m+1-j)/m if j else 0) for j,v in enumerate(row)]
    return sum(row)/2
def partition(m,n,q):
    row=[1]+[0]*m; ans=F(0)
    for t in range(n+1):
        ans+=comb(n,t)*q**t*(1-q)**(n-t)*sum(F(row[j]*2**j,(2*m)**t) for j in range(m+1))/2
        row=[j*v+((m-j+1)*row[j-1] if j else 0) for j,v in enumerate(row)]
    return ans
def tree(mode,n,a,q):
    # One four-symbol block plus two heads. Latent direction and fair sign stay fixed.
    total=F(0); leaves=0
    def visit(hist,weights):
        nonlocal total,leaves
        if len(hist)==n:
            total+=min(sum(weights[:2]),sum(weights[2:]))/4;leaves+=1;return
        port=1 if (mode==0 or (mode==1 and len(hist)%2==0) or (mode==2 and (not hist or hist[-1][0]==1))) else -1
        if q<1:visit(hist+[(0,port)],[p*(1-q) for p in weights])
        for u,v in itertools.product((-1,1),repeat=2):
            prob=[q*(1+port*z*a*f)/4 for f in (u,v) for z in (-1,1)]
            visit(hist+[(u,v)],[x*y for x,y in zip(weights,prob)])
    visit([], [F(1)]*4);return total,leaves
v=0
for m,n,q in itertools.product(range(1,8),range(12),(F(1,4),F(2,3),F(1))):
    assert risk(m,n,q)==partition(m,n,q);v+=1
l=0;g=0
for n,a,q in itertools.product((1,2,3),(F(1,3),F(1)),(F(2,3),F(1))):
    vals=[]
    for mode in range(3):
        x,nl=tree(mode,n,a,q);vals.append(x);l+=nl;g+=1
    assert len(set(vals))==1
    if a==1:assert vals[0]==risk(1,n,q)
a=risk(32,18,F(3,4));b=risk(32,19,F(3,4));assert a>F(1,8)>b
out=dict(verified=True,independent_rational_pairs=v,adaptive_models=g,transcript_leaves=l,example_B18=str(a),example_B19=str(b))
Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8",newline="\n");print(out)
