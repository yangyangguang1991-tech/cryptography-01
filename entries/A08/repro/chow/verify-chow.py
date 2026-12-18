"""Exhaust self-dual shifted upsets, with exact first-level masses and integer witnesses."""
from fractions import Fraction
from pathlib import Path
import argparse
import json


def regular_pairs(n):
    size = 1 << n
    last = size - 1
    full = (1 << size) - 1
    upward = []
    downward = []
    # Dominance on all prefixes, ordered by decreasing weight.
    prefixes = [tuple((x & ((1 << i) - 1)).bit_count() for i in range(1, n + 1)) for x in range(size)]
    for x in range(size):
        sup = [y for y in range(size) if all(a <= b for a,b in zip(prefixes[x],prefixes[y]))]
        upward.append(sum(1 << y for y in sup))
        downward.append(sum(1 << (last ^ y) for y in sup))  # negatives forced by x being positive
    def visit(yes,no):
        vacant = full ^ (yes | no)
        if not vacant:
            yield yes
            return
        low = vacant & -vacant
        x = low.bit_length() - 1
        for y in (x, last ^ x):
            pos,neg = upward[y],downward[y]
            if not ((yes & neg) | (no & pos) | (pos & neg)):
                yield from visit(yes | pos,no | neg)
    yield from visit(0,0)


KNOWN = {1:[1],2:[1,0],3:[1,1,1],4:[2,1,1,1],5:[2,2,1,1,1],
         6:[4,3,3,2,2,1],7:[7,6,5,5,4,3,3],8:[14,12,11,10,9,7,6,4],
         9:[25,23,22,19,18,16,14,12,8]}


def probe(n):
    size = 1 << n
    columns = [sum(1 << x for x in range(size) if x >> j & 1) for j in range(n)]
    best = None
    ties = count = 0
    exclusions = {}
    if n == 9:
        exclusions = json.loads(Path(__file__).with_name('nine-separators.json').read_bytes())
    excluded = set()
    for mask in regular_pairs(n):
        count += 1
        score = sum((4 * (mask & column).bit_count() - size)**2 for column in columns)
        if n==9 and score*256<167*size*size:
            key=format(mask,'x');cert=exclusions[key];excluded.add(key)
            assert cert and all(isinstance(k,int) and k>0 and 0<=x<size and mask>>x&1 for x,k in cert)
            assert all(sum(k*(2*(x>>j&1)-1) for x,k in cert)==0 for j in range(n))
        if best is None or score < best:
            best, first, ties = score, mask, 1
        elif score == best:
            ties += 1
    result = dict(n=n, self_dual_shifted=count, minimum=str(Fraction(best,size*size)),
                  minimizing_tables=ties, example=format(first,'x'))
    if n in KNOWN:
        weights = KNOWN[n]
        dots = [sum(w*(2*(x>>j&1)-1) for j,w in enumerate(weights)) for x in range(size)]
        assert 0 not in dots
        threshold = sum(1 << x for x,d in enumerate(dots) if d>0)
        value=sum((4*(threshold & col).bit_count()-size)**2 for col in columns)
        if n==9:
            assert value*256==167*size*size and len(excluded)==1445 and excluded==set(exclusions)
        else:
            assert value==best
        result.update(threshold_minimum=str(Fraction(value,size*size)),excluded_strictly_lower=len(excluded),
                      threshold_weights=weights,threshold_table=format(threshold,'x'))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-n',type=int,default=9)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    rows=[]
    for dim in range(1,args.max_n+1):
        rows.append(probe(dim))
        print(json.dumps(rows[-1]),flush=True)
    if args.output:
        args.output.write_text(json.dumps(rows,indent=2)+'\n',encoding='utf8')
