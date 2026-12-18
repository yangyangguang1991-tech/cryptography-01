"""Full length-four strict primal certificate by alternating marking and integer lower Schur complements."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, perm
from pathlib import Path
import json

SCALE = 10**15
HERE = Path(__file__).resolve().parent


def rename(w, d=0):
    names = list(range(1, d+1))
    out = []
    for x in w:
        if abs(x) not in names:
            names.append(abs(x))
        j = names.index(abs(x))+1
        out.append(j if x > 0 else -j)
    return tuple(out)


def normal(w):
    inversions = sum(i < 0 < j and i != -j
                     for k, j in enumerate(w) for i in w[:k])
    out = []
    for side in (1, -1):
        stack = []
        for x in w:
            if side*x > 0:
                if stack and stack[-1] == x:
                    stack.pop()
                else:
                    stack.append(x)
        out.extend(stack)
    return rename(out), (-1)**inversions


@lru_cache(None)
def canonical(w):
    forms = {normal(tuple(s*x for x in v)) for v in (w, w[::-1]) for s in (-1, 1)}
    key, sign = min(forms)
    return key, (0 if (key, -sign) in forms else sign)


def patterns(limit, w=()):
    yield w
    if len(w) < limit:
        for a in range(1, 2+max(map(abs, w), default=0)):
            for x in (a, -a):
                if w and (w[-1] == x or w[-1] < 0 < x):
                    continue
                yield from patterns(limit, w+(x,))


def seeds(d):
    rows = set()
    for w in patterns(4):
        names = set(map(abs, w))
        for order in permutations(sorted(names), d):
            labels = list(order)+sorted(names-set(order))
            z = tuple((1 if x > 0 else -1)*(labels.index(abs(x))+1) for x in w)
            rows.add(rename(z, d))
    return sorted(rows)


def matchings(d, full):
    # Fix the four left slots. Each right slot can match an unused left
    # slot or use a fresh name. Decide the right slots in order.
    def rec(images, unused):
        j = len(images)+1
        if j == 5:
            s = sum(i == x for i, x in enumerate(images[:d], 1))
            n = len(set(images) | {1, 2, 3, 4}) - (2*d-s)
            yield tuple([0]+images), s, n
            return
        for i in sorted(unused):
            if i <= d and j <= d and i != j:
                continue
            if not full and ((i <= d) != (j <= d)):
                continue
            yield from rec(images+[i], unused-{i})
        yield from rec(images+[4+j], unused)
    yield from rec([], {1, 2, 3, 4})


def positive(A):
    n=len(A)
    lower=[]
    for k in range(n):
        p=A[k][k]
        assert p>0,(k,p)
        lower.append(p)
        for i in range(k+1,n):
            x=A[i][k]
            for j in range(k+1,i+1):
                A[i][j]-=x*A[j][k]//p
            A[i][i]-=n-k
    return min(lower)
def check_block(d,K,values):
    rows=seeds(d)
    weights=Counter()
    for image,s,n in matchings(d,True):
        weights[image]+=(-1)**(d-s)*perm(K-2*d+s,n)
    for t in range(d+1):
        assert sum(abs(x) for image,x in weights.items() if sum(image[i]==i for i in range(1,d+1))==t)==comb(d,t)*perm(K-d,4-d)**2
    A=[]
    for i,u in enumerate(rows):
        row=[]
        for v in rows[:i+1]:
            terms=Counter()
            for image,z in weights.items():
                terms[rename(u[::-1]+tuple(image[x] if x>0 else -image[-x] for x in v))]+=z
            entry=0
            for word,coef in terms.items():
                key,sign=canonical(word)
                if sign:entry+=coef*sign*values[key]
            row.append(entry)
        A.append(row)
    print(K,d,len(A),positive(A),flush=True)
def audit(filename):
    data=json.loads((HERE/filename).read_bytes())
    K=data['K'];D=data['D']
    assert type(D) is int and D>0
    values={}
    for w,a in zip(data['keys'],data['nums'],strict=True):
        key,sign=canonical(tuple((1 if j=='b' else -1)*(i+1) for j,i in w))
        assert sign and key not in values and type(a) is int
        values[key]=a*sign
    assert set(values)=={k for w in patterns(8) for k,t in [canonical(w)] if t}
    assert len(values)==3099 and values[()]==D
    def L(w):
        key,s=canonical(w)
        return values[key]*s
    J=L((1,))+L((-1,))+L((1,-1))-D
    assert J>0 and K*J**2>4*D**2
    print(K,D,J,K*J**2-4*D**2,flush=True)
    for d in range(5):check_block(d,K,values)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    import sys
    for k in sys.argv[1:] or [72]:audit('raw'+str(k)+'.json')
