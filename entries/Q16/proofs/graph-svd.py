"""Exact upper certificate after the two correlation SVD reductions.

The written reduction is essential: this is the induced 24-observable
graph, not the original 45-observable graph. Standard library only.
"""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import hashlib,json


def pauli(s):
    x=z=0
    for j,a in enumerate(s):
        if a in 'XY':x|=1<<j
        if a in 'YZ':z|=1<<j
    return x,z


def positive_definite(A):
    A=[row[:] for row in A];pivots=[]
    for k in range(len(A)):
        p=A[k][k];assert p>0;pivots.append(p)
        for i in range(k+1,len(A)):
            for j in range(i,len(A)):
                A[i][j]-=A[i][k]*A[k][j]/p
                A[j][i]=A[i][j]
    return pivots


def main():
    vertices=[('A',i,i) for i in range(3)]+[('U',i,a) for i in range(3) for a in range(3)]+[('V',a,a) for a in range(3)]+[('D',i,a) for i in range(3) for a in range(3)]
    g=['XII','YII','ZXI','ZYI','ZZX','ZZY'];axes='XYZ'
    labels=[g[i]+axes[a]+'I' if t=='A' else g[i]+'I'+axes[a] if t=='U' else g[3+i]+'I'+axes[a] if t=='V' else 'III'+axes[i]+axes[a] for t,i,a in vertices]
    words=[pauli(s) for s in labels];n=len(words)
    anti=[[((x&w).bit_count()+(z&y).bit_count())%2 for y,w in words] for x,z in words]
    lookup={v:i for i,v in enumerate(vertices)};maps=[]
    for p in permutations(range(3)):
        for q in permutations(range(3)):
            m=[]
            for t,i,a in vertices:
                v=(t,p[i],p[a]) if t=='A' else (t,q[i],q[a]) if t=='V' else (t,p[i],q[a])
                m.append(lookup[v])
            assert all(anti[i][j]==anti[m[i]][m[j]] for i in range(n) for j in range(n))
            maps.append(m)
    edges={(i,j) for i in range(n) for j in range(i+1,n) if anti[i][j]};orbits=[]
    while edges:
        i,j=min(edges);orb={tuple(sorted((m[i],m[j]))) for m in maps}
        assert orb<=edges;edges-=orb;orbits.append(sorted(orb))
    numerators=[13808,10794,16192,8832,23552,27617,13808,13808,16192,24288,8096]
    assert len(orbits)==len(numerators)==11
    bound=F(81,25)
    Z=[[bound*(i==j)-1 for j in range(n)] for i in range(n)]
    for numerator,orbit in zip(numerators,orbits):
        for i,j in orbit:
            Z[i][j]+=F(numerator,10000);Z[j][i]+=F(numerator,10000)
    pivots=positive_definite(Z)
    result=dict(all_passed=True,observables=n,edge_orbits=len(orbits),
        correlation_bound='81/25',positive_pivots=len(pivots),
        dual_weight_numerators=numerators,dual_weight_denominator=10000,
        orbit_representatives=[o[0] for o in orbits],orbit_sizes=[len(o) for o in orbits],
        all_K_traceless_qubit_MoE_bound='1/2+sqrt(7)/(5sqrt(K))',
        scope='Requires the two exact SVD rotations; neither the sharp bound 3 nor unrestricted receiver dimensions are established',
        checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
