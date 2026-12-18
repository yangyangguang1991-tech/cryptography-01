"""Exhaustive integer checks of classical biases only."""
from itertools import combinations
from collections import Counter

def data(n):
    chars=[[(-1)**((s&x).bit_count()) for x in range(2**n)] for s in range(1,2**n)]
    def spectrum(A):
        return [abs(sum(row[x] for x in A)) for row in chars]
    t=2**(n-3)
    kinds=Counter()
    for A in combinations(range(2**n),4):
        values=spectrum(A)
        counts=(values.count(4),values.count(2))
        assert counts in [(2*t-1,0),(t-1,4*t)]
        kinds[counts]+=1
    print("dimension",n,"quadruple spectra",dict(kinds))
    if n==3:
        maxima=[max(sum(spectrum(A)) for A in combinations(range(8),k)) for k in range(9)]
        assert maxima==[0,7,6,9,8,9,6,7,0]
        print("256 vertices",maxima,"unassisted 1/7, classical 9/56")
if __name__=="__main__":
    if not __debug__: raise SystemExit("Enable Python assertions")
    for n in (3,4):data(n)
    print("PASS")
