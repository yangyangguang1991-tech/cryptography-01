"""Exact null audit on three singleton alternatives, with q=1/2."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb

@lru_cache(None)
def best(t,marked):
    # Maximum number of distinct hit ports in expectation over adaptive choices.
    if t==0:return F(marked.bit_count())
    return max((best(t-1,marked)+best(t-1,marked|(1<<i)))/2 for i in range(3))

for n in range(13):
    direct=F(sum(min(z,3)*comb(n,z) for z in range(n+1)),2**n)
    assert best(n,0)==direct
    # Symmetrization attains equal miss at each singleton.
    miss=1-direct/3
    assert 3*(1-miss)<=F(n,2)
    assert miss<=F(5,6)**n
    print("Calls and optimal worst miss:",n,miss)
