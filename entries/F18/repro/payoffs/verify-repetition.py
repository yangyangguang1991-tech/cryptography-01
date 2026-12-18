"""Compare optimal play, endpoints and random-face completions by finite exact arithmetic."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import random


def boolean_census(m):
    size = 1 << m
    faces = []
    for marks in product((0, 1, 2), repeat=m):
        faces.append(sum(1 << x for x in range(size)
                         if all(t == 2 or t == (x >> j & 1) for j, t in enumerate(marks))))
    total = 3 ** m
    # A fixed star choice agrees with a given output in two possible markers per matching bit.
    weights = [[1 << (m - (x ^ choice).bit_count()) for x in range(size)] for choice in range(size)]
    axes = [[(x, x | 1 << j) for x in range(size) if not (x >> j & 1)] for j in range(m)]
    count = widest = 0
    for truth in range(1 << size):
        wins = [x for x in range(size) if truth >> x & 1]
        upper = sum(bool(truth & face) for face in faces)
        separate = max(sum(row[x] for x in wins) for row in weights)
        unate = all(len({((truth >> y & 1) - (truth >> x & 1)) for x, y in pairs} - {0}) <= 1
                    for pairs in axes)
        assert (upper == separate) == unate and upper >= separate
        count += unate
        widest = max(widest, upper - separate)
    return dict(coordinates=m, payoff_tables=1 << size, unate=count, largest_gain=str(Q(widest,total)))


def expectation(prob, pay):
    m = len(prob)
    result = Q(0)
    for x, value in enumerate(pay):
        w = Q(1)
        for i, p in enumerate(prob):
            w *= p if x >> i & 1 else 1 - p
        result += w * value
    return result


def face_value(intervals, pay):
    m = len(intervals)
    val = Q()
    for marks in product((0, 1, 2), repeat=m):
        w = Q(1)
        for (lo,hi), t in zip(intervals,marks):
            w *= (1-hi,lo,hi-lo)[t]
        val += w * max(v for x,v in enumerate(pay)
                       if all(t==2 or t==(x>>i&1) for i,t in enumerate(marks)))
    return val


def interactive(seed, m):
    rng = random.Random(seed)
    # Independent private tapes. Stage 0 sends a challenge, stage 1 takes a message,
    # stage 2 draws a secret-dependent follow-up, stage 3 takes the final message.
    # Conditional probabilities specify a valid finite perfect-recall verifier.
    coins = [{h:Q(rng.randrange(1,8),8) for k in (0,2,4)
              for h in product((0,1),repeat=k)} for _ in range(m)]
    pay = [Q(rng.randrange(-7,9),5) for _ in range(1 << m)]

    @lru_cache(None)
    def end(i,h,hi):
        if len(h)==4:
            return coins[i][h]
        v0,v1=(end(i,h+(b,),hi) for b in (0,1))
        if len(h)%2:
            return (max if hi else min)(v0,v1)
        p=coins[i][h]
        return (1-p)*v0+p*v1

    @lru_cache(None)
    def joint(histories):
        k=len(histories[0])
        if k==4:
            return expectation([coins[i][h] for i,h in enumerate(histories)],pay)
        values=[]
        for x in range(1<<m):
            children=tuple(h+(x>>i&1,) for i,h in enumerate(histories))
            values.append(joint(children))
        if k%2:
            return max(values)
        return expectation([coins[i][h] for i,h in enumerate(histories)],values)

    intervals=[(end(i,(),False),end(i,(),True)) for i in range(m)]
    low=max(expectation(p,pay) for p in product(*intervals))
    value=joint(((),)*m)
    high=face_value(intervals,pay)
    assert low<=value<=high
    return low<value, value<high


def main():
    census=[boolean_census(m) for m in range(1,5)]
    checks=[interactive(345+i,i%2+2) for i in range(16)]
    for m in range(1,8):
        pay=[x.bit_count()%2 for x in range(1<<m)]
        lo,hi=Q(1,3),Q(2,3)
        assert face_value([(lo,hi)]*m,pay)==1-(Q(2,3)**m)/2
        assert expectation([hi]+[lo]*(m-1),pay)==(1+Q(1,3)**m)/2
    return dict(verified=True,census=census,exact_private_tree_tests=len(checks),
                strict_above_lower=sum(x for x,y in checks),strict_below_upper=sum(y for x,y in checks),
                parity_block_lengths=list(range(1,8)))


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--write',type=Path,required=True)
    args=parser.parse_args()
    result=main()
    args.write.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))
