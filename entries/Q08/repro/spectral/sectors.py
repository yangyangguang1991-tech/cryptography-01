"""Rebuild and certify all distance-eight Gram tests for one invariant functional."""
from fractions import Fraction
from functools import lru_cache, reduce
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
import importlib.util
import json

ROOT = Path(__file__).resolve().parent


def library(name):
    spec = importlib.util.spec_from_file_location(name, ROOT/name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def lower_schur(A, precision):
    """Sufficient PD test by symmetric row-sum bounds, with integer-only rounding."""
    n = len(A)
    if any(A[i][i] <= 0 for i in range(n)):
        return False
    scales = [1 << ((A[i][i].bit_length()-1)//2) for i in range(n)]
    q = [[(v << precision)//(scales[i]*scales[j]) - (n if i == j else 0)
          for j,v in enumerate(row)] for i,row in enumerate(A)]
    for k in range(n):
        pivot = q[k][k]
        if pivot <= 0:
            return False
        m = n-k-1
        for i in range(k+1,n):
            a = q[k][i]
            for j in range(i,n):
                # floor(S_ij) of the Schur complement, followed by -m I.
                q[i][j] += (-a*q[k][j])//pivot
            q[i][i] -= m
    return True


def certify_pd(A):
    assert A == [list(row) for row in zip(*A)]
    for bits in (96,160,256,512):
        if lower_schur(A,bits):
            return bits
    raise ArithmeticError('Could not certify strict positivity')


def primitive(col):
    den = lcm(*(v.denominator for v in col.values()))
    raw = {w:int(v*den) for w,v in col.items()}
    div = reduce(gcd,map(abs,raw.values()))
    return {w:v//div for w,v in raw.items()}


def check_block(cols,sizes,mom,core):
    @lru_cache(None)
    def pair(u,v):
        value = core.polynomial_pair(u,v,sizes)
        return sum(z*mom[w] for w,z in value.items())
    n = len(cols)
    G = [[0]*n for _ in range(n)]
    for i,u in enumerate(cols):
        for j in range(i,n):
            G[i][j] = G[j][i] = sum(a*b*pair(w,v) for w,a in u.items() for v,b in cols[j].items())
    bits = certify_pd(G)
    core.polynomial_pair.cache_clear()
    core.coordinate.cache_clear()
    return bits


def partitions(n, bound=4):
    if n == 0:
        yield ()
    for width in range(min(n, bound), 0, -1):
        for rest in partitions(n-width, width):
            yield (width,) + rest


def check_metadata(meta, ranks, centers):
    """Check the degree-four template before specializing the long row."""
    shapes = [s for degree in range(5) for s in partitions(degree)]
    if list(centers) != [s for s in shapes if sum(s) <= 3]:
        raise ValueError('Wrong ordered list of center shapes')
    expected = {(s, parity) for s in shapes for parity in (1, -1)}
    for idx, (block, rank) in enumerate(zip(meta, ranks, strict=True)):
        tail, parity = tuple(block['tail']), block['parity']
        if (any(type(v) is not int for v in tail + (parity,))
                or (tail, parity) not in expected):
            raise ValueError(f'Invalid or repeated shape and parity at vertex {idx}')
        expected.remove((tail, parity))
        if (type(rank) is not int or type(block['dimension']) is not int
                or not rank == block['dimension'] == len(block['seeds'])):
            raise ValueError(f'Inconsistent multiplicity at vertex {idx}')
        # The input records a 41-box template. Labels 0..3 lie in the
        # top row and the remaining active labels follow the shorter rows.
        if (block['sizes'] != [41-sum(tail), *tail]
                or any(type(v) is not int for v in block['sizes'])):
            raise ValueError(f'Incorrect template shape at vertex {idx}')
        columns = [[j] for j in range(max(tail, default=0))]
        end = 4
        for width in tail:
            for j in range(width):
                columns[j].append(end+j)
            end += width
        if (block['columns'] != columns or any(type(x) is not int
                for col in block['columns'] for x in col)):
            raise ValueError(f'Incorrect tableau at vertex {idx}')
        for word in block['seeds']:
            if len(word) > 4 or any(letter not in ('b', 'c') or type(label) is not int
                                    or not 0 <= label < end for letter, label in word):
                raise ValueError(f'Invalid seed word at vertex {idx}')
    if expected:
        raise ValueError('Missing vertex sectors')


def main():
    if not __debug__:
        raise RuntimeError('Run without Python optimization')
    core = library('verify-moe-degree4-sos.py')
    rep = library('verify-moe-level4-reduction.py')
    mid = library('nov19-d8-centers.py')
    names = ('dec01b-strong-point.json','seeds.json','nov19-d8-centers.py',
             'verify-moe-degree4-sos.py','verify-moe-level4-reduction.py')
    hashes = {n:sha256((ROOT/n).read_bytes()).hexdigest() for n in names}
    p = json.loads((ROOT/names[0]).read_bytes())
    seeds = json.loads((ROOT/names[1]).read_bytes())['meta']
    check_metadata(seeds, p['positive_definite_block_ranks'], mid.TAILS)
    k = p['K']
    assert k == 100 and p['level'] == 4 and len(seeds) == 24
    mom = {tuple(map(tuple,w)):int(v) for w,v in zip(p['moment_keys'],p['numerators'],strict=True)}
    den = int(p['denominator'])
    assert len(mom) == len(p['numerators']) == 3099 and 0 < den == mom[()] == max(map(abs,mom.values()))
    all_keys = set()
    for d in range(9):
        for pattern in rep.patterns(d):
            for cut in range(d+1):
                sign,w = core.coordinate(tuple(('b' if i<cut else 'c',j) for i,j in enumerate(pattern)))
                if sign:
                    all_keys.add(w)
    assert all_keys == set(mom)
    H = Fraction(k*(2*mom[(('b',0),)]+mom[(('b',0),('c',0))]),den)
    prob = (k+H)/(4*k)
    assert H == Fraction(p['H']) and prob == Fraction(p['formal_probability']) > Fraction(11,20)
    # The control suite includes a singular and an indefinite matrix.
    assert lower_schur([[1]],96) and lower_schur([[2,-1],[-1,2]],96)
    assert not lower_schur([[1,-2],[-2,4]],96) and not lower_schur([[2,3],[3,2]],96)
    blocks = []
    covered = 0
    for i,md in enumerate(seeds):
        sizes = (k-sum(md['tail']),*md['tail'])
        cols = [primitive(rep.projected_seed(tuple(map(tuple,w)),sizes,md['columns'],md['parity']))
                for w in md['seeds']]
        bits = check_block(cols,sizes,mom,core)
        covered += len(cols)*rep.specht_dimension(sizes)
        blocks.append(dict(vertex=i,rank=len(cols),precision=bits))
        if i%6 == 5:
            print('vertex blocks',i+1,flush=True)
    assert covered == 492060001 and [b['rank'] for b in blocks] == p['positive_definite_block_ranks']
    want = {1:[29,51,27,27,4,8,4],2:[160,210,78,78,8,16,8]}
    for d,outcome in ((1,0),(1,1),(1,3),(2,0)):
        cover = 0
        for ix,tail in enumerate(mid.TAILS):
            sizes,cols = mid.center(d,tail,outcome,k)
            bits = check_block([primitive(col) for col in cols],sizes,mom,core)
            n = len(cols)
            assert n == want[d][ix]
            cover += n*rep.specht_dimension(sizes[:-d])
            blocks.append(dict(anchors=d,outcome=outcome,tail=tail,rank=n,precision=bits))
        assert cover == d*sum((q+1)*(k-1)**q for q in range(4))
        print('center verified',d,outcome,flush=True)
    assert len(blocks) == 52
    out = dict(verified=True,K=k,all_word_distance_tests=8,inequivalent_blocks=52,
               moment_coordinates=len(mom),ordinary_gram_order=covered,each_midpoint_gram_order=15643192,
               H=str(H),formal_probability=str(prob),gap_above_conjecture=str(prob-Fraction(11,20)),
               blocks=blocks,input_sha256=hashes)
    (ROOT/'sector-proof.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print('PASS all 52 blocks; exact formal probability',prob,flush=True)


if __name__ == '__main__':
    main()
