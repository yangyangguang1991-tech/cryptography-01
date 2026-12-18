"""Independent exact transcript law of a two-leaf protocol, and seed checks."""
from collections import Counter
from itertools import product
import compare as c
def exhaustive():
    # Use the same gate, with a deliberately small fingerprint range D=2.
    old=c.depth_cost
    c.depth_cost=lambda h:1
    try:
        for x,y in product(range(2),repeat=2):
            g=int(x>y)
            hist=Counter()
            for linear,(eq,qe),(ne,qn) in product(range(2),[(0,3),(7,5)],[(0,1),(1,7)]):
                for a,b,u,p in product(range(4),range(4),range(2),range(2)):
                    for tau,gain,pad in product(range(2),range(4),range(4)):
                        tape=({1:([linear],eq,ne)},{1:(a,b,u,p)},tau,gain,pad)
                        A=c.encode(x,1,0,tape)
                        B=c.encode(y,1,1,tape)
                        msg=(A[0][1],B[0][1],tuple(A[1]),tuple(B[1]))
                        hist[msg]+=qe*qn
            assert sum(hist.values())==262144
            # Build the ideal histogram without the encoders or their decoder.
            ideal=Counter()
            for a,u,b,v in product(range(4),range(2),range(4),range(2)):
                r=((a&b).bit_count()+u+v)%2
                for A in product(range(2),repeat=2):
                    for err,mass in [(0,5),(1,3)]:
                        for other in range(2):
                            B=[other]*2
                            B[r^err]=g^A[r^err]
                            ideal[(a,u),(b,v),A,tuple(B)]+=mass*64
            assert hist==ideal
            print('x,y,GT,positive atoms',x,y,g,len(hist))
    finally:
        c.depth_cost=old
def seeds():
    total=0
    for m in range(1,7):
        for r in range(1,6):
            for difference in range(1,1<<m):
                hist=Counter()
                for seed in range(1<<(m+r-1)):
                    v=tuple(((seed>>i)&difference).bit_count()%2 for i in range(r))
                    hist[v]+=1
                assert len(hist)==1<<r and set(hist.values())=={1<<(m-1)}
                total+=1
    print('full-rank seed distributions',total)
    for n in (1,2,7,8,15,64,128,127,4096,2**64-1):
        L=c.parameters(n)
        a,b=c.lengths(n)
        assert a<390*L and b<432*L,(n,a,b)
    print('PASS')
if __name__=='__main__':
    exhaustive();seeds()
