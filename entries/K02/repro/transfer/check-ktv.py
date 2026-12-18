"""Exact posterior checks in Khesin--Tung--Vedula coordinates with Bob compressed."""
from fractions import Fraction as Q
from itertools import product
import json


def source(a):
    """Entries are (raw X, raw Y, Eve label, unnormalised joint mass) as on p. 16."""
    for x, y in product(range(4), repeat=2):
        if x < 2 and y < 2:
            yield x, y, x ^ y, Q(1, 8)
        elif x == y:
            yield x, y, x % 2, Q(1, 4)
        elif (x < 2) != (y < 2):
            yield x, y, (x, y), a


def garble(a, bit, t):
    """Construct probabilities P(W|Z), including each unused private remainder."""
    low, high = sorted([0, 1], key=lambda j: bit[j])
    small, large = sorted([2, 3], key=lambda j: bit[j])
    L, H = bit[high]-bit[low], bit[large]-bit[small]
    h = Q(1, 4) / (a*t)
    ell = t / (8*a)
    assert 0 <= h <= 1 and 0 <= ell <= 1
    channel = {z: {} for _, _, z, _ in source(a)}
    if L <= t*H:
        mode = "split"
        z, z2 = small-2, large-2
        channel[z][z] = channel[z2][z2] = Q(1)
        channel[small, high][z] = channel[large, low][z2] = h
        for x in [0, 1]:
            ratio = (bit[high]-bit[x ^ z])/(t*H) if H else Q(1, 2)
            channel[x, small].update({z: ell*(1-ratio), z2: ell*ratio})
            channel[x, large].update({z: ell*ratio, z2: ell*(1-ratio)})
    else:
        mode = "pooled"
        channel[0][0] = channel[1][0] = Q(1)
        for x in [0, 1]:
            for y in [2, 3]:
                channel[x, y][0] = ell
        for x in [small, large]:
            r = (L+t*(bit[small]+bit[large]-2*bit[x]))/(2*L)
            channel[x, low][0] = h*(1-r)
            channel[x, high][0] = h*r
    for z, outputs in channel.items():
        if isinstance(z, tuple):
            outputs[z] = 1-sum(outputs.values())
        assert sum(outputs.values()) == 1
        assert all(Q(0) <= p <= 1 for p in outputs.values())
        assert set(outputs) <= {0, 1, z}
    assert any(channel[z].get(w,0) == 0 for z, w in product(range(2),repeat=2))
    return channel, mode


def check(a, bit, t):
    channel, mode = garble(a, bit, t)
    # Accumulate from the source law without using any target from the construction.
    slices = {}
    for x, y, z, p in source(a):
        for w, transition in channel[z].items():
            if not transition:
                continue
            table = slices.setdefault(w, [[Q(0), Q(0)] for _ in range(4)])
            table[x][0] += p*transition*bit[y]
            table[x][1] += p*transition*(1-bit[y])
    assert sum(sum(map(sum,m)) for m in slices.values()) == 1+8*a
    for m in slices.values():
        for x, r in product(range(4),repeat=2):
            assert m[x][0]*m[r][1] == m[x][1]*m[r][0]
    missing = {str(w): [x for x,row in enumerate(m) if sum(row)==0]
               for w,m in slices.items() if isinstance(w,int)}
    return mode, missing


def run():
    totals = {"split": 0, "pooled": 0}
    witness = {}
    for a,t in [(Q(3,16),Q(3,2)),(Q(1,4),Q(1)),(Q(1,4),Q(2)),(Q(1),Q(2))]:
        for bit in product([Q(i,4) for i in range(5)], repeat=4):
            mode, _ = check(a, bit, t)
            totals[mode] += 1
        # Normalized affine witness from the proof on pp. 17--18.
        bit = [Q(0),1/(3*a+3),2/(3*a+3),Q(1)]
        mode, missing = check(a,bit,t)
        assert mode=="split" and missing=={"0":[3], "1":[2]}
        witness[str(a)] = missing
    return dict(verified=True, direct_ktv_channel_checks=sum(totals.values()),
                modes=totals, paper_witness_zero_rows=witness,
                condition="all positive-mass slices have all 2-by-2 minors zero",
                raw_party="X", compressed_party="Y", private_labels="remain or go to 0 or 1")


if __name__ == "__main__":
    print(json.dumps(run()))
