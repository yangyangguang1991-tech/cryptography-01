"""Test local register selection on two entangled seeds by partial tracing their actual tensor product."""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import numpy as np

from game_values import game_value, xor_product


def keep_subsystems(state, dims, kept):
    shape = tuple(dims)
    discarded = [i for i in range(len(shape)) if i not in kept]
    axes = list(kept) + discarded
    operator = state.reshape(shape + shape).transpose(axes + [i+len(shape) for i in axes])
    kept_size = int(np.prod([shape[i] for i in kept]))
    rest_size = int(np.prod([shape[i] for i in discarded]))
    return np.trace(operator.reshape(kept_size, rest_size, kept_size, rest_size), axis1=1, axis2=3)


def make_seeds(states, dims, q):
    a, b = 1-q, q
    marg = [[keep_subsystems(rho, dims, [j]) for j in (0,1)] for rho in states]
    u = [[(a*marg[s][j]-b*marg[1-s][j])/(a-b) for j in (0,1)] for s in (0,1)]
    crossed = np.kron(u[0][0],u[1][1]) + np.kron(u[1][0],u[0][1])
    return [(a*a*states[s]-b*b*states[1-s]-a*b*(a*a-b*b)*crossed)/(a**4-b**4) for s in (0,1)]


def run_switches(seeds, dims, q):
    composite = np.kron(seeds[0],seeds[1])
    choices = {(x,y):keep_subsystems(composite,dims+dims,[2*x,2*y+1]) for x,y in product(range(2),repeat=2)}
    def p(t,s):
        return 1-q if t == s else q
    return [sum(p(x,s)*p(y,s)*rho for (x,y),rho in choices.items()) for s in (0,1)]


def random_density(rng, dim):
    g = rng.normal(size=(dim,dim)) + 1j*rng.normal(size=(dim,dim))
    rho = g@g.conj().T + rng.uniform(.05,2)*np.eye(dim)
    return rho/np.trace(rho)


def exact_entangled_instance():
    f = Fraction
    a,b = f(9,10),f(1,10)
    # Computational-basis distributions and off-diagonal coherence of the two pure seeds.
    D = [[f(49,50),0,0,f(1,50)],[f(1,50),0,0,f(49,50)]]
    seeds = []
    for row in D:
        mat = np.diag(np.array(row,dtype=object))
        mat[0,3] = mat[3,0] = f(7,50)
        seeds.append(mat)
    signal = run_switches(seeds,(2,2),b)
    assert np.any(signal[0]@signal[1] != signal[1]@signal[0])
    for s in (0,1):
        mat = signal[s]
        assert mat[1,1] == mat[2,2] and mat[1,1] > 0
        assert mat[0,0]*mat[3,3] > mat[0,3]**2 and min(mat[0,0],mat[3,3]) > 0
        # Evaluate the partial transpose on the antisymmetric vector, before normalization.
        pt = mat.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
        vec = np.array([0,1,-1,0], dtype=object)
        assert vec@pt@vec < 0
    loc = sum((1 if k<2 else -1)*signal[0][k,k] for k in range(4))
    corr = sum((1 if k in (0,3) else -1)*signal[0][k,k] for k in range(4))
    assert (loc,corr)==(f(96,125),f(20441,31250))
    for s in (0,1):
        z = np.array([f(1),f(-1)])
        assert sum(np.kron(z,z)*np.diag(signal[s]))==corr
        assert sum(np.kron(z,[1,1])*np.diag(signal[s]))==(-1)**s*loc
        assert sum(np.kron([1,1],z)*np.diag(signal[s]))==(-1)**s*loc
    lower = [(1+2*loc**n+corr**n)/4 for n in range(1,5)]
    assert min(lower[:3])>f(1,2)
    raw = {(s,(x,y)):(9 if x==s else 1)*(9 if y==s else 1) for s,x,y in product(range(2),repeat=3)}
    block = raw
    for n in range(1,5):
        value = game_value(block)
        assert value == max(f(1,2),(1+(a-b)**n)**2/4) and value >= lower[n-1]
        if n<4:
            block = xor_product(block,raw,(2,2))
    assert value==f(1,2)
    return {'first_exact_half':4, 'local_bias':str(loc),'output_correlation':str(corr),
            'min_partial_transpose_eigenvalue':str(signal[0][1,1]-signal[0][0,3]),
            'parity_decoder_n1_n2_n3':[str(p) for p in lower[:3]]}


def main():
    rng=np.random.default_rng(892227); draws=0
    for dims in [(2,2),(2,3),(3,2),(3,3),(1,3)]:
        for _ in range(12):
            states=[random_density(rng,int(np.prod(dims))) for s in (0,1)]
            lam=min(np.linalg.eigvalsh(rho)[0] for rho in states)
            seeds=make_seeds(states,dims,lam/8)
            assert all(np.linalg.eigvalsh(tau)[0] >= lam/2-1e-10 for tau in seeds)
            assert all(abs(np.trace(tau)-1)<1e-12 for tau in seeds)
            recovered=run_switches(seeds,dims,lam/8)
            assert all(np.max(np.abs(a-b))<1e-11 for a,b in zip(recovered,states))
            draws+=1
    stress=0
    for den in (5,6,8,12,16,25):
        raw={(s,(x,y)):(den-3 if (x,y)==(s,s) else 1) for s,x,y in product(range(2),repeat=3)}
        block=raw
        for n in range(1,6):
            assert game_value(block)==max(Fraction(1,2),(1+3*(1-Fraction(4,den))**n)/4)
            stress+=1
            if n<5:
                block=xor_product(block,raw,(2,2))
    out=dict(verified=True,independent_four_register_reconstructions=draws,raw_conditioning_scale_checks=stress,
             rational_entangled_example=exact_entangled_instance(),same_nonrectangular_support_counterexample=True)
    # In the two-dimensional correlated support both players observe exactly the same noisy secret.
    imperfect={(s,(x,x)):(9 if x==s else 1) for s,x in product(range(2),repeat=2)}
    block=imperfect
    for n in range(1,7):
        assert game_value(block)==(1+Fraction(4,5)**n)/2
        if n<6:
            block=xor_product(block,imperfect,(2,2))
    args=ArgumentParser();args.add_argument('--write',type=Path);opt=args.parse_args()
    if opt.write:
        opt.write.write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print(json.dumps(out))

if __name__=='__main__':
    main()
