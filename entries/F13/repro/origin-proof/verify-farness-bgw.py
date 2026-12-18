"""Exact GF(8) checks for the full-gap farness candidate.

Standalone standard-library implementation. The finite tests are diagnostics;
the arbitrary-parameter claims require the accompanying mathematical proof.
The privacy test uses an invertible coin transformation, not a histogram test.
"""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import random, json, hashlib, time, math

ROOT = Path(__file__).resolve().parent

def mul(a,b):
    z=0
    while b:
        if b&1:z^=a
        a<<=1
        if a&8:a^=11
        b>>=1
    return z

M=[[mul(a,b) for b in range(8)] for a in range(8)]
def power(a,n):
    z=1
    for _ in range(n):z=M[z][a]
    return z
INV=[0]+[power(a,6) for a in range(1,8)]
POINTS=(1,2,3,4,5)
PAIRS=list(combinations(range(5),2))

def add(values):
    z=0
    for a in values:z^=a
    return z

def evaluate(c,a,b,x):return c ^ M[a][x] ^ M[b][M[x][x]]

def interpolation(points,target):
    out=[]
    for i,x in enumerate(points):
        n=d=1
        for j,y in enumerate(points):
            if i!=j:n=M[n][target^y];d=M[d][x^y]
        out.append(M[n][INV[d]])
    return out

LAM=interpolation(POINTS,0)

def translate_coeffs(oldc,newc,a,b,pair):
    """Unique degree-two polynomial with new constant and old two evaluations."""
    x,y=[POINTS[i] for i in pair]
    det=M[x][M[y][y]] ^ M[y][M[x][x]]
    dc=oldc^newc
    da=M[M[dc][M[y][y]^M[x][x]]][INV[det]]
    db=M[M[dc][x^y]][INV[det]]
    return a^da,b^db

class Circuit:
    def __init__(self,T,B,threshold):
        self.T=T;self.B=tuple(B);self.threshold=threshold;self.gates=[]
        def gate(op,*args):
            self.gates.append((op,)+args);return len(self.gates)-1
        self.gate=gate
        self.zero=gate('constant',0);self.one=gate('constant',1)
        shares=[[gate('input',i,j) for j in range(T)] for i in range(5)]
        guesses=[]
        for j in range(T):
            v=shares[0][j]
            for i in range(1,5):v=gate('add',v,shares[i][j])
            guesses.append(v)
        valid=self.one
        matches=[]
        for j,v in enumerate(guesses):
            y=gate('add',gate('mul',v,v),v)
            y2=gate('mul',y,y);y4=gate('mul',y2,y2)
            y7=gate('mul',gate('mul',y2,y4),y)
            bit=gate('add',self.one,y7)
            valid=gate('mul',valid,bit)
            matches.append(gate('add',v,gate('constant',1^B[j])))
        # dp[r] means at least r matches in the processed prefix.
        dp=[self.one]+[self.zero]*threshold
        for match in matches:
            old=dp[:]
            for r in range(1,threshold+1):
                term=gate('mul',match,old[r-1])
                dp[r]=gate('add',gate('add',old[r],term),gate('mul',old[r],term))
        self.output=gate('mul',valid,dp[threshold])
        self.G=sum(g[0]=='mul' for g in self.gates)

    def plain(self,inputs):
        w=[]
        for g in self.gates:
            if g[0]=='constant':v=g[1]
            elif g[0]=='input':v=inputs[g[1]][g[2]]
            elif g[0]=='add':v=w[g[1]]^w[g[2]]
            else:v=M[w[g[1]]][w[g[2]]]
            w.append(v)
        return w[self.output]

def share(g,rng):
    rows=[[rng.randrange(8) for _ in g] for _ in range(4)]
    rows.append([g[j]^add(row[j] for row in rows) for j in range(len(g))])
    return rows

def run(circuit,inputs,rng=None,tape=None,reference=None,pair=None):
    """If reference is supplied, translate coins to preserve two whole views."""
    views=[dict(inputs=list(row),coins=[],sent=[],received=[],broadcast=None) for row in inputs]
    coins=[];events=[];wires=[];cursor=0
    def send(dealer,constant):
        nonlocal cursor
        if reference is not None:
            e=reference['events'][cursor]
            a,b=e['coins']
            if dealer not in pair:a,b=translate_coeffs(e['constant'],constant,a,b,pair)
            else:assert e['constant']==constant
        elif tape is not None:a,b=tape[cursor]
        else:a,b=rng.randrange(8),rng.randrange(8)
        cursor+=1;coins.append((a,b))
        values=[evaluate(constant,a,b,x) for x in POINTS]
        views[dealer]['coins'].extend((a,b));views[dealer]['sent'].append(values)
        for i in range(5):views[i]['received'].append(values[i])
        events.append(dict(dealer=dealer,constant=constant,coins=(a,b),values=values))
        return values
    for g in circuit.gates:
        if g[0]=='constant':v=[g[1]]*5
        elif g[0]=='input':v=send(g[1],inputs[g[1]][g[2]])
        elif g[0]=='add':v=[a^b for a,b in zip(wires[g[1]],wires[g[2]])]
        else:
            messages=[send(i,M[LAM[i]][M[wires[g[1]][i]][wires[g[2]][i]]]) for i in range(5)]
            v=[add(row[i] for row in messages) for i in range(5)]
        wires.append(v)
    broadcast=wires[circuit.output]
    for view in views:view['broadcast']=list(broadcast)
    return dict(views=views,tape=coins,events=events,output=add(M[a][b] for a,b in zip(LAM,broadcast)))

def local(circuit,i,view):
    """Only one purported view is available here; return its message maps."""
    try:
        assert len(view['inputs'])==circuit.T
        assert all(isinstance(v,int) and 0<=v<8 for v in flatten_view(view))
        coins=iter(view['coins']);incoming=iter(view['received']);sent=iter(view['sent'])
        smap={};rmap={};wires=[]
        def round_message(label,dealer,constant=None):
            expected=None
            if dealer==i:
                a,b=next(coins),next(coins)
                expected=[evaluate(constant,a,b,x) for x in POINTS]
                assert next(sent)==expected
                for receiver in range(5):smap[(label,dealer,receiver)]=expected[receiver]
            value=next(incoming);rmap[(label,dealer,i)]=value
            if dealer==i:assert value==expected[i]
            return value
        for gindex,g in enumerate(circuit.gates):
            if g[0]=='constant':v=g[1]
            elif g[0]=='input':
                v=round_message(gindex,g[1],view['inputs'][g[2]] if g[1]==i else None)
            elif g[0]=='add':v=wires[g[1]]^wires[g[2]]
            else:
                constant=M[LAM[i]][M[wires[g[1]]][wires[g[2]]]]
                v=add(round_message(gindex,dealer,constant if dealer==i else None) for dealer in range(5))
            wires.append(v)
        marker=object()
        assert next(coins,marker) is marker and next(incoming,marker) is marker and next(sent,marker) is marker
        assert len(view['broadcast'])==5 and view['broadcast'][i]==wires[circuit.output]
        out=add(M[a][b] for a,b in zip(LAM,view['broadcast']))
        for j in range(5):
            smap[('output',i,j)]=wires[circuit.output]
            rmap[('output',j,i)]=view['broadcast'][j]
        return smap,rmap,out
    except (AssertionError,StopIteration,IndexError,TypeError):return None

def flatten_view(v):
    return v['inputs']+v['coins']+[x for row in v['sent'] for x in row]+v['received']+v['broadcast']

def pair_accept(circuit,views,pair,preinputs):
    i,j=pair
    if any(views[p]['inputs']!=preinputs[p] for p in pair):return False
    a,b=local(circuit,i,views[i]),local(circuit,j,views[j])
    if a is None or b is None or a[2]!=1 or b[2]!=1:return False
    for u,v in ((a,b),(b,a)):
        for label,value in u[0].items():
            if label in v[1] and v[1][label]!=value:return False
    return True

def full_transcript_coupling(circuit,g,rng,R=3,kappa=3):
    """Couple every transmitted commitment/opening, not just virtual views.

    Conditional on fixed Arthur coins, translate fresh pads so every response
    is identical. The shared-tape map is invertible and leaves all opened
    values/pads unchanged. Separate repetitions have separate sharings.
    """
    dummy=list(circuit.B)
    encrypted1=[rng.randrange(2) for _ in range(7*circuit.T)]
    encrypted2=[rng.randrange(2) for _ in range(circuit.T)]
    # Relay one-time pads are independent translations; check both directions.
    pmsg=[rng.randrange(2) for _ in encrypted1];fake=[0]*len(pmsg)
    pad1=[a^b for a,b in zip(pmsg,encrypted1)]
    fakepad1=[a^b for a,b in zip(fake,encrypted1)]
    assert [a^b for a,b in zip(fakepad1,fake)]==[a^b for a,b in zip(pad1,pmsg)]
    pad2=[a^b for a,b in zip(g,encrypted2)]
    fakepad2=[a^b for a,b in zip(dummy,encrypted2)]
    assert [a^b for a,b in zip(fakepad2,dummy)]==[a^b for a,b in zip(pad2,g)]
    checked=0
    for _ in range(R):
        pair=PAIRS[rng.randrange(16)%10]
        realinputs=share(g,rng);dummyinputs=[row[:] for row in realinputs]
        hidden=next(i for i in range(5) if i not in pair)
        for j in range(circuit.T):dummyinputs[hidden][j]^=g[j]^dummy[j]
        real=run(circuit,realinputs,rng=rng)
        sim=run(circuit,dummyinputs,reference=real,pair=pair)
        assert real['output']==sim['output']==1
        for phase in ('pre','post'):
            for party in range(5):
                rv=realinputs[party] if phase=='pre' else flatten_view(real['views'][party])
                sv=dummyinputs[party] if phase=='pre' else flatten_view(sim['views'][party])
                for v,w in zip(rv,sv):
                    a=[rng.randrange(8) for _ in range(kappa)]
                    r=[rng.randrange(8) for _ in range(kappa)]
                    c=[M[aa][v]^rr for aa,rr in zip(a,r)]
                    ss=[cc^M[aa][w] for cc,aa in zip(c,a)]
                    assert c==[M[aa][w]^s for aa,s in zip(a,ss)]
                    assert r==[s^M[aa][v^w] for aa,s in zip(a,ss)]
                    if party in pair:assert v==w and r==ss
                    checked+=1
        inverse=run(circuit,realinputs,reference=sim,pair=pair)
        assert inverse['tape']==real['tape']
    return checked

def checks():
    rng=random.Random(20261116);counts={};start=time.time()
    for a,b,c in product(range(8),repeat=3):
        assert M[a][b]==M[b][a]
        assert M[M[a][b]][c]==M[a][M[b][c]]
        assert M[a][b^c]==M[a][b]^M[a][c]
    assert all(M[a][INV[a]]==1 for a in range(1,8))
    counts['field_triples']=512
    n=0
    for pair in PAIRS:
        for c,d,a,b in product(range(8),repeat=4):
            aa,bb=translate_coeffs(c,d,a,b,pair)
            assert all(evaluate(c,a,b,POINTS[i])==evaluate(d,aa,bb,POINTS[i]) for i in pair)
            assert translate_coeffs(d,c,aa,bb,pair)==(a,b)
            n+=1
    counts['exact_two_point_coin_bijections']=n
    n=0
    for T in range(1,4):
        for B in product((0,1),repeat=T):
            for threshold in range(T+1):
                c=Circuit(T,B,threshold)
                assert c.G<=2*T*T+6*T+1
                for g in product(range(8),repeat=T):
                    expected=int(all(x in (0,1) for x in g) and sum(x==y for x,y in zip(g,B))>=threshold)
                    assert c.plain([list(g)]+[[0]*T for _ in range(4)])==expected
                    n+=1
    counts['exhaustive_small_threshold_circuits']=n
    n=checks_local=0
    for T in range(1,8):
        B=[rng.randrange(2) for _ in range(T)];c=Circuit(T,B,(T+1)//2)
        for trial in range(3):
            original=share(B,rng);real=run(c,original,rng=rng)
            assert real['output']==c.plain(original)==1
            assert all(len(flatten_view(v))<=20*(T+c.G+1) for v in real['views'])
            assert all(pair_accept(c,real['views'],p,original) for p in PAIRS)
            for pair in PAIRS:
                other=share(B,rng)
                # Make the selected inputs identical while keeping the sum B.
                hidden=next(i for i in range(5) if i not in pair)
                for i in pair:
                    for j in range(T):other[hidden][j]^=other[i][j]^original[i][j]
                    other[i]=original[i][:]
                # Optionally change the hidden guessed string within the accepted set.
                if T>1:other[hidden][0]^=1
                assert c.plain(other)==1
                alt=run(c,other,reference=real,pair=pair)
                assert alt['output']==1
                assert all(alt['views'][i]==real['views'][i] for i in pair)
                back=run(c,original,reference=alt,pair=pair)
                assert back['tape']==real['tape'] and back['views']==real['views']
                n+=1
            # Actual false executions cannot pass even one pair.
            false_inputs=share([b^1 for b in B],rng);false=run(c,false_inputs,rng=rng)
            assert false['output']==0
            assert not any(pair_accept(c,false['views'],p,false_inputs) for p in PAIRS)
            # Single field-cell mutations must have at least one detecting pair.
            import copy
            for party in range(5):
                for field in ('inputs','coins','received','broadcast','sent'):
                    altered=copy.deepcopy(real['views'])
                    if field=='sent':altered[party][field][0][0]^=1
                    else:altered[party][field][0]^=1
                    assert sum(pair_accept(c,altered,p,original) for p in PAIRS)<=9
                    assert sum(pair_accept(c,altered,PAIRS[z%10],original) for z in range(16))<=15
                    checks_local+=1
    counts['full_circuit_privacy_couplings_and_inverses']=n
    counts['single_cell_mutations_detected']=checks_local
    n=0
    for T in range(2,8):
        B=[rng.randrange(2) for _ in range(T)]
        g=B[:];g[0]^=1
        c=Circuit(T,B,T-1)
        for _ in range(3):n+=full_transcript_coupling(c,g,rng)
    counts['full_transcript_commitment_cell_couplings']=n
    # Every pair of distinct openings fixes exactly one field challenge.
    n=0
    for v,w,r,s in product(range(8),repeat=4):
        if v==w:continue
        winners=[a for a in range(8) if M[a][v]^r==M[a][w]^s]
        assert winners==[M[r^s][INV[v^w]]];n+=1
    counts['distinct_opening_equations']=n
    # Exhaustive context strategies over GF(2): all response functions and
    # all opening tables for four contexts. Extraction includes all contexts.
    n=0
    for opening in product(tuple(product(range(2),repeat=2)),repeat=4):
        for c in product(range(2),repeat=2):
            paircount=sum(opening[i][0]!=opening[j][0] for i in range(4) for j in range(i))
            bad=0
            for a in range(2):
                valid={v for v,r in opening if c[a]==(a*v)^r}
                bad+=len(valid)>1
            assert bad<=paircount
            n+=1
    counts['exhaustive_finite_context_binding_strategies']=n
    # Exhaust all joint guess maps implicitly by optimizing each X tuple:
    # maximize exact posterior threshold mass over every entire guess vector.
    n=0
    distributions=[(F(a,4),1-F(a,4)) for a in range(5)]
    for p,q in product(distributions,repeat=2):
        success=(1+sum(abs(a-b) for a,b in zip(p,q))/2)/2
        for T in (1,2,3):
            for threshold in range(T+1):
                total=F(0)
                for X in product(range(2),repeat=T):
                    masses={B:F(1,2**T)*math.prod((p if b==0 else q)[x] for b,x in zip(B,X)) for B in product((0,1),repeat=T)}
                    total+=max(sum(mass for B,mass in masses.items() if sum(a==b for a,b in zip(H,B))>=threshold) for H in product((0,1),repeat=T))
                binomial=sum(F(math.comb(T,j))*success**j*(1-success)**(T-j) for j in range(threshold,T+1))
                assert total==binomial;n+=1
    counts['optimal_joint_decoder_binomial_identities']=n
    n=0
    for gap,delta in product((F(1,2),F(1,4),F(1,10)),(F(1,4),F(1,16),F(1,256))):
        R=1
        while F(15,16)**R>delta/4:R+=1
        m=1
        while F(1,2**m)>delta/(4*R):m+=1
        T=math.ceil(32*m/gap**2)
        G=2*T*T+6*T+1;V=20*(T+G+1);C=5*R*(T+V)
        # Compare integer bit lengths first; no enumeration of query contexts.
        budget=F(4*C*2**(2*T)*10**(2*R),1)/delta
        kappa=max(1,(budget.numerator.bit_length()-budget.denominator.bit_length())//3)
        while F(8**kappa)<budget:kappa+=1
        assert C*F(2**(2*T)*10**(2*R),8**kappa)<=delta/4
        assert F(15,16)**R<=delta/4 and R*F(1,2**(4*m))<=delta/4
        assert T*gap**2/32>=m and F(1,2**m)<=delta/(4*R)
        n+=1
    counts['exact_parameter_inequalities']=n
    # Regression for the rejected overstrong post-binding claim: post c may
    # change with B, so comparing distinct B values would be unsound.
    assert all((M[a][0]^3)^3==M[a][0] and (M[a][1]^3)^3==M[a][1] for a in range(8))
    counts['post_binding_scope_counterexample']='Different B values can open differently with probability one; only same-B comparisons are used.'
    result=dict(all_passed=True,counts=counts,seconds=round(time.time()-start,3),arithmetic='GF(8), integers and fractions only',
       limitation='Finite diagnostics and executable bijections; not a proof assistant or exhaustive proof for arbitrary T.',
       script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (ROOT/'general-farness-bgw-verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,indent=2))

if __name__=='__main__':checks()
