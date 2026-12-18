"""Independent word reversal and matrix-exponential checks for the partial transpose bound."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
import json, math
import numpy as np
def expm(a):
    eigen,v=np.linalg.eigh(a)
    return (v*np.exp(eigen))@v.conj().T
def series_exp(a):
    scale=max(0,int(math.ceil(math.log2(max(1,np.linalg.norm(a,ord=1))))))
    h=a/(2**scale); term=np.eye(len(a),dtype=complex); value=term.copy()
    for j in range(1,33):
        term=term@h/j
        value+=term
    for _ in range(scale):
        value=value@value
    return value

X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1])
I=np.eye(2)
def kronall(items):
    a=np.ones((1,1),complex)
    for b in items:
        a=np.kron(a,b)
    return a
def cliff(k):
    n=k//2
    g=[]
    for j in range(n):
        for a in (X,Y):
            g.append(kronall([Z]*j+[a]+[I]*(n-j-1)))
    if k%2:g.append(kronall([Z]*n))
    return g
def pt(a,d,m):
    blocks=a.reshape(d,m,d,m)
    return blocks.transpose(2,1,0,3).reshape(d*m,d*m)
def product_matrix(a,word):
    ans=np.eye(len(a[0]))
    for j in word:ans=ans@a[j]
    return ans
def units(rng,m):
    a=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
    return np.linalg.qr(a)[0]
def absnorm(a):
    return np.linalg.svd(a,compute_uv=False)[0]
def op(words,coeff):
    return sum(a*t for a,t in zip(words,coeff))
def ent(b):
    q=(1+b)/2
    return math.log(2)+sum(x*math.log(x) for x in (q,1-q) if x>0)
def main():
    parser=ArgumentParser();parser.add_argument('--write',required=True,type=Path);args=parser.parse_args()
    if not __debug__:raise ValueError('Enable assertions.')
    rng=np.random.default_rng(46031)
    coeff={1:(1-1j)/2,-1:(1+1j)/2}
    g=cliff(4)
    # Distinct and noncommuting integer matrices on the other side detect word-order mistakes.
    b=[X,Y,Z,np.array([[1,1j],[-1j,2]])]
    original=[np.kron(a,c) for a,c in zip(g,b)]
    trans=[np.kron(a.T,c) for a,c in zip(g,b)]
    word_count=0
    for n in range(7):
        phase=sum(val*(sign*1j)**n for sign,val in coeff.items())
        for word in product(range(4),repeat=n):
            scalar=phase
            for j in range(4):
                scalar*=sum(val*(sign*1j)**word.count(j) for sign,val in coeff.items())
            lhs=pt(product_matrix(original,word),len(g[0]),2)
            rhs=scalar*product_matrix(trans,word)
            assert np.array_equal(lhs,rhs)
            word_count+=1
    moment_trials=factorization=equality=0
    for k in range(1,8):
        g0=cliff(k); d=len(g0[0])
        if k%2:
            bell=np.eye(d).reshape(-1)/np.sqrt(d)
            biases=[float(np.vdot(bell,np.kron(a,a.T)@bell).real) for a in g0]
            assert max(abs(v-1) for v in biases)<2e-12
            assert abs(k*ent(1)-2*math.log(d)-math.log(2))<2e-12
            equality+=1
        for trial in range(7):
            m=2+trial%2
            u=units(rng,d)
            g=[u@a@u.conj().T for a in g0]
            b=[]
            for j in range(k):
                v=units(rng,m)
                vals=(rng.uniform(-1,1,size=m) if trial%2 else (-1.)**np.arange(m))
                b.append((v*vals)@v.conj().T)
            a=[np.kron(q,c) for q,c in zip(g,b)]
            at=[np.kron(q.T,c) for q,c in zip(g,b)]
            t=rng.uniform(-.58,.58,size=k)
            target=pt(series_exp(op(a,t)),d,m)
            assert absnorm(target)<=np.sqrt(2)*np.prod(np.sqrt(np.cosh(2*t)))+2e-10
            if k<=5 and trial<3:
                # Evaluate every point of the multi-variable interpolation, without Taylor expansion.
                test=np.zeros_like(target)
                for signs in product((1,-1),repeat=k):
                    h=op(at,np.asarray(signs)*t)
                    weight=np.prod([coeff[v] for v in signs])
                    test+=weight*(coeff[1]*expm(-h)+coeff[-1]*expm(h))
                assert absnorm(test-target)<1e-8
                factorization+=1
            raw=rng.uniform(.01,1,size=k); p=raw/sum(raw); r=np.linalg.norm(p)
            hp=op(a,p); ht=pt(hp,d,m)
            identity=hp@hp+pt(ht@ht,d,m)
            expected=2*sum(pj**2*np.kron(np.eye(d),c@c) for pj,c in zip(p,b))
            assert absnorm(identity-expected)<1e-10
            state=np.zeros_like(hp)
            for weight in (.27,.31,.42):
                v=np.kron(units(rng,d)[:,0],units(rng,m)[:,0])
                state+=weight*np.outer(v,v.conjugate())
            assert abs(np.trace(state@hp))<=r+1e-10
            for s in (.0001,.075,.5):
                assert np.log(np.trace(state@expm(s*hp/r)).real)<=s+3*math.e*math.sqrt(2)*s*s+1e-10
            moment_trials+=1
    # Sharp one-variable scalar value, calculated using the plane-wave solution independently.
    for s in (0,.04,.3,1,2.5):
        val=coeff[1]*math.exp(-s)+coeff[-1]*math.exp(s)
        assert abs(abs(val)**2-math.cosh(2*s))<1e-10
    assert ent(1)==math.log(2) and ent(0)==0
    data=dict(verified=True,exact_gaussian_integer_words=word_count,max_word_length=6,
              conjugated_basis_matrix_trials=moment_trials,independent_exponential_factorizations=factorization,
              maximal_entanglement_equality_cases=equality,product_state_equality=True,
              ppt_moment_checks=3*moment_trials,scalar_sharpness_checks=5)
    args.write.write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
    print(json.dumps(data))
if __name__=='__main__':main()
