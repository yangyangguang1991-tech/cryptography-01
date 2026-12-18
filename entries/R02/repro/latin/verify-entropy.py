"""Check information equalities exactly as integer powers of primes."""
from collections import Counter
from functools import cache
from itertools import permutations,product
from pathlib import Path
import json

root=Path(__file__).resolve().parent
@cache
def factor(n):
    out=[];p=2
    while p*p<=n:
        m=0
        while n%p==0:n//=p;m+=1
        if m:out.append((p,m))
        p+=1
    if n>1:out.append((n,1))
    return out

def nlog(result,base,coefficient):
    if coefficient:
        assert base>0
        for p,e in factor(base):result[p]+=e*coefficient
def clean(c):return {p:n for p,n in c.items() if n}

def weighted_mi(cells,q):
    result=Counter();r=[0]*(2*q);c=r.copy();T=0
    for i,j,w in cells:r[i]+=w;c[j]+=w;T+=w;nlog(result,w,w)
    nlog(result,T,T)
    for m in r+c:nlog(result,m,-m)
    return result

def below_false(diff):
    num=den=1
    for p,power in diff.items():
        if power>=0:num*=p**power
        else:den*=p**(-power)
    assert num>=den

def make(q,model):
    if model=='S3':
        elements=list(permutations(range(3)))
        return [[elements.index(tuple(a[b[k]] for k in range(3))) for b in elements] for a in elements]
    if model=='Klein':return [[i^j for j in range(q)] for i in range(q)]
    return [[(i+j)%q for j in range(q)] for i in range(q)]

def check(q,model,A,B,exhaustive=False):
    latin=make(q,model)
    assert all(set(r)==set(range(q)) for r in list(latin)+list(zip(*latin)))
    buckets=[[] for _ in range(q+2*q*q)]
    for i,j in product(range(q),repeat=2):
        buckets[latin[i][j]].append((i,j,B))
        buckets[q+i*q+j].append((i,q+j,A))
        buckets[q+q*q+i*q+j].append((i+q,j,A))
    for i in range(q):buckets[i].append((i+q,i+q,q*B))
    target=Counter()
    nlog(target,q,q*q*B)
    if A<=B:
        d=2*q*q
        nlog(target,2,d*(A+B));nlog(target,A,d*A)
        nlog(target,B,d*B);nlog(target,A+B,-d*(A+B))
    filled=[(i,j,w if idx<q else min(A,B)) for idx,z in enumerate(buckets) for i,j,w in z]
    actual=weighted_mi(filled,q)
    assert clean(actual)==clean(target)
    count=0
    if exhaustive:
        for mask in range(1<<len(buckets)):
            slices=[[],[]]
            for k,z in enumerate(buckets):slices[(mask>>k)&1].extend(z)
            info=weighted_mi(slices[0],q);info.update(weighted_mi(slices[1],q));info.subtract(target)
            below_false(info);count+=1
    return count

models=[(q,'cyclic') for q in range(2,10)]+[(4,'Klein'),(6,'S3')]
ratios=[(0,1),(1,6),(1,3),(1,2),(1,1),(7,5),(4,1),(12,1)]
total=sum(check(q,model,A,B,q==2) for (q,model),(A,B) in product(models,ratios))
report=dict(exact_prime_log_equalities=len(models)*len(ratios),
            four_symbol_two_output_deterministic_degradations=total,
            noncyclic_groups=['Klein four','S3'],uses_floating_point=False)
(root/'entropy-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
print(json.dumps(report))
