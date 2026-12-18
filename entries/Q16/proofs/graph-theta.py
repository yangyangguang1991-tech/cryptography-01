"""Exact Lovasz-theta certificate for the six-Clifford correlation graph.

Standard library only; regenerates the 45 Pauli words and uses rational
PSD elimination. This bounds a relaxation at 18/5, not the candidate 3.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib,json


def pauli(s):
    x=z=0
    for j,a in enumerate(s):
        if a in 'XY':x|=1<<j
        if a in 'YZ':z|=1<<j
    return x,z


def psd(A):
    A=[row[:] for row in A];n=len(A);rank=0;zeros=0
    assert all(A[i][j]==A[j][i] for i in range(n) for j in range(n))
    for k in range(n):
        pivot=A[k][k];assert pivot>=0
        if pivot==0:
            assert all(A[k][j]==0 for j in range(k,n));zeros+=1
        else:
            rank+=1
            for i in range(k+1,n):
                for j in range(i,n):
                    A[i][j]-=A[i][k]*A[k][j]/pivot
                    A[j][i]=A[i][j]
    return dict(rank=rank,zero_pivots=zeros)


def main():
    K=6
    vertices=[('B',i,a) for i in range(K) for a in range(3)]+[('C',i,a) for i in range(K) for a in range(3)]+[('D',a,b) for a in range(3) for b in range(3)]
    gamma=['XII','YII','ZXI','ZYI','ZZX','ZZY'];axes='XYZ'
    labels=[gamma[i]+axes[a]+'I' if f=='B' else gamma[i]+'I'+axes[a] if f=='C' else 'III'+axes[i]+axes[a] for f,i,a in vertices]
    words=[pauli(s) for s in labels];n=len(words)
    anti=[[((x&w).bit_count()+(z&y).bit_count())%2 for y,w in words] for x,z in words]
    dual=[[F(18,5)*(u==v)-1 for v in range(n)] for u in range(n)]
    weights=[F(6,5),F(12,5),F(6,5),F(3,2),F(3,2)]
    counts=[0]*5
    for u,(f,i,a) in enumerate(vertices):
        for v,(g,j,b) in enumerate(vertices):
            if u>=v:continue
            orbit=None
            if f==g and f in 'BC':
                if i==j and a!=b:orbit=0
                if i!=j and a==b:orbit=1
            elif {f,g}=={'B','C'}:
                if i!=j:orbit=2
            elif f in 'BC' and g=='D':
                if a!=(j if f=='B' else b):orbit=3
            elif f==g=='D':
                if (i==j)!=(a==b):orbit=4
            assert (orbit is not None)==bool(anti[u][v])
            if orbit is not None:
                dual[u][v]+=weights[orbit];dual[v][u]+=weights[orbit]
                counts[orbit]+=1
    primal=[[F(5*(i==j)+(i!=j and anti[i][j]==0),180) if i<36 and j<36 else F(0) for j in range(n)] for i in range(n)]
    assert sum(primal[i][i] for i in range(n))==1
    assert sum(map(sum,primal))==F(18,5)
    assert all(primal[i][j]==0 for i in range(n) for j in range(n) if anti[i][j])
    p=psd(primal);d=psd(dual)
    assert sum(dual[i][j]*primal[j][i] for i in range(n) for j in range(n))==0

    # Exhaustive maximum independent set of the anticommutation graph,
    # equivalently the maximum pairwise-commuting Pauli subset.
    comm=[sum(1<<j for j in range(n) if j!=i and not anti[i][j]) for i in range(n)]
    best=[];nodes=0
    def expand(clique,candidates):
        nonlocal best,nodes
        nodes+=1
        while candidates and len(clique)+candidates.bit_count()>len(best):
            bit=candidates&-candidates;candidates-=bit;i=bit.bit_length()-1
            larger=clique+[i]
            if len(larger)>len(best):best=larger
            expand(larger,candidates&comm[i])
    expand([], (1<<n)-1);assert len(best)==3
    result=dict(all_passed=True,observables=n,theta='18/5',edge_orbit_counts=counts,
        dual_weights=[str(w) for w in weights],primal_PSD=p,dual_PSD=d,
        primal='(5I + commuting adjacency)/180 on first 36 vertices; zero on last 9',
        largest_pairwise_commuting_subset=3,commuting_witness=[labels[i] for i in best],
        exhaustive_nodes=nodes,complementarity_trace='0',
        scope='Exact graph relaxation; does not prove or refute the physical squared-correlation candidate bound 3',
        checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
