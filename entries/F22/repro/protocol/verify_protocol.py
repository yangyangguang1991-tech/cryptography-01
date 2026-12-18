"""Full two-stage toy transcript including unused coins. m=t=1, match required.
The parameters here test identities before the asymptotic choice of m.
"""
from itertools import product
from collections import Counter
from fractions import Fraction as F
def first(side,mass,r,s,d,w):
    # Two positive masses, ordered by their common cutoff.
    j=int(mass>=2)
    if side==0:
        a=1<<j
        return a^r,((a&s).bit_count()%2)^d
    b=(1<<j)-1
    return b^s,((r&(b^s)).bit_count()%2)^d^w
def parse(A,B):
    return ((A[0]&B[0]).bit_count()%2)^A[1]^B[1]
def question(X,Y0,C,entry):
    # X,Y0 are packed arrays of two bits.
    mask=1<<entry
    return (Y0&(3^mask))|((X^(C*3))&mask)
def check(laws):
    true=Counter();sim=Counter()
    single=[Counter(),Counter()];ideal=[Counter(),Counter()]
    for origin,x in product(range(2),repeat=2):
        weight=laws[origin][x]
        for r,s,d,w in product(range(4),range(4),range(2),range(2)):
            A,B=[first(i,laws[i][x],r,s,d,w) for i in (0,1)]
            for X,Y0,C,R in product(range(4),range(4),range(2),range(2)):
                Y=question(X,Y0,C,parse(A,B)^origin)
                replies=(((X>>w)&1)^R,((Y>>w)&1)^R)
                coins=origin,x,X,Y0,C
                key=coins,A,B,Y,replies,int((replies[0]^replies[1])==C)
                true[key]+=weight
                # Simulator receives no masses. Reuse loop counters as uniform fields.
                S,T=(r,d),(s,w)
                Ysim=question(X,Y0,C,parse(S,T)^origin)
                sim[coins,S,T,Ysim,(R,R^C),1]+=weight
                tape=r,s,d,w,R
                for j,first_msg in enumerate((A,B)):
                    visible=(x,tape,first_msg)
                    single[j][visible,(X,Y)[j],replies[j]]+=weight
                    # Local simulator uses only its own law and a mixture sample.
                    ideal[j][visible,X,((X>>w)&1)^R]+=weight
    assert single==ideal
    assert sum(true.values())==sum(sim.values())==32768
    prob=F(sum(w for view,w in true.items() if view[-1]),sum(true.values()))
    distance=F(sum(abs(true[q]-sim[q]) for q in (true.keys()|sim.keys())),2*sum(true.values()))
    assert distance==1-prob
    assert prob==F(1,2)+F(sum(max(a,b) for a,b in zip(*laws)),16)
    print('masses/4',laws,'acceptance',prob,'full TV',distance,'both individual TVs zero')
if __name__=='__main__':
    for data in [((3,1),(1,3)),((2,2),(2,2)),((4,0),(0,4))]:check(data)
    print('PASS')
