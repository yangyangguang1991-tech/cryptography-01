"""Exact finite checks for rearrangement, high-confidence error conversion and hidden supports."""
from fractions import Fraction as F
from itertools import product,permutations,combinations
from collections import defaultdict
from pathlib import Path
import json
def main():
 W=lambda x,p:p if x else 1-p
 runs=groups=post=0
 for p,q in [(F(1,2),F(1,2)),(F(1,3),F(1,3)),(F(3,4),F(1,4))]:
  for weights in product(range(3),repeat=4):
   G=lambda x,y:F(weights[2*x+y],2)
   err=defaultdict(F);true=avg=F(0)
   for a,b,c,d in product(range(2),repeat=4):
    pr=W(a,p)*W(b,q)*W(c,p)*W(d,q)
    h=sum(G(i,j) for i in (a,b) for j in (c,d))/4
    key=(tuple(sorted((a,b))),tuple(sorted((c,d))))
    err[key]+=pr*(G(a,d)-h)
    true+=pr*G(a,d);avg+=pr*h
   def mean(x,y):return sum(W(i,x)*W(j,y)*G(i,j) for i,j in product(range(2),repeat=2))
   assert true==mean(p,q) and avg==mean((p+q)/2,(p+q)/2)
   if p==q:assert all(v==0 for v in err.values());groups+=len(err)
   runs+=1
 for b,r,j in [(4,2,1),(5,3,1),(6,3,2),(7,4,1)]:
  thin=[v for u,v in permutations(range(b),2) if u==0]
  assert max(F(thin.count(i),len(thin)) for i in range(b))==F(1,b-1)
  sets=list(map(set,combinations(range(b),r)))
  prior=[(A,C) for A,C in product(sets,repeat=2) if len(A&C)==j]
  for n in range(6):
   for x in range(b):
    value=sum(F(b,r)*(x in A)*(F(r,j)*(x in A&C))**n for A,C in prior)/len(prior)
    assert value==(F(1) if n==0 else F(r,j)**(n-1));post+=1
 A,C={0,1,2},{1,2,3,4};acc=defaultdict(F);cnt=defaultdict(int)
 for xs in product(A,repeat=3):
  D=set(xs);d=len(D);acc[d]+=F(len(A)*len(D&C),len(C)*d);cnt[d]+=1
 assert all(acc[d]/cnt[d]==F(len(A&C),len(C)) for d in cnt)
 # Squared affinity lower bound for finite prior risks via elementary rational examples.
 for a in range(1,20):
  for b in range(1,20):
   # For majority of three, error <= 3e^2 exactly.
   e=F(a,b+20);assert e**3+3*e**2*(1-e)<=3*e**2
 result=dict(verified=True,conditional_randomizations=runs,exchangeable_orbits=groups,flat_multipliers=post,training_cardinalities=len(cnt))
 path=Path(__file__).with_suffix('.json');path.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8');print(result)
if __name__=='__main__':main()
