"""Replay the finite-kernel construction with fractions, including the likelihood-layer factorization."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from math import factorial, prod
from pathlib import Path
import json

def mask(q):
    return {i for i, v in enumerate(q) if v}

def matmul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def inv(a):
    n=len(a)
    x=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        pivot=next(i for i in range(j,n) if x[i][j])
        x[pivot],x[j]=x[j],x[pivot]
        div=x[j][j];x[j]=[v/div for v in x[j]]
        for i in range(n):
            if i!=j:
                fac=x[i][j];x[i]=[u-fac*v for u,v in zip(x[i],x[j])]
    return [row[n:] for row in x]

def counts(n,k):
    if k==1:
        yield (n,)
    else:
        for a in range(n+1):
            for tail in counts(n-a,k-1):
                yield (a,)+tail

def classify(source,target,n):
    k=len(source[0]);d=len(source);z=len(target[0])
    A=list(map(mask,source));B=list(map(mask,target))
    default=[min(set.intersection(*(B[i] for i in range(d) if t in A[i]))) for t in range(k)]
    M=[[F(0) for j in range(d)] for i in range(d)]
    H=[[F(0) for y in range(z)] for i in range(d)]
    action={}
    for h in counts(n,k):
        S=mask(h);cand=[j for j in range(d) if A[j]==S]
        winner=min(cand,key=lambda j:sum(abs(F(x,n)-a) for x,a in zip(h,source[j]))) if cand else None
        action[h]=winner
        c=factorial(n)//prod(factorial(e) for e in h)
        for i,q in enumerate(source):
            p=c*prod(v**t for v,t in zip(q,h))
            if winner is not None:
                M[i][winner]+=p
            else:
                for t,x in enumerate(h):
                    H[i][default[t]]+=p*F(x,n)
    for i in range(d):
        assert sum(M[i])+sum(H[i])==1
        assert all(M[i][j]==0 for j in range(d) if not A[j]<=A[i])
    return M,H,action,default

def kernel_test():
    Q=[[F(1),F(0),F(0)],[F(1,4),F(3,4),F(0)],[F(3,4),F(1,4),F(0)],[F(1,5),F(0),F(4,5)]]
    P=[[F(1,2),F(1,2),0,0],[F(1,3),F(1,6),F(1,2),0],[F(1,8),F(1,8),F(3,4),0],[F(1,5),F(1,4),0,F(11,20)]]
    logs=[]
    # Ordered words give an independent calculation of the grouped classifier and its fallback.
    M,H,who,default=classify(Q,P,4)
    for i,q in enumerate(Q):
        row=[F(0)]*4;fall=[F(0)]*4
        for word in product(range(3),repeat=4):
            p=prod(q[t] for t in word);u=who[tuple(word.count(x) for x in range(3))]
            if u is None:fall[default[word[0]]]+=p
            else:row[u]+=p
        assert row==M[i] and fall==H[i]
    for n in (8,16,32):
        M,H,_,_=classify(Q,P,n);B=inv(M)
        sub=[[x-y for x,y in zip(a,b)] for a,b in zip(P,H)]
        G=matmul(B,sub);result=matmul(M,G)
        assert all(all(x+y==z for x,y,z in zip(a,b,c)) for a,b,c in zip(result,H,P))
        assert all(sum(row)==1 for row in G)
        assert all(B[i][j]==0 for i in range(4) for j in range(4) if not mask(Q[j])<=mask(Q[i]))
        if min(map(min,G))>=0:
            logs.append(dict(n=n,smallest_positive=str(min(x for r in G for x in r if x)),
                             corrected_stochastic=True,nonzero_fallback=sum(x>0 for row in H for x in row)))
    assert logs
    return Q,P,logs

def check_layers(Q,P):
    d=len(Q);A=list(map(mask,Q));ys=range(len(P[0]));H={};bands={}
    for y in ys:
        for j in range(d):
            a=sum(min(P[i][y],P[j][y]) for i in range(d) if A[i]<=A[j])
            for i in range(d):
                H[i,j,y]=P[j][y]*min(P[i][y],P[j][y])/a if a and A[i]<=A[j] else F(0)
            assert sum(H[i,j,y] for i in range(d))==P[j][y]
    for i in range(d):
        for y in ys:
            if P[i][y]:
                ratio=max(P[i][y]/P[j][y] for j in range(d) if A[i]<=A[j])
                k=0
                while 2**(k+1)<=ratio:k+=1
                bands.setdefault((i,k),[]).append(y)
    result=[[F(0) for y in ys] for j in Q]
    for (i,k),members in bands.items():
        weight=sum(P[i][y] for y in members);kernel=[]
        for j in range(d):
            row=[H[i,j,y]/(2*weight) if y in members else F(0) for y in ys]
            row.append(1-sum(row));assert row[-1]>=F(1,2);kernel.append(row)
            for y in ys:result[j][y]+=weight*row[y]/d
        for j in range(d):
            for l in range(d):
                if A[j]<=A[l]:assert all(x<=d*2**(k+1)*z for x,z in zip(kernel[j],kernel[l]))
    assert result==[[v/(2*d) for v in row] for row in P]
    return len(bands)

def run():
    Q,P,test=kernel_test()
    return dict(verified=True,rational_reruns=test,ordered_sample_words=3**4,
                nonempty_likelihood_bands=check_layers(Q,P),one_trial_success='1/8',parameter_rows=len(Q))
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--write',type=Path);a=p.parse_args();r=run()
    if a.write:a.write.write_text(json.dumps(r,indent=2)+'\n',encoding='utf8')
    print(json.dumps(r))
