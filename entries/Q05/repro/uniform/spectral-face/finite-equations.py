"""Separate leading and collision terms in every finite-key eigenstate equation."""
from collections import Counter
from importlib import util
import argparse,json
from pathlib import Path

HERE=Path(__file__).resolve().parent
sp=util.spec_from_file_location('loc',HERE/'build-local.py');loc=util.module_from_spec(sp);sp.loader.exec_module(loc)
def equations(n,d):
    def H(w,i):return (w+((0,i),),w+((1,i),),w+((0,i),(1,i)))
    result=[]
    for w in loc.gen.shapes(6):
        r=loc.gen.arity(w);fresh=H(w,r)
        lead=loc.terms([(d,z) for z in fresh]+[(-(4*n-d),w)])
        coll=loc.terms([(d,z) for i in range(r) for z in H(w,i)]+[(-d*r,z) for z in fresh])
        result.append((lead,coll))
    return result
def rank(rows,p=1000003):
    basis={}
    for incoming in rows:
        a={u:z%p for u,z in incoming.items() if z%p}
        while a:
            pivot=max(a);v=a[pivot]
            if pivot not in basis:
                t=pow(v,-1,p)
                basis[pivot]={u:(c*t)%p for u,c in a.items()};break
            for u,c in basis[pivot].items():
                a[u]=(a.get(u,0)-c*v)%p
                if a[u]==0:del a[u]
    return len(basis)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('n',type=int);p.add_argument('d',type=int);a=p.parse_args()
    eq=equations(a.n,a.d)
    for K in ('infinity',46,177,1009,26471):
        r=[]
        for lead,collision in eq:
            row=Counter(dict(lead))
            if K!='infinity':
                row=Counter({j:c*K for j,c in lead});row.update(dict(collision))
            r.append(row)
        print(K,len(r),rank(r),rank([*r,{0:1}]))
