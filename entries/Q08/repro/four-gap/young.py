"""Complete Young audit of the K=71 strict level-four pseudo-moment.

Run python -B young.py in a directory containing raw.json. Python 3.10+.
No other input, third-party packages, discovery code or numerical solver.
See the H41 proof for the primitive Young line and dimension argument.
"""
from collections import defaultdict
from functools import cache, lru_cache
from hashlib import sha256
from itertools import permutations, product
from math import factorial, gcd, perm, prod
from pathlib import Path
import json

K = 71
TAILS = [(),(1,),(2,),(1,1),(3,),(2,1),(1,1,1),
         (4,),(3,1),(2,2),(2,1,1),(1,1,1,1)]
# Consecutive rows give + then - exchange parity for one tail.
# Seeds are normal words with "-" denoting the empty word.
SEEDS = [
    '- b0 b0c0 b0b1 b0b1b0 b0b1c0 b0b1c1 b0b1b2 b0b1c2 b0b1b0b1 b0b1b0c0 b0b1b0c1 b0b1c0c1 b0b1c1c0 b0b1b0b2 b0b1b0c2 b0b1b2b0 b0b1b2b1 b0b1b2c0 b0b1b2c1 b0b1b2c2 b0b1c1c2 b0b1b2b3 b0b1b2c3 b0b1c2c3',
    'b0 b0b1 b0c1 b0b1b0 b0b1c0 b0b1c1 b0b1b2 b0b1c2 b0b1b0b1 b0b1b0c0 b0b1b0c1 b0b1b0b2 b0b1b0c2 b0b1b2b0 b0b1b2b1 b0b1b2c0 b0b1b2c1 b0b1b2c2 b0b1c0c2 b0b1c1c2 b0b1c2c1 b0b1b2b3 b0b1b2c3',
    'b0 b0c0 b0b1 b0b4 b0c1 b0b1b0 b0b1c0 b0b1c1 b0b4b0 b0b4c0 b0b4c4 b0b1b2 b0b1b4 b0b1c2 b0b1c4 b0b4b1 b0b4c1 b0b1b0b1 b0b1b0c0 b0b1b0c1 b0b1c0c1 b0b1c1c0 b0b4b0b4 b0b4b0c0 b0b4b0c4 b0b4c0c4 b0b1b0b2 b0b1b0b4 b0b1b0c2 b0b1b0c4 b0b1b2b0 b0b1b2b1 b0b1b2c0 b0b1b2c1 b0b1b2c2 b0b1b4b0 b0b1b4b1 b0b1b4c0 b0b1b4c1 b0b1b4c4 b0b1c0c4 b0b1c1c2 b0b1c1c4 b0b1c2c0 b0b1c2c1 b0b4b0b1 b0b4b0c1 b0b4b1b0 b0b4b1b4 b0b4b1c0 b0b4b1c1 b0b4b1c4 b0b1b2b3 b0b1b2b4 b0b1b2c3 b0b1b2c4 b0b1b4b2 b0b1b4c2 b0b1c2c3 b0b1c2c4 b0b4b1b2 b0b4b1c2',
    'b0 b0b1 b0b4 b0c1 b0b1b0 b0b1c0 b0b1c1 b0b4b0 b0b4c0 b0b4c4 b0b1b2 b0b1b4 b0b1c2 b0b1c4 b0b4b1 b0b4c1 b0b1b0b1 b0b1b0c0 b0b1b0c1 b0b1c1c0 b0b4b0b4 b0b4b0c0 b0b4b0c4 b0b1b0b2 b0b1b0b4 b0b1b0c2 b0b1b0c4 b0b1b2b0 b0b1b2b1 b0b1b2c0 b0b1b2c1 b0b1b2c2 b0b1b4b0 b0b1b4b1 b0b1b4c0 b0b1b4c1 b0b1b4c4 b0b1c0c2 b0b1c0c4 b0b1c1c2 b0b1c1c4 b0b1c2c0 b0b1c2c1 b0b4b0b1 b0b4b0c1 b0b4b1b0 b0b4b1b4 b0b4b1c0 b0b4b1c1 b0b4b1c4 b0b4c1c4 b0b1b2b3 b0b1b2b4 b0b1b2c3 b0b1b2c4 b0b1b4b2 b0b1b4c2 b0b1c2c3 b0b1c2c4 b0b4b1b2 b0b4b1c2',
    'b0b1 b0b1b0 b0b1c0 b0b1c1 b0b1b2 b0b1b4 b0b1b5 b0b1c2 b0b1c4 b0b1c5 b0b1b0b1 b0b1b0c0 b0b1b0c1 b0b1c0c1 b0b1c1c0 b0b1b0b2 b0b1b0b4 b0b1b0b5 b0b1b0c2 b0b1b0c4 b0b1b0c5 b0b1b2b0 b0b1b2b1 b0b1b2c0 b0b1b2c1 b0b1b2c2 b0b1b4b0 b0b1b4b1 b0b1b4c0 b0b1b4c1 b0b1b4c4 b0b1b5b0 b0b1b5b1 b0b1b5c0 b0b1b5c1 b0b1b5c5 b0b1c0c2 b0b1c1c2 b0b1c1c4 b0b1c1c5 b0b1c2c1 b0b1b2b3 b0b1b2b4 b0b1b2b5 b0b1b2c3 b0b1b2c4 b0b1b2c5 b0b1b4b2 b0b1b4b5 b0b1b4c2 b0b1b4c5 b0b1b5b2 b0b1b5c2 b0b1c2c3 b0b1c2c4 b0b1c2c5 b0b1c5c2',
    'b0b1 b0c1 b0b1b0 b0b1c0 b0b1c1 b0b1b2 b0b1b4 b0b1b5 b0b1c2 b0b1c4 b0b1c5 b0b1b0b1 b0b1b0c0 b0b1b0c1 b0b1b0b2 b0b1b0b4 b0b1b0b5 b0b1b0c2 b0b1b0c4 b0b1b0c5 b0b1b2b0 b0b1b2b1 b0b1b2c0 b0b1b2c1 b0b1b2c2 b0b1b4b0 b0b1b4b1 b0b1b4c0 b0b1b4c1 b0b1b4c4 b0b1b5b0 b0b1b5b1 b0b1b5c0 b0b1b5c1 b0b1b5c5 b0b1c0c2 b0b1c0c4 b0b1c1c2 b0b1c1c4 b0b1c1c5 b0b1c2c1 b0b1c5c1 b0b1b2b3 b0b1b2b4 b0b1b2b5 b0b1b2c3 b0b1b2c4 b0b1b2c5 b0b1b4b2 b0b1b4b5 b0b1b4c2 b0b1b4c5 b0b1b5b2 b0b1b5c2 b0b1c2c3 b0b1c2c5',
    'b0b4 b0c4 b0b4b0 b0b4c0 b0b4c4 b0b1b4 b0b1c4 b0b4b1 b0b4b5 b0b4c1 b0b4c5 b0b4b0b4 b0b4b0c0 b0b4b0c4 b0b4c0c4 b0b1b0b4 b0b1b0c4 b0b1b4b0 b0b1b4b1 b0b1b4c0 b0b1b4c1 b0b1b4c4 b0b1c0c4 b0b1c1c4 b0b1c4c0 b0b1c4c1 b0b4b0b1 b0b4b0b5 b0b4b0c1 b0b4b0c5 b0b4b1b0 b0b4b1b4 b0b4b1c0 b0b4b1c1 b0b4b1c4 b0b4b5b0 b0b4b5b4 b0b4b5c0 b0b4b5c4 b0b4b5c5 b0b4c0c5 b0b4c1c0 b0b4c1c4 b0b1b2b4 b0b1b2c4 b0b1b4b2 b0b1b4b5 b0b1b4c2 b0b1b4c5 b0b1c2c4 b0b1c4c5 b0b4b1b2 b0b4b1b5 b0b4b1c2 b0b4b1c5 b0b4b5b1 b0b4b5c1',
    'b0b4 b0b4b0 b0b4c0 b0b4c4 b0b1b4 b0b1c4 b0b4b1 b0b4b5 b0b4c1 b0b4c5 b0b4b0b4 b0b4b0c0 b0b4b0c4 b0b4c4c0 b0b1b0b4 b0b1b0c4 b0b1b4b0 b0b1b4b1 b0b1b4c0 b0b1b4c1 b0b1b4c4 b0b1c0c4 b0b1c1c4 b0b1c4c0 b0b4b0b1 b0b4b0b5 b0b4b0c1 b0b4b0c5 b0b4b1b0 b0b4b1b4 b0b4b1c0 b0b4b1c1 b0b4b1c4 b0b4b5b0 b0b4b5b4 b0b4b5c0 b0b4b5c4 b0b4b5c5 b0b4c1c0 b0b4c1c4 b0b1b2b4 b0b1b2c4 b0b1b4b2 b0b1b4b5 b0b1b4c2 b0b1b4c5 b0b1c2c4 b0b1c4c2 b0b1c4c5 b0b4b1b2 b0b4b1b5 b0b4b1c2 b0b4b1c5 b0b4b5b1 b0b4b5c1 b0b4c1c5',
    'b0b1b2 b0b1c2 b0b1b0b2 b0b1b0c2 b0b1b2b0 b0b1b2b1 b0b1b2c0 b0b1b2c1 b0b1b2c2 b0b1c1c2 b0b1b2b3 b0b1b2b4 b0b1b2b5 b0b1b2b6 b0b1b2c3 b0b1b2c4 b0b1b2c5 b0b1b2c6 b0b1c2c3 b0b1c2c4',
    'b0b1b2 b0b1c2 b0b1b0b2 b0b1b0c2 b0b1b2b0 b0b1b2b1 b0b1b2c0 b0b1b2c1 b0b1b2c2 b0b1c0c2 b0b1c1c2 b0b1c2c1 b0b1b2b3 b0b1b2b4 b0b1b2b5 b0b1b2b6 b0b1b2c3 b0b1b2c4 b0b1b2c5 b0b1b2c6 b0b1c2c3 b0b1c2c4',
    'b0b1b4 b0b1c4 b0b4b1 b0b4c1 b0b1b0b4 b0b1b0c4 b0b1b4b0 b0b1b4b1 b0b1b4c0 b0b1b4c1 b0b1b4c4 b0b1c0c4 b0b1c1c4 b0b1c4c0 b0b1c4c1 b0b4b0b1 b0b4b0c1 b0b4b1b0 b0b4b1b4 b0b4b1c0 b0b4b1c1 b0b4b1c4 b0b1b2b4 b0b1b2c4 b0b1b4b2 b0b1b4b5 b0b1b4b6 b0b1b4c2 b0b1b4c5 b0b1b4c6 b0b1b5b4 b0b1b5c4 b0b1c2c4 b0b1c4c2 b0b1c4c6 b0b1c5c4 b0b4b1b2 b0b4b1b5 b0b4b1b6 b0b4b1c2 b0b4b1c5 b0b4b1c6',
    'b0b1b4 b0b1c4 b0b4b1 b0b4c1 b0b1b0b4 b0b1b0c4 b0b1b4b0 b0b1b4b1 b0b1b4c0 b0b1b4c1 b0b1b4c4 b0b1c0c4 b0b1c1c4 b0b1c4c0 b0b4b0b1 b0b4b0c1 b0b4b1b0 b0b4b1b4 b0b4b1c0 b0b4b1c1 b0b4b1c4 b0b4c1c4 b0b1b2b4 b0b1b2c4 b0b1b4b2 b0b1b4b5 b0b1b4b6 b0b1b4c2 b0b1b4c5 b0b1b4c6 b0b1b5b4 b0b1b5c4 b0b1c2c4 b0b1c4c2 b0b1c4c6 b0b1c5c4 b0b4b1b2 b0b4b1b5 b0b4b1b6 b0b4b1c2 b0b4b1c5 b0b4b1c6',
    'b0b4b5 b0b4c5 b0b4b0b5 b0b4b0c5 b0b4b5b0 b0b4b5b4 b0b4b5c0 b0b4b5c4 b0b4b5c5 b0b4c0c5 b0b4c4c5 b0b4c5c4 b0b1b4b5 b0b1b4c5 b0b1c4c5 b0b4b1b5 b0b4b1c5 b0b4b5b1 b0b4b5b6 b0b4b5c1 b0b4b5c6 b0b4c1c5',
    'b0b4b5 b0b4c5 b0b4b0b5 b0b4b0c5 b0b4b5b0 b0b4b5b4 b0b4b5c0 b0b4b5c4 b0b4b5c5 b0b4c4c5 b0b1b4b5 b0b1b4c5 b0b1c4c5 b0b4b1b5 b0b4b1c5 b0b4b5b1 b0b4b5b6 b0b4b5c1 b0b4b5c6 b0b4c1c5',
    'b0b1b2b3 b0b1b2c3 b0b1c2c3',
    'b0b1b2b3 b0b1b2c3',
    'b0b1b2b4 b0b1b2c4 b0b1b4b2 b0b1b4c2 b0b1c2c4 b0b4b1b2 b0b4b1c2',
    'b0b1b2b4 b0b1b2c4 b0b1b4b2 b0b1b4c2 b0b1c2c4 b0b1c4c2 b0b4b1b2 b0b4b1c2',
    'b0b1b4b5 b0b1b4c5 b0b1b5b4 b0b1b5c4 b0b1c4c5 b0b1c5c4',
    'b0b1b4b5 b0b1b4c5 b0b1b5b4 b0b1b5c4',
    'b0b1b4b6 b0b1b4c6 b0b1c4c6 b0b4b1b6 b0b4b1c6 b0b4b6b1 b0b4b6c1',
    'b0b1b4b6 b0b1b4c6 b0b1c4c6 b0b4b1b6 b0b4b1c6 b0b4b6b1 b0b4b6c1 b0b4c1c6',
    'b0b4b5b6 b0b4b5c6 b0b4c5c6',
    'b0b4b5b6 b0b4b5c6',
]

# Independent comparisons with the 24 archived K=71 native blocks.
# The hashes never enter the positivity or completeness computation.
PROJECTION_DIGEST = 'efb203e0cef8e07639e139f7d8d2148a7692fa1b8678ab7b0e5df2d320655ca3'
BLOCK_DIGESTS = [
    'd7a6f01918baeaeff5a0eb1fb58712f75098786de4d4bf95474bec90463598ad',
    '11ad95b595c9dbc31dde84819af6a7e9e47fec5bd0adafc5317ffdb694fa75ec',
    'cc6da7e413d4419bed5afc403bacad6189fe801b332ea23a35273a6f2709f221',
    '576bb8df151d10f55d2d5257c5bc6d1acb967c8b9a6a3eef4a90aa87e18c60aa',
    '5c94f094e24714726ec042abb3c55f01192ed5d4fd2c8d4d69029efc79c71b71',
    'dd1328f9eec78f8b03de00dfa66e74b96ae59fb43f29d6bc263ea97e07a28d56',
    '1ac097e3f68d0cfe5f1189950b82980af34c77509b6aa2b1e78f4d2e065d9641',
    'f2b9c8ac79bde216369992fefc7aadcffe9a50e6af723317cf53f891e38a3c72',
    'ae5e1013f93fb54531c69de318080af42c0b2a93e2245e5f139205c15d67662a',
    'c63b7c0a0e96229c9fa01d3a350ec6a6e4487e8bcd2357a2017154a2f3090709',
    '0837b555153d53d5ff5c96b6ea0ca133d41c819e0bf555b1594792b79574c152',
    '0c9b69a825fe5cb7f623e6613fd071bff05090660e81f91cc90fdd966ee81987',
    'a85b13d6bd499a56aefbb68f553042563f3555832b413f77e756ffb4b6d3981e',
    '2bcf07458858cde8209e5a2443c58384ea935c9078b7eb568d22caaef162f36b',
    '67ca43aa401963d6319b57b35bc29510d389ea732a0cb10d5f2e7c9d6a1401ad',
    '70a2c2e27bd383ac35d35223cff78e7a1edd58114da79c3e43f4a3adba2f1b0f',
    'd4a2d827da316da7b943b56e76fad0408fee18676a3de40fadee69064220c990',
    'b0c6b425771a04572b3108bcef3c432955a1456a770636867cfb9e55b3b2ea02',
    'e8ae23ce80fb517d49bbeb480bbee6bfca2c16d566413153d18c53d857572587',
    'ebbbcd338f82912e35cd8013e6a8aa94e39f36cabd6f0885108b12a322249ac4',
    'fdf31ef69b36e7e927365f5acb4cd4e6d363bcb38d35cc722794367fe1acbe97',
    '0eac9d8ea8c17dc87d569685b7fb70e3157687bae5b2f1f2038dc84f24e95547',
    '361c2236ad9336b61cf605b9320290dec552ebbe7117e7c3841e89236a0f1b17',
    '41d05a102122f4d87cdb9a917a233e104bb23bbab81326781e930694d3515ffc',
]


def digest(x):
    return sha256(json.dumps(x, separators=(',',':')).encode('ascii')).hexdigest()


def specht(shape):
    hooks = prod(n-j+sum(v>j for v in shape[i+1:])
                 for i,n in enumerate(shape) for j in range(n))
    q,r = divmod(factorial(sum(shape)), hooks)
    assert not r
    return q


def split(word):
    b = tuple(j for a,j in word if a == 'b')
    c = tuple(j for a,j in word if a == 'c')
    assert tuple(word) == letters(b,c)
    assert all(i != j for w in (b,c) for i,j in zip(w,w[1:]))
    return b,c


def letters(b,c):
    return tuple(('b',j) for j in b)+tuple(('c',j) for j in c)


def swap_sign(b,c):
    return (-1)**sum(i != j for i in b for j in c)


def project(code, shape, parity):
    """Primitive integer multiple of (I + parity*exchange) R C seed."""
    if code == '-':
        code = ''
    seed = tuple((code[i], int(code[i+1])) for i in range(0,len(code),2))
    assert len(seed) <= 4 and all(0 <= i < 8 for f,i in seed)
    b,c = split(seed)
    # The other top-row slots carry labels outside the lower-row sets.
    # Only the first four columns can contain nontrivial permutations.
    lower = []
    start = 4
    for size in shape[1:]:
        lower.append(tuple(range(start,start+size)))
        start += size
    row = {i:h for h,r in enumerate(lower,1) for i in r}
    groups = []
    for i in range(4):
        col = (i,)+tuple(r[i] for r in lower if len(r)>i)
        options = []
        for v in permutations(col):
            inv = sum(x>y for j,x in enumerate(v) for y in v[j+1:])
            options.append((dict(zip(col,v)),(-1)**inv))
        groups.append(options)

    # The scalar clears every row-orbit denominator.
    scale = prod(perm(m,min(m,4)) for m in shape)
    result = defaultdict(int)
    for choices in product(*groups):
        rename, sign = {}, 1
        for change, z in choices:
            rename.update(change)
            sign *= z
        versions = ((seed,1), (letters(c,b),parity*swap_sign(b,c)))
        for word, phase in versions:
            slots = [{} for m in shape]
            pattern = []
            for f,j in word:
                i = rename.get(j,j)
                g = row.get(i,0)
                h = slots[g].setdefault(i,len(slots[g]))
                pattern.append((f,g,h))
            mult = prod(perm(m,len(s)) for m,s in zip(shape,slots))
            assert mult and scale%mult == 0
            result[tuple(pattern)] += sign*phase*(scale//mult)
    out = {w:x for w,x in result.items() if x}
    assert out
    unit = gcd(*out.values()) * (1 if out[min(out)]>0 else -1)
    return {w:c//unit for w,c in out.items()}


def normalize(b,c):
    names = {}
    return tuple((f,names.setdefault(i,len(names))) for f,i in letters(b,c))


@cache
def canonical(b,c):
    """On normal chains. The two reversed orders are the adjoint images."""
    z = swap_sign(b,c)
    terms = [(normalize(b,c),1),(normalize(c[::-1],b[::-1]),1),
             (normalize(b[::-1],c[::-1]),z),(normalize(c,b),z)]
    key = min(w for w,s in terms)
    phases = {s for w,s in terms if w == key}
    if len(phases)>1:
        return (),0
    return key,phases.pop()


def patterns(n, word=()):
    if len(word) == n:
        yield word
        return
    for i in range(max(word,default=-1)+2):
        yield from patterns(n,word+(i,))


def exhaustive():
    keys = set()
    for n in range(9):
        for ids in patterns(n):
            for k in range(n+1):
                b,c = ids[:k], ids[k:]
                if any(i==j for w in (b,c) for i,j in zip(w,w[1:])):
                    continue
                key,z = canonical(b,c)
                if z:
                    keys.add(key)
    assert len(keys) == 3099
    return keys


def atom(w):
    """Encode a row orbit by first-occurrence labels and their row profile."""
    ids = {}
    normal = [(f,ids.setdefault((g,i),len(ids))) for f,g,i in w]
    return (*split(normal),tuple(g for g,i in ids))


@cache
def joins(left,right,shape):
    """All partial matches preserving rows, by sequential injection of right."""
    out = []
    def visit(labels, slots, count):
        if len(slots) == len(right):
            out.append((slots,count))
            return
        row = right[len(slots)]
        for i,j in enumerate(left):
            if j == row and i not in slots:
                visit(labels,slots+(i,),count)
        fresh = shape[row]-labels.count(row)
        if fresh:
            visit(labels+(row,),slots+(len(labels),),count*fresh)

    def many(seq):
        return prod(perm(n,seq.count(i)) for i,n in enumerate(shape))
    visit(left,(),many(left))
    assert sum(z for assign,z in out) == many(left)*many(right)
    return tuple(out)


def join_chain(left,right):
    # Reduce reverse(left) right by removing the common initial segment.
    i = 0
    while i < len(left) and i < len(right) and left[i] == right[i]:
        i += 1
    return left[i:][::-1]+right[i:]


@cache
def signed_product(b,c,d,e):
    # (b c)^* (d e) = reverse(c) reverse(b) d e.
    key,z = canonical(join_chain(b,d),join_chain(c,e))
    return key, z*swap_sign(c,b+d)


@lru_cache(maxsize=32768)
def contraction(left,right,shape):
    b,c,L = left
    d,e,R = right
    out = defaultdict(int)
    for assign,z in joins(L,R,shape):
        u = tuple(assign[j] for j in d)
        v = tuple(assign[j] for j in e)
        key,s = signed_product(b,c,u,v)
        if s:
            out[key] += s*z
    return tuple((w,v) for w,v in out.items() if v)


def positive(A):
    """Fraction-free symmetric elimination, all leading minors strictly positive."""
    assert A == list(map(list, zip(*A)))
    B = [row[:] for row in A]
    prev = 1
    for k in range(len(B)):
        pivot = B[k][k]
        assert pivot > 0, (k,pivot)
        for i in range(k+1,len(B)):
            for j in range(i,len(B)):
                B[i][j],r = divmod(pivot*B[i][j]-B[k][i]*B[k][j],prev)
                assert not r
        prev = pivot
    return prev


def block(columns,shape,y):
    atoms = [[(atom(w),c) for w,c in col.items()] for col in columns]
    n = len(atoms)
    metric = [[0]*n for _ in range(n)]
    gram = [[0]*n for _ in range(n)]
    entries, used, terms = [], set(), 0
    for i in range(n):
        for j in range(i,n):
            sums = defaultdict(int)
            for left,p in atoms[i]:
                for right,q in atoms[j]:
                    coefficient = p*q
                    for key,s in contraction(left,right,shape):
                        sums[key] += coefficient*s
            cell = sorted((w,z) for w,z in sums.items() if z)
            entries.append([i,j,cell])
            terms += len(cell)
            used.update(w for w,z in cell)
            gram[i][j] = gram[j][i] = sum(y[w]*z for w,z in cell)
            metric[i][j] = metric[j][i] = sums[()]
            # Separate ordinary orbit metric, independent of multiplication.
            check = 0
            for w,v in columns[i].items():
                if w in columns[j]:
                    profile = atom(w)[2]
                    multiplicity = prod(perm(m,profile.count(h)) for h,m in enumerate(shape))
                    check += v*columns[j][w]*multiplicity
            assert metric[i][j] == check
    positive(metric)
    det = positive(gram)
    contraction.cache_clear()
    joins.cache_clear()
    return digest(entries), used, terms, det


def verify():
    data = json.loads(Path(__file__).with_name('raw.json').read_bytes())
    assert data['K'] == K and type(data['D']) is int and data['D'] > 0
    keys, nums, D = data['keys'], data['nums'], data['D']
    assert len(keys) == len(nums) == 3099
    assert all(type(x) is int for x in nums)
    assert all(type(j) is int and f in ('b','c') for w in keys for f,j in w)
    y = {tuple(map(tuple,w)):v for w,v in zip(keys,nums)}
    assert y[()] == D and set(y) == exhaustive()
    u = 2*y[(('b',0),)]+y[(('b',0),('c',0))]-D
    diff = K*u*u-4*D*D
    assert u > 0 and diff > 0
    print('D, surplus numerator above 1, squared gap:',D,u,diff,flush=True)

    shapes, sectors, represented = [], [], 0
    assert len(SEEDS) == len(BLOCK_DIGESTS) == 2*len(TAILS) == 24
    for h,line in enumerate(SEEDS):
        tail = TAILS[h//2]
        shape = (K-sum(tail),)+tail
        assert list(shape) == sorted(shape,reverse=True)
        parity = (-1)**h
        columns = [project(s,shape,parity) for s in line.split()]
        sectors.append(columns)
        shapes.append(shape)
        represented += specht(shape)*len(columns)
    projected = [[sorted(c.items()) for c in cols] for cols in sectors]
    assert digest(projected) == PROJECTION_DIGEST
    counts = [1]+[K*(K-1)**(r-1) for r in range(1,5)]
    full = sum(counts[i]*counts[j] for i in range(5) for j in range(5-i))
    assert full == represented == 124225364
    ranks, terms, used = 0, 0, set()
    for h,(cols,shape) in enumerate(zip(sectors,shapes)):
        fingerprint, present, count, det = block(cols,shape,y)
        assert fingerprint == BLOCK_DIGESTS[h], (h,fingerprint)
        used.update(present)
        terms += count
        ranks += len(cols)
        print('sector, size, terms, determinant bits:',
              h,len(cols),count,det.bit_length(),flush=True)
    assert set(y) == used
    assert ranks == 615 and terms == 715082
    print('Full dimension',full,'projected columns',ranks,'real coordinates',len(y))
    print('All ordinary and moment blocks strictly positive. Strict level-four gap.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    verify()
