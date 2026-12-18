"""Each field element is represented by its three binary coefficients. Addition is XOR."""
from itertools import product
from math import comb
# At one coordinate enumerate both of the second player's responses.
best=0
for p0,p1 in product(range(8),repeat=2):
    wins=sum(max(int(c==p0)+int((c^p1)==x) for c in range(8)) for x in range(8))
    assert wins==9
    best=max(best,wins)
# Count the Walsh character orthogonality terms on each possible challenge support.
for n in (1,2):
    words=list(product(range(8),repeat=n))
    for s in words:
        nonzero=sum(x!=0 for x in s)
        for mask in product((0,1),repeat=n):
            val=sum((-1)**sum((a&x).bit_count()*b for a,b,x in zip(s,mask,w)) for w in words)
            assert val==(8**n if all(not a or not b for a,b in zip(s,mask)) else 0)
    assert len(words)==sum(comb(n,h)*7**h for h in range(n+1))
print("One-site optimum",best,"of 16. All one- and two-coordinate Walsh sums passed.")
