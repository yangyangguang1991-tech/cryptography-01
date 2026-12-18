"""Independent exact modular linear algebra on the original four-by-four arrays."""
from collections import deque
import json
import numpy as np


PRIME = 1009


def generators(weights, omitted):
    w = np.array(weights, dtype=np.int64)
    w = (w * pow(int(w.sum()), -1, PRIME)) % PRIME
    points = np.arange(16).reshape(4,4)
    family = []
    for k, line in enumerate([*points, *points.T]):
        if k != omitted:
            delta = np.zeros((16,16),dtype=np.int64)
            delta[np.ix_(line,line)] = (np.eye(4,dtype=np.int64)-w) % PRIME
            assert not np.any((delta@delta-delta)%PRIME)
            family.append(delta)
    return family


def rank(family, brackets):
    # Reduce a breadth-first stream of commutator words over the prime field.
    pivots = {}
    queue = deque(family)
    while queue:
        data = queue.popleft().ravel().copy()
        for lead, value in pivots.items():
            if data[lead]:
                data = (data - data[lead]*value) % PRIME
        indices = np.flatnonzero(data)
        if not indices.size:
            continue
        head = int(indices[0])
        data = (data * pow(int(data[head]), -1, PRIME)) % PRIME
        pivots[head] = data
        if brackets:
            a = data.reshape(16,16)
            for p in family:
                queue.append((a@p-p@a)%PRIME)
        if len(pivots)==225 and brackets:
            break
    return len(pivots)


def run():
    full=generators([1,1,1,1],-1)
    assert rank(full,False)==8
    # The signed example has entries exactly one after normalisation. No positivity
    # or non-isotropic-vector heuristic is available for that example.
    results=[]
    for w, omit in [([1,1,1,1],0), ([1,2,3,4],1), ([1,1,1,-2],7), ([1,2,-1,5],4)]:
        family=generators(w,omit)
        assert rank(family,False)==7
        dimension=rank(family,True)
        assert dimension==225
        results.append(dict(weights=w, omitted_line=omit, lie_rank=dimension))
    zero=[0,1,1,1]
    others=generators(zero,0)
    target=generators(zero,-1)[0]
    for p in others:
        assert not np.any(p[4:,:4]) and np.array_equal(p[:4,:4],np.diag(np.diag(p[:4,:4])))
    assert target[0,1]!=0
    return dict(verified=True, field=PRIME, all_line_linear_rank=8,
                lie_algebra_exact_lower_bounds=results, zero_weight_invariant_verified=True,
                method="commutator closure modulo a prime and the invariant dimension upper bound")


if __name__ == "__main__":
    print(json.dumps(run()))
