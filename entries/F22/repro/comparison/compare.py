"""Two local encoders for private simultaneous comparison. Zero-bit ties.
Every wire is an integer representing a fixed number of bits. Random is
used only for reproducible test vectors. The proof uses uniform coins.
"""
from random import Random
def parity(x):return x.bit_count()&1
def parameters(n):
    assert n>0
    return 1<<n.bit_length() # accommodates one terminator
def depth_cost(h):
    return 3+2*(h-1).bit_length()
def tape(n,rng):
    L=parameters(n)
    raw=rng.getrandbits
    levels={}
    for h in range(1,L.bit_length()):
        m=1<<(h-1)
        r=depth_cost(h)
        # Each row is a shifted window of one (m+r-1)-bit Toeplitz seed.
        seed=raw(m+r-1)
        levels[h]=([(seed>>j)&((1<<m)-1) for j in range(r)],raw(2*r+1),raw(2*r+1))
    nodes={}
    for i in range(1,L):
        h=L.bit_length()-i.bit_length()
        d=1<<depth_cost(h)
        nodes[i]=(raw(d),raw(d),raw(1),raw(1))
    return levels,nodes,raw(L),raw(L),raw(L)
def encode(x,n,side,T):
    # Only one input x, plus the common tape.
    assert 0<=x<2**n
    L=parameters(n)
    levels,nodes,tau,gain,pad=T
    word=((x<<1)+side)<<(L-n-1)
    arr=list(map(int,format(word,'0%db'%L)))
    gates=[None]*L
    leaves=[None]*L
    def visit(i,start,h):
        if h==0:
            z=parity((gain>>start)&(arr[start]^side))
            for j in range(start):
                z^=((tau>>(start-1-j))&1)*arr[j]
            leaves[i-L]=z^((pad>>start)&1)^(arr[start] if not side else 0)
            return
        half=1<<(h-1)
        fingerprint,coineq,coinne=levels[h]
        d=1<<len(fingerprint)
        a,b,c,p=nodes[i]
        piece=(word>>(L-start-half))&((1<<half)-1)
        key=sum(parity(piece&mask)<<j for j,mask in enumerate(fingerprint))
        if side==0:
            u=1<<key
            gates[i]=(u^a,parity(u&b)^c)
        else:
            e=int(coineq>=2*d-1)
            v=((1<<d)-1 if coinne==0 else 0)
            if e!=(coinne==0):v^=1<<key
            gates[i]=(v^b,parity(a&(v^b))^c^p)
        visit(i*2,start+p*half,h-1)
        visit(i*2+1,start+(1-p)*half,h-1)
    visit(1,0,L.bit_length()-1)
    return gates,leaves
def gate(A,B,i):
    a,u=A[0][i]
    b,v=B[0][i]
    return parity(a&b)^u^v
def decode(A,B):
    L=len(A[1]); i=1
    while i<L:i=2*i+gate(A,B,i)
    return A[1][i-L]^B[1][i-L]
def simulate(n,g,rng):
    L=parameters(n)
    A=([None]*L,[rng.getrandbits(1) for _ in range(L)])
    B=([None]*L,[rng.getrandbits(1) for _ in range(L)])
    for i in range(1,L):
        h=L.bit_length()-i.bit_length()
        d=1<<depth_cost(h)
        for T in A,B:T[0][i]=(rng.getrandbits(d),rng.getrandbits(1))
    i=1
    while i<L:
        h=L.bit_length()-i.bit_length()
        d=1<<depth_cost(h)
        err=int(rng.randrange(2*d*d)<2*d-1)
        i=2*i+(gate(A,B,i)^err)
    B[1][i-L]=g^A[1][i-L]
    return A,B
def lengths(n):
    L=parameters(n)
    bits=2*L
    coins=3*L
    for h in range(1,L.bit_length()):
        r=depth_cost(h);d=1<<r
        add=(L>>h)*(2*d+2)
        bits+=add;coins+=add+(1<<(h-1))+r-1+4*r+2
    return bits,coins
if __name__=='__main__':
    from fractions import Fraction as F
    from itertools import product
    # Verify the noise law, including dyadic thresholds.
    for h in range(1,80):
        d=1<<depth_cost(h)
        rate=F(2*d-1,2*d*d)
        assert (1-rate)/d+F(d-1,2*d**3)==rate
        assert rate<=F(1,8*h*h)
    # For every first mismatch pattern test full rank of the inactive differences.
    tested=0
    for L in range(2,13):
        for diff in range(1,1<<L):
            j=(diff&-diff).bit_length()-1
            pivots={}
            for i in range(L):
                v=((1<<(i+L)) if not (diff>>i)&1 else 0)
                for a in range(i):
                    if diff>>a&1:v^=1<<(i-a-1)
                assert (v==0)==(i==j)
                while v:
                    p=v.bit_length()-1
                    if p not in pivots:pivots[p]=v;break
                    v^=pivots[p]
            assert len(pivots)==L-1
            tested+=1
    print('inactive difference ranks',tested)
    # Check the local encoders independently of the reconstruction of the simulator.
    rng=Random(861216)
    for n in (1,2,3,4,7,8,31,63):
        t=0;counts=[0,0]
        L=parameters(n)
        cases=list(product(range(1<<n),repeat=2)) if n<=4 else [(rng.getrandbits(n),rng.getrandbits(n)) for _ in range(200)]+[(0,0)]
        for x,y in cases:
            T=tape(n,rng)
            A,B=[encode(v,n,s,T) for s,v in enumerate([x,y])]
            g=int(x>y)
            j=n-(x^y).bit_length() if x!=y else n
            i=1
            for bit in reversed(range(L.bit_length()-1)):
                i=2*i+(((j>>bit)&1)^T[1][i][3])
            assert A[1][i-L]^B[1][i-L]==g
            counts[0]+=int(decode(A,B)!=g)
            counts[1]+=int(decode(*simulate(n,g,rng))!=g)
            t+=1
        print('n',n,'bits and coins',lengths(n),'trials',t,'observed errors real/simulated',counts)
    print('PASS')
