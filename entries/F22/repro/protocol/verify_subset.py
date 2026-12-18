"""Exhaust protocol's N=2 table, and check the first-stage transcript."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
from math import comb
def table():
    def vector(S):
        counts=Counter()
        for x,y0,c in product(range(4),range(4),range(2)):
            y=((x^(3*c))&S)|(y0&(3^S))
            counts[x,y,c]+=1
        return [sum(w for (x,y,c),w in counts.items() if (((f>>x)^(g>>y))&1)==c)
                for f in range(16) for g in range(16)]
    scores=list(zip(*(vector(S) for S in range(4))))
    count=0
    for prior in product(range(5),repeat=4):
        if sum(prior)!=4:continue
        optimum=max(sum(a*b for a,b in zip(prior,score)) for score in scores)
        target=max(prior[1],prior[2])+prior[3]
        assert F(optimum,128)==F(1,2)+F(target,8)
        count+=1
    print('deterministic pairs',len(scores),'priors',count)
    n=0
    for S in range(4):
        # Difference noise with q=4. Independent of X, which kills unequal frequencies.
        differences=Counter()
        for c,z0,z1 in product(range(4),repeat=3):
            differences[c,c if S&1 else z0,c if S&2 else z1]+=1
        for u,v,w in product(range(1,4),range(4),range(4)):
            raw=sum(weight*(-1)**(((u&c)^(v&a)^(w&b)).bit_count()&1)
                    for (c,a,b),weight in differences.items())
            expected=(v^w)==u and (v==0 or S&1) and (w==0 or S&2)
            assert raw==64*bool(expected)
            n+=1
    print('q=4 diagonal Fourier tests',n)
def messages():
    for j,l in product(range(2),repeat=2):
        u,v=1<<j,(1<<l)-1
        hist=Counter()
        for r,s,d,w in product(range(4),range(4),range(2),range(2)):
            a,b=u^r,v^s
            c=((u&s).bit_count()&1)^d
            e=((r&b).bit_count()&1)^d^w
            assert ((a&b).bit_count()&1)^c^e^w==int(j<l)
            hist[a,b,c,e]+=1
        assert len(hist)==64 and set(hist.values())=={1}
    print('masked 2-bucket histograms all uniform')
def posterior():
    # Verify directly the expected conditional maximum on nonflat laws
    # with zeros and ties. Includes every prediction using the full sample.
    count=0
    for p,q in [((0,1,5),(3,2,1)),((3,1,2),(1,3,2)),((1,4,1),(1,4,1)),((6,0,0),(0,4,2))]:
        m=3
        rho=F(sum(map(max,p,q)),12)
        labels=list(product(range(2),repeat=m))
        for h in range(m+2):
            opt=0
            for x in product(range(3),repeat=m):
                weights=[]
                for b in labels:
                    w=1
                    for i,letter in enumerate(x):w*=(p,q)[b[i]][letter]
                    weights.append(w)
                opt+=max(sum(w for b,w in zip(labels,weights) if
                             sum(a==c for a,c in zip(b,r))>=h) for r in labels)
            assert F(opt,12**m)==sum(comb(m,j)*rho**j*(1-rho)**(m-j) for j in range(h,m+1))
            count+=1
    print('posterior maxima versus binomial tails',count)
if __name__=='__main__':
    table();messages();posterior()
    print('PASS')
