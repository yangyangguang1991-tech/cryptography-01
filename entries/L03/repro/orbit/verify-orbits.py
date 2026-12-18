"""Raw input games, orbit quotients, independent convolution, and exact cutoff examples."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,random,math
from game_values import game_value,xor_product,exhaustive_two
def parity(x):return x.bit_count()%2
def main():
    rng=random.Random(20261211);raw=brute=0
    for m,n in [(1,3),(2,2),(2,3),(3,2),(3,3),(4,2)]:
        for i in range(13):
            # Arbitrary nonzero linear form, biased target, and correlated observations.
            mask=rng.randrange(1,1<<n)
            subgroup=[h for h in range(1<<n) if not parity(mask&h)]
            full=defaultdict(int);dist=defaultdict(int);secret=[0,0]
            for k in range(rng.randrange(1,20)):
                t=rng.randrange(2);a=[rng.randrange(1<<n) for _ in range(m)];weight=rng.randrange(1,12)
                for h in subgroup:full[t,tuple(v^h for v in a)]+=weight
                secret[t]+=weight
                dist[tuple(parity(mask&v)^t for v in a)]+=weight
            answer=F(max(max(secret),max(dist.values())),sum(secret))
            assert game_value(full)==answer;raw+=1
            if m==2:assert exhaustive_two(full)==answer;brute+=1
    alpha=F(4,5)
    base={(s,(i,j)):(9 if i==s else 1)*(9 if j==s else 1)
          for s,i,j in product(range(2),repeat=3)}
    parts={(0,(0,0)):1};values=[]
    for n in range(1,7):
        parts=xor_product(parts,base,(2,2))
        val=game_value(parts)
        assert val==max(F(1,2),((1+alpha**n)/2)**2)
        values.append(str(val))
        if n<=3:assert exhaustive_two(parts)==val
    # With a common flag some copies are already known to everyone. All
    # remaining copies are ordinary BSC pairs. Test the exact finite correction.
    mixture=base.copy();mixture[0,(2,2)]=100
    parts={(0,(0,0)):1};mixed=[]
    for n in range(1,5):
        parts=xor_product(parts,mixture,(3,3))
        got=2*game_value(parts)-1
        target=F(1,3)**n+sum(math.comb(n,k)*F(1,3)**(n-k)*F(2,3)**k*
                              (2*F(values[k-1])-1) for k in range(1,min(n,3)+1))
        assert got==target;mixed.append(str(got))
    # All affine support dimensions, including translations, on F_2^3.
    classes=[0]*4;walks=0
    for support in range(1,256):
        nu=[(rng.randrange(1,5) if support>>x&1 else 0) for x in range(8)]
        total=sum(nu);a=next(i for i,v in enumerate(nu) if v)
        span={0}
        for i,v in enumerate(nu):
            if v:span|={y^i^a for y in tuple(span)}
        dim=len(span).bit_length()-1;classes[dim]+=1
        hats=[sum(v*(-1)**parity(x&k) for x,v in enumerate(nu)) for k in range(8)]
        prev=[1]+[0]*7;old_peak=F(1)
        for n in range(1,13):
            curr=[sum(prev[x^y]*nu[y] for y in range(8)) for x in range(8)]
            fourier=[sum((-1)**parity(x&k)*hats[k]**n for k in range(8))//8 for x in range(8)]
            assert curr==fourier
            peak=F(max(curr),total**n)
            assert peak<=old_peak
            if dim==0:assert peak==1
            if dim==1:
                w=[z for z in nu if z]
                assert peak==(1+F(abs(w[0]-w[1]),total)**n)/2
            if dim>=2:
                other=[F(abs(z),total) for z in hats if abs(z)<total]
                bound=(1+(len(span)-1)*max(other)**n)/len(span)
                assert peak<=bound
            old_peak=peak;prev=curr;walks+=1
    obj=dict(verified=True,raw_correlated_orbit_games=raw,independent_two_player_exhaustions=brute,
             bsc_full_input_values=values,common_flag_biases=mixed,
             supports_by_affine_dimension=classes,convolution_fourier_equalities=walks)
    p=ArgumentParser();p.add_argument('--write',type=Path);args=p.parse_args()
    if args.write:args.write.write_text(json.dumps(obj,indent=2)+'\n',encoding='utf8')
    print(json.dumps(obj))
if __name__=='__main__':main()
