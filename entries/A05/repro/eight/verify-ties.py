"""Check the second-order perturbation at even n, and the first dimensions with a strict odd-function loss."""
import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path

root=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('envelope',root/'verify-erasure-eight.py')
env=importlib.util.module_from_spec(spec);spec.loader.exec_module(env)


def profile(f,n):
    size=1<<n
    a=[0]*(n+1)
    for obs in range(size):
        buckets=defaultdict(int)
        for x in range(size):buckets[x&obs]+=2*(f>>x&1)-1
        a[obs.bit_count()]+=sum(map(abs,buckets.values()))
    return tuple(a)


def odd(f,n):
    sz=1<<n
    return all(((f>>x)^(f>>(sz-1-x)))&1 for x in range(sz//2))


def small():
    tables=[0,2,3]
    out=[]
    for n in range(1,8):
        size=1<<n
        if n>1:tables=list(env.extend(tables,n))
        vals=defaultdict(list)
        for f in tables:
            if f.bit_count()==size//2:vals[profile(f,n)].append(f)
        candidates=[v for v,fs in vals.items() if any(odd(f,n) for f in fs)]
        active={}
        for k in range(1,151):
            val={v:env.exact_eval(v,k,151) for v in vals}
            peak=max(val.values())
            for v in candidates:
                if val[v]==peak:active[v]=k
        failures=[]
        depth=0
        for v in vals:
            polys=[env.bernstein(tuple(a-b for a,b in zip(w,v))) for w in active]
            try:depth=max(depth,env.dominates(polys))
            except AssertionError:failures.append(v)
        if failures:
            for k in range(1,601):
                if max(env.exact_eval(v,k,601) for v in vals)>max(env.exact_eval(v,k,601) for v in candidates):
                    out.append(dict(n=n,all_p_odd_optimum=False,p=str(Fraction(k,k+601))));break
            else:raise AssertionError('No certificate or counterexample')
        else:out.append(dict(n=n,all_p_odd_optimum=True,covers=len(active),depth=depth))
    return out


def tie_data():
    doc=json.loads((root/'erasure-eight.json').read_bytes())
    n=8;N=1<<n;f=int(doc['degree_eight_envelope'][0]['table'],16)
    signs=[[2*(x>>i&1)-1 for i in range(n)] for x in range(N)]
    y=[2*(f>>x&1)-1 for x in range(N)]
    a=[sum(v*s[i] for s,v in zip(signs,y)) for i in range(n)]
    edges=[];linear=[0]*n;quad=[]
    for i,j in combinations(range(n),2):
        b=sum(v*s[i]*s[j] for s,v in zip(signs,y))
        if abs(a[i]-a[j])>=abs(b):
            t=1 if a[i]>=a[j] else -1
            linear[i]+=t;linear[j]-=t
        else:quad.append([i,j,1 if b>0 else -1])
    middle=[x for x in range(N) if x.bit_count()==4]
    def H(x):
        s=signs[x]
        return sum(t*v for t,v in zip(linear,s))+sum(t*s[i]*s[j] for i,j,t in quad)
    values=sorted(H(x) for x in middle)
    med=values[len(values)//2]
    assert all(y[x]*(H(x)-med)>=0 for x in middle) and sum(y[x] for x in middle)==0
    score_all=sum(abs(H(x)-med) for x in middle)
    score_odd=sum(abs(sum((n-1-2*i)*s for i,s in enumerate(signs[x]))) for x in middle)
    L1=sum(a)
    assert (n-1)*L1+score_all==2*doc['degree_eight_envelope'][0]['a'][2]
    return dict(linear=linear,quadratic=quad,median=med,middle_l1_odd=score_odd,middle_l1_witness=score_all,
                first_two_all=[L1,((n-1)*L1+score_all)//2],
                first_two_odd=[L1,((n-1)*L1+score_odd)//2],middle_count=len(middle))


if __name__=='__main__':
    data=dict(dimensions=small(),eight=tie_data())
    print(json.dumps(data),flush=True)
    (root/'tie-evidence.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
